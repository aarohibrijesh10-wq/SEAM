
# SEAM - Conversation Manager
from core.time_manager import TimeManager
from core.ai_engine import AIEngine
from memory.memory_manager import MemoryManager


class ConversationManager:

    def __init__(self):
        self.ai = AIEngine()
        self.memory = MemoryManager()
        self.time_manager = TimeManager()

        self.history = []
        self.max_history = 20

    def send_message(self, message, context="general"):

        # Automatically save useful information
        self.memory.auto_save(message)

        # Retrieve only relevant memories
        stored_memories = self.memory.search_memories(
            message, limit=5
        )

        memory_context = "\n".join(
            item[1] for item in stored_memories
        )

        # Add current message to conversation
        self.history.append({
            "role": "user",
            "content": message
        })

        # Keep complete conversation exchanges
        recent_history = self.history[-self.max_history:]

        if recent_history and recent_history[0]["role"] == "assistant":
           recent_history = recent_history[1:]

        system_prompt = self.ai.personality.get_system_prompt(context)

        if memory_context:
            system_prompt += (
                "\n\nLONG-TERM MEMORY:\n"
                + memory_context
                + "\nUse these memories when relevant."
            )
        # Add current real-time context
        time_context = self.time_manager.get_time_context()

        system_prompt += (
            "\n\nCURRENT TIME CONTEXT:\n"
            f"Date: {time_context['date']}\n"
            f"Time: {time_context['time']}\n"
            f"Day: {time_context['day']}\n"
            f"Timezone: {time_context['timezone']}\n"
            f"Period: {time_context['period']}\n"
            "\nUse this information to understand temporal references. "
            "Prefer natural expressions like 'in two hours' or "
            "'the day after tomorrow' when appropriate. "
            "Do not unnecessarily announce timestamps."
        )
        try:
            response = self.ai.client.chat(
                model=self.ai.model,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    *recent_history
                ]
            )

            answer = response["message"]["content"]

            self.history.append({
                "role": "assistant",
                "content": answer
            })

            return answer

        except Exception as error:
            return f"SEAM encountered an error: {error}"
        
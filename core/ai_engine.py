
# SEAM - Local AI Engine

import ollama

from core.personality import PersonalityEngine
from core.tool_orchestrator import ToolOrchestrator
from core.tool_registry import ToolRegistry


class AIEngine:

    def __init__(self, orchestrator=None):

        self.personality = PersonalityEngine()

        # Initialize the tool system
        self.orchestrator = orchestrator or ToolOrchestrator()

        self.tool_registry = ToolRegistry(self.orchestrator)
        self.tool_registry.register_all()

        # Connect to local Ollama
        self.client = ollama.Client()
        self.model = "qwen2.5:7b"

    def think(self, message, context="general"):

        system_prompt = self.personality.get_system_prompt(context)

        try:
            response = self.client.chat(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            )

            return response.message.content

        except Exception as error:
            return f"SEAM encountered an AI engine error: {error}"

    def respond(self, messages):

        available_tools = self.orchestrator.get_available_tools()

        # Limit repeated tool-calling rounds
        for _ in range(5):

            response = self.client.chat(
                model=self.model,
                messages=messages,
                tools=available_tools
            )

            assistant_message = response.message

            # Preserve the AI response
            messages.append(assistant_message)

            tool_calls = assistant_message.tool_calls or []

            # Return when the AI no longer requests tools
            if not tool_calls:
                return assistant_message.content

            # Execute requested tools
            for tool_call in tool_calls:

                tool_name = tool_call.function.name
                arguments = tool_call.function.arguments

                try:
                    result = self.orchestrator.execute_tool(
                        tool_name,
                        arguments
                    )

                except Exception as error:
                    result = {
                        "status": "error",
                        "message": str(error)
                    }

                # Return the result to the AI
                messages.append({
                    "role": "tool",
                    "tool_name": tool_name,
                    "content": str(result)
                })

        return (
            "SEAM reached its tool-calling limit. "
            "Please try a simpler request."
        )

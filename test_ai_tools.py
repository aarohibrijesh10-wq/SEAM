
# SEAM - Complete AI Tool Cycle Test

import ollama

from core.tool_orchestrator import ToolOrchestrator
from core.tool_registry import ToolRegistry


# 1. Initialize the tool system
orchestrator = ToolOrchestrator()
registry = ToolRegistry(orchestrator)
registry.register_all()

# 2. Initialize Ollama
client = ollama.Client()
model = "qwen2.5:7b"

# 3. Prepare conversation
messages = [
    {
        "role": "user",
        "content": (
            "Use web_search to search for recent "
            "developments in quantum computing. "
            "Then summarize the result."
        )
    }
]

# 4. Ask AI to select a tool
print("\nSEAM: Thinking...")

response = client.chat(
    model=model,
    messages=messages,
    tools=orchestrator.get_available_tools()
)

# 5. Check for tool calls
messages.append(response.message)

tool_calls = response.message.tool_calls or []

if not tool_calls:

    print("\nSEAM:", response.message.content)

else:

    # 6. Execute requested tools
    for call in tool_calls:

        tool_name = call.function.name
        arguments = call.function.arguments

        print(f"\nSEAM: Executing {tool_name}...")
        print("Arguments:", arguments)

        try:
            result = orchestrator.execute_tool(
                tool_name,
                arguments
            )

        except Exception as error:
            result = {
                "status": "error",
                "message": str(error)
            }

        print("Tool result:", result)

        # 7. Return result to the AI
        messages.append({
            "role": "tool",
            "tool_name": tool_name,
            "content": str(result)
        })

    # 8. Ask AI to formulate its final response
    final_response = client.chat(
        model=model,
        messages=messages
    )

    print("\nSEAM FINAL RESPONSE:")
    print(final_response.message.content)



# SEAM - Tool Orchestrator

class ToolOrchestrator:

    def __init__(self):
        self.tools = {}

    # Register a tool
    def register_tool(
        self,
        name,
        function,
        description,
        parameters
    ):
        self.tools[name] = {
            "function": function,
            "description": description,
            "parameters": parameters
        }

    # Get tools available to the AI
    def get_available_tools(self):

        return [
            {
                "type": "function",
                "function": {
                    "name": name,
                    "description": tool["description"],
                    "parameters": tool["parameters"]
                }
            }
            for name, tool in self.tools.items()
        ]

    # Execute a selected tool
    def execute_tool(self, name, arguments):

        if name not in self.tools:
            raise ValueError(
                f"Unknown SEAM tool: {name}"
            )

        if not isinstance(arguments, dict):
            raise TypeError(
                "Tool arguments must be a dictionary."
            )

        return self.tools[name]["function"](**arguments)

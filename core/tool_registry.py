
# SEAM - Tool Registry

class ToolRegistry:

    def __init__(self, orchestrator):
        self.orchestrator = orchestrator

    def register_all(self):

        # Web Research
        web_search_parameters = {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The information to search for."
                }
            },
            "required": ["query"],
            "additionalProperties": False
        }

        self.orchestrator.register_tool(
            name="web_search",
            function=self.web_search,
            description="Search the internet for current information.",
            parameters=web_search_parameters
        )

    def web_search(self, query):

        # Web search integration will be connected later.
        return {
            "status": "not_connected",
            "message": "Web search is not configured yet.",
            "query": query
        }


# SEAM - Tool System Test

from core.tool_orchestrator import ToolOrchestrator
from core.tool_registry import ToolRegistry

# 1. Initialize the orchestrator
orchestrator = ToolOrchestrator()

# 2. Register all tools
registry = ToolRegistry(orchestrator)
registry.register_all()

# 3. Check registered tools
print("\nREGISTERED TOOLS:")
print(orchestrator.tools.keys())

# 4. Check AI-compatible tool definitions
print("\nAVAILABLE TOOLS:")
print(orchestrator.get_available_tools())

# 5. Test tool execution
print("\nEXECUTION TEST:")
result = orchestrator.execute_tool(
    "web_search",
    {"query": "Quantum computing developments"}
)

print(result)

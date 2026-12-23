
from memory.memory_manager import MemoryManager

memory = MemoryManager()

query = input("What would you like SEAM to remember? ")

results = memory.search_memories(query)

print("\nRelevant memories:")

if results:
    for item in results:
        print(item)
else:
    print("No relevant memories found.")

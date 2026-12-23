
# SEAM - Memory Management Console

from memory.memory_manager import MemoryManager

memory = MemoryManager()


def show_memories():

    memories = memory.get_memories()

    print("\n===== SEAM MEMORY DATABASE =====\n")

    if not memories:
        print("No memories stored.")
        return

    for item in memories:
        print(f"ID: {item[0]}")
        print(f"Information: {item[1]}")
        print(f"Category: {item[2]}")
        print("-" * 35)


while True:

    print("\nSEAM MEMORY MANAGER")
    print("1. View memories")
    print("2. Update memory")
    print("3. Delete memory")
    print("4. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        show_memories()

    elif choice == "2":
        show_memories()

        memory_id = int(input("\nEnter memory ID: "))
        information = input("Enter corrected information: ")
        category = input("Enter category (leave blank to keep current): ")

        result = memory.update_memory(
            memory_id,
            information,
            category if category else None
        )

        print(result)

    elif choice == "3":
        show_memories()

        memory_id = int(input("\nEnter memory ID to delete: "))

        confirmation = input("Are you sure? (yes/no): ")

        if confirmation.lower() == "yes":
            print(memory.delete_memory(memory_id))
        else:
            print("Deletion cancelled.")

    elif choice == "4":
        print("SEAM Memory Manager closed.")
        break

    else:
        print("Invalid option.")

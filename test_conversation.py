
# SEAM - Conversation Test

from core.conversation import ConversationManager

seam = ConversationManager()

print("SEAM: Conversation started. Type 'exit' to stop.\n")

while True:
    message = input("You: ")

    if message.lower() == "exit":
        print("SEAM: Conversation ended.")
        break

    response = seam.send_message(message)
    print("\nSEAM:", response, "\n")

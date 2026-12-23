
import asyncio
import json
import websockets

from core.conversation import ConversationManager


HOST = "127.0.0.1"
PORT = 8765

# Initialise SEAM's existing conversation system.
conversation = ConversationManager()

# Prevent simultaneous messages from interfering with conversation history.
conversation_lock = asyncio.Lock()


async def handle_client(websocket):

    print("Godot connected to SEAM.")

    try:
        async for raw_message in websocket:

            try:
                data = json.loads(raw_message)

                if data.get("type") != "message":
                    continue

                user_message = data.get("text", "").strip()

                if not user_message:
                    continue

                print(f"User: {user_message}")

                # Run the synchronous AI engine without blocking WebSockets.
                async with conversation_lock:
                    response = await asyncio.to_thread(
                        conversation.send_message,
                        user_message
                    )

                await websocket.send(json.dumps({
                    "type": "response",
                    "text": response
                }))

                print(f"SEAM: {response}")

            except json.JSONDecodeError:
                await websocket.send(json.dumps({
                    "type": "error",
                    "text": "Invalid message format."
                }))

    except websockets.exceptions.ConnectionClosed:
        print("Godot disconnected from SEAM.")


async def main():

    print("=" * 40)
    print("       SEAM WEBSOCKET SERVER")
    print("=" * 40)

    async with websockets.serve(
        handle_client,
        HOST,
        PORT
    ):
        print(f"SEAM listening on ws://{HOST}:{PORT}")
        print("Waiting for Godot connection...")

        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())

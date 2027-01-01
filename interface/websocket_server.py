
import asyncio
import json
import websockets

from core.conversation import ConversationManager
from auth.auth_manager import AuthManager


HOST = "127.0.0.1"
PORT = 8765

conversation = ConversationManager()
auth_manager = AuthManager()

conversation_lock = asyncio.Lock()


async def handle_client(websocket):

    print("Godot connected to SEAM.")

    authenticated = False

    try:
        async for raw_message in websocket:

            try:
                data = json.loads(raw_message)

                if not isinstance(data, dict):
                    raise ValueError("Invalid message format.")

                message_type = data.get("type")

                # ACCOUNT REGISTRATION
                if message_type == "auth_register":

                    username = data.get("username")
                    password = data.get("password")

                    if not isinstance(username, str) or not isinstance(password, str):
                        success = False
                        message = "Invalid username or password."
                    else:
                        success, message = await asyncio.to_thread(
                            auth_manager.register_user,
                            username,
                            password
                        )

                    if success:
                        authenticated = True
                        print(f"Account created: {username.strip()}")

                    await websocket.send(json.dumps({
                        "type": "auth_result",
                        "action": "register",
                        "success": success,
                        "text": message
                    }))

                    continue

                # ACCOUNT LOGIN
                elif message_type == "auth_login":

                    username = data.get("username")
                    password = data.get("password")

                    if not isinstance(username, str) or not isinstance(password, str):
                        success = False
                    else:
                        success = await asyncio.to_thread(
                            auth_manager.authenticate_user,
                            username,
                            password
                        )

                    authenticated = success

                    await websocket.send(json.dumps({
                        "type": "auth_result",
                        "action": "login",
                        "success": success,
                        "text": (
                            "Sign-in successful."
                            if success
                            else "Invalid username or password."
                        )
                    }))

                    continue

                # CHAT
                elif message_type == "message":

                    if not authenticated:
                        await websocket.send(json.dumps({
                            "type": "error",
                            "text": "Please sign in first."
                        }))
                        continue

                    user_message = data.get("text", "").strip()

                    if not user_message:
                        continue

                    print(f"User: {user_message}")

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

                else:
                    await websocket.send(json.dumps({
                        "type": "error",
                        "text": "Unknown message type."
                    }))

            except (json.JSONDecodeError, ValueError):
                await websocket.send(json.dumps({
                    "type": "error",
                    "text": "Invalid message format."
                }))

            except Exception as error:
                print(f"Server error: {error}")

                await websocket.send(json.dumps({
                    "type": "error",
                    "text": "An internal server error occurred."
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

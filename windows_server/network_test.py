import asyncio
import json
import os

import websockets


# SERVER_IP = "127.0.0.1"

SERVER_IP = "192.168.1.4"
SERVER_PORT = 8765


async def test_connection():

    uri = f"ws://{SERVER_IP}:{SERVER_PORT}"

    token = os.getenv("BED_REMOTE_AUTH_TOKEN")

    if not token:
        print("ERROR: BED_REMOTE_AUTH_TOKEN is not set.")
        return

    print(f"Connecting to {uri}...")

    try:
        async with websockets.connect(uri) as websocket:

            print("✓ WebSocket connection successful")

            # --------------------------------------------
            # Authentication
            # --------------------------------------------

            auth_message = {
                "type": "auth",
                "token": token
            }

            await websocket.send(
                json.dumps(auth_message)
            )

            response = await websocket.recv()

            print("\nAuthentication response:")
            print(response)

            response_data = json.loads(response)

            if response_data.get("status") != "ok":
                print("\n✗ Authentication failed")
                return

            print("✓ Authentication successful")

            # --------------------------------------------
            # Ping
            # --------------------------------------------

            print("\nSending ping...")

            await websocket.send(
                json.dumps({
                    "type": "ping"
                })
            )

            response = await websocket.recv()

            print("Ping response:")
            print(response)

            # --------------------------------------------
            # Mouse movement
            # --------------------------------------------

            print("\nSending mouse movement command...")

            await websocket.send(
                json.dumps({
                    "type": "command",
                    "command": "mouse_move",
                    "data": {
                        "dx": 10,
                        "dy": 0
                    }
                })
            )

            response = await websocket.recv()

            print("Mouse command response:")
            print(response)

            print("\n✓ Network + authentication test completed")

    except Exception as e:

        print("\n✗ Test failed")
        print(f"Error: {e}")


if __name__ == "__main__":
    asyncio.run(test_connection())
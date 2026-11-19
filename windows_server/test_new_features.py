import asyncio
import json
import os

import websockets


SERVER_URL = "ws://127.0.0.1:8765"
AUTH_TOKEN = os.getenv(
    "BED_REMOTE_AUTH_TOKEN",
    "bed-remote-test-token-2026"
)


async def send_command(
    websocket,
    command,
    data=None
):

    message = {
        "type": "command",
        "command": command
    }

    if data is not None:
        message["data"] = data

    await websocket.send(
        json.dumps(message)
    )

    response = await websocket.recv()

    print(
        f"{command}: {response}"
    )


async def main():

    async with websockets.connect(
        SERVER_URL
    ) as websocket:

        # Authenticate
        await websocket.send(
            json.dumps({
                "type": "auth",
                "token": AUTH_TOKEN
            })
        )

        response = await websocket.recv()

        print(
            "AUTH:",
            response
        )

        # --------------------------------------------------
        # Horizontal scroll
        # --------------------------------------------------

        await send_command(
            websocket,
            "mouse_horizontal_scroll",
            {"amount": 1}
        )

        await asyncio.sleep(1)

        # --------------------------------------------------
        # Windows key
        # --------------------------------------------------

        await send_command(
            websocket,
            "windows_key"
        )

        await asyncio.sleep(1)

        # --------------------------------------------------
        # Task View
        # --------------------------------------------------

        await send_command(
            websocket,
            "show_task_view"
        )

        await asyncio.sleep(2)

        # --------------------------------------------------
        # Show Desktop
        # --------------------------------------------------

        await send_command(
            websocket,
            "show_desktop"
        )

        await asyncio.sleep(2)

        print()
        print("Basic new-feature tests completed.")

                # --------------------------------------------------
        # Zoom in
        # --------------------------------------------------

        await send_command(
            websocket,
            "zoom_in"
        )

        await asyncio.sleep(1)

        # --------------------------------------------------
        # Zoom out
        # --------------------------------------------------

        await send_command(
            websocket,
            "zoom_out"
        )

        await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(main())
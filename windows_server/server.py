import asyncio
import threading

from config import HOST, PORT
from controllers.mouse_controller import MouseController
from controllers.keyboard_controller import KeyboardController
from controllers.media_controller import MediaController
from network.websocket_server import WebSocketServer
from network.discovery_server import DiscoveryServer

def main():

    print("========================================")
    print(" BED REMOTE - WINDOWS SERVER")
    print("========================================")

    print()
    print("Initializing controllers...")

    mouse_controller = MouseController()
    keyboard_controller = KeyboardController()
    media_controller = MediaController()

    print("✓ Mouse controller ready")
    print("✓ Keyboard controller ready")
    print("✓ Media controller ready")

    print()
    print("Starting discovery server on UDP 8766...")

    discovery_server = DiscoveryServer()

    discovery_thread = threading.Thread(
    target=discovery_server.start,
    daemon=True,
    )

    discovery_thread.start()

    print()
    print(f"Starting WebSocket server on {HOST}:{PORT}")

    server = WebSocketServer(
        mouse_controller=mouse_controller,
        keyboard_controller=keyboard_controller,
        media_controller=media_controller,
        host=HOST,
        port=PORT
    )

    try:
        asyncio.run(server.start())

    except KeyboardInterrupt:
        print()
        print("Server stopped.")


if __name__ == "__main__":
    main()
import asyncio
import json
import socket
import uuid
from datetime import datetime


DISCOVERY_PORT = 8766
WEBSOCKET_PORT = 8765

SERVER_NAME = "Lap Remote"


class DiscoveryServer:
    """
    UDP discovery server.

    Flutter sends a discovery request to UDP port 8766.
    This server responds with the Windows laptop's LAN IP
    and the WebSocket port.
    """

    def __init__(self):
        self.server_id = str(uuid.uuid4())
        self.transport = None
        self.protocol = None

    def get_local_ip(self):
        """
        Determine the LAN IP address of this Windows machine.

        This does not hard-code an IP address.
        """
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

        try:
            # This does not actually send data.
            # It lets Windows determine which local interface
            # would be used to reach the network.
            sock.connect(("8.8.8.8", 80))
            local_ip = sock.getsockname()[0]
        except Exception:
            local_ip = "127.0.0.1"
        finally:
            sock.close()

        return local_ip

    def build_response(self):
        """
        Build the discovery response sent to Flutter.
        """

        local_ip = self.get_local_ip()

        response = {
            "type": "lap_remote_discovery_response",
            "server_name": SERVER_NAME,
            "server_id": self.server_id,
            "ip": local_ip,
            "websocket_port": WEBSOCKET_PORT,
            "discovery_port": DISCOVERY_PORT,
            "protocol_version": 1,
            "timestamp": datetime.now().isoformat(),
        }

        return json.dumps(response).encode("utf-8")

    def start(self):
        """
        Start the UDP discovery server.
        """

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        class DiscoveryProtocol(asyncio.DatagramProtocol):

            def __init__(protocol_self, parent):
                protocol_self.parent = parent

            def connection_made(protocol_self, transport):
                protocol_self.transport = transport
                self.transport = transport
                self.protocol = protocol_self

                local_ip = self.get_local_ip()

                print()
                print("=" * 60)
                print("Lap Remote Discovery Server")
                print("=" * 60)
                print(f"Discovery IP : 0.0.0.0")
                print(f"Discovery Port : {DISCOVERY_PORT}")
                print(f"Windows LAN IP : {local_ip}")
                print(f"WebSocket Port : {WEBSOCKET_PORT}")
                print("=" * 60)
                print("Waiting for Flutter discovery requests...")
                print()

            def datagram_received(protocol_self, data, addr):
                try:
                    message = data.decode("utf-8").strip()

                    print(
                        f"[DISCOVERY] Request from "
                        f"{addr[0]}:{addr[1]} -> {message}"
                    )

                    try:
                        request = json.loads(message)
                    except json.JSONDecodeError:
                        request = {}

                    if request.get("type") != "lap_remote_discovery":
                        print("[DISCOVERY] Ignored unknown request")
                        return

                    response = self.build_response()

                    protocol_self.transport.sendto(
                        response,
                        addr,
                    )

                    print(
                        f"[DISCOVERY] Response sent to "
                        f"{addr[0]}:{addr[1]}"
                    )

                except Exception as exc:
                    print(f"[DISCOVERY] Error: {exc}")

            def error_received(protocol_self, exc):
                print(f"[DISCOVERY] Socket error: {exc}")

            def connection_lost(protocol_self, exc):
                print("[DISCOVERY] Server stopped")

        async def run():
            transport, _ = await loop.create_datagram_endpoint(
                lambda: DiscoveryProtocol(self),
                local_addr=("0.0.0.0", DISCOVERY_PORT),
                allow_broadcast=True,
                reuse_port=False,
            )

            self.transport = transport

            try:
                await asyncio.Future()
            finally:
                transport.close()

        try:
            loop.run_until_complete(run())
        except KeyboardInterrupt:
            print()
            print("[DISCOVERY] Shutting down...")
        finally:
            loop.close()


if __name__ == "__main__":
    DiscoveryServer().start()
import asyncio
import websockets

from network.authentication import (
    Authentication,
    AuthenticationError
)

from network.protocol import (
    Protocol,
    ProtocolError,
    MessageType,
    CommandType
)


class WebSocketServer:

    def __init__(
        self,
        mouse_controller,
        keyboard_controller,
        media_controller,
        host="0.0.0.0",
        port=8765
    ):

        self.mouse = mouse_controller
        self.keyboard = keyboard_controller
        self.media = media_controller

        self.host = host
        self.port = port

        self.authentication = Authentication()

    # ========================================================
    # Response
    # ========================================================

    async def send_response(
        self,
        websocket,
        status,
        message=None
    ):

        response = {
            "status": status
        }

        if message:

            response["message"] = message

        await websocket.send(
            Protocol.encode(
                response
            )
        )

    # ========================================================
    # Command handler
    # ========================================================

    async def handle_command(
        self,
        command,
        data
    ):

        # ----------------------------------------------------
        # Mouse movement
        # ----------------------------------------------------

        if command == CommandType.MOUSE_MOVE:

            self.mouse.move(
                data.get("dx", 0),
                data.get("dy", 0)
            )

        # ----------------------------------------------------
        # Mouse clicks
        # ----------------------------------------------------

        elif command == CommandType.MOUSE_LEFT_CLICK:

            self.mouse.left_click()

        elif command == CommandType.MOUSE_RIGHT_CLICK:

            self.mouse.right_click()

        elif command == CommandType.MOUSE_DOUBLE_CLICK:

            self.mouse.double_click()

        # ----------------------------------------------------
        # Vertical scrolling
        # ----------------------------------------------------

        elif command == CommandType.MOUSE_SCROLL:

            self.mouse.scroll(
                data.get("amount", 0)
            )

        # ----------------------------------------------------
        # Horizontal scrolling
        # ----------------------------------------------------

        elif command == CommandType.MOUSE_HORIZONTAL_SCROLL:

            self.mouse.scroll_horizontal(
                data.get("amount", 0)
            )

        # ----------------------------------------------------
        # Zoom
        # ----------------------------------------------------

        elif command == CommandType.ZOOM_IN:

            self.keyboard.zoom_in()

        elif command == CommandType.ZOOM_OUT:

            self.keyboard.zoom_out()

        # ----------------------------------------------------
        # Keyboard
        # ----------------------------------------------------

        elif command == CommandType.KEY_PRESS:

            self.keyboard.press(
                data["key"]
            )

        elif command == CommandType.KEY_TYPE:

            self.keyboard.type_text(
                data["text"]
            )

        elif command == CommandType.KEY_HOTKEY:

            self.keyboard.hotkey(
                *data["keys"]
            )

        # ----------------------------------------------------
        # Windows key
        # ----------------------------------------------------

        elif command == CommandType.WINDOWS_KEY:

            self.keyboard.windows_key()

        # ----------------------------------------------------
        # Application switching
        # ----------------------------------------------------

        elif command == CommandType.SWITCH_APP_NEXT:

            self.keyboard.switch_app_next()

        elif command == CommandType.SWITCH_APP_PREVIOUS:

            self.keyboard.switch_app_previous()

        # ----------------------------------------------------
        # Windows Task View
        # ----------------------------------------------------

        elif command == CommandType.SHOW_TASK_VIEW:

            self.keyboard.show_task_view()

        # ----------------------------------------------------
        # Show desktop / minimize all
        # ----------------------------------------------------

        elif command == CommandType.SHOW_DESKTOP:

            self.keyboard.show_desktop()

        # ----------------------------------------------------
        # Virtual desktops
        # ----------------------------------------------------

        elif command == CommandType.SWITCH_DESKTOP_NEXT:

            self.keyboard.switch_desktop_next()

        elif command == CommandType.SWITCH_DESKTOP_PREVIOUS:

            self.keyboard.switch_desktop_previous()

        # ----------------------------------------------------
        # Media
        # ----------------------------------------------------

        elif command == CommandType.VOLUME_UP:

            self.media.volume_up()

        elif command == CommandType.VOLUME_DOWN:

            self.media.volume_down()

        elif command == CommandType.MUTE:

            self.media.mute()

        elif command == CommandType.PLAY_PAUSE:

            self.media.play_pause()

        elif command == CommandType.NEXT_TRACK:

            self.media.next_track()

        elif command == CommandType.PREVIOUS_TRACK:

            self.media.previous_track()

        # ----------------------------------------------------
        # Unknown command
        # ----------------------------------------------------

        else:

            raise ProtocolError(
                f"Unknown command: {command}"
            )

    # ========================================================
    # WebSocket handler
    # ========================================================

    async def handler(
        self,
        websocket
    ):

        authenticated = False

        try:

            async for raw_message in websocket:

                try:

                    message = Protocol.decode(
                        raw_message
                    )

                    message_type = message["type"]

                    # ========================================
                    # Authentication
                    # ========================================

                    if message_type == MessageType.AUTH:

                        token = Protocol.validate_auth(
                            message
                        )

                        try:

                            self.authentication.require(
                                token
                            )

                            authenticated = True

                            await self.send_response(
                                websocket,
                                "ok",
                                "authenticated"
                            )

                        except AuthenticationError:

                            await self.send_response(
                                websocket,
                                "error",
                                "authentication_failed"
                            )

                            await websocket.close()

                            return

                        continue

                    # ========================================
                    # Authentication required
                    # ========================================

                    if not authenticated:

                        await self.send_response(
                            websocket,
                            "error",
                            "authentication_required"
                        )

                        await websocket.close()

                        return

                    # ========================================
                    # Ping
                    # ========================================

                    if message_type == MessageType.PING:

                        await self.send_response(
                            websocket,
                            "ok",
                            "pong"
                        )

                        continue

                    # ========================================
                    # Command
                    # ========================================

                    if message_type == MessageType.COMMAND:

                        command, data = (
                            Protocol.validate_command(
                                message
                            )
                        )

                        await self.handle_command(
                            command,
                            data
                        )

                        await self.send_response(
                            websocket,
                            "ok"
                        )

                        continue

                    # ========================================
                    # Unknown message type
                    # ========================================

                    raise ProtocolError(
                        f"Unknown message type: {message_type}"
                    )

                except (
                    ProtocolError,
                    KeyError,
                    TypeError,
                    ValueError
                ) as e:

                    await self.send_response(
                        websocket,
                        "error",
                        str(e)
                    )

                except Exception as e:

                    await self.send_response(
                        websocket,
                        "error",
                        f"Command execution failed: {e}"
                    )

        except websockets.exceptions.ConnectionClosed:

            pass

    # ========================================================
    # Start server
    # ========================================================

    async def start(self):

        print(
            f"WebSocket server listening on "
            f"{self.host}:{self.port}"
        )

        async with websockets.serve(
            self.handler,
            self.host,
            self.port
        ):

            await asyncio.Future()
import json


class ProtocolError(Exception):
    pass


class MessageType:

    AUTH = "auth"
    COMMAND = "command"
    PING = "ping"


class CommandType:

    # ========================================================
    # Mouse
    # ========================================================

    MOUSE_MOVE = "mouse_move"

    MOUSE_LEFT_CLICK = "mouse_left_click"

    MOUSE_RIGHT_CLICK = "mouse_right_click"

    MOUSE_DOUBLE_CLICK = "mouse_double_click"

    MOUSE_SCROLL = "mouse_scroll"

    MOUSE_HORIZONTAL_SCROLL = "mouse_horizontal_scroll"

    # ========================================================
    # Zoom
    # ========================================================

    ZOOM_IN = "zoom_in"

    ZOOM_OUT = "zoom_out"
    # ========================================================
    # Keyboard
    # ========================================================

    KEY_PRESS = "key_press"

    KEY_TYPE = "key_type"

    KEY_HOTKEY = "key_hotkey"

    # ========================================================
    # Windows / navigation
    # ========================================================

    WINDOWS_KEY = "windows_key"

    SWITCH_APP_NEXT = "switch_app_next"

    SWITCH_APP_PREVIOUS = "switch_app_previous"

    SHOW_TASK_VIEW = "show_task_view"

    SHOW_DESKTOP = "show_desktop"

    SWITCH_DESKTOP_NEXT = "switch_desktop_next"

    SWITCH_DESKTOP_PREVIOUS = "switch_desktop_previous"

    # ========================================================
    # Media
    # ========================================================

    VOLUME_UP = "volume_up"

    VOLUME_DOWN = "volume_down"

    MUTE = "mute"

    PLAY_PAUSE = "play_pause"

    NEXT_TRACK = "next_track"

    PREVIOUS_TRACK = "previous_track"


class Protocol:

    @staticmethod
    def decode(raw_message):

        try:

            message = json.loads(
                raw_message
            )

        except json.JSONDecodeError as e:

            raise ProtocolError(
                f"Invalid JSON: {e}"
            )

        if not isinstance(message, dict):

            raise ProtocolError(
                "Message must be a JSON object"
            )

        if "type" not in message:

            raise ProtocolError(
                "Message type is missing"
            )

        return message

    @staticmethod
    def encode(message):

        return json.dumps(
            message
        )

    @staticmethod
    def validate_auth(message):

        if message.get("type") != MessageType.AUTH:

            raise ProtocolError(
                "Expected authentication message"
            )

        token = message.get(
            "token"
        )

        if not token:

            raise ProtocolError(
                "Authentication token is missing"
            )

        return token

    @staticmethod
    def validate_command(message):

        if message.get("type") != MessageType.COMMAND:

            raise ProtocolError(
                "Expected command message"
            )

        command = message.get(
            "command"
        )

        if not command:

            raise ProtocolError(
                "Command is missing"
            )

        return command, message.get(
            "data",
            {}
        )
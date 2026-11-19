import ctypes
import time


# ============================================================
# Windows types
# ============================================================

DWORD = ctypes.c_ulong
WORD = ctypes.c_ushort
UINT = ctypes.c_uint
ULONG_PTR = ctypes.c_size_t


# ============================================================
# INPUT constants
# ============================================================

INPUT_MOUSE = 0
INPUT_KEYBOARD = 1
INPUT_HARDWARE = 2


# Keyboard flags
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004


# ============================================================
# MOUSEINPUT
# Required because INPUT contains a union that includes
# mouse, keyboard and hardware input.
# ============================================================

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", DWORD),
        ("dwFlags", DWORD),
        ("time", DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


# ============================================================
# KEYBDINPUT
# ============================================================

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", WORD),
        ("wScan", WORD),
        ("dwFlags", DWORD),
        ("time", DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


# ============================================================
# HARDWAREINPUT
# ============================================================

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", DWORD),
        ("wParamL", WORD),
        ("wParamH", WORD),
    ]


# ============================================================
# INPUT UNION
# ============================================================

class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT),
    ]


# ============================================================
# INPUT structure
# ============================================================

class INPUT(ctypes.Structure):
    _anonymous_ = ("u",)

    _fields_ = [
        ("type", DWORD),
        ("u", INPUT_UNION),
    ]


# ============================================================
# Keyboard API
# ============================================================

class KeyboardAPI:

    # --------------------------------------------------------
    # Virtual-key codes
    # --------------------------------------------------------

    KEY_MAP = {
        "backspace": 0x08,
        "tab": 0x09,
        "enter": 0x0D,

        "shift": 0x10,
        "ctrl": 0x11,
        "alt": 0x12,

        "pause": 0x13,
        "capslock": 0x14,

        "esc": 0x1B,
        "escape": 0x1B,

        "space": 0x20,

        "pageup": 0x21,
        "pagedown": 0x22,

        "end": 0x23,
        "home": 0x24,

        "left": 0x25,
        "up": 0x26,
        "right": 0x27,
        "down": 0x28,

        "printscreen": 0x2C,
        "insert": 0x2D,
        "delete": 0x2E,

        # Windows key
        "win": 0x5B,
        "windows": 0x5B,

        # Function keys
        "f1": 0x70,
        "f2": 0x71,
        "f3": 0x72,
        "f4": 0x73,
        "f5": 0x74,
        "f6": 0x75,
        "f7": 0x76,
        "f8": 0x77,
        "f9": 0x78,
        "f10": 0x79,
        "f11": 0x7A,
        "f12": 0x7B,

        # Numpad
        "num0": 0x60,
        "num1": 0x61,
        "num2": 0x62,
        "num3": 0x63,
        "num4": 0x64,
        "num5": 0x65,
        "num6": 0x66,
        "num7": 0x67,
        "num8": 0x68,
        "num9": 0x69,
    }

    # --------------------------------------------------------
    # Initialization
    # --------------------------------------------------------

    def __init__(self):

        self.user32 = ctypes.WinDLL(
            "user32",
            use_last_error=True
        )

        self.user32.SendInput.argtypes = [
            UINT,
            ctypes.POINTER(INPUT),
            ctypes.c_int
        ]

        self.user32.SendInput.restype = UINT

    # ========================================================
    # Internal methods
    # ========================================================

    def _send_key(self, vk, flags=0):

        keyboard_input = KEYBDINPUT(
            wVk=vk,
            wScan=0,
            dwFlags=flags,
            time=0,
            dwExtraInfo=0
        )

        input_event = INPUT(
            type=INPUT_KEYBOARD,
            ki=keyboard_input
        )

        result = self.user32.SendInput(
            1,
            ctypes.byref(input_event),
            ctypes.sizeof(INPUT)
        )

        if result != 1:

            error_code = ctypes.get_last_error()

            raise OSError(
                error_code,
                f"SendInput failed with error code {error_code}"
            )

    # --------------------------------------------------------
    # Key down
    # --------------------------------------------------------

    def _key_down(self, vk):

        self._send_key(
            vk,
            0
        )

    # --------------------------------------------------------
    # Key up
    # --------------------------------------------------------

    def _key_up(self, vk):

        self._send_key(
            vk,
            KEYEVENTF_KEYUP
        )

    # --------------------------------------------------------
    # Resolve key name
    # --------------------------------------------------------

    def _resolve_key(self, key):

        key = str(key).lower()

        # Special key
        if key in self.KEY_MAP:
            return self.KEY_MAP[key]

        # Single character
        if len(key) == 1:

            character = key.upper()

            return ord(character)

        raise ValueError(
            f"Unsupported key: {key}"
        )

    # ========================================================
    # Public keyboard operations
    # ========================================================

    # def press(self, key):

    #     vk = self._resolve_key(key)

    #     self._key_down(vk)

    #     self._key_up(vk)


    def press(self, key):

        vk = self._resolve_key(key)

        self._key_down(vk)

        self._key_up(vk)

    # ========================================================
    # Key down
    # ========================================================

    def key_down(self, key):

        """
        Hold a key down.
        """

        vk = self._resolve_key(key)

        self._key_down(vk)

    # ========================================================
    # Key up
    # ========================================================

    def key_up(self, key):

        """
        Release a key.
        """

        vk = self._resolve_key(key)

        self._key_up(vk)


    # --------------------------------------------------------
    # Hotkey
    # --------------------------------------------------------

    def hotkey(self, *keys):

        if not keys:
            raise ValueError(
                "At least one key is required"
            )

        resolved_keys = [
            self._resolve_key(key)
            for key in keys
        ]

        try:

            # Press keys in order
            for vk in resolved_keys:
                self._key_down(vk)

            # Small delay so Windows receives
            # the complete combination correctly
            time.sleep(0.03)

        finally:

            # Release in reverse order
            for vk in reversed(resolved_keys):
                self._key_up(vk)

    # ========================================================
    # Unicode text input
    # ========================================================

    def _send_unicode_character(self, code_point):

        # Key down
        down = KEYBDINPUT(
            wVk=0,
            wScan=code_point,
            dwFlags=KEYEVENTF_UNICODE,
            time=0,
            dwExtraInfo=0
        )

        # Key up
        up = KEYBDINPUT(
            wVk=0,
            wScan=code_point,
            dwFlags=(
                KEYEVENTF_UNICODE |
                KEYEVENTF_KEYUP
            ),
            time=0,
            dwExtraInfo=0
        )

        events = (INPUT * 2)(
            INPUT(
                type=INPUT_KEYBOARD,
                ki=down
            ),
            INPUT(
                type=INPUT_KEYBOARD,
                ki=up
            )
        )

        result = self.user32.SendInput(
            2,
            events,
            ctypes.sizeof(INPUT)
        )

        if result != 2:

            error_code = ctypes.get_last_error()

            raise OSError(
                error_code,
                f"Unicode SendInput failed with error code {error_code}"
            )

    # --------------------------------------------------------
    # Type text
    # --------------------------------------------------------

    def type_text(self, text):

        if not isinstance(text, str):
            raise TypeError(
                "text must be a string"
            )

        for character in text:

            code_point = ord(character)

            # Basic Multilingual Plane
            if code_point <= 0xFFFF:

                self._send_unicode_character(
                    code_point
                )

            else:

                # Convert Unicode code point
                # into UTF-16 surrogate pair

                code_point -= 0x10000

                high_surrogate = (
                    0xD800 +
                    (code_point >> 10)
                )

                low_surrogate = (
                    0xDC00 +
                    (code_point & 0x3FF)
                )

                self._send_unicode_character(
                    high_surrogate
                )

                self._send_unicode_character(
                    low_surrogate
                )

    # ========================================================
    # Convenience operations
    # ========================================================

    def copy(self):

        self.hotkey(
            "ctrl",
            "c"
        )

    def paste(self):

        self.hotkey(
            "ctrl",
            "v"
        )

    def windows_key(self):

        self.press(
            "windows"
        )

    def print_screen(self):

        self.press(
            "printscreen"
        )

    def alt_tab(self):

        self.hotkey(
            "alt",
            "tab"
        )

    def enter(self):

        self.press(
            "enter"
        )

    def backspace(self):

        self.press(
            "backspace"
        )
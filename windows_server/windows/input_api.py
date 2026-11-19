import ctypes
import time


DWORD = ctypes.c_ulong
LONG = ctypes.c_long
WORD = ctypes.c_ushort
UINT = ctypes.c_uint
ULONG_PTR = ctypes.c_size_t


INPUT_MOUSE = 0


# ============================================================
# Mouse event flags
# ============================================================

MOUSEEVENTF_MOVE = 0x0001

MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004

MOUSEEVENTF_RIGHTDOWN = 0x0008
MOUSEEVENTF_RIGHTUP = 0x0010

MOUSEEVENTF_MIDDLEDOWN = 0x0020
MOUSEEVENTF_MIDDLEUP = 0x0040

MOUSEEVENTF_WHEEL = 0x0800

# Horizontal wheel
MOUSEEVENTF_HWHEEL = 0x1000


# ============================================================
# Wheel
# ============================================================

WHEEL_DELTA = 120


# ============================================================
# Windows INPUT structures
# ============================================================

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", LONG),
        ("dy", LONG),
        ("mouseData", DWORD),
        ("dwFlags", DWORD),
        ("time", DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", WORD),
        ("wScan", WORD),
        ("dwFlags", DWORD),
        ("time", DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", DWORD),
        ("wParamL", WORD),
        ("wParamH", WORD),
    ]


class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT),
    ]


class INPUT(ctypes.Structure):
    _anonymous_ = ("u",)

    _fields_ = [
        ("type", DWORD),
        ("u", INPUT_UNION),
    ]


# ============================================================
# Input API
# ============================================================

class InputAPI:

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
    # Internal mouse input
    # ========================================================

    def _send_mouse_input(
        self,
        dx=0,
        dy=0,
        mouse_data=0,
        flags=0
    ):

        mouse_input = MOUSEINPUT(
            dx=int(dx),
            dy=int(dy),
            mouseData=int(mouse_data),
            dwFlags=int(flags),
            time=0,
            dwExtraInfo=0
        )

        input_event = INPUT(
            type=INPUT_MOUSE,
            mi=mouse_input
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
                f"SendInput failed: {error_code}"
            )

    # ========================================================
    # Mouse movement
    # ========================================================

    def move_relative(self, dx, dy):

        self._send_mouse_input(
            dx=dx,
            dy=dy,
            flags=MOUSEEVENTF_MOVE
        )

    # ========================================================
    # Left click
    # ========================================================

    def left_click(self):

        self._send_mouse_input(
            flags=MOUSEEVENTF_LEFTDOWN
        )

        self._send_mouse_input(
            flags=MOUSEEVENTF_LEFTUP
        )

    # ========================================================
    # Right click
    # ========================================================

    def right_click(self):

        self._send_mouse_input(
            flags=MOUSEEVENTF_RIGHTDOWN
        )

        self._send_mouse_input(
            flags=MOUSEEVENTF_RIGHTUP
        )

    # ========================================================
    # Double click
    # ========================================================

    def double_click(self):

        self.left_click()

        time.sleep(0.05)

        self.left_click()

    # ========================================================
    # Vertical scroll
    # ========================================================

    def scroll(self, amount):

        wheel_value = int(
            amount * WHEEL_DELTA
        )

        if wheel_value == 0:
            return

        self._send_mouse_input(
            mouse_data=wheel_value,
            flags=MOUSEEVENTF_WHEEL
        )

    # ========================================================
    # Horizontal scroll
    # ========================================================

    def scroll_horizontal(self, amount):

        wheel_value = int(
            amount * WHEEL_DELTA
        )

        if wheel_value == 0:
            return

        self._send_mouse_input(
            mouse_data=wheel_value,
            flags=MOUSEEVENTF_HWHEEL
        )

    # ========================================================
    # Zoom
    # ========================================================

    def zoom_in(self):

        """
        Zoom in using Ctrl + mouse wheel.
        """

        self.scroll(1)

    def zoom_out(self):

        """
        Zoom out using Ctrl + mouse wheel.
        """

        self.scroll(-1)
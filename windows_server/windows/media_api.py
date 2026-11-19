import ctypes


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


# ============================================================
# Keyboard event flags
# ============================================================

KEYEVENTF_KEYUP = 0x0002


# ============================================================
# Windows media virtual-key codes
# ============================================================

VK_VOLUME_MUTE = 0xAD
VK_VOLUME_DOWN = 0xAE
VK_VOLUME_UP = 0xAF

VK_MEDIA_NEXT_TRACK = 0xB0
VK_MEDIA_PREV_TRACK = 0xB1
VK_MEDIA_PLAY_PAUSE = 0xB3


# ============================================================
# MOUSEINPUT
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
# Media API
# ============================================================

class MediaAPI:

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
    # Internal media key method
    # ========================================================

    def _press_media_key(self, vk):

        # ----------------------------------------------------
        # Key down
        # ----------------------------------------------------

        down = KEYBDINPUT(
            wVk=vk,
            wScan=0,
            dwFlags=0,
            time=0,
            dwExtraInfo=0
        )

        # ----------------------------------------------------
        # Key up
        # ----------------------------------------------------

        up = KEYBDINPUT(
            wVk=vk,
            wScan=0,
            dwFlags=KEYEVENTF_KEYUP,
            time=0,
            dwExtraInfo=0
        )

        # ----------------------------------------------------
        # Create two INPUT events
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # Send to Windows
        # ----------------------------------------------------

        result = self.user32.SendInput(
            2,
            events,
            ctypes.sizeof(INPUT)
        )

        # ----------------------------------------------------
        # Error handling
        # ----------------------------------------------------

        if result != 2:

            error_code = ctypes.get_last_error()

            raise OSError(
                error_code,
                f"Media key SendInput failed with error code {error_code}"
            )

    # ========================================================
    # Volume controls
    # ========================================================

    def volume_up(self):

        self._press_media_key(
            VK_VOLUME_UP
        )

    def volume_down(self):

        self._press_media_key(
            VK_VOLUME_DOWN
        )

    def mute(self):

        self._press_media_key(
            VK_VOLUME_MUTE
        )

    # ========================================================
    # Media controls
    # ========================================================

    def play_pause(self):

        self._press_media_key(
            VK_MEDIA_PLAY_PAUSE
        )

    def next_track(self):

        self._press_media_key(
            VK_MEDIA_NEXT_TRACK
        )

    def previous_track(self):

        self._press_media_key(
            VK_MEDIA_PREV_TRACK
        )
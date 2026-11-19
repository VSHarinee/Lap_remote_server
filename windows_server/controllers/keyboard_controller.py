# from windows.keyboard_api import KeyboardAPI


# class KeyboardController:

#     def __init__(self):

#         self.keyboard_api = KeyboardAPI()

#     # ========================================================
#     # Text
#     # ========================================================

#     def type_text(self, text):

#         """
#         Type text using the native keyboard API.
#         """

#         self.keyboard_api.type_text(
#             text
#         )

#     # ========================================================
#     # Single key
#     # ========================================================

#     def press(self, key):

#         """
#         Press a single key.
#         """

#         self.keyboard_api.press(
#             key
#         )

#     # ========================================================
#     # Hotkey
#     # ========================================================

#     def hotkey(self, *keys):

#         """
#         Press a keyboard combination.

#         Examples:
#             hotkey("ctrl", "c")
#             hotkey("alt", "tab")
#         """

#         self.keyboard_api.hotkey(
#             *keys
#         )

#     # ========================================================
#     # Clipboard
#     # ========================================================

#     def copy(self):

#         """
#         Ctrl + C
#         """

#         self.keyboard_api.copy()

#     def paste(self):

#         """
#         Ctrl + V
#         """

#         self.keyboard_api.paste()

#     # ========================================================
#     # Windows key
#     # ========================================================

#     def windows_key(self):

#         """
#         Press the Windows key.
#         """

#         self.keyboard_api.windows_key()

#     # ========================================================
#     # Print screen
#     # ========================================================

#     def print_screen(self):

#         """
#         Press Print Screen.
#         """

#         self.keyboard_api.print_screen()

#     # ========================================================
#     # Alt + Tab
#     # ========================================================

#     def alt_tab(self):

#         """
#         Alt + Tab.
#         """

#         self.keyboard_api.alt_tab()

#     # ========================================================
#     # Next application
#     # ========================================================

#     def switch_app_next(self):

#         """
#         Switch to the next application/window.

#         Equivalent to:
#             Alt + Tab
#         """

#         self.keyboard_api.hotkey(
#             "alt",
#             "tab"
#         )

#     # ========================================================
#     # Previous application
#     # ========================================================

#     def switch_app_previous(self):

#         """
#         Switch to the previous application/window.

#         Equivalent to:
#             Alt + Shift + Tab
#         """

#         self.keyboard_api.hotkey(
#             "alt",
#             "shift",
#             "tab"
#         )

#     # ========================================================
#     # Task View
#     # ========================================================

#     def show_task_view(self):

#         """
#         Open Windows Task View.

#         Equivalent to:
#             Windows + Tab
#         """

#         self.keyboard_api.hotkey(
#             "win",
#             "tab"
#         )

#     # ========================================================
#     # Show desktop
#     # ========================================================

#     def show_desktop(self):

#         """
#         Show desktop / minimize all visible windows.

#         Equivalent to:
#             Windows + D
#         """

#         self.keyboard_api.hotkey(
#             "win",
#             "d"
#         )

#     # ========================================================
#     # Next virtual desktop
#     # ========================================================

#     def switch_desktop_next(self):

#         """
#         Switch to the next virtual desktop.

#         Equivalent to:
#             Windows + Ctrl + Right
#         """

#         self.keyboard_api.hotkey(
#             "win",
#             "ctrl",
#             "right"
#         )

#     # ========================================================
#     # Previous virtual desktop
#     # ========================================================

#     def switch_desktop_previous(self):

#         """
#         Switch to the previous virtual desktop.

#         Equivalent to:
#             Windows + Ctrl + Left
#         """

#         self.keyboard_api.hotkey(
#             "win",
#             "ctrl",
#             "left"
#         )

#     # ========================================================
#     # Enter
#     # ========================================================

#     def enter(self):

#         """
#         Press Enter.
#         """

#         self.keyboard_api.enter()

#     # ========================================================
#     # Backspace
#     # ========================================================

#     def backspace(self):

#         """
#         Press Backspace.
#         """

#         self.keyboard_api.backspace()

#     # ========================================================
#     # Zoom
#     # ========================================================

#     def zoom_in(self):

#         """
#         Zoom in.

#         Equivalent to:
#             Ctrl + +
#         """

#         self.keyboard_api.hotkey(
#             "ctrl",
#             "+"
#         )

#     def zoom_out(self):

#         """
#         Zoom out.

#         Equivalent to:
#             Ctrl + -
#         """

#         self.keyboard_api.hotkey(
#             "ctrl",
#             "-"
#         )

from windows.keyboard_api import KeyboardAPI
from windows.input_api import InputAPI


class KeyboardController:

    def __init__(self):

        self.keyboard_api = KeyboardAPI()
        self.input_api = InputAPI()

    # ========================================================
    # Text
    # ========================================================

    def type_text(self, text):

        """
        Type text using the native keyboard API.
        """

        self.keyboard_api.type_text(
            text
        )

    # ========================================================
    # Single key
    # ========================================================

    def press(self, key):

        """
        Press a single key.
        """

        self.keyboard_api.press(
            key
        )

    # ========================================================
    # Hotkey
    # ========================================================

    def hotkey(self, *keys):

        """
        Press a keyboard combination.

        Examples:
            hotkey("ctrl", "c")
            hotkey("alt", "tab")
        """

        self.keyboard_api.hotkey(
            *keys
        )

    # ========================================================
    # Clipboard
    # ========================================================

    def copy(self):

        """
        Ctrl + C
        """

        self.keyboard_api.copy()

    def paste(self):

        """
        Ctrl + V
        """

        self.keyboard_api.paste()

    # ========================================================
    # Windows key
    # ========================================================

    def windows_key(self):

        """
        Press the Windows key.
        """

        self.keyboard_api.windows_key()

    # ========================================================
    # Print screen
    # ========================================================

    def print_screen(self):

        """
        Press Print Screen.
        """

        self.keyboard_api.print_screen()

    # ========================================================
    # Alt + Tab
    # ========================================================

    def alt_tab(self):

        """
        Alt + Tab.
        """

        self.keyboard_api.alt_tab()

    # ========================================================
    # Next application
    # ========================================================

    def switch_app_next(self):

        """
        Switch to the next application/window.

        Equivalent to:
            Alt + Tab
        """

        self.keyboard_api.hotkey(
            "alt",
            "tab"
        )

    # ========================================================
    # Previous application
    # ========================================================

    def switch_app_previous(self):

        """
        Switch to the previous application/window.

        Equivalent to:
            Alt + Shift + Tab
        """

        self.keyboard_api.hotkey(
            "alt",
            "shift",
            "tab"
        )

    # ========================================================
    # Task View
    # ========================================================

    def show_task_view(self):

        """
        Open Windows Task View.

        Equivalent to:
            Windows + Tab
        """

        self.keyboard_api.hotkey(
            "win",
            "tab"
        )

    # ========================================================
    # Show desktop
    # ========================================================

    def show_desktop(self):

        """
        Show desktop / minimize all visible windows.

        Equivalent to:
            Windows + D
        """

        self.keyboard_api.hotkey(
            "win",
            "d"
        )

    # ========================================================
    # Next virtual desktop
    # ========================================================

    def switch_desktop_next(self):

        """
        Switch to the next virtual desktop.

        Equivalent to:
            Windows + Ctrl + Right
        """

        self.keyboard_api.hotkey(
            "win",
            "ctrl",
            "right"
        )

    # ========================================================
    # Previous virtual desktop
    # ========================================================

    def switch_desktop_previous(self):

        """
        Switch to the previous virtual desktop.

        Equivalent to:
            Windows + Ctrl + Left
        """

        self.keyboard_api.hotkey(
            "win",
            "ctrl",
            "left"
        )

    # ========================================================
    # Zoom in
    # ========================================================

    def zoom_in(self):

        """
        Zoom in using:

            Ctrl + Mouse Wheel Up
        """

        try:

            # Hold Ctrl
            self.keyboard_api.key_down(
                "ctrl"
            )

            # Scroll up while Ctrl is held
            self.input_api.scroll(
                1
            )

        finally:

            # Always release Ctrl
            self.keyboard_api.key_up(
                "ctrl"
            )

    # ========================================================
    # Zoom out
    # ========================================================

    def zoom_out(self):

        """
        Zoom out using:

            Ctrl + Mouse Wheel Down
        """

        try:

            # Hold Ctrl
            self.keyboard_api.key_down(
                "ctrl"
            )

            # Scroll down while Ctrl is held
            self.input_api.scroll(
                -1
            )

        finally:

            # Always release Ctrl
            self.keyboard_api.key_up(
                "ctrl"
            )

    # ========================================================
    # Enter
    # ========================================================

    def enter(self):

        """
        Press Enter.
        """

        self.keyboard_api.enter()

    # ========================================================
    # Backspace
    # ========================================================

    def backspace(self):

        """
        Press Backspace.
        """

        self.keyboard_api.backspace()
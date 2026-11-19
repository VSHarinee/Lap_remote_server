from windows.input_api import InputAPI


class MouseController:

    def __init__(self):

        self.input_api = InputAPI()

    # ========================================================
    # Mouse movement
    # ========================================================

    def move(self, dx, dy):

        """
        Move the mouse relative to its current position.
        """

        self.input_api.move_relative(
            dx,
            dy
        )

    # ========================================================
    # Left click
    # ========================================================

    def left_click(self):

        """
        Perform a left mouse click.
        """

        self.input_api.left_click()

    # ========================================================
    # Right click
    # ========================================================

    def right_click(self):

        """
        Perform a right mouse click.
        """

        self.input_api.right_click()

    # ========================================================
    # Double click
    # ========================================================

    def double_click(self):

        """
        Perform a double left click.
        """

        self.input_api.double_click()

    # ========================================================
    # Vertical scroll
    # ========================================================

    def scroll(self, amount):

        """
        Scroll vertically.

        Positive value  -> scroll up
        Negative value  -> scroll down
        """

        self.input_api.scroll(
            amount
        )

    # ========================================================
    # Horizontal scroll
    # ========================================================

    def scroll_horizontal(self, amount):

        """
        Scroll horizontally.

        Positive value  -> scroll right
        Negative value  -> scroll left
        """

        self.input_api.scroll_horizontal(
            amount
        )
import json

from health.health_service import HealthService

from controllers.mouse_controller import MouseController
from controllers.keyboard_controller import KeyboardController
from controllers.media_controller import MediaController


# ============================================================
# HEALTH TEST
# ============================================================

def test_health():

    print("\n==============================")
    print(" HEALTH CHECK")
    print("==============================")

    health = HealthService()

    result = health.check()

    print(
        json.dumps(
            result,
            indent=4
        )
    )

    if result["status"] != "ok":
        raise RuntimeError(
            "Health check failed"
        )

    print("\n✓ Health check PASSED")


# ============================================================
# MOUSE TEST
# ============================================================

def test_mouse():

    print("\n==============================")
    print(" MOUSE TEST")
    print("==============================")

    mouse = MouseController()

    print("\n1. Mouse movement")
    input(
        "Press Enter to move mouse 200 pixels right..."
    )

    mouse.move(200, 0)

    print("✓ Mouse movement completed")

    print("\n2. Left click")
    input(
        "Place mouse over a safe clickable area and press Enter..."
    )

    mouse.left_click()

    print("✓ Left click completed")

    print("\n3. Right click")
    input(
        "Place mouse over a safe area and press Enter..."
    )

    mouse.right_click()

    print("✓ Right click completed")

    print("\n4. Double click")
    input(
        "Place mouse over a safe area and press Enter..."
    )

    mouse.double_click()

    print("✓ Double click completed")

    print("\n5. Scroll UP")
    input(
        "Press Enter to scroll up..."
    )

    mouse.scroll(3)

    print("✓ Scroll up completed")

    print("\n6. Scroll DOWN")
    input(
        "Press Enter to scroll down..."
    )

    mouse.scroll(-3)

    print("✓ Scroll down completed")

    print("\n✓ Mouse test PASSED")


# ============================================================
# KEYBOARD TEST
# ============================================================

def test_keyboard():

    print("\n==============================")
    print(" KEYBOARD TEST")
    print("==============================")

    keyboard = KeyboardController()

    print()
    print("Open Notepad before continuing.")
    print("Click inside the Notepad text area.")
    input("Then press Enter here...")

    print("\n1. Type text")

    keyboard.type_text(
        "Bed Remote Keyboard Test"
    )

    print("✓ Text typing completed")

    print("\n2. Enter")

    keyboard.enter()

    print("✓ Enter completed")

    print("\n3. Type second line")

    keyboard.type_text(
        "Second line"
    )

    print("✓ Second line typed")

    print("\n4. Backspace")

    input(
        "Press Enter to remove the last character..."
    )

    keyboard.backspace()

    print("✓ Backspace completed")

    print("\n5. Ctrl+A")

    input(
        "Press Enter to test Ctrl+A..."
    )

    keyboard.hotkey(
        "ctrl",
        "a"
    )

    print("✓ Ctrl+A completed")

    print("\n6. Ctrl+C")

    keyboard.copy()

    print("✓ Ctrl+C completed")

    print("\n7. Ctrl+V")

    input(
        "Press Enter to test Ctrl+V..."
    )

    keyboard.paste()

    print("✓ Ctrl+V completed")

    print("\n8. Windows key")

    input(
        "Press Enter to test Windows key..."
    )

    keyboard.windows_key()

    print("✓ Windows key completed")

    print("\n9. Alt+Tab")

    input(
        "Press Enter to test Alt+Tab..."
    )

    keyboard.alt_tab()

    print("✓ Alt+Tab completed")

    print("\n10. Print Screen")

    input(
        "Press Enter to test Print Screen..."
    )

    keyboard.print_screen()

    print("✓ Print Screen completed")

    print("\n✓ Keyboard test PASSED")


# ============================================================
# MEDIA TEST
# ============================================================

def test_media():

    print("\n==============================")
    print(" MEDIA TEST")
    print("==============================")

    media = MediaController()

    print("\n1. Volume UP")

    input(
        "Press Enter to increase volume..."
    )

    media.volume_up()

    print("✓ Volume up completed")

    print("\n2. Volume DOWN")

    input(
        "Press Enter to decrease volume..."
    )

    media.volume_down()

    print("✓ Volume down completed")

    print("\n3. Mute")

    input(
        "Press Enter to toggle mute..."
    )

    media.mute()

    print("✓ Mute completed")

    print("\n4. Play / Pause")

    input(
        "Press Enter to test Play/Pause..."
    )

    media.play_pause()

    print("✓ Play/Pause completed")

    print("\n5. Next Track")

    input(
        "Press Enter to test Next Track..."
    )

    media.next_track()

    print("✓ Next Track completed")

    print("\n6. Previous Track")

    input(
        "Press Enter to test Previous Track..."
    )

    media.previous_track()

    print("✓ Previous Track completed")

    print("\n✓ Media test PASSED")


# ============================================================
# MAIN
# ============================================================

def main():

    print("========================================")
    print(" BED REMOTE - COMPLETE FEATURE TEST")
    print("========================================")

    try:

        test_health()

        test_mouse()

        test_keyboard()

        test_media()

        print("\n========================================")
        print(" ALL FEATURES PASSED")
        print("========================================")

    except Exception as e:

        print("\n========================================")
        print(" TEST FAILED")
        print("========================================")

        print()
        print(f"Error: {e}")

        raise


if __name__ == "__main__":
    main()
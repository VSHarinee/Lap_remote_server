import platform
import sys
import ctypes
from datetime import datetime


class HealthService:

    def __init__(self):
        self.started_at = datetime.now()

    def check_python(self):
        return {
            "status": "ok",
            "version": platform.python_version()
        }

    def check_platform(self):
        is_windows = sys.platform == "win32"

        return {
            "status": "ok" if is_windows else "error",
            "platform": platform.system(),
            "windows": is_windows
        }

    def check_user32(self):
        try:
            user32 = ctypes.windll.user32

            if user32:
                return {
                    "status": "ok",
                    "library": "user32.dll"
                }

            return {
                "status": "error",
                "library": "user32.dll"
            }

        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }

    def check_screen(self):
        try:
            user32 = ctypes.windll.user32

            width = user32.GetSystemMetrics(0)
            height = user32.GetSystemMetrics(1)

            if width > 0 and height > 0:
                return {
                    "status": "ok",
                    "width": width,
                    "height": height
                }

            return {
                "status": "error",
                "message": "Could not determine screen size"
            }

        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }

    def check(self):
        checks = {
            "python": self.check_python(),
            "platform": self.check_platform(),
            "user32": self.check_user32(),
            "screen": self.check_screen()
        }

        overall_status = (
            "ok"
            if all(check["status"] == "ok" for check in checks.values())
            else "error"
        )

        return {
            "status": overall_status,
            "service": "bed_remote_windows",
            "timestamp": datetime.now().isoformat(),
            "uptime_seconds": (
                datetime.now() - self.started_at
            ).total_seconds(),
            "checks": checks
        }
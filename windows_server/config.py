import json
import os
from pathlib import Path


# ==========================================================
# Network
# ==========================================================

HOST = "0.0.0.0"

WEBSOCKET_PORT = 8765

DISCOVERY_PORT = 8766


# Backward-compatible name
PORT = WEBSOCKET_PORT


# ==========================================================
# Authentication
# ==========================================================

AUTH_TOKEN_ENV = "BED_REMOTE_AUTH_TOKEN"


# ==========================================================
# Application configuration directory
# ==========================================================

APP_NAME = "BedRemote"

APP_DATA_DIR = (
    Path(os.getenv("APPDATA", Path.home()))
    / APP_NAME
)

CONFIG_FILE = APP_DATA_DIR / "config.json"


# ==========================================================
# Existing development token
# ==========================================================
#
# We keep your current token so the existing Flutter app
# continues to work without any change.
#
# Later we can add a proper pairing system.
#

DEFAULT_AUTH_TOKEN = "bed-remote-test-token-2026"


# ==========================================================
# Ensure application directory
# ==========================================================

def ensure_app_directory():
    APP_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )


# ==========================================================
# Load configuration
# ==========================================================

def load_config():
    ensure_app_directory()

    if not CONFIG_FILE.exists():

        config = {
            "auth_token": DEFAULT_AUTH_TOKEN,
        }

        save_config(config)

        return config

    try:

        with CONFIG_FILE.open(
            "r",
            encoding="utf-8",
        ) as file:

            config = json.load(file)

    except Exception:

        config = {
            "auth_token": DEFAULT_AUTH_TOKEN,
        }

        save_config(config)

    return config


# ==========================================================
# Save configuration
# ==========================================================

def save_config(config):

    ensure_app_directory()

    with CONFIG_FILE.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            config,
            file,
            indent=4,
        )


# ==========================================================
# Get authentication token
# ==========================================================

def get_auth_token():

    # ------------------------------------------------------
    # Environment variable has priority.
    #
    # This keeps your current development workflow working.
    # ------------------------------------------------------

    environment_token = os.getenv(
        AUTH_TOKEN_ENV
    )

    if environment_token:
        return environment_token

    # ------------------------------------------------------
    # Normal application mode
    # ------------------------------------------------------

    config = load_config()

    token = config.get(
        "auth_token"
    )

    if not token:
        raise RuntimeError(
            "Authentication token is not configured."
        )

    return token


# ==========================================================
# Local configuration information
# ==========================================================

def get_config_path():

    return CONFIG_FILE
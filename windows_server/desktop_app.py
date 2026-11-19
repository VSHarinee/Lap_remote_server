import os
import socket
import threading
import time
import traceback
import tkinter as tk

from tkinter import ttk
from tkinter import messagebox

import config


# ==========================================================
# Colors
# ==========================================================

BG = "#101114"
CARD = "#1A1C20"
CARD_LIGHT = "#22252A"
TEXT = "#F5F5F5"
SECONDARY = "#A7ADB7"

GREEN = "#35D07F"
RED = "#FF5C5C"
ORANGE = "#FFB454"
BLUE = "#6EA8FE"


# ==========================================================
# Utility
# ==========================================================

def get_local_ip():

    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM,
    )

    try:

        # This does not actually send data.
        # It simply lets Windows select the active
        # network interface.

        sock.connect(
            ("8.8.8.8", 80)
        )

        return sock.getsockname()[0]

    except Exception:

        try:

            hostname = socket.gethostname()

            addresses = socket.gethostbyname_ex(
                hostname
            )[2]

            for address in addresses:

                if address.startswith(
                    "192.168."
                ):

                    return address

                if address.startswith(
                    "10."
                ):

                    return address

                if address.startswith(
                    "172."
                ):

                    return address

        except Exception:

            pass

        return "Unknown"

    finally:

        sock.close()


# ==========================================================
# Check TCP port
# ==========================================================

def is_tcp_port_open(
    host,
    port,
    timeout=0.5,
):

    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    sock.settimeout(timeout)

    try:

        result = sock.connect_ex(
            (host, port)
        )

        return result == 0

    except Exception:

        return False

    finally:

        sock.close()


# ==========================================================
# Check UDP port
# ==========================================================

def can_bind_udp_port(port):

    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM,
    )

    try:

        sock.bind(
            ("0.0.0.0", port)
        )

        return True

    except OSError:

        return False

    finally:

        sock.close()


# ==========================================================
# Main GUI
# ==========================================================

class BedRemoteDesktopApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Bed Remote Server"
        )

        self.root.geometry(
            "720x620"
        )

        self.root.minsize(
            650,
            560,
        )

        self.root.configure(
            bg=BG
        )

        self.server_thread = None

        self.server_running = False

        self.server_error = None

        self.start_time = None

        self.log_lines = []

        self._build_ui()

        self._load_configuration()

        self.root.after(
            500,
            self._start_server,
        )

        self.root.after(
            1000,
            self._update_status,
        )


    # ======================================================
    # UI
    # ======================================================

    def _build_ui(self):

        # --------------------------------------------------
        # Header
        # --------------------------------------------------

        header = tk.Frame(
            self.root,
            bg=BG,
        )

        header.pack(
            fill="x",
            padx=25,
            pady=(22, 10),
        )

        title = tk.Label(
            header,
            text="BED REMOTE",
            font=("Segoe UI", 22, "bold"),
            fg=TEXT,
            bg=BG,
        )

        title.pack(
            side="left"
        )

        subtitle = tk.Label(
            header,
            text="Windows Server",
            font=("Segoe UI", 11),
            fg=SECONDARY,
            bg=BG,
        )

        subtitle.pack(
            side="left",
            padx=(12, 0),
            pady=(8, 0),
        )


        # --------------------------------------------------
        # Main status card
        # --------------------------------------------------

        self.status_card = tk.Frame(
            self.root,
            bg=CARD,
        )

        self.status_card.pack(
            fill="x",
            padx=25,
            pady=10,
        )

        self.status_indicator = tk.Label(
            self.status_card,
            text="●",
            font=("Segoe UI", 26),
            fg=ORANGE,
            bg=CARD,
        )

        self.status_indicator.pack(
            side="left",
            padx=(20, 10),
            pady=15,
        )

        status_text_frame = tk.Frame(
            self.status_card,
            bg=CARD,
        )

        status_text_frame.pack(
            side="left",
            pady=15,
        )

        self.status_title = tk.Label(
            status_text_frame,
            text="STARTING",
            font=("Segoe UI", 16, "bold"),
            fg=ORANGE,
            bg=CARD,
        )

        self.status_title.pack(
            anchor="w"
        )

        self.status_message = tk.Label(
            status_text_frame,
            text="Initializing...",
            font=("Segoe UI", 10),
            fg=SECONDARY,
            bg=CARD,
        )

        self.status_message.pack(
            anchor="w",
            pady=(3, 0),
        )


        # --------------------------------------------------
        # Information grid
        # --------------------------------------------------

        info = tk.Frame(
            self.root,
            bg=BG,
        )

        info.pack(
            fill="x",
            padx=25,
            pady=10,
        )

        self.ip_value = self._create_info_row(
            info,
            "LAN IP",
            "Detecting...",
        )

        self.websocket_value = self._create_info_row(
            info,
            "WebSocket",
            "TCP 8765",
        )

        self.discovery_value = self._create_info_row(
            info,
            "Discovery",
            "UDP 8766",
        )

        self.auth_value = self._create_info_row(
            info,
            "Authentication",
            "Checking...",
        )

        self.config_value = self._create_info_row(
            info,
            "Configuration",
            str(config.get_config_path()),
        )


        # --------------------------------------------------
        # Server log
        # --------------------------------------------------

        log_title = tk.Label(
            self.root,
            text="Server Log",
            font=("Segoe UI", 12, "bold"),
            fg=TEXT,
            bg=BG,
        )

        log_title.pack(
            anchor="w",
            padx=25,
            pady=(15, 5),
        )

        log_frame = tk.Frame(
            self.root,
            bg=CARD,
        )

        log_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 10),
        )

        self.log_text = tk.Text(
            log_frame,
            bg=CARD,
            fg="#D8DCE3",
            insertbackground=TEXT,
            relief="flat",
            font=("Consolas", 9),
            wrap="word",
        )

        self.log_text.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10,
        )

        self.log_text.configure(
            state="disabled"
        )


        # --------------------------------------------------
        # Buttons
        # --------------------------------------------------

        buttons = tk.Frame(
            self.root,
            bg=BG,
        )

        buttons.pack(
            fill="x",
            padx=25,
            pady=(0, 20),
        )

        self.restart_button = tk.Button(
            buttons,
            text="RESTART SERVER",
            command=self._restart_server,
            bg=CARD_LIGHT,
            fg=TEXT,
            activebackground="#30343A",
            activeforeground=TEXT,
            relief="flat",
            padx=20,
            pady=9,
            font=("Segoe UI", 10, "bold"),
        )

        self.restart_button.pack(
            side="left"
        )

        self.close_button = tk.Button(
            buttons,
            text="CLOSE",
            command=self._close_application,
            bg="#3A2020",
            fg="#FFB5B5",
            activebackground="#4A2828",
            activeforeground="#FFFFFF",
            relief="flat",
            padx=20,
            pady=9,
            font=("Segoe UI", 10, "bold"),
        )

        self.close_button.pack(
            side="right"
        )


    # ======================================================
    # Information row
    # ======================================================

    def _create_info_row(
        self,
        parent,
        label,
        value,
    ):

        row = tk.Frame(
            parent,
            bg=CARD,
        )

        row.pack(
            fill="x",
            pady=3,
        )

        label_widget = tk.Label(
            row,
            text=label,
            font=("Segoe UI", 10),
            fg=SECONDARY,
            bg=CARD,
            width=20,
            anchor="w",
        )

        label_widget.pack(
            side="left",
            padx=(15, 10),
            pady=10,
        )

        value_widget = tk.Label(
            row,
            text=value,
            font=("Segoe UI", 10, "bold"),
            fg=TEXT,
            bg=CARD,
            anchor="w",
        )

        value_widget.pack(
            side="left",
            pady=10,
        )

        return value_widget


    # ======================================================
    # Configuration
    # ======================================================

    def _load_configuration(self):

        try:

            token = config.get_auth_token()

            if token:

                self.auth_value.configure(
                    text="✓ ACTIVE",
                    fg=GREEN,
                )

                self._log(
                    "Authentication configuration loaded."
                )

            else:

                self.auth_value.configure(
                    text="✗ NOT CONFIGURED",
                    fg=RED,
                )

        except Exception as error:

            self.auth_value.configure(
                text="✗ ERROR",
                fg=RED,
            )

            self._log(
                f"Authentication error: {error}"
            )


    # ======================================================
    # Start server
    # ======================================================

    def _start_server(self):

        if self.server_thread is not None:
            return

        self.server_error = None

        self.start_time = time.time()

        self._log(
            "Starting Bed Remote server..."
        )

        self._log(
            "Initializing controllers..."
        )

        self.server_thread = threading.Thread(
            target=self._server_worker,
            daemon=True,
        )

        self.server_thread.start()


    # ======================================================
    # Server worker
    # ======================================================

    def _server_worker(self):

        try:

            # ------------------------------------------------
            # Make the token available to the existing
            # authentication layer.
            #
            # This means the existing server architecture
            # continues working unchanged.
            # ------------------------------------------------

            os.environ[
                config.AUTH_TOKEN_ENV
            ] = config.get_auth_token()

            # ------------------------------------------------
            # Import only after configuration is ready.
            # ------------------------------------------------

            from server import main

            self._log(
                "Starting existing Windows server..."
            )

            main()

        except Exception as error:

            self.server_error = (
                error,
                traceback.format_exc(),
            )

            self._log(
                f"SERVER ERROR: {error}"
            )

            self.server_running = False


    # ======================================================
    # Status update
    # ======================================================

    def _update_status(self):

        ip = get_local_ip()

        self.ip_value.configure(
            text=ip
        )

        websocket_running = (
            is_tcp_port_open(
                "127.0.0.1",
                config.WEBSOCKET_PORT,
            )
        )

        if websocket_running:

            self.server_running = True

            self.status_indicator.configure(
                fg=GREEN
            )

            self.status_title.configure(
                text="SERVER RUNNING",
                fg=GREEN,
            )

            self.status_message.configure(
                text="Ready for phone connections.",
                fg=SECONDARY,
            )

            self.websocket_value.configure(
                text="✓ LISTENING",
                fg=GREEN,
            )

        else:

            if self.server_error:

                self.status_indicator.configure(
                    fg=RED
                )

                self.status_title.configure(
                    text="SERVER ERROR",
                    fg=RED,
                )

                self.status_message.configure(
                    text=str(
                        self.server_error[0]
                    ),
                    fg=RED,
                )

                self.websocket_value.configure(
                    text="✗ NOT LISTENING",
                    fg=RED,
                )

            else:

                self.status_indicator.configure(
                    fg=ORANGE
                )

                self.status_title.configure(
                    text="STARTING",
                    fg=ORANGE,
                )

                self.status_message.configure(
                    text="Waiting for WebSocket server...",
                    fg=SECONDARY,
                )

                self.websocket_value.configure(
                    text="○ STARTING",
                    fg=ORANGE,
                )


        # --------------------------------------------------
        # Discovery status
        #
        # We don't bind to the UDP port here because the
        # discovery server may already own it.
        # --------------------------------------------------

        discovery_available = self._check_udp_port()

        if discovery_available:

            self.discovery_value.configure(
                text="✓ AVAILABLE",
                fg=GREEN,
            )

        else:

            self.discovery_value.configure(
                text="✓ IN USE / RUNNING",
                fg=GREEN,
            )


        self.root.after(
            1000,
            self._update_status,
        )


    # ======================================================
    # UDP status
    # ======================================================

    def _check_udp_port(self):

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM,
        )

        try:

            sock.bind(
                (
                    "0.0.0.0",
                    config.DISCOVERY_PORT,
                )
            )

            # If we can bind it, nothing currently owns
            # the port.
            return True

        except OSError:

            # Port already owned.
            # Usually this means the discovery server
            # is running.
            return False

        finally:

            sock.close()


    # ======================================================
    # Restart
    # ======================================================

    def _restart_server(self):

        messagebox.showinfo(
            "Restart",
            "Close this Bed Remote Server window and start it again.",
        )


    # ======================================================
    # Logging
    # ======================================================

    def _log(self, message):

        timestamp = time.strftime(
            "%H:%M:%S"
        )

        line = (
            f"[{timestamp}] {message}\n"
        )

        self.log_lines.append(
            line
        )

        if len(self.log_lines) > 200:

            self.log_lines.pop(0)

        if hasattr(
            self,
            "log_text",
        ):

            self.log_text.configure(
                state="normal"
            )

            self.log_text.insert(
                "end",
                line,
            )

            self.log_text.see(
                "end"
            )

            self.log_text.configure(
                state="disabled"
            )


    # ======================================================
    # Close
    # ======================================================

    def _close_application(self):

        if self.server_running:

            answer = messagebox.askyesno(
                "Close Bed Remote",
                "The server is running.\n\n"
                "Close the Bed Remote server?",
            )

            if not answer:
                return

        self.root.destroy()


# ==========================================================
# Main
# ==========================================================

def main():

    root = tk.Tk()

    app = BedRemoteDesktopApp(
        root
    )

    root.protocol(
        "WM_DELETE_WINDOW",
        app._close_application,
    )

    root.mainloop()


if __name__ == "__main__":
    main()
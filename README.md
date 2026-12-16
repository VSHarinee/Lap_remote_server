
# Lap Remote Server

A lightweight Python desktop server that lets you control your Windows PC's mouse, keyboard, and media over a local Wi-Fi network from a mobile companion app.

---

## Features

- **Remote Input Control:** Mouse cursor movement/clicks, keyboard typing, and system media controls.
- **Auto-Discovery:** Broadcasts server presence on UDP port `8766` for automatic pairing on the same network.
- **Real-Time Communication:** Low-latency command execution over WebSockets.

---

## Project Structure

```text
windows_server/
├── controllers/          # Mouse, keyboard, and media control handlers
├── health/               # Server health checks
├── network/              # UDP discovery and WebSocket servers
├── windows/              # Windows-specific utilities
├── config.py             # Host and port configuration
├── desktop_app.py        # Desktop GUI wrapper
├── server.py             # Main server entry point
└── requirements.txt      # Python dependencies
```

---

## Quick Start

### Prerequisites

- Windows PC
- Python installed
- Mobile phone and PC connected to the same Wi-Fi network

### 1. Install Dependencies

Open a terminal and navigate to the `windows_server` directory:

```bash
cd windows_server
pip install -r requirements.txt
```

### 2. Run the Server

Start the Python server:

```bash
python server.py
```

### 3. Connect

Ensure your phone and PC are connected to the same Wi-Fi network, then open the Lap Remote mobile app to connect automatically.

import json
import os
import socket
import sys
import threading
import time
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import mido

IS_FROZEN = getattr(sys, "frozen", False)
BUNDLE_DIR = sys._MEIPASS if IS_FROZEN else os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.dirname(os.path.abspath(sys.executable if IS_FROZEN else __file__))

os.chdir(BUNDLE_DIR)
HTML_FILE = "index.html"
DATA_FILE = os.path.join(APP_DIR, "flow8_server_data.json")
PORT = 8000

midi_port = None
midi_port_name = ""

def sync_flow8_port():
    global midi_port, midi_port_name
    try:
        names = mido.get_output_names()
        flow_ports = [n for n in names if "flow" in n.lower()]
        if flow_ports:
            target = flow_ports[0]
            if midi_port is None or midi_port_name != target:
                if midi_port:
                    try:
                        midi_port.close()
                    except Exception:
                        pass
                midi_port = mido.open_output(target)
                midi_port_name = target
                print(f"[MIDI] Connected to: {target}", flush=True)
        elif midi_port is not None:
            print("[MIDI] FLOW 8 disconnected – waiting...", flush=True)
            try:
                midi_port.close()
            except Exception:
                pass
            midi_port = None
            midi_port_name = ""
    except Exception:
        midi_port = None
        midi_port_name = ""

def usb_watch_loop():
    while True:
        sync_flow8_port()
        time.sleep(1.5)

sync_flow8_port()
threading.Thread(target=usb_watch_loop, daemon=True).start()
live_state = {"seq": 0, "sender": "", "bytes": []}

class BridgeHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        if self.path in ("/", ""):
            self.path = "/" + HTML_FILE
            return super().do_GET()
        elif self.path == "/live-state":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(live_state).encode("utf-8"))
        elif self.path == "/storage":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            if os.path.exists(DATA_FILE):
                with open(DATA_FILE, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.wfile.write(b"{}")
        else:
            return super().do_GET()

    def do_POST(self):
        global live_state, midi_port, midi_port_name
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)
        if self.path == "/midi":
            try:
                data = json.loads(raw.decode("utf-8"))
                msg_bytes = data.get("bytes", [])
                sender = data.get("sender", "")
                if msg_bytes:
                    if not data.get("mirrorOnly"):
                        if midi_port is None:
                            sync_flow8_port()
                        if midi_port:
                            try:
                                midi_port.send(mido.Message.from_bytes(msg_bytes))
                            except Exception:
                                midi_port = None
                                midi_port_name = ""
                                sync_flow8_port()
                                if midi_port:
                                    midi_port.send(mido.Message.from_bytes(msg_bytes))
                    live_state = {"seq": live_state["seq"] + 1, "sender": sender, "bytes": msg_bytes, "ts": time.time()}
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'{"ok":true}')
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(str(e).encode("utf-8"))
        elif self.path == "/storage":
            try:
                with open(DATA_FILE, "wb") as f:
                    f.write(raw)
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'{"ok":true}')
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(str(e).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()

if __name__ == "__main__":
    ip = get_local_ip()
    print("====================================================")
    print(" BEHRINGER FLOW 8 PC & TABLET CONSOLE")
    print(f" Local PC:        http://localhost:{PORT}")
    print(f" Wi-Fi / Tablet:  http://{ip}:{PORT}")
    print("====================================================")
    threading.Timer(1.0, lambda: webbrowser.open(f"http://localhost:{PORT}")).start()
    ThreadingHTTPServer(("0.0.0.0", PORT), BridgeHandler).serve_forever()


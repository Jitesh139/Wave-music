"""
Browser visualizer for AirWave PC: a Chladni standing-wave plate driven by the
live Air gestures. Stdlib only — a tiny local server hands visualizer.html the
latest gesture values; the page polls /vals and draws them.
"""
import json
import os
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visualizer.html")

# Replaced whole (atomic) by update(); the server threads only ever read it.
_state = {"raise": 0.0, "tilt": 0.0, "glide": 0.0, "slide": 0.0,
          "flex": 0.0, "grasp": 0.0, "detected": False}


def update(vals, detected):
    global _state
    _state = dict(vals, detected=detected)


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/vals"):
            body, ctype = json.dumps(_state).encode(), "application/json"
        else:
            with open(PAGE, "rb") as f:
                body, ctype = f.read(), "text/html; charset=utf-8"
        try:
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
        except OSError:
            pass              # browser tab closed mid-response

    def log_message(self, *args):
        pass                  # keep the console for AirWave's own output


def start(port=8420):
    """Serve the plate on localhost and open it. Returns the server, or None."""
    try:
        server = ThreadingHTTPServer(("127.0.0.1", port), _Handler)
    except OSError as e:
        print(f"[AirWave] Visualizer off — port {port} unavailable ({e}).")
        return None
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{port}/"
    print(f"[AirWave] Visualizer: {url}")
    webbrowser.open(url)
    return server


if __name__ == "__main__":      # self-check: serve it with fake moving gestures
    import math
    import time
    srv = start()
    try:
        while srv:
            t = time.monotonic()
            update({k: 0.5 + 0.5 * math.sin(t * f) for k, f in
                    (("raise", 0.3), ("tilt", 0.2), ("glide", 0.5),
                     ("slide", 0.4), ("flex", 0.6), ("grasp", 0.05))}, True)
            time.sleep(0.05)
    except KeyboardInterrupt:
        srv.shutdown()

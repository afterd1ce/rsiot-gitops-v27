import os
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

APP_NAME = "alerts"
VARIANT = 27
PORT = int(os.environ.get("PORT", "8107"))
RELEASE_MESSAGE = os.environ.get("RELEASE_MESSAGE", "alerts v2")


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"status": "ok"})
        elif self.path == "/version":
            self._send(200, {"app": APP_NAME, "variant": VARIANT, "release": RELEASE_MESSAGE})
        elif self.path == "/alerts":
            self._send(200, {
                "app": APP_NAME,
                "variant": VARIANT,
                "alerts": [
                    {"id": 1, "device": "dev-230259-01", "level": "warn", "value": 21.5},
                    {"id": 2, "device": "dev-230259-02", "level": "info", "value": 23.1},
                ],
            })
        else:
            self._send(404, {"error": "not found"})

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    print(f"{APP_NAME} v{VARIANT} listening on :{PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()

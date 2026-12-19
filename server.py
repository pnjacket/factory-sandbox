"""A tiny HTTP service for the factory's staging test (standard library only).

GET /         the greeting and the running version
GET /readme   README.md as built into the image
GET /healthz  200 when healthy (the readiness and liveness probe)
"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from greet import greet

VERSION = os.environ.get("APP_VERSION", "dev")
README = Path(__file__).with_name("README.md")


def healthy() -> bool:
    return True


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            ok = healthy()
            self._send(200 if ok else 500, "ok\n" if ok else "unhealthy\n")
        elif self.path == "/readme":
            self._send(200, README.read_text())
        elif self.path == "/":
            self._send(200, f"{greet('staging')}\nversion {VERSION}\n")
        else:
            self._send(404, "not found\n")

    def _send(self, code: int, text: str):
        body = text.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("", int(os.environ.get("PORT", "8080"))), Handler).serve_forever()

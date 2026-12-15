import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

COURSES = ["Python", "Linux", "DevOps"]
VERSION = os.environ.get("APP_VERSION", "dev")


def route(path):
    """Return (status, body) for a request path."""
    if path == "/health":
        return 200, {"status": "ok", "version": VERSION}
    if path == "/api/courses":
        return 200, {"courses": COURSES}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = route(self.path)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def log_request(self, code="-", size="-"):
        print(f"{self.command} {self.path} {code}", flush=True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"shop-api {VERSION} listening on port {port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

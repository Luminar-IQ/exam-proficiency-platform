import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer


def explain(prompt: str, answer: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        return f"Gemini-backed explanation placeholder for '{answer}' in prompt '{prompt[:60]}...'."
    return f"Mock explanation: '{answer}' is correct because it best matches the conceptual requirements of the question."


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._json_response(200, {"status": "ok"})
            return
        self._json_response(404, {"detail": "Not found"})

    def do_POST(self):
        if self.path != "/explain":
            self._json_response(404, {"detail": "Not found"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        message = explain(payload.get("prompt", ""), payload.get("answer", ""))
        self._json_response(200, {"explanation": message})

    def log_message(self, *args, **kwargs):
        return

    def _json_response(self, status: int, body: dict):
        raw = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


def run_server(port: int = 8010):
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    run_server()

"""Local JSON API + dashboard for ARA 2026, bound to 127.0.0.1 only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo_payload, payload
from .web import PAGE

PORT = 20260

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara2026", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo_payload()))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/board":
            self._send(404, json.dumps({"error": "not found"})); return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            items = data.get("items", [])
            if not isinstance(items, list):
                raise ValueError("items must be a list")
            self._send(200, json.dumps(payload(items)))
        except (ValueError, json.JSONDecodeError) as exc:
            self._send(400, json.dumps({"error": str(exc)}))

    def log_message(self, *args):
        pass

def serve(port=PORT):
    print(f"ARA 2026 at http://127.0.0.1:{port} (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()

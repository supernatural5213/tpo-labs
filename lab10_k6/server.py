from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
import json


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/health":
            status, data = 200, {"status": "ok"}
        elif url.path == "/api/price":
            q = parse_qs(url.query)
            raw = q.get("amount", [""])[0]
            zone = q.get("zone", [""])[0]
            if not raw.isdecimal() or zone not in ("city", "region"):
                status, data = 400, {"error": "bad input"}
            else:
                amount = int(raw)
                fee = 0 if amount >= 10000 else (1000 if zone == "city" else 2000)
                status, data = 200, {"fee": fee, "total": amount + fee}
        else:
            status, data = 404, {"error": "not found"}
        payload = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


ThreadingHTTPServer(("127.0.0.1", 8001), Handler).serve_forever()

#!/usr/bin/env python3
"""Serve the dashboard locally so it can load workspace/briefs/latest.json.

Usage: python3 scripts/serve_app.py [port]   (default 8765)
Then open http://localhost:8765
"""
import functools
import http.server
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.path = "/app/index.html"
        return super().do_GET()


handler = functools.partial(Handler, directory=str(ROOT))
with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler) as httpd:
    print(f"Dashboard: http://localhost:{PORT}  (reads workspace/briefs/latest.json)")
    httpd.serve_forever()

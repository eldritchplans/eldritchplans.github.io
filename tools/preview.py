"""Preview the site locally the way GitHub Pages serves it.

Like Pages: /privacy serves privacy.html (clean URLs, no .html), and a missing page gets 404.html.

Usage:
    uv run python tools/preview.py          # http://127.0.0.1:8765/
    uv run python tools/preview.py 9000     # another port
"""
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class PagesHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        path = Path(self.translate_path(self.path))
        if not path.exists() and not path.suffix and path.with_suffix(".html").is_file():
            # /privacy -> privacy.html, keeping any query string
            clean, sep, rest = self.path.partition("?")
            self.path = clean.rstrip("/") + ".html" + sep + rest
        return super().send_head()

    def send_error(self, code, message=None, explain=None):
        page = ROOT / "404.html"
        if code == 404 and page.is_file():
            body = page.read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)
            return
        super().send_error(code, message, explain)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    server = ThreadingHTTPServer(("127.0.0.1", port), partial(PagesHandler, directory=str(ROOT)))
    print(f"Serving {ROOT} at http://127.0.0.1:{port}/ (Ctrl+C to stop)")
    server.serve_forever()

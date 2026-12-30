#!/usr/bin/env python3
"""Serve the Umber Finch read-only scanner on loopback only."""
from __future__ import annotations
import argparse
import ipaddress
import json
import subprocess
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
INDEX_FILE = ROOT / "web" / "index.html"
SCAN_TIMEOUT_SECONDS = 120
MAX_REQUEST_BYTES = 1024
SCAN_LOCK = threading.Lock()

def is_loopback_host(header_value: str, expected_port: int) -> bool:
    """Accept only loopback Host headers, with an optional matching port."""
    try:
        parsed = urlsplit("//" + (header_value or ""))
        hostname = parsed.hostname
        supplied_port = parsed.port
        if not hostname or parsed.username or parsed.password:
            return False
        if supplied_port not in (None, expected_port):
            return False
        if hostname.lower() == "localhost":
            return True
        return ipaddress.ip_address(hostname).is_loopback
    except (ValueError, TypeError):
        return False

def is_loopback_origin(origin: str | None, expected_port: int) -> bool:
    """Reject cross-origin browser requests; allow clients without an Origin header."""
    if not origin:
        return True
    try:
        parsed = urlsplit(origin)
        if parsed.scheme != "http" or parsed.username or parsed.password:
            return False
        if parsed.path not in ("", "/") or parsed.query or parsed.fragment:
            return False
        if parsed.hostname not in ("127.0.0.1", "localhost"):
            return False
        return parsed.port == expected_port
    except (ValueError, TypeError):
        return False

def execute_scan() -> dict:
    """Run the existing scanner with fixed arguments and without a shell."""
    command = [sys.executable, str(ROOT / "umber_finch_check.py")]
    try:
        completed = subprocess.run(
            command, cwd=str(ROOT), capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=SCAN_TIMEOUT_SECONDS,
            check=False, shell=False,
        )
        return {
            "ok": completed.returncode in (0, 1, 2),
            "exit_code": completed.returncode,
            "output": completed.stdout,
            "error": completed.stderr[:2000],
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "exit_code": None, "output": "",
                "error": "The scan exceeded the 120-second safety limit."}
    except OSError:
        return {"ok": False, "exit_code": None, "output": "",
                "error": "Python could not start the scanner. Check that the source file is present and readable."}

class LocalRequestHandler(BaseHTTPRequestHandler):
    server_version = "UmberFinchLocal/1.0"
    sys_version = ""

    def _local_request_allowed(self) -> bool:
        port = int(self.server.server_address[1])
        return (is_loopback_host(self.headers.get("Host", ""), port)
                and is_loopback_origin(self.headers.get("Origin"), port))

    def _send_bytes(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; connect-src 'self'; img-src 'self' data:; "
            "style-src 'self'; script-src 'self'; "
            "base-uri 'none'; form-action 'self'; frame-ancestors 'none'",
        )
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self._send_bytes(status, body, "application/json; charset=utf-8")

    def do_GET(self) -> None:
        if not self._local_request_allowed():
            self._send_json(403, {"ok": False, "error": "Local requests only."})
            return
        if self.path in ("/", "/index.html"):
            try:
                body = INDEX_FILE.read_bytes()
            except OSError:
                self._send_json(500, {"ok": False, "error": "The dashboard file is unavailable."})
                return
            self._send_bytes(200, body, "text/html; charset=utf-8")
            return
        static_files = {
            "/styles.css": (ROOT / "web" / "styles.css", "text/css; charset=utf-8"),
            "/app.js": (ROOT / "web" / "app.js", "text/javascript; charset=utf-8"),
        }
        if self.path in static_files:
            static_path, content_type = static_files[self.path]
            try:
                body = static_path.read_bytes()
            except OSError:
                self._send_json(500, {"ok": False, "error": "A dashboard asset is unavailable."})
                return
            self._send_bytes(200, body, content_type)
            return
        if self.path == "/api/health":
            self._send_json(200, {"ok": True, "service": "umber-finch-local-dashboard"})
            return
        self._send_json(404, {"ok": False, "error": "Not found."})

    def do_POST(self) -> None:
        if not self._local_request_allowed():
            self._send_json(403, {"ok": False, "error": "Local requests only."})
            return
        if self.path != "/api/scan":
            self._send_json(404, {"ok": False, "error": "Not found."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send_json(400, {"ok": False, "error": "Invalid request length."})
            return
        if length < 0 or length > MAX_REQUEST_BYTES:
            self._send_json(413, {"ok": False, "error": "Request is too large."})
            return
        if length:
            try:
                request_body = json.loads(self.rfile.read(length).decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                self._send_json(400, {"ok": False, "error": "Expected an empty JSON object."})
                return
            if request_body != {}:
                self._send_json(400, {"ok": False, "error": "The scan endpoint accepts no options or file paths."})
                return
        if not SCAN_LOCK.acquire(blocking=False):
            self._send_json(409, {"ok": False, "error": "A scan is already running."})
            return
        try:
            result = execute_scan()
        finally:
            SCAN_LOCK.release()
        self._send_json(200 if result["ok"] else 500, result)

def create_server(host: str = "127.0.0.1", port: int = 8765) -> ThreadingHTTPServer:
    """Create the server on IPv4 loopback only."""
    if host != "127.0.0.1":
        raise ValueError("The dashboard may only bind to 127.0.0.1.")
    server = ThreadingHTTPServer((host, port), LocalRequestHandler)
    server.daemon_threads = True
    return server

def main() -> int:
    parser = argparse.ArgumentParser(description="Start the private Umber Finch local dashboard.")
    parser.add_argument("--host", default="127.0.0.1", choices=("127.0.0.1",))
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true", help="Do not open a browser automatically.")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535.")
    try:
        server = create_server(args.host, args.port)
    except OSError as exc:
        print("Could not start the local dashboard: " + str(exc), file=sys.stderr)
        return 1
    url = "http://" + args.host + ":" + str(server.server_address[1]) + "/"
    print("Umber Finch local dashboard")
    print("Listening only on " + url)
    print("No login, cloud account, credentials or access tokens are used.")
    print("Press Ctrl+C to stop.")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping the local dashboard.")
    finally:
        server.server_close()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

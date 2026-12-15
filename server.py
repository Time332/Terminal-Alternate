#!/usr/bin/env python3
r"""
STUDIO Portfolio â€” Local & Self-Hosted Disk Server
Streams uploads and saves all layout/curation settings directly to D:\Portfolio\uploads
Uses only Python 3 standard library (compatible with Python 3.8 â€“ 3.13+).
"""

import http.server
import json
import os
import re
import socket
import socketserver
import urllib.parse
from datetime import datetime
from pathlib import Path

HOST = "0.0.0.0"
PORT = 8090

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_D_ROOT = Path(r"D:\Portfolio")
PORTFOLIO_ROOT = DEFAULT_D_ROOT if DEFAULT_D_ROOT.exists() else SCRIPT_DIR
UPLOADS_DIR = PORTFOLIO_ROOT / "uploads"
STATE_FILE = UPLOADS_DIR / "portfolio-state.json"

UPLOADS_DIR.mkdir(parents=True, exist_ok=True)


def safe_filename(raw_name: str) -> str:
    decoded = urllib.parse.unquote(raw_name or "upload.bin")
    base = os.path.basename(decoded).strip()
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", base).strip("._")
    if not cleaned:
        cleaned = "asset.bin"
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:19]
    return f"{stamp}_{cleaned}"


def is_local_ip(ip: str) -> bool:
    return ip in ("127.0.0.1", "::1", "::ffff:127.0.0.1")


def load_saved_state():
    if not STATE_FILE.exists():
        return None
    try:
        with STATE_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as exc:
        print(f"[WARN] Could not read {STATE_FILE}: {exc}")
        return None


def save_state_atomic(data: dict):
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    tmp_file = STATE_FILE.with_suffix(".tmp")
    with tmp_file.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(tmp_file, STATE_FILE)


def get_lan_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


class StudioHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PORTFOLIO_ROOT), **kwargs)

    def end_headers(self):
        path_only = urllib.parse.urlparse(self.path).path
        if path_only.startswith("/api/") or path_only in ("/", "/index.html"):
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        super().end_headers()

    def _send_json(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _is_authorized(self) -> bool:
        client_ip = self.client_address[0]
        proxied = bool(self.headers.get('X-Forwarded-For') or self.headers.get('Cf-Connecting-Ip') or self.headers.get('Tailscale-User-Login'))
        if is_local_ip(client_ip) and not proxied:
            return True
        saved = load_saved_state() or {}
        pin = str(saved.get("settings", {}).get("adminPin", "")).strip()
        if not pin:
            return False
        provided_pin = str(self.headers.get("X-Admin-Pin", "")).strip()
        return provided_pin == pin

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/state":
            saved = load_saved_state()
            self._send_json(
                200,
                {
                    "ok": True,
                    "exists": saved is not None,
                    "isAuthorized": self._is_authorized(),
                    "isLocal": is_local_ip(self.client_address[0]),
                    "uploadsPath": str(UPLOADS_DIR),
                    "state": saved,
                },
            )
            return

        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)

        if parsed.path == "/api/state":
            if not self._is_authorized():
                self._send_json(403, {"ok": False, "error": "Admin authorization required."})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length)
                data = json.loads(raw.decode("utf-8"))
                if not isinstance(data, dict):
                    raise ValueError("Payload must be a JSON object.")
                save_state_atomic(data)
                self._send_json(200, {"ok": True, "savedTo": str(STATE_FILE)})
            except Exception as exc:
                self._send_json(400, {"ok": False, "error": str(exc)})
            return

        if parsed.path == "/api/upload":
            if not self._is_authorized():
                self._send_json(403, {"ok": False, "error": "Admin authorization required."})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if length <= 0:
                    self._send_json(400, {"ok": False, "error": "Empty upload body."})
                    return

                raw_name = self.headers.get("X-Filename", "upload.bin")
                filename = safe_filename(raw_name)
                dest_path = UPLOADS_DIR / filename

                remaining = length
                with dest_path.open("wb") as out:
                    while remaining > 0:
                        chunk = self.rfile.read(min(65536, remaining))
                        if not chunk:
                            break
                        out.write(chunk)
                        remaining -= len(chunk)

                self._send_json(
                    200,
                    {
                        "ok": True,
                        "url": f"/uploads/{filename}",
                        "filename": filename,
                        "savedTo": str(dest_path),
                    },
                )
            except Exception as exc:
                self._send_json(500, {"ok": False, "error": str(exc)})
            return

        if parsed.path == "/api/delete-file":
            if not self._is_authorized():
                self._send_json(403, {"ok": False, "error": "Admin authorization required."})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                body = json.loads(self.rfile.read(length).decode("utf-8"))
                rel_url = str(body.get("url", ""))
                if rel_url.startswith("/uploads/"):
                    fname = os.path.basename(rel_url)
                    target = (UPLOADS_DIR / fname).resolve()
                    if (
                        target.parent == UPLOADS_DIR.resolve()
                        and target.name != STATE_FILE.name
                        and target.is_file()
                    ):
                        target.unlink()
                self._send_json(200, {"ok": True})
            except Exception as exc:
                self._send_json(400, {"ok": False, "error": str(exc)})
            return

        self._send_json(404, {"ok": False, "error": "Unknown API endpoint."})


if __name__ == "__main__":
    lan_ip = get_lan_ip()
    server = ThreadingHTTPServer((HOST, PORT), StudioHandler)
    print("=" * 62)
    print("  STUDIO PORTFOLIO SERVER â€” ONLINE")
    print(f"  Serving Root   : {PORTFOLIO_ROOT}")
    print(f"  Uploads Folder : {UPLOADS_DIR}")
    print(f"  Local URL      : http://localhost:{PORT}")
    print(f"  Wi-Fi / LAN    : http://{lan_ip}:{PORT}")
    print("  Press Ctrl+C to stop the server.")
    print("=" * 62)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down STUDIO server...")
        server.server_close()
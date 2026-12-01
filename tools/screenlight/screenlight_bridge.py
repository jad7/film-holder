#!/usr/bin/env python3
"""Virtual Scanlight for NegPy -> RGB color on a browser display.

macOS/Linux, Python 3.9+, standard library only.
Negotiates the Scanlight v2/v3 RGB-only USB serial protocol on a PTY.
Does not emulate any physical shutter output.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import pty
import select
import sqlite3
import sys
import threading
import tty
from urllib.parse import urlsplit

START = 0xFE
SET_COLOR = 0
GET_FW_VERSION = 2
SHUTTER_PULSE = 3
FW_VERSION_REPLY = 3
FW_VERSION = 400  # Emulated firmware version; not actual firmware
HW_VERSION = 2   # Scanlight v2/v3; RGB only, no dedicated white or IR LED

PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Screenlight — NegPy RGB display</title>
<style>
html,body{margin:0;padding:0;width:100%;height:100%;overflow:hidden;background:#000;}
body{cursor:none;transition:none!important;}
</style></head><body>
<script>
'use strict';
function apply(rgb) {
  if(!Array.isArray(rgb) || rgb.length !== 3) return;
  document.body.style.backgroundColor = `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`;
}
function connect(){
  const ev=new EventSource('/events');
  ev.onmessage=(e)=>{try{apply(JSON.parse(e.data).rgb)}catch(_){}};
  // EventSource reconnects automatically if the server is briefly unavailable.
}
fetch('/state',{cache:'no-store'}).then(r=>r.json()).then(d=>apply(d.rgb)).catch(()=>{});
connect();
document.body.addEventListener('dblclick',()=>{
  if(!document.fullscreenElement) document.documentElement.requestFullscreen?.().catch(()=>{});
  else document.exitFullscreen?.().catch(()=>{});
});
</script></body></html>'''


class ColorState:
    def __init__(self):
        self.cond = threading.Condition()
        self.rgb = [0, 0, 0]
        self.version = 0

    def update(self, r: int, g: int, b: int) -> None:
        with self.cond:
            self.rgb = [r, g, b]
            self.version += 1
            self.cond.notify_all()
        print(f"Light RGB: {r:3d}, {g:3d}, {b:3d}", flush=True)

    def snapshot(self) -> dict:
        with self.cond:
            return {'rgb': self.rgb.copy(), 'version': self.version}


def packet(header: int, data: bytes = b'') -> bytes:
    return bytes([START, header, len(data)]) + data


def serial_loop(master_fd: int, state: ColorState) -> None:
    buffer = bytearray()
    while True:
        try:
            readable, _, _ = select.select([master_fd], [], [], 0.5)
            if not readable:
                continue
            chunk = os.read(master_fd, 1024)
            if not chunk:
                continue
            buffer.extend(chunk)
            while buffer:
                pos = buffer.find(bytes([START]))
                if pos < 0:
                    buffer.clear()
                    break
                if pos > 0:
                    del buffer[:pos]
                if len(buffer) < 3:
                    break
                header, size = buffer[1], buffer[2]
                if len(buffer) < size + 3:
                    break
                data = bytes(buffer[3:3 + size])
                del buffer[:3 + size]

                if header == SET_COLOR and len(data) >= 5:
                    r, g, b, white, infrared = data[:5]
                    if infrared:
                        print('WARNING: IR not available on an RGB MacBook screen.', file=sys.stderr)
                    if white and not any((r, g, b)):
                        r = g = b = white  # simulated white, not a white LED
                    state.update(r, g, b)
                elif header == GET_FW_VERSION:
                    word = (HW_VERSION << 16) | FW_VERSION
                    os.write(master_fd, packet(FW_VERSION_REPLY, word.to_bytes(4, 'big')))
                elif header == SHUTTER_PULSE:
                    # No physical trigger cable; USB camera release still works through NegPy.
                    print('WARNING: hardware shutter pulse unsupported; use USB shutter release.', file=sys.stderr)
        except OSError as exc:
            print('Serial connection error:', exc, file=sys.stderr)
            return


def handler_factory(state: ColorState):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'

        def log_message(self, format, *args):
            pass

        def do_GET(self):
            path = urlsplit(self.path).path
            if path in ('/', '/index.html'):
                body = PAGE.encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif path == '/state':
                body = json.dumps(state.snapshot()).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif path == '/events':
                self.send_response(200)
                self.send_header('Content-Type', 'text/event-stream; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache, no-transform')
                self.send_header('Connection', 'keep-alive')
                self.end_headers()
                last = -1
                try:
                    while True:
                        with state.cond:
                            state.cond.wait_for(lambda: state.version != last, timeout=10.0)
                            snap = {'rgb': state.rgb.copy(), 'version': state.version}
                        if snap['version'] != last:
                            self.wfile.write(('data: ' + json.dumps(snap) + '\n\n').encode('utf-8'))
                            last = snap['version']
                        else:
                            self.wfile.write(b': keepalive\n\n')
                        self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError, OSError):
                    pass
            else:
                self.send_error(404)
    return Handler


def configure_negpy(path: Path, serial_port: str) -> Path:
    """Edit only the port in NegPy's global scanlight_settings, after a SQLite backup."""
    if not path.is_file():
        raise FileNotFoundError(f'{path} does not exist. Launch NegPy once, close it, then retry.')
    with sqlite3.connect(str(path)) as db:
        table = db.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='global_settings'"
        ).fetchone()
        if table is None:
            raise ValueError(f'{path} has no NegPy global_settings table; no changes made.')
        entry = db.execute(
            "SELECT value_json FROM global_settings WHERE key='scanlight_settings'"
        ).fetchone()
        settings = json.loads(entry[0]) if entry and entry[0] else {}
        if not isinstance(settings, dict):
            raise ValueError('scanlight_settings is not an object; no changes made.')
        settings['port'] = serial_port
        stamp = datetime.now().strftime('%Y%m%d-%H%M%S')
        backup = path.with_name(path.name + '.backup-' + stamp)
        with sqlite3.connect(str(backup)) as dest:
            db.backup(dest)
        db.execute(
            "INSERT OR REPLACE INTO global_settings (key, value_json) VALUES (?, ?)",
            ('scanlight_settings', json.dumps(settings))
        )
        db.commit()
    return backup


def main() -> int:
    parser = argparse.ArgumentParser(description='Virtual Scanlight -> MacBook RGB fullscreen')
    parser.add_argument('--host', default='127.0.0.1', help='Web server interface; default local only')
    parser.add_argument('--port', type=int, default=8765, help='Web server port, default 8765')
    parser.add_argument('--configure-negpy', action='store_true', help='Back up and update NegPy settings.db with virtual serial port (quit NegPy first)')
    parser.add_argument('--db', type=Path, default=Path(os.environ.get('NEGPY_USER_DIR', str(Path.home() / 'Documents' / 'NegPy'))) / 'settings.db', help='NegPy settings.db path')
    args = parser.parse_args()

    master, slave = pty.openpty()
    tty.setraw(slave)
    serial_port = os.ttyname(slave)
    state = ColorState()
    threading.Thread(target=serial_loop, args=(master, state), name='virtual-scanlight', daemon=True).start()

    if args.configure_negpy:
        try:
            backup = configure_negpy(args.db.expanduser(), serial_port)
            print(f'NegPy configured: {args.db}\nBackup: {backup}', flush=True)
        except Exception as exc:
            print(f'Could not configure NegPy: {exc}', file=sys.stderr)
            return 1

    print(f'Virtual Scanlight port: {serial_port}', flush=True)
    print(f'Open browser: http://127.0.0.1:{args.port}/', flush=True)
    print('Keep this process running. Double-click the browser page for fullscreen.', flush=True)
    print('When restarting the server, re-run with --configure-negpy (PTY path may change).', flush=True)
    if args.host != '127.0.0.1':
        print('WARNING: HTTP server is exposed on your network without authentication.', file=sys.stderr)
    server = ThreadingHTTPServer((args.host, args.port), handler_factory(state))
    server.daemon_threads = True
    try:
        server.serve_forever(poll_interval=0.2)
    except KeyboardInterrupt:
        print('\nStopped.')
    finally:
        server.server_close()
        os.close(master)
        os.close(slave)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

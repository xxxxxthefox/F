import os
import sys
import time
import threading
import http.server
import socketserver

BASE_DIR = "/storage/emulated/0/Download/ps4_thefox"
PORT = 8080


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        super().end_headers()

    def log_message(self, format, *args):
        pass


def live_status():
    ticks = 0
    while True:
        ticks += 1
        sys.stdout.write(f"\r[*] Server running offline | Uptime: {ticks}s   ")
        sys.stdout.flush()
        time.sleep(1)


if not os.path.isdir(BASE_DIR):
    print(f"[!] Folder not found: {BASE_DIR}")
    sys.exit(1)

print("==========================================")
print(" PS4 Offline Server - by xxxxxthefox")
print(" Base Exploit & Web Origin: raw13g")
print("==========================================")
print(f"[*] Serving: {BASE_DIR}")
print("==========================================")

threading.Thread(target=live_status, daemon=True).start()

with socketserver.TCPServer(("0.0.0.0", PORT), QuietHandler) as httpd:
    httpd.allow_reuse_address = True
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[*] Server stopped.")

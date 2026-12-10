import os
import socket
import http.server
import socketserver

BASE_DIR = "/storage/emulated/0/Download/ps4_thefox"
PORT = 8080

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        super().end_headers()

if not os.path.isdir(BASE_DIR):
    print(f"[!] Folder not found: {BASE_DIR}")
    exit(1)

local_ip = get_local_ip()
print("==========================================")
print(" PS4 Offline Server - by xxxxxthefox")
print(" Base Exploit & Web Origin: raw13g")
print("==========================================")
print(f"[*] Serving: {BASE_DIR}")
print(f"[*] Open on PS4 Browser: http://{local_ip}:{PORT}/")
print("==========================================")

with socketserver.TCPServer(("0.0.0.0", PORT), QuietHandler) as httpd:
    httpd.allow_reuse_address = True
    httpd.serve_forever()

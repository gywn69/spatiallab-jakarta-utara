"""Local preview without stale server paths; Python standard library only."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser
ROOT=Path(__file__).resolve().parent
class LocalHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control","no-cache")
        super().end_headers()
# A fresh port prevents accidentally opening a previous release on localhost.
server=None
for port in range(8766,8786):
    try:
        server=ThreadingHTTPServer(("127.0.0.1",port),partial(LocalHandler,directory=str(ROOT)))
        break
    except OSError:
        continue
if server is None:
    raise SystemExit("Tidak menemukan port lokal kosong 8766–8785.")
url=f"http://127.0.0.1:{server.server_port}/"
print("SpatialLab:",url,flush=True)
print("Tutup terminal atau tekan Ctrl+C untuk menghentikan preview.",flush=True)
webbrowser.open(url)
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    server.server_close()

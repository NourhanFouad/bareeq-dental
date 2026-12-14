import http.server, socketserver, threading, os, subprocess, sys, time
from functools import partial
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8211
RECORDS = []
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_head(self):
        path = self.translate_path(self.path)
        r = super().send_head()
        try: size = os.path.getsize(path) if os.path.isfile(path) else 0
        except OSError: size = 0
        RECORDS.append((self.path, size))
        return r
def measure(page, width=390, height=7000):
    RECORDS.clear()
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(("127.0.0.1", PORT), partial(H, directory=ROOT))
    t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
    time.sleep(0.3)
    subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--hide-scrollbars",
                    "--window-size=%d,%d"%(width,height),"--screenshot=/tmp/m.png","--virtual-time-budget=15000",
                    "http://127.0.0.1:%d/%s"%(PORT,page)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    srv.shutdown(); srv.server_close()
    return sum(s for _,s in RECORDS), list(RECORDS)
if __name__ == "__main__":
    for page in sys.argv[1:]:
        tot, recs = measure(page)
        print("%-24s %6.0f KB" % (page or "index.html", tot/1024))
        for p,s in sorted(recs,key=lambda r:-r[1])[:5]:
            if s>20000: print("      %-46s %5.0f KB" % (p[:46], s/1024))

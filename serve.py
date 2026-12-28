#!/usr/bin/env python3
"""Local preview with clean URLs (like Cloudflare Pages): python3 serve.py [port]"""
import http.server, os, sys
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p):
        r = super().translate_path(p)
        if os.path.isdir(r) and not os.path.exists(os.path.join(r,'index.html')) and os.path.exists(r.rstrip('/') + '.html'): return r.rstrip('/') + '.html'
        if not os.path.exists(r) and os.path.exists(r + ".html"): return r + ".html"
        return r
    def send_error(self, code, *a, **k):
        if code == 404 and os.path.exists("404.html"):
            self.send_response(404); self.send_header("Content-Type","text/html"); self.end_headers()
            self.wfile.write(open("404.html","rb").read()); return
        super().send_error(code, *a, **k)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
http.server.ThreadingHTTPServer(("0.0.0.0", int(sys.argv[1]) if len(sys.argv)>1 else 8080), H).serve_forever()

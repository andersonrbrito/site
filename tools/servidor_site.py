#!/usr/bin/env python3
"""Servidor local do site com suporte a Range, para poder avançar os vídeos.
Uso: python3 tools/servidor_site.py 8093"""
import os, re, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class H(SimpleHTTPRequestHandler):
    resto = None

    def send_head(self):
        self.resto = None
        m = re.fullmatch(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
        p = self.translate_path(self.path)
        if not m or not (m[1] or m[2]) or not os.path.isfile(p):
            return super().send_head()
        n = os.path.getsize(p)
        ini = int(m[1]) if m[1] else max(0, n - int(m[2]))
        fim = min(int(m[2]), n - 1) if m[1] and m[2] else n - 1
        if ini > fim:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{n}")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None
        f = open(p, "rb")
        f.seek(ini)
        self.resto = fim - ini + 1
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(p))
        self.send_header("Content-Range", f"bytes {ini}-{fim}/{n}")
        self.send_header("Content-Length", str(self.resto))
        self.end_headers()
        return f

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def copyfile(self, src, dst):
        try:
            if self.resto is None:
                return super().copyfile(src, dst)
            while self.resto > 0:
                b = src.read(min(65536, self.resto))
                if not b:
                    break
                dst.write(b)
                self.resto -= len(b)
        except (BrokenPipeError, ConnectionResetError):
            pass


ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8093), H).serve_forever()

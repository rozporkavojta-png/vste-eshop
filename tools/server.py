"""Malý místní server pro e-shop, který umí částečné čtení souborů (hlavička Range) – bez něj prohlížeč
neumí převíjet videa otáčení. Obyčejné `python -m http.server` Range neumí.
Spuštění: python tools/server.py [port]   (výchozí port 5300), pak http://localhost:5300/"""
import os, re, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class Obsluha(SimpleHTTPRequestHandler):
    def send_head(self):
        rozsah = re.match(r"bytes=(\d*)-(\d*)$", self.headers.get("Range", ""))
        cesta = self.translate_path(self.path)
        if not rozsah or not os.path.isfile(cesta):
            return super().send_head()
        velikost = os.path.getsize(cesta)
        od = int(rozsah.group(1)) if rozsah.group(1) else max(0, velikost - int(rozsah.group(2) or 0))
        do = min(int(rozsah.group(2)), velikost - 1) if rozsah.group(1) and rozsah.group(2) else velikost - 1
        if od > do or od >= velikost:
            self.send_error(416); return None
        f = open(cesta, "rb"); f.seek(od)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(cesta))
        self.send_header("Content-Range", f"bytes {od}-{do}/{velikost}")
        self.send_header("Content-Length", str(do - od + 1))
        self.send_header("Accept-Ranges", "bytes")
        self.end_headers()
        self._zbyva = do - od + 1
        return f

    def copyfile(self, zdroj, cil):
        zbyva = getattr(self, "_zbyva", None)
        if zbyva is None:
            return super().copyfile(zdroj, cil)
        while zbyva > 0:
            kus = zdroj.read(min(65536, zbyva))
            if not kus: break
            cil.write(kus); zbyva -= len(kus)
        self._zbyva = None

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def log_message(self, *a): pass

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5300
    print(f"VŠTE Shop běží na http://localhost:{port}/")
    ThreadingHTTPServer(("127.0.0.1", port), Obsluha).serve_forever()

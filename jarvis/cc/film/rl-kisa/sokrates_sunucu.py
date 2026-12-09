"""Sokratik tutor panelinin yerel aktarıcısı (ajan değil; yalnız dosyaya yazar ve dosyadan okur).

Ders sayfasındaki ikinci sohbet paneli bu sunucuyla konuşur; Lavish'in mesaj kuyruğuna ve
dersi üreten ana oturuma hiç uğramaz. Tutor oturumu aynı dosyayı `sokrates_bekle.py` ile dinler,
`sokrates_yaz.py` ile cevaplar.

  python sokrates_sunucu.py            (127.0.0.1:4391)

  GET  /konusma   -> {"mesajlar": [...], "tutor_bagli": true|false}
  POST /gonder    <- {"metin": "..", "parca": "..", "kimlik": ".."}

Sayfa kum havuzunda (kökeni "null") çalıştığı için bütün cevaplar CORS başlığı taşır.
"""
import json
import pathlib
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

KOK = pathlib.Path(__file__).resolve().parent
KAYIT = KOK / "sokrates" / "konusma.json"
NABIZ = KOK / "sokrates" / "tutor-nabiz.txt"   # sokrates_bekle.py her saniye dokunur
KILIT = threading.Lock()
PORT = 4391


def oku():
    if KAYIT.exists():
        try:
            return json.loads(KAYIT.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            time.sleep(0.1)
            return json.loads(KAYIT.read_text(encoding="utf-8"))
    return {"mesajlar": []}


def tutor_bagli():
    try:
        return (time.time() - NABIZ.stat().st_mtime) < 180
    except OSError:
        return False


class Isleyici(BaseHTTPRequestHandler):
    def _baslik(self, kod=200):
        self.send_response(kod)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()

    def do_OPTIONS(self):
        self._baslik(204)

    def do_GET(self):
        if self.path.startswith("/konusma"):
            veri = oku()
            veri["tutor_bagli"] = tutor_bagli()
            self._baslik()
            self.wfile.write(json.dumps(veri, ensure_ascii=False).encode("utf-8"))
        else:
            self._baslik(404)
            self.wfile.write(b"{}")

    def do_POST(self):
        if not self.path.startswith("/gonder"):
            self._baslik(404)
            self.wfile.write(b"{}")
            return
        boy = int(self.headers.get("Content-Length") or 0)
        try:
            m = json.loads(self.rfile.read(boy).decode("utf-8"))
            metin = str(m.get("metin", "")).strip()[:4000]
        except (ValueError, AttributeError):
            metin = ""
        if not metin:
            self._baslik(400)
            self.wfile.write(b'{"hata": "metin yok"}')
            return
        with KILIT:
            veri = oku()
            kimlik = str(m.get("kimlik") or ("s" + str(int(time.time() * 1000))))
            if not any(x.get("kimlik") == kimlik for x in veri["mesajlar"]):
                veri["mesajlar"].append(
                    {"rol": "salih", "metin": metin, "parca": str(m.get("parca", ""))[:120], "kimlik": kimlik}
                )
                KAYIT.parent.mkdir(exist_ok=True)
                KAYIT.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
        self._baslik()
        self.wfile.write(b'{"tamam": true}')

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print("sokrates sunucusu 127.0.0.1:%d" % PORT, flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Isleyici).serve_forever()

"""Sokratik tutor paneline mesaj ekler.

Kullanım:
  python sokrates_yaz.py salih "<metin>" --parca "7b · zamansal fark" --kimlik s123
  python sokrates_yaz.py tutor --dosya cevap.md --parca "7b · zamansal fark"

Çıktı: C:\\sistem\\sistem\\jarvis\\.lavish\\rl-sokrates-veri.js (sayfa betik etiketiyle okur).
Kayıt: aynı içerik sokrates/konusma.json içinde de tutulur (kaynak budur; .js ondan üretilir).
"""
import argparse
import json
import pathlib
import time

KOK = pathlib.Path(__file__).resolve().parent
KAYIT = KOK / "sokrates" / "konusma.json"
SAYFA = KOK.parents[2] / ".lavish" / "rl-sokrates-veri.js"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("rol", choices=["salih", "tutor"])
    p.add_argument("metin", nargs="?", default=None)
    p.add_argument("--dosya")
    p.add_argument("--parca", default="")
    p.add_argument("--kimlik", default=None)
    a = p.parse_args()

    metin = a.metin
    if a.dosya:
        metin = pathlib.Path(a.dosya).read_text(encoding="utf-8").strip()
    if not metin:
        raise SystemExit("metin boş")

    KAYIT.parent.mkdir(exist_ok=True)
    veri = {"mesajlar": []}
    if KAYIT.exists():
        veri = json.loads(KAYIT.read_text(encoding="utf-8"))

    kimlik = a.kimlik or ("t" + str(int(time.time() * 1000)))
    if not any(m.get("kimlik") == kimlik for m in veri["mesajlar"]):
        veri["mesajlar"].append({"rol": a.rol, "metin": metin, "parca": a.parca, "kimlik": kimlik})

    KAYIT.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    SAYFA.write_text("window.__sokratesVeri(" + json.dumps(veri, ensure_ascii=False) + ");\n", encoding="utf-8")
    print(len(veri["mesajlar"]), "mesaj")


if __name__ == "__main__":
    main()

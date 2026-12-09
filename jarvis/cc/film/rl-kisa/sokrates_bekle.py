"""Tutor oturumunun dinleme komutu: Salih'in cevaplanmamış panel mesajı gelene kadar sessizce bekler.

  python sokrates_bekle.py

Çıktı (gelince): cevaplanmamış mesajlar, her biri parça + kimlik + metin. Sonra çıkar.
Beklerken sokrates/tutor-nabiz.txt dosyasına dokunur; panel "tutor bağlı" bilgisini oradan alır.
Sunucu (sokrates_sunucu.py) ayakta değilse başlatır.
"""
import json
import pathlib
import socket
import subprocess
import sys
import time

KOK = pathlib.Path(__file__).resolve().parent
KAYIT = KOK / "sokrates" / "konusma.json"
NABIZ = KOK / "sokrates" / "tutor-nabiz.txt"


def sunucu_ayakta():
    s = socket.socket()
    s.settimeout(0.5)
    try:
        s.connect(("127.0.0.1", 4391))
        return True
    except OSError:
        return False
    finally:
        s.close()


def bekleyenler():
    try:
        veri = json.loads(KAYIT.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    cikti = []
    for m in reversed(veri.get("mesajlar", [])):
        if m.get("rol") != "salih":
            break
        cikti.append(m)
    return list(reversed(cikti))


def main():
    KAYIT.parent.mkdir(exist_ok=True)
    if not sunucu_ayakta():
        bayrak = 0x00000008 | 0x00000200 if sys.platform == "win32" else 0  # ayrık süreç
        subprocess.Popen(
            [sys.executable, str(KOK / "sokrates_sunucu.py")],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL,
            creationflags=bayrak, close_fds=True,
        )
        print("sunucu başlatıldı", flush=True)
    while True:
        NABIZ.write_text(str(time.time()), encoding="utf-8")
        b = bekleyenler()
        if b:
            time.sleep(0.4)  # art arda yazılan mesajlar birlikte gelsin
            for m in bekleyenler():
                print("parça: %s\nkimlik: %s\nmetin: %s\n---" % (m.get("parca", ""), m.get("kimlik", ""), m.get("metin", "")))
            return
        time.sleep(1)


if __name__ == "__main__":
    main()

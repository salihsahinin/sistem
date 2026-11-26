# Ders slaytı metninden sayfa aralığı basar (kaynağın tamamını bağlama dökmemek için).
# kullanım: PYTHONIOENCODING=utf-8 python hazirlik/sayfa.py hafta-5-6 28 36
#   ad: hafta-2 | hafta-3-4 | hafta-5-6 | hafta-7 ; sayılar PDF sayfa numarasıdır (plan.md'deki "s." değerleri).
#   [K] ile başlayan satır PDF'te kırmızıdır: sınavda yok, filme girmez.
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
ad, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
t = open(r"C:\sistem\ders-veri\mth416\metin\%s.txt" % ad, encoding="utf-8").read()
for blok in t.split("\n===== ")[1:]:
    s = int(re.match(r"\S+ s\.(\d+) =====", blok).group(1))
    if a <= s <= b:
        satirlar = [x for x in blok.split("\n")
                    if x.strip() and x.strip() != "•" and "| Sayfa" not in x
                    and not x.startswith("Görsel Veri Analizine Giriş  |") and not x.startswith("[gorsel=")
                    and "GÖRSEL VERİ ANALİZİNE GİRİŞ" not in x]
        print("===== " + "\n".join(satirlar))

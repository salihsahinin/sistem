# PDF slaytlarından sayfa sayfa metin + kırmızı yazı/çizim tespiti çıkarır.
# kullanım: python pdf_metin.py  -> C:\sistem\ders-veri\mth416\metin\<ad>.txt + kirmizi-<ad>.txt
import fitz, os, sys
KOK = r"C:\sistem\ders-veri\mth416"
def kirmizi_mi(c):
    r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    return r > 170 and g < 90 and b < 90
def kirmizi_rgb(t):
    if not t: return False
    r, g, b = t[:3]
    return r > 0.65 and g < 0.35 and b < 0.35
for ad in ["hafta-2", "hafta-3-4", "hafta-5-6", "hafta-7"]:
    d = fitz.open(os.path.join(KOK, "pdf", ad + ".pdf"))
    cik, kir = [], []
    for i, p in enumerate(d, 1):
        cik.append(f"\n===== {ad} s.{i} =====")
        kspan = []
        for blk in p.get_text("dict")["blocks"]:
            if blk.get("type") != 0: continue
            for ln in blk["lines"]:
                satir = "".join(s["text"] for s in ln["spans"]).strip()
                if not satir: continue
                k = any(kirmizi_mi(s["color"]) and s["text"].strip() for s in ln["spans"])
                cik.append(("[K] " if k else "") + satir)
                if k: kspan.append(satir)
        cizim = sum(1 for g in p.get_drawings() if kirmizi_rgb(g.get("color")) or kirmizi_rgb(g.get("fill")))
        notlar = [a.type[1] for a in (p.annots() or [])]
        gorsel = len(p.get_images())
        cik.append(f"[gorsel={gorsel} kirmizi_cizim={cizim} not={notlar}]")
        if kspan or cizim or notlar:
            kir.append(f"s.{i}: kirmizi_yazi={len(kspan)} kirmizi_cizim={cizim} not={notlar} | " + " / ".join(kspan)[:200])
    open(os.path.join(KOK, "metin", ad + ".txt"), "w", encoding="utf-8").write("\n".join(cik))
    open(os.path.join(KOK, "metin", "kirmizi-" + ad + ".txt"), "w", encoding="utf-8").write("\n".join(kir))
    print(ad, "sayfa", len(d), "karakter", sum(len(x) for x in cik), "kirmizi_sayfa", len(kir))

"""Çizim 9a-1'in SVG ızgara katmanları (sayfa-09-izgara.json'dan). Çıktı: sayfa/c9a1-svg.html (sayfaya yapıştırılır)."""
import json

with open("sayfa/sayfa-09-izgara.json", encoding="utf-8") as f:
    d = json.load(f)

X0, Y0, CW, CH = 40, 14, 22, 15
nI, nJ = 16, 12


def rect(i, j, renk, opak, ek=""):
    x = X0 + i * CW
    y = Y0 + (nJ - 1 - j) * CH
    return '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="%.2f"%s/>' % (x + 1, y + 1, CW - 2, CH - 2,
                                                                                         renk, opak, ek)


satirlar = []
# taban ızgara
satirlar.append('<g fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".18">' +
                "".join('<rect x="%d" y="%d" width="%d" height="%d"/>' % (X0 + i * CW, Y0 + (nJ - 1 - j) * CH, CW, CH)
                        for i in range(nI) for j in range(nJ)) + "</g>")
# adım 1: tablo tek kare
satirlar.append('<g data-s="1" data-e="2">' + rect(14, 8, "#f97316", 0.9) + "</g>")
# adım 2: ayak izi
g = []
for i in range(nI):
    for j in range(nJ):
        o = abs(d["oran"]["%d,%d" % (i, j)])
        if o >= 0.02:
            g.append(rect(i, j, "#f97316", min(1.0, o) * 0.9))
satirlar.append('<g data-s="2" data-e="3">' + "".join(g) + "</g>")
# adım 3 ve 4: hata haritaları (6a yüzeyinden mutlak fark), kırmızı opaklık = fark (1'de doygun)
for ad, s, e in (("t100", 3, 4), ("l100", 4, 5)):
    g = []
    for i in range(nI):
        for j in range(nJ):
            fark = abs(d[ad][i][j] - d["sup"][i][j])
            g.append(rect(i, j, "#dc2626", min(1.0, fark) * 0.85))
            if ad == "t100" and d[ad][i][j] == 0.0:
                x = X0 + i * CW + CW / 2
                y = Y0 + (nJ - 1 - j) * CH + CH / 2
                g.append('<circle cx="%.1f" cy="%.1f" r="2.2" fill="currentColor"/>' % (x, y))
    satirlar.append('<g data-s="%d" data-e="%d">' % (s, e) + "".join(g) + "</g>")
# çerçeveli kare (her adımda)
satirlar.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#f97316" stroke-width="2.5"/>' % (
    X0 + 14 * CW, Y0 + (nJ - 1 - 8) * CH, CW, CH))
with open("sayfa/c9a1-svg.html", "w", encoding="utf-8") as f:
    f.write("\n".join(satirlar) + "\n")
print("yazildi", sum(len(s) for s in satirlar), "karakter; ızgara", X0, Y0, X0 + nI * CW, Y0 + nJ * CH)

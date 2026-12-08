"""Sayfa 9 metninin ve adım adım çizimlerinin sayıları (bolum_09.hesap'tan). Çıktı: sayfa/sayfa-09-sayilar.txt + SVG parçaları.

Koşum: python sayfa_09_sayilar.py
"""
import sim
import bolum_09 as b9


def v(x, n=3):
    s = "%.*f" % (n, x)
    if float(s) == 0:
        s = "%.*f" % (n, 0.0)
    return s.replace("-", "−").replace(".", ",")


def main():
    d = b9.hesap()
    out = []
    x, f, a0, a1 = d["x"], d["x"]["f"], d["a0"], d["a1"]
    top = sorted(range(len(f)), key=lambda k: -f[k])[:4]
    out.append("s %s %s  kare %s" % (v(x["e"]), v(x["w"]), sim.iz_kare(x["e"], x["w"])))
    out.append("m %s  s2 %s %s kare %s  R %s" % (v(x["m"], 2), v(x["e2"]), v(x["w2"]), sim.iz_kare(x["e2"], x["w2"]),
                                                v(x["R"])))
    out.append("Vhat(s) %s Vhat(s2) %s  hedef %s  fark %s" % (v(x["v"]), v(x["v2"]), v(x["R"] + 0.9 * x["v2"]),
                                                            v(x["fark"])))
    for k in top:
        out.append("  ozellik %d merkez (%s; %s) phi %s  w %s -> %s  dw %s" % (
            k, v(d["merkez"][k][0], 1), v(d["merkez"][k][1], 2), v(f[k]), v(a0[k]), v(a1[k]), v(a1[k] - a0[k], 4)))
    kalan = sum(sorted(f, reverse=True)[4:])
    out.append("  kalan 16 ozellik phi toplami %s ; sum phi %s ; sum phi2 %s" % (v(kalan), v(sum(f)), v(sum(p * p for p in f))))
    out.append("  4 en buyugun katkisi w*phi: %s" % " ".join(v(a0[k] * f[k]) for k in top))
    out.append("  4 en buyuk katki toplami %s, kalan %s" % (v(sum(a0[k] * f[k] for k in top)),
                                                           v(x["v"] - sum(a0[k] * f[k] for k in top))))
    dv = d["yeni_v"] - x["v"]
    out.append("yeni Vhat(s) %s  degisim %s (alfa fark sum phi2 = %s)" % (v(d["yeni_v"]), v(dv, 4),
                                                                         v(0.1 * x["fark"] * sum(p * p for p in f), 4)))
    t = d["t_secim"]
    out.append("tablo ayni adim: eski %s V(s2) %s hedef %s fark %s yeni %s" % (v(t["eski"]), v(t["v2"]),
                                                                                v(t["R"] + 0.9 * t["v2"]), v(t["fark"]),
                                                                                v(t["yeni"])))
    out.append("6a sup ornek %s ; sup s2 karesi %s" % (v(d["sup"][14][8]), v(d["sup"][13][7])))
    out.append("ayak %d / 192 ; oran (13,8) %s (14,7) %s (12,8) %s" % (d["ayak"], v(d["oran"][(13, 8)], 2),
                                                                        v(d["oran"][(14, 7)], 2), v(d["oran"][(12, 8)], 2)))
    out.append("t_fark " + " ".join("%d:%s" % (b, v(d["t_fark"][b])) for b in sorted(d["t_fark"])))
    out.append("l_fark " + " ".join("%d:%s" % (b, v(d["l_fark"][b])) for b in sorted(d["l_fark"])))
    out.append("hic " + " ".join("%d:%d" % (b, d["hic"][b]) for b in sorted(d["hic"])))
    out.append("kotu fark %s ; uyum iyi %s kotu %s" % (v(d["k_fark"]), v(d["uyum"]["iyi"], 3), v(d["uyum"]["kotu"], 3)))
    out.append("sigma %s %s" % (v(d["gen"][0], 2), v(d["gen"][1], 3)))
    out.append("w son " + " ".join(v(w, 2) for w in d["w_l"]))
    # tablo en az kaç bölümde 0,10 altına iniyor, doğrusal kaç bölümde
    for ad, fk in (("tablo", d["t_fark"]), ("lin", d["l_fark"])):
        ilk = min([b for b in fk if fk[b] <= 0.13] or [None])
        out.append("%s 0,13 altina ilk kayit bolumu %s" % (ad, ilk))
    # ızgaraları SVG için
    import json
    svg = {"t100": d["g_t"][100], "l100": d["lin_iz"][100], "sup": d["sup"],
           "oran": {"%d,%d" % c: d["oran"][c] for c in d["oran"]}}
    with open("sayfa/sayfa-09-izgara.json", "w", encoding="utf-8") as fh:
        json.dump(svg, fh)
    with open("sayfa/sayfa-09-sayilar.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()

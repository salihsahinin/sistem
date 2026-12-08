"""Sayfa 10 eğitim koşuları (sinir ağıyla Q). Sonuç veri_10.json'a önbelleğe alınır; bolum_10.py yalnız okur.

Koşum: python veri_10_uret.py   (yaklaşık 15-20 dakika; 4 düzen × 5 tohum × 3000 bölüm)
Düzenler: (deneyim tekrarı, hedef ağ) ∈ {evet, hayır}². Her koşu sabit tohumlu, tekrarlanabilir.
"""
import json
import random
import sys
import time

import sim

gama = 0.9
bolum = 3000
tohumlar = (1, 2, 3, 4, 5)
ana_tohum = 3
kayit = tuple(sorted({0, 25, 50} | set(range(100, bolum + 1, 100)) | {250}))
film = (0, 25, 50, 100, 250, 500, 1000, 2000, 3000)
duzenler = {"ikisi": (True, True), "hicbiri": (False, False), "tekrar": (True, False), "hedef": (False, True)}
bas = (sim.hedef_aci[0] - sim.baslangic[0], 0.0)
kare = [(i, j) for i in range(sim.iz_sut) for j in range(sim.iz_sat)]


def temel():
    pol = sim.tek_politika(14, 7)
    sup = sim.iz_degerlendir(pol, gama, 40)[40]
    tablo = sim.iz_acgozlu(sup, gama)
    q8, _, _ = sim.q_ogren(gama, 0.1, 0.1, 20000)
    return pol, sup, tablo, q8


def main():
    pol, sup, tablo, q8 = temel()
    p8 = sim.q_politika(q8)
    t8 = [p8(*sim.iz_merkez(i, j)) for i, j in kare]
    m8 = [max(q8[i][j]) for i, j in kare]

    def olcer(b, ag):
        q = sim.ag_izgara(ag)
        p = sim.ag_politika(ag)
        pp = [p(*sim.iz_merkez(i, j)) for i, j in kare]
        a6 = sum(1 for (i, j), m in zip(kare, pp) if m == tablo[i][j])
        a8 = sum(1 for m, t in zip(pp, t8) if m == t)
        mq = [max(q[i][j]) for i, j in kare]
        fark = sum(abs(x - y) for x, y in zip(mq, m8)) / len(kare)
        return {"a6": a6, "a8": a8, "getiri": sim.tek_getiri(p, bas[0], bas[1], gama), "fark8": fark}

    sonuc = {"bolum": bolum, "kayit": list(kayit), "tohumlar": list(tohumlar), "ana_tohum": ana_tohum,
             "duzen": {}, "film": {}, "katman": [2, 32, 32, 5]}
    for ad, (tk, hd) in duzenler.items():
        sonuc["duzen"][ad] = {}
        for t in tohumlar:
            t0 = time.time()
            ag, ol, kop = sim.dqn_ogren(gama, bolum, tohum=t, tekrar=tk, hedef_ag=hd, kayit=kayit, olcer=olcer)
            sonuc["duzen"][ad][str(t)] = {str(b): ol[b] for b in kayit}
            print(ad, t, round(time.time() - t0), ol[bolum], flush=True)
            if ad == "ikisi" and t == ana_tohum:
                sonuc["film"] = {str(b): sim.ag_izgara(kop[b]) for b in film}
                sonuc["agirlik"] = {"W": [w.tolist() for w in ag.W], "b": [x.tolist() for x in ag.b]}
                sonuc["agirlik250"] = {"W": [w.tolist() for w in kop[250].W], "b": [x.tolist() for x in kop[250].b]}
                sonuc["parametre"] = ag.sayi()
    with open("veri_10.json", "w", encoding="utf-8") as f:
        json.dump(sonuc, f)
    print("yazildi veri_10.json")


if __name__ == "__main__":
    main()

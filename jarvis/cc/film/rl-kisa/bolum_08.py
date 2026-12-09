"""Sayfa 8: eylem değeri. Klip a: Q(s, a) ile modelsiz karar. Klip b: Q-öğrenme ve epsilon-açgözlü keşif.

v2 (2026-12-02, kılavuz v2): klipler görsel tasvirdir; sayı sayı zincir sayfadaki adım adım çizimlere taşındı.
Klip a (ThreeDScene): bir durumdan beş tork beş ok; her okun ucunda boyu Q olan çubuk; model düşünce oklar gider,
çubuklar durumun kendisine bağlanır. Klip b (iki boyut): bir güncellemede tek çubuğun çekilmesi; denenen hücrelerin
yanması, politika bölgelerinin oturması; tablo -5'ten başlarken epsilon = 0 ile epsilon = 0,1 farkı.
"""
import random

from stil import *

import sim
from bolum_05 import Duzlem, gama, isi, tex
from bolum_07 import p3, taban, yuz

ornek = (13, 6)          # 6b'de beş torkun denendiği kare
alfa, eps = 0.1, 0.1
q_bolum = 20000
q_kayit = (500, 2000, 5000, 20000)
q_film = (10, 50, 200, 500, 2000, 5000, 20000)     # klip b'deki harita kareleri
q_secim = 3430           # klipte ve sayfada adım adım gösterilen güncellemenin bölümü
kotu_bas = -5.0          # klip b, ikinci bölüm: kötümser başlangıç
bas = (sim.hedef_aci[0] - sim.baslangic[0], 0.0)


def q_model(sup, i, j):
    """8a: Q^dengeli(s, a) = R + gama V(s'), modelle (kare merkezinden beş tork)."""
    e, w = sim.iz_merkez(i, j)
    satir = []
    for m in sim.tork_secenek:
        e2, w2 = sim.tek_adim(e, w, m)
        R, v2 = sim.tek_odul(e2), sim.iz_ara(sup, e2, w2)
        satir.append({"m": m, "e2": e2, "w2": w2, "R": R, "v2": v2, "q": R + gama * v2})
    return satir


def denenen(qq, deger=0.0):
    """Her karede başlangıç değerinden ayrılmış (en az bir kez güncellenmiş) hücre sayısı."""
    return [[sum(1 for x in qq[i][j] if x != deger) for j in range(sim.iz_sat)] for i in range(sim.iz_sut)]


def hesap():
    pol = sim.tek_politika(14, 7)
    sup = sim.iz_degerlendir(pol, gama, 40)[40]
    tablo = sim.iz_acgozlu(sup, gama)
    satir = q_model(sup, *ornek)
    an = {}

    def gozcu(b, x, qq):
        if b == q_secim and x["k"] == ornek and "s" not in an:
            an["s"] = qq[x["k"][0]][x["k"][1]][:]
            an["s2"] = qq[x["k2"][0]][x["k2"][1]][:]

    kayit = tuple(sorted(set(q_kayit) | set(q_film)))
    q, goruntu, dokum = sim.q_ogren(gama, alfa, eps, q_bolum, kayit=kayit, izle=[ornek], gozcu=gozcu)
    kareler = [(i, j) for i in range(sim.iz_sut) for j in range(sim.iz_sat)]

    def ayni(qq):
        p = sim.q_politika(qq)
        return sum(1 for i, j in kareler if p(*sim.iz_merkez(i, j)) == tablo[i][j])

    secim = [x for x in dokum if x["k"] == ornek and x["b"] == q_secim][0]
    qp = sim.q_politika(q)
    gurultulu = {}
    for ad, p in (("eski", pol), ("dp", sim.iz_politika(tablo)), ("q", qp)):
        r = random.Random(5)
        gurultulu[ad] = sum(sim.mc_getiri(p, bas[0], bas[1], gama, r) for _ in range(1000)) / 1000
    kesif = sum(1 for x in dokum[:400] if x["kesif"])
    # keşif karşılaştırması: tablo kotu_bas'tan başlar, eps = 0 ve eps = 0,1
    kars = {}
    for e_ in (0.0, eps):
        qk, gk, _ = sim.q_ogren(gama, alfa, e_, q_bolum, kayit=q_film, bas_q=kotu_bas)
        kars[e_] = {"goruntu": gk, "denenen": {b: sum(map(sum, denenen(gk[b], kotu_bas))) for b in gk},
                    "ayni": ayni(qk), "getiri": sim.tek_getiri(sim.q_politika(qk), bas[0], bas[1], gama)}
    q0, _, _ = sim.q_ogren(gama, alfa, 0.0, q_bolum)
    return {"pol": pol, "sup": sup, "tablo": tablo, "satir": satir, "q": q, "goruntu": goruntu,
            "ayni": {b: ayni(goruntu[b]) for b in goruntu}, "secim": secim, "n": len(kareler),
            "eski_g": sim.tek_getiri(pol, bas[0], bas[1], gama),
            "dp_g": sim.tek_getiri(sim.iz_politika(tablo), bas[0], bas[1], gama),
            "q_g": sim.tek_getiri(qp, bas[0], bas[1], gama), "gurultulu": gurultulu,
            "q_satir": q[ornek[0]][ornek[1]], "kesif400": kesif, "an": an, "kars": kars,
            "denenen": {b: sum(map(sum, denenen(goruntu[b]))) for b in goruntu},
            "eps0_ayni": ayni(q0), "eps0_g": sim.tek_getiri(sim.q_politika(q0), bas[0], bas[1], gama),
            "uc": sum(1 for i, j in kareler if abs(qp(*sim.iz_merkez(i, j))) == sim.tork_siniri)}


def sutun_rengi(m):
    return yesil if m > 0 else (kirmizi if m < 0 else ink)


q_taban, q_olcek = -2.0, 1.2      # klip a: çubuk boyu = (Q - taban) * ölçek


class Bolum08a(Kisa3B):
    """Klip a: beş tork, beş ok, beş çubuk; model düşer, çubuklar duruma bağlanır."""
    no = 8
    baslik = "Eylem değeri Q(s, a)"
    phi, theta = 62 * DEGREES, -50 * DEGREES

    def govde(self):
        d = hesap()
        sup, satir = d["sup"], d["satir"]
        i0, j0 = ornek
        es, ws = sim.iz_merkez(i0, j0)
        ps = p3(es, ws, z=0.0)
        self.set_camera_orientation(phi=self.phi, theta=self.theta, zoom=1.55,
                                    frame_center=ps + np.array([-0.5, 0.1, 0.8]))
        izgara = VGroup()
        for i in range(sim.iz_sut + 1):
            e = -sim.iz_e + i * 2 * sim.iz_e / sim.iz_sut
            izgara.add(Line(p3(e, -sim.iz_w, z=0), p3(e, sim.iz_w, z=0), color="#26313C", stroke_width=1))
        for j in range(sim.iz_sat + 1):
            w = -sim.iz_w + j * 2 * sim.iz_w / sim.iz_sat
            izgara.add(Line(p3(-sim.iz_e, w, z=0), p3(sim.iz_e, w, z=0), color="#26313C", stroke_width=1))
        zem = taban()
        hedef = Dot3D(p3(0, 0, z=0.02), radius=0.07, color=sari, resolution=(6, 6))
        kare = Polygon(*[p3(es + a * sim.iz_e / sim.iz_sut, ws + b * sim.iz_w / sim.iz_sat, z=0.01)
                         for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], stroke_color=mavi, stroke_width=3,
                       fill_color=mavi, fill_opacity=0.25)
        n_s = Dot3D(ps + np.array([0, 0, 0.03]), radius=0.06, color=mavi, resolution=(8, 8))
        eks = VGroup(yuz(yazi("açı hatası ekseni", 15, dim), self.phi, self.theta).move_to(p3(-0.17, -0.17, z=0)),
                     yuz(yazi("hız ekseni", 15, dim), self.phi, self.theta).move_to(p3(-0.05, 1.2, z=0)),
                     yuz(yazi("hedef", 15, sari), self.phi, self.theta).move_to(p3(0.05, -0.38, z=0)))
        self.play(FadeIn(izgara), FadeIn(zem), FadeIn(hedef), FadeIn(eks), run_time=0.7)
        self.play(FadeIn(kare), FadeIn(n_s), run_time=0.5)
        self.anlat("Kol bu durumda (mavi kare). Elinde beş tork var: −8, −4, 0, +4, +8.", bekle=2.6)

        # beş ok: modelle hesaplanan varış yerleri
        oklar, uclar = VGroup(), VGroup()
        for s in satir:
            q2 = p3(s["e2"], s["w2"], z=0.03)
            oklar.add(Line(ps + np.array([0, 0, 0.03]), q2, color=sutun_rengi(s["m"]), stroke_width=4))
            uclar.add(Dot3D(q2, radius=0.045, color=sutun_rengi(s["m"]), resolution=(6, 6)))
        lej = VGroup(VGroup(Dot(color=yesil, radius=0.07), yazi("artı tork", 17, yesil)).arrange(RIGHT, buff=0.12),
                     VGroup(Dot(color=ink, radius=0.07), yazi("sıfır", 17, ink)).arrange(RIGHT, buff=0.12),
                     VGroup(Dot(color=kirmizi, radius=0.07), yazi("eksi tork", 17, kirmizi)).arrange(RIGHT, buff=0.12)
                     ).arrange(RIGHT, buff=0.4).move_to([-3.6, 2.45, 0])
        self.play(LaggedStart(*[Create(o) for o in oklar], lag_ratio=0.15), FadeIn(uclar), FadeIn(self.sabit(lej)),
                  run_time=1.2)
        self.anlat("6b'de her torku modelle denedik. Her ok, o torkla kolun bir adım sonra varacağı yer.", bekle=3.2)

        def cubuk(q, renk, gen=0.17):
            h = (q - q_taban) * q_olcek
            return Prism(dimensions=[gen, gen, h], fill_color=renk, fill_opacity=0.92, stroke_width=0.6,
                         stroke_color="#0C1014")

        cubuklar = VGroup()
        for s, u in zip(satir, uclar):
            c = cubuk(s["q"], sutun_rengi(s["m"]))
            c.move_to(p3(s["e2"], s["w2"], z=(s["q"] - q_taban) * q_olcek / 2))
            cubuklar.add(c)
        ol = yazi("çubuk boyu: Q(s, a) · taban −2", 17, sari).move_to([3.4, 2.45, 0])
        self.play(LaggedStart(*[GrowFromPoint(c, c.get_nadir()) for c in cubuklar], lag_ratio=0.15),
                  FadeIn(self.sabit(ol)), run_time=1.4)
        self.anlat("Okun ucundaki çubuk: o torkla başlayıp sonra politikayla sürdürmenin değeri, Q(s, a).", bekle=3.4,
                   renk=sari)
        en_iyi = max(range(5), key=lambda k: satir[k]["q"])
        self.play(cubuklar[en_iyi].animate.set_fill(turuncu), run_time=0.5)
        self.anlat("En uzun çubuk en iyi tork: burada +8, kolu hedefe doğru tam güçle iten tork.", bekle=3.0,
                   renk=turuncu)

        # model düşer
        soru = VGroup(*[yuz(yazi("?", 30, kirmizi, True), self.phi, self.theta).move_to(u.get_center() + OUT * 0.25)
                        for u in uclar])
        self.play(FadeOut(oklar), FadeOut(uclar), FadeIn(soru), run_time=0.8)
        self.anlat("Model yoksa okların ucu bilinmez: kolun nereye varacağını hesaplayamayız.", bekle=2.8, renk=kirmizi)
        hedefler = []
        for k, c in enumerate(cubuklar):
            yer = ps + np.array([(k - 2) * 0.3, 0.0, 0]) + OUT * (c.get_zenith()[2] - c.get_nadir()[2]) / 2
            hedefler.append(c.animate.move_to(yer))
        self.play(FadeOut(soru), *hedefler, run_time=1.4)
        etk = VGroup(*[yuz(yazi(virgullu(s["m"], 0, s["m"] != 0), 15, sutun_rengi(s["m"]), True), self.phi,
                           self.theta).move_to(ps + np.array([(k - 2) * 0.3, -0.3, 0.0]))
                       for k, s in enumerate(satir)])
        self.play(FadeIn(etk), run_time=0.4)
        self.anlat("Ama çubukların boyu bilinirse oka gerek yok. Çubukları durumun kendisine bağlarız.", bekle=3.2)
        self.anlat("Karar artık bir okuma: bu durumdaki en uzun çubuğun torku. Model gerekmez.", bekle=3.2,
                   renk=turuncu)

        # bedeli: her karede beş çubuk
        komsu = VGroup()
        for i in range(i0 - 1, i0 + 2):
            for j in range(j0 - 1, j0 + 2):
                if (i, j) == ornek:
                    continue
                e, w = sim.iz_merkez(i, j)
                for k, s in enumerate(q_model(sup, i, j)):
                    c = cubuk(s["q"], sutun_rengi(s["m"]), 0.055)
                    c.move_to(p3(e, w, z=0) + np.array([(k - 2) * 0.07, 0, 0]) +
                              OUT * (c.get_zenith()[2] - c.get_nadir()[2]) / 2)
                    komsu.add(c)
        kucuk = []
        for k, c in enumerate(cubuklar):
            yer = ps + np.array([(k - 2) * 0.07, 0, 0]) + OUT * (c.get_zenith()[2] - c.get_nadir()[2]) / 2
            kucuk.append(c.animate.stretch_to_fit_width(0.055).stretch_to_fit_height(0.055).move_to(yer))
        self.play(FadeOut(etk), *kucuk, run_time=0.8)
        self.move_camera(zoom=1.15, frame_center=ps + np.array([-0.3, 0.0, 0.6]), run_time=1.0)
        self.play(LaggedStart(*[GrowFromPoint(c, c.get_nadir()) for c in komsu], lag_ratio=0.02), run_time=1.6)
        self.anlat("Bedeli: V tablosunda kare başına bir sayı vardı; Q tablosunda her karede beş.", bekle=3.2)
        self.anlat("Bu çubukları burada modelle hesapladık. 8b: aynı tablo, model olmadan, deneyimden.", bekle=3.2)


class Bolum08b(Kisa):
    """Klip b: tek çubuğun çekilmesi; tablonun deneyimle dolması; keşfin farkı."""
    no = 8
    baslik = "Q-öğrenme ve keşif"

    def govde(self):
        d = hesap()
        x, an = d["secim"], d["an"]

        # --- bölüm 1: bir güncellemede tek çubuk çekilir ---
        taban_q, olcek = -0.7, 5.0
        y_alt = -1.2

        def satir_ciz(cx, satir, baslik, renk):
            g = VGroup()
            kutu = Rectangle(width=3.2, height=2.85, stroke_color=renk, stroke_width=3).move_to([cx, 0.15, 0])
            g.add(kutu, yazi(baslik, 19, renk, True).next_to(kutu, UP, buff=0.12))
            for k, (m, q) in enumerate(zip(sim.tork_secenek, satir)):
                h = (q - taban_q) * olcek
                c = Rectangle(width=0.42, height=h, stroke_width=0, fill_color=sutun_rengi(m), fill_opacity=0.85)
                c.move_to([cx + (k - 2) * 0.56, y_alt + h / 2, 0])
                g.add(c)
            for k, m in enumerate(sim.tork_secenek):
                g.add(yazi(virgullu(m, 0, m != 0), 15, sutun_rengi(m)).move_to([cx + (k - 2) * 0.56, y_alt - 0.2, 0]))
            return g

        sol = satir_ciz(-3.3, an["s"], "durum s: beş torkun Q'su", turuncu)
        sag = satir_ciz(3.3, an["s2"], "kolun vardığı s′", mavi)
        olc = yazi("çubuk boyu: Q · taban −0,7", 15, dim).move_to([0, -1.75, 0])
        self.play(FadeIn(sol), FadeIn(olc), run_time=0.6)
        self.anlat("Q tablosunun bir satırı: kolun durduğu karede beş torkun beş çubuğu.", bekle=1.8)
        a = x["a"]
        sec = sol[2 + a]
        ok = Arrow([-1.55, 0.6, 0], [1.55, 0.6, 0], color=yesil, stroke_width=5, buff=0)
        ok_y = yazi("tork %s uygulandı" % virgullu(x["m"], 0, True), 16, yesil).next_to(ok, UP, buff=0.08)
        self.play(GrowArrow(ok), FadeIn(ok_y), FadeIn(sag), run_time=0.8)
        self.anlat("Kol en uzun çubuğun torkunu denedi, yeni bir duruma vardı, ödül geldi.", bekle=2.2)
        en = max(range(5), key=lambda k: an["s2"][k])
        halka = SurroundingRectangle(sag[2 + en], color=mavi, buff=0.05, stroke_width=3)
        self.play(Create(halka), run_time=0.5)
        self.anlat("Hedef için varılan karenin en uzun çubuğu okunur: oradan en iyi torkla devam edileceği varsayılır.",
                   bekle=3.0, renk=mavi)
        hedef_q = x["R"] + gama * x["maks2"]
        hy = y_alt + (hedef_q - taban_q) * olcek
        cx = sec.get_center()[0]
        cizgi_h = DashedLine([cx - 0.4, hy, 0], [cx + 0.4, hy, 0], color=sari, stroke_width=4, dash_length=0.06)
        h_y = yazi("hedef", 15, sari, True).next_to(cizgi_h, UP, buff=0.04)
        self.play(Create(cizgi_h), FadeIn(h_y), run_time=0.6)
        self.anlat("Sarı çizgi hedef: ödül artı o en uzun çubuğun γ katı. Denenen çubuk hedefin üstünde kaldı.",
                   bekle=2.9, renk=sari)
        h_yeni = (x["yeni"] - taban_q) * olcek
        self.play(sec.animate.stretch_to_fit_height(h_yeni).move_to([cx, y_alt + h_yeni / 2, 0]), run_time=1.0)
        self.anlat("Yalnız denenen çubuk, hedefe doğru farkın onda biri kadar çekildi. Öbür dördü yerinde kaldı.",
                   bekle=3.1, renk=turuncu)
        self.play(FadeOut(VGroup(sol, sag, olc, ok, ok_y, halka, cizgi_h, h_y)), run_time=0.4)

        # --- bölüm 2: tablo deneyimle doluyor ---
        da = Duzlem(-6.2, -1.25, 0.3, 0.27)
        db = Duzlem(1.6, -1.25, 0.3, 0.27)
        g, tablo = d["goruntu"], d["tablo"]

        def isik(dz, qq, deger=0.0):
            n = denenen(qq, deger)
            return VGroup(*[dz.kare(i, j, sari if n[i][j] else "#1B232C", 0.15 + 0.85 * n[i][j] / 5 if n[i][j] else 1)
                            for i in range(sim.iz_sut) for j in range(sim.iz_sat)])

        def qharita(dz, qq):
            p = sim.q_politika(qq)
            return dz.politika_haritasi(lambda i, j: p(*sim.iz_merkez(i, j)))

        def pano(ust, satirlar):
            return VGroup(yazi(ust, 22, turuncu, True), *[yazi(s, 17, r, True) for s, r in satirlar]).arrange(
                DOWN, buff=0.14).move_to([-0.05, 0.6, 0])

        ha = isik(da, g[0])
        ta = da.etiket("her karede denenen tork sayısı", 15)
        pano_m = pano("bölüm 0", [("denenen hücre: 0 / 960", ink)])
        self.play(FadeIn(ha), FadeIn(da.eksen()), FadeIn(ta), FadeIn(pano_m), run_time=0.6)
        self.anlat("Bütün tablo: kare ne kadar parlaksa o karede o kadar çok tork denenmiş. Başta hiçbiri.", bekle=0)
        self.wait(1.0)
        for b in (10, 50, 200):
            ha.become(isik(da, g[b]))
            pano_m.become(pano("bölüm %d" % b, [("denenen hücre: %d / 960" % d["denenen"][b], ink)]))
            self.wait(0.7)
        self.wait(0.3)
        hp = qharita(da, g[200])
        hb = db.politika_haritasi(lambda i, j: tablo[i][j])
        tp = da.etiket("en uzun çubuğun torku (model yok)", 15)
        tb = db.etiket("6b açgözlü politika (model ile)", 15)
        self.play(ReplacementTransform(ha, hp), ReplacementTransform(ta, tp), FadeIn(hb), FadeIn(db.eksen()),
                  FadeIn(tb), pano_m.animate.become(pano("bölüm 200", [("6b ile aynı tork:", dim),
                                                                         ("%d / 192 kare" % d["ayni"][200], ink)])),
                  run_time=0.8)
        self.anlat("Şimdi her karede en uzun çubuğun torku. Yeşil artı, kırmızı eksi; parlak renk büyük tork.",
                   bekle=0)
        for b in (500, 2000, 5000, 20000):
            self.wait(0.75)
            hp.become(qharita(da, g[b]))
            pano_m.become(pano("bölüm %d" % b, [("6b ile aynı tork:", dim), ("%d / 192 kare" % d["ayni"][b], ink)]))
        self.wait(0.4)
        self.anlat("Bölgeler oturdu: solda modelsiz öğrenilen politika, sağda modelle bulunanla hemen hemen aynı.",
                   bekle=2.6, renk=turuncu)
        self.play(FadeOut(VGroup(hp, tp, hb, tb, pano_m)), run_time=0.4)

        # --- bölüm 3: keşfin farkı, tablo -5'ten başlarken ---
        k0, k1 = d["kars"][0.0], d["kars"][eps]
        h0, h1 = isik(da, k0["goruntu"][0], kotu_bas), isik(db, k1["goruntu"][0], kotu_bas)
        t0, t1 = da.etiket("ε = 0: keşif yok", 15), db.etiket("ε = 0,1: arada bir rastgele tork", 15)

        def pano3(b):
            return pano("bölüm %d" % b, [("denenen hücre", dim), ("sol: %d / 960" % k0["denenen"][b], ink),
                                         ("sağ: %d / 960" % k1["denenen"][b], ink)])

        p3_ = pano3(0)
        self.play(FadeIn(h0), FadeIn(h1), FadeIn(t0), FadeIn(t1), FadeIn(p3_), run_time=0.6)
        self.anlat("Keşif ne işe yarar? Tabloyu her hücrede −5'ten başlatıp iki kolu karşılaştıralım.", bekle=0)
        self.wait(1.1)
        for b in (10, 50, 200, 2000, 20000):
            h0.become(isik(da, k0["goruntu"][b], kotu_bas))
            h1.become(isik(db, k1["goruntu"][b], kotu_bas))
            p3_.become(pano3(b))
            self.wait(0.7)
        self.anlat("Keşifsiz kol ilk denediği torka takıldı: 960 hücrenin yalnız %d'sı denendi." % k0["denenen"][20000], bekle=3.0,
                   renk=kirmizi)
        self.anlat("ε = 0,1 her torka arada bir şans verdi; zamanla bütün tablo yandı.", bekle=2.5, renk=turuncu)


if __name__ == "__main__":
    d = hesap()
    for s in d["satir"]:
        print({k: round(v, 4) for k, v in s.items()})
    print("ayni", d["ayni"], "n", d["n"], "uc", d["uc"], "kesif400", d["kesif400"])
    print("denenen", d["denenen"])
    print("getiri eski/dp/q", round(d["eski_g"], 4), round(d["dp_g"], 4), round(d["q_g"], 4))
    print("eps0 (bas 0): ayni", d["eps0_ayni"], "getiri", round(d["eps0_g"], 4))
    for e_, k in d["kars"].items():
        print("bas -5 eps", e_, "denenen", k["denenen"], "ayni", k["ayni"], "getiri", round(k["getiri"], 4))
    print("gurultulu 1000 kosu", {k: round(v, 4) for k, v in d["gurultulu"].items()})
    print("q satir", [round(v, 4) for v in d["q_satir"]])
    print("an s", [round(v, 4) for v in d["an"]["s"]], "s2", [round(v, 4) for v in d["an"]["s2"]])
    print("secim", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in d["secim"].items()})

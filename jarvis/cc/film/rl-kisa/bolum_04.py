"""Sayfa 4: politika ve değer fonksiyonu. Klip a: politika = durum haritası. Klip b: değer = başlangıç durumuna göre getiri."""
from stil import *

import sim

koyu = "#1B232C"


def kol_grubu(taban, aci, renk=ink, kalinlik=8):
    def nokta(p):
        return taban + np.array([p[0], p[1], 0.0])
    dn, un = nokta(sim.dirsek(aci[0])), nokta(sim.uc(*aci))
    return VGroup(Line(taban, dn, color=renk, stroke_width=kalinlik), Line(dn, un, color=renk, stroke_width=kalinlik),
                  Dot(taban, radius=0.1, color=dim), Dot(dn, radius=0.08, color=dim), Dot(un, radius=0.08, color=mavi))


class Bolum04(Kisa):
    no = 4
    baslik = "Politika ve değer fonksiyonu"
    parca = "a"

    def govde(self):
        if self.parca == "a":
            self.klip_a()
        else:
            self.klip_b()

    # ---------- klip a: politika bir haritadır ----------
    def klip_a(self):
        n = sim.adim_sayisi
        kazanc = {"dengeli": (14, 7), "aceleci": (45, 2)}
        kosu = {ad: sim.kos(sim.oransal_ajan(*k)) for ad, k in kazanc.items()}
        d = {"ad": "dengeli"}
        t = ValueTracker(0)
        # durum düzlemi (1. eklem): yatay açı hatası, dikey hız
        sut, sat, hx, hy = 16, 12, 0.34, 0.34
        sol, alt = -6.35, -2.0
        e_ust, w_ust = 0.4, 2.0

        def konum(e, w):
            return np.array([sol + (e + e_ust) / (2 * e_ust) * sut * hx, alt + (w + w_ust) / (2 * w_ust) * sat * hy, 0.0])

        def tork(ad, e, w):
            kp, kd = kazanc[ad]
            return sim.kirp(kp * e - kd * w)

        def harita(ad):
            g = VGroup()
            for i in range(sut):
                for j in range(sat):
                    e = -e_ust + (i + 0.5) * 2 * e_ust / sut
                    w = -w_ust + (j + 0.5) * 2 * w_ust / sat
                    m = tork(ad, e, w)
                    r = Rectangle(width=hx * 0.94, height=hy * 0.94, stroke_width=0,
                                  fill_color=yesil if m >= 0 else kirmizi,
                                  fill_opacity=0.12 + 0.8 * abs(m) / sim.tork_siniri)
                    r.move_to([sol + (i + 0.5) * hx, alt + (j + 0.5) * hy, 0])
                    g.add(r)
            return g

        h_m = harita("dengeli")
        ex = Line(konum(-e_ust, 0), konum(e_ust, 0), color=ink, stroke_width=1.2)
        ey = Line(konum(0, -w_ust), konum(0, w_ust), color=ink, stroke_width=1.2)
        merkez = Dot(konum(0, 0), radius=0.07, color=sari)
        yx = yazi("açı hatası (hedef − açı 1)  →", 17, dim).move_to([sol + sut * hx / 2, alt - 0.28, 0])
        yy = yazi("hız  →", 17, dim).rotate(PI / 2).move_to([sol - 0.28, alt + sat * hy / 2, 0])
        ust = yazi("1. eklemin durum haritası", 20, ink, True).move_to([sol + sut * hx / 2, alt + sat * hy + 0.3, 0])
        gosterge = VGroup(
            VGroup(Square(0.2, stroke_width=0, fill_color=yesil, fill_opacity=0.9), yazi("ileri it", 16, yesil)).arrange(
                RIGHT, buff=0.12),
            VGroup(Square(0.2, stroke_width=0, fill_color=kirmizi, fill_opacity=0.9), yazi("geri it", 16, kirmizi)).arrange(
                RIGHT, buff=0.12),
            VGroup(Dot(radius=0.07, color=sari), yazi("hedefte, duruyor", 16, sari)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-0.55, 1.6, 0], aligned_edge=LEFT)

        taban = np.array([3.6, -1.7, 0.0])
        hedef_n = taban + np.array([sim.hedef[0], sim.hedef[1], 0.0])
        hedef_m = VGroup(Dot(hedef_n, radius=0.07, color=sari), Circle(radius=0.18, color=sari, stroke_width=2).move_to(hedef_n))
        zemin = Line(taban + LEFT * 0.45, taban + RIGHT * 0.45, color=cizgi, stroke_width=4).shift(DOWN * 0.13)
        kol_m = always_redraw(lambda: kol_grubu(taban, sim.ara_aci(kosu[d["ad"]], t.get_value())))

        def iz():
            k = kosu[d["ad"]]
            x = t.get_value()
            pts = []
            adim = 0.0
            while adim <= x + 1e-9:
                a = sim.ara_aci(k, adim)
                b = sim.ara_aci(k, min(adim + 0.05, float(n)))
                w = (b[0] - a[0]) / (0.05 * sim.adim_suresi) if adim + 0.05 <= n else 0.0
                e = sim.hedef_aci[0] - a[0]
                pts.append(konum(max(-e_ust, min(e_ust, e)), max(-w_ust, min(w_ust, w))))
                adim += 0.1
            g = VGroup()
            if len(pts) > 1:
                g.add(VMobject(color=ink, stroke_width=3).set_points_as_corners(pts))
            g.add(Dot(pts[-1], radius=0.09, color=mavi))
            return g

        iz_m = always_redraw(iz)
        ad_m = yazi("politika: dengeli", 22, turuncu, True).move_to([3.6, 2.2, 0])

        self.play(FadeIn(h_m), FadeIn(ex), FadeIn(ey), FadeIn(yx), FadeIn(yy), FadeIn(ust), FadeIn(merkez), run_time=0.8)
        self.anlat("Her kare bir durum: yatayda hedefe kalan açı, dikeyde hız.", bekle=3.2)
        self.play(FadeIn(gosterge), run_time=0.4)
        self.anlat("Karenin rengi, ajanın o durumda verdiği tork: yeşil ileri iter, kırmızı geri iter.", bekle=4.0)
        self.anlat("Politika: her duruma bir eylem atayan kural. Bu harita politikanın kendisidir.", bekle=4.0,
                   renk=turuncu)
        self.play(FadeIn(zemin), FadeIn(hedef_m), FadeIn(ad_m), run_time=0.4)
        self.add(kol_m, iz_m)
        self.anlat("Kol hareket ettikçe durum haritada gezer; her adımda bulunduğu karenin torkunu alır.", bekle=0)
        self.play(t.animate.set_value(n), run_time=5.5, rate_func=linear)
        self.wait(0.5)
        self.anlat("Dengeli politikada sınır eğik: kol hızlıysa hedefe varmadan frenler. Durum merkeze iner.",
                   bekle=4.2)

        yeni_ad = yazi("politika: aceleci", 22, turuncu, True).move_to([3.6, 2.2, 0])
        self.play(t.animate.set_value(0), run_time=0.6)
        d["ad"] = "aceleci"
        self.play(Transform(h_m, harita("aceleci")), Transform(ad_m, yeni_ad), run_time=1.0)
        self.anlat("Aceleci politika: aynı durumlar, başka renkler. Sınır neredeyse dik.", bekle=0)
        self.play(t.animate.set_value(n), run_time=5.5, rate_func=linear)
        self.anlat("Hedefi geçmeden frenlemiyor. Durum merkezin etrafında dönüyor: kol sallanıyor.", bekle=4.0)
        self.anlat("Ajanı değiştirmek bu haritayı değiştirmektir. Öğrenmek, iyi haritayı bulmaktır.", bekle=4.0,
                   renk=turuncu)

    # ---------- klip b: değer fonksiyonu ----------
    def klip_b(self):
        n = sim.adim_sayisi
        gama = 0.9
        ajan = {"dengeli": sim.oransal_ajan(14, 7), "aceleci": sim.oransal_ajan(45, 2)}
        sut, sat, hx, hy = 17, 16, 0.31, 0.25
        sol, alt = -6.3, -1.95

        def poz(i, j):
            return (math.radians(10 * i), math.radians(10 * j))

        deger = {ad: [[sim.iskontolu(sim.kos(a, poz(i, j)), gama) for j in range(sat)] for i in range(sut)]
                 for ad, a in ajan.items()}
        en_kotu = min(min(min(c) for c in deger[ad]) for ad in deger)

        def renk(v):
            return interpolate_color(ManimColor(koyu), ManimColor(sari), max(0.0, 1 - v / en_kotu) ** 1.6)

        def kare(i, j, dolgu, opak=1.0):
            return Rectangle(width=hx * 0.93, height=hy * 0.9, stroke_width=0, fill_color=dolgu,
                             fill_opacity=opak).move_to([sol + (i + 0.5) * hx, alt + (j + 0.5) * hy, 0])

        bos = VGroup(*[kare(i, j, koyu) for i in range(sut) for j in range(sat)])
        dolu = VGroup(*[kare(i, j, renk(deger["dengeli"][i][j])) for i in range(sut) for j in range(sat)])
        yx = yazi("başlangıç açı 1:  0° … 160°  →", 16, dim).move_to([sol + sut * hx / 2, alt - 0.26, 0])
        yy = yazi("başlangıç açı 2:  0° … 150°  →", 16, dim).rotate(PI / 2).move_to([sol - 0.26, alt + sat * hy / 2, 0])
        ust = yazi("her kare: kolun başladığı bir durum (hız sıfır)", 18, ink, True).move_to(
            [sol + sut * hx / 2, alt + sat * hy + 0.28, 0])

        taban = np.array([3.4, -1.75, 0.0])
        hedef_n = taban + np.array([sim.hedef[0], sim.hedef[1], 0.0])
        hedef_m = VGroup(Dot(hedef_n, radius=0.07, color=sari), Circle(radius=0.18, color=sari, stroke_width=2).move_to(hedef_n))
        zemin = Line(taban + LEFT * 0.45, taban + RIGHT * 0.45, color=cizgi, stroke_width=4).shift(DOWN * 0.13)
        d = {"k": sim.kos(ajan["dengeli"], poz(1, 2))}
        t = ValueTracker(0)
        kol_m = always_redraw(lambda: kol_grubu(taban, sim.ara_aci(d["k"], t.get_value())))
        formul = MathTex(r"V^{\pi}(s) = \mathbb{E}_{\pi}\left[\,G_t \mid S_t = s\,\right]", font_size=38, color=ink).move_to(
            [3.4, 2.25, 0])

        self.play(FadeIn(bos), FadeIn(yx), FadeIn(yy), FadeIn(ust), FadeIn(zemin), FadeIn(hedef_m), run_time=0.8)
        self.add(kol_m)
        self.anlat("Soru: kol şu durumdan başlarsa ve dengeli politikayı izlerse getirisi ne olur?", bekle=3.8)

        cerceve = None
        for sira, (i, j) in enumerate(((1, 2), (14, 10), (3, 7))):
            d["k"] = sim.kos(ajan["dengeli"], poz(i, j))
            t.set_value(0)
            v = deger["dengeli"][i][j]
            c = kare(i, j, renk(v))
            yeni = SurroundingRectangle(c, color=turuncu, buff=0.03, stroke_width=2.5)
            if cerceve is None:
                self.play(Create(yeni), run_time=0.3)
            else:
                self.play(Transform(cerceve, yeni), run_time=0.3)
            cerceve = cerceve or yeni
            if sira == 0:
                self.anlat("Deneyelim: o kareden başlat, politikayı çalıştır, ödülleri iskontolu topla.", bekle=0)
            elif sira == 1:
                self.anlat("Hedeften uzak bir başlangıç: getiri çok daha düşük.", bekle=0)
            else:
                self.anlat("Hedefe yakın bir başlangıç: getiri sıfıra yakın.", bekle=0)
            self.play(t.animate.set_value(n), run_time=2.6, rate_func=linear)
            sayi = yazi("getiri = %s" % virgullu(v), 24, sari, True).move_to([3.4, 1.35, 0])
            self.play(FadeIn(sayi), FadeIn(c), run_time=0.4)
            self.wait(1.3)
            self.play(FadeOut(sayi), run_time=0.2)

        self.play(FadeOut(cerceve), run_time=0.2)
        self.anlat("Bunu bütün kareler için yapalım. Parlak kare: yüksek getiri.", bekle=0)
        self.play(LaggedStart(*[FadeIn(c) for c in dolu], lag_ratio=0.006), run_time=3.0)
        self.wait(0.8)
        self.play(Write(formul), run_time=1.2)
        self.anlat("Değer fonksiyonu: bir durumdan başlayıp politikayı izleyince beklenen getiri.", bekle=4.2,
                   renk=turuncu)

        fark = VGroup()
        for i in range(sut):
            for j in range(sat):
                f = deger["dengeli"][i][j] - deger["aceleci"][i][j]
                fark.add(kare(i, j, yesil if f >= 0 else mavi, min(0.95, 0.25 + abs(f) * 1.2)))
        g2 = VGroup(
            VGroup(Square(0.2, stroke_width=0, fill_color=yesil, fill_opacity=0.9), yazi("dengeli daha yüksek", 16, yesil)).arrange(
                RIGHT, buff=0.12),
            VGroup(Square(0.2, stroke_width=0, fill_color=mavi, fill_opacity=0.9), yazi("aceleci daha yüksek", 16, mavi)).arrange(
                RIGHT, buff=0.12)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([0.2, 1.3, 0], aligned_edge=LEFT)
        self.anlat("Değer politikaya bağlıdır. Aynı kareleri aceleci politikayla karşılaştıralım.", bekle=0)
        self.play(FadeIn(fark), FadeIn(g2), run_time=1.4)
        self.wait(2.0)
        self.anlat("Çoğu başlangıçta dengeli, bazı uzak başlangıçlarda aceleci daha iyi. Hiçbiri her yerde en iyi değil.",
                   bekle=5.0)


class Bolum04a(Bolum04):
    parca = "a"


class Bolum04b(Bolum04):
    parca = "b"

from stil import *


def sigdir(m, gen):
    if m.width > gen:
        m.scale_to_fit_width(gen)
    return m


class Bolum10(Bolum):
    NO = 10
    BASLIK = "Örnek vaka ve özet"

    def govde(self):
        N = 10
        merkez = np.array([3.4, 0.1, 0.0])
        yaricap = 2.0

        # ---- 1. Örnek vaka: adımlar solda, graf sağda
        adimlar = [
            ["1  Salih tek cümleyle istedi"],
            ["2  Ana-sıra ajan konuyu %d bölüme ayırdı" % N],
            ["3  Haritaya 1 hedef ve %d iş düğümü açıldı" % N],
            ["4  Her bölüm ayrı bir işçiye verildi;", "    işçi yalnız kendi bölümünü bilir"],
            ["5  %d işçi aynı anda çalıştı" % N],
            ["6  Ana-sıra ajan denetledi, birleştirdi"],
        ]
        ys = [2.3, 1.55, 0.8, 0.05, -0.8, -1.55]
        adim_nesne = []
        for sat, y in zip(adimlar, ys):
            g = VGroup(*[yazi(s, 17) for s in sat]).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            sigdir(g, 6.0)
            g.move_to([-6.5, y, 0], aligned_edge=LEFT)
            adim_nesne.append(g)

        # graf nesneleri
        hedef = VGroup(Circle(radius=0.5, color=CYAN, stroke_width=3, fill_color=PANEL, fill_opacity=1),
                       yazi("hedef", 16, INK))
        hedef.move_to(merkez)
        dugumler, cizgiler = [], []
        for i in range(N):
            a = math.pi / 2 - 2 * math.pi * i / N
            p = merkez + yaricap * np.array([math.cos(a), math.sin(a), 0])
            c = Circle(radius=0.24, color=DIM, stroke_width=2.5, fill_color=SLAB, fill_opacity=1).move_to(p)
            t = yazi(str(i + 1), 14, INK).move_to(p)
            dugumler.append(VGroup(c, t))
            cizgiler.append(Line(merkez, p, color=SLAB, stroke_width=2).set_z_index(-1))
        cizgi_g = VGroup(*cizgiler)
        dugum_g = VGroup(*dugumler)

        lej = VGroup()
        for renk, ad in [(DIM, "bekliyor"), (AMBER, "çalışıyor"), (GREEN, "tamam")]:
            lej.add(VGroup(Dot(radius=0.07, color=renk), yazi(ad, 14, DIM)).arrange(RIGHT, buff=0.12))
        lej.arrange(RIGHT, buff=0.5).move_to([3.4, -2.45, 0])

        # adım 1
        self.play(FadeIn(adim_nesne[0]), run_time=0.5)
        a = self.altyazi("Salih bu filmin kendisini tek cümleyle sistemden istedi.")
        self.wait(2.0)
        # adım 2
        self.play(FadeIn(adim_nesne[1]), run_time=0.5)
        a = self.altyazi("Ana-sıra ajan: işi bölen ve denetleyen ana yapay zekâ programı.", eski=a)
        self.wait(2.4)
        # adım 3
        self.play(FadeIn(adim_nesne[2]), run_time=0.5)
        self.play(FadeIn(hedef), Create(cizgi_g), FadeIn(dugum_g), FadeIn(lej), run_time=1.2)
        a = self.altyazi("İş haritası: kimin hangi işi yaptığını gösteren görev panosu.", eski=a)
        self.wait(2.4)
        # adım 4
        self.play(FadeIn(adim_nesne[3]), run_time=0.5)
        self.play(LaggedStart(*[Indicate(d, color=CYAN, scale_factor=1.3) for d in dugumler],
                              lag_ratio=0.12, run_time=1.4))
        a = self.altyazi("İşçi: tek bir işi yapan ajan. Yalnız kendi bölümünün bilgisini alır.", eski=a)
        self.wait(2.2)
        # adım 5
        self.play(FadeIn(adim_nesne[4]), run_time=0.5)
        self.play(*[d[0].animate.set_color(AMBER) for d in dugumler],
                  *[c.animate.set_color(AMBER) for c in cizgiler], run_time=0.8)
        a = self.altyazi("Sarı renk: on işçi aynı anda çalışıyor, hiçbiri ötekini beklemiyor.", eski=a)
        self.wait(2.2)
        # adım 6
        self.play(FadeIn(adim_nesne[5]), run_time=0.5)
        self.play(LaggedStart(*[AnimationGroup(d[0].animate.set_color(GREEN).set_fill(GREEN, 0.35),
                                               c.animate.set_color(GREEN))
                                for d, c in zip(dugumler, cizgiler)],
                              lag_ratio=0.2, run_time=2.2))
        self.play(hedef[0].animate.set_color(GREEN), run_time=0.5)
        a = self.altyazi("Yeşil: bölümler denetlendi ve tek filmde birleşti.", eski=a)
        self.wait(2.2)

        # ---- 2. Neden böyle
        self.play(FadeOut(VGroup(*adim_nesne, hedef, cizgi_g, dugum_g, lej, a)), run_time=0.6)
        baslik = yazi("Neden böyle?", 24, AMBER, True).move_to([0, 2.4, 0])
        k1 = kutu("Az bilgi, az karışıklık", 5.6, 1.0, CYAN, 20).move_to([-3.1, 0.9, 0])
        k2 = kutu("Paralel iş, bekleme yok", 5.6, 1.0, GREEN, 20).move_to([3.1, 0.9, 0])
        s1 = yazi("Her işçi yalnız kendi konusunu\nbildiği için başka bölümle\nkarıştırmaz.", 17, DIM).move_to([-3.1, -0.7, 0])
        s2 = yazi("İşler birbirine bağlı değil;\nbiri bitmeden öteki\nbaşlayabilir.", 17, DIM).move_to([3.1, -0.7, 0])
        self.play(FadeIn(baslik), run_time=0.5)
        self.play(FadeIn(k1), FadeIn(k2), run_time=0.6)
        b = self.altyazi("Rol tanımı net olan çalışan gibi: kapsamı dar, işi bellidir.")
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.6)
        self.wait(2.6)

        # ---- 3. Özet, altı satır
        self.play(FadeOut(VGroup(baslik, k1, k2, s1, s2, b)), run_time=0.6)
        ozet_b = yazi("Özet: altı cümle", 24, AMBER, True).move_to([0, 2.45, 0])
        ozet = [
            "Kararı tek kişi verir: Salih.",
            "Kurallar kısa ve yazılıdır.",
            "Kararlar seçenekli sunulur: artı, eksi, öneri.",
            "İşler küçüktür, bitiş ölçütü baştan bellidir.",
            "İş haritası kendiliğinden güncellenir.",
            "Yapan ölçmez; her rakam kaynaklıdır.",
        ]
        self.play(FadeIn(ozet_b), run_time=0.5)
        ozet_nesne = []
        for i, s in enumerate(ozet):
            y = 1.6 - i * 0.62
            nokta = Dot(radius=0.07, color=CYAN).move_to([-5.6, y, 0])
            t = yazi(s, 20, INK)
            sigdir(t, 10.8)
            t.move_to([-5.3, y, 0], aligned_edge=LEFT)
            ozet_nesne.append(VGroup(nokta, t))
            self.play(FadeIn(ozet_nesne[-1], shift=RIGHT * 0.2), run_time=0.5)
            self.wait(1.0)
        c = self.altyazi("Bir bölüm, bir cümle: filmin tamamı bu altı satıra sığar.")
        self.wait(2.2)

        # ---- 4. İK için üç çıkarım
        self.play(FadeOut(VGroup(ozet_b, *ozet_nesne, c)), run_time=0.6)
        ik_b = yazi("İK için üç çıkarım", 24, AMBER, True).move_to([0, 2.45, 0])
        cikarim = [
            ("Rol ve yetki yazılı olunca", "ekip büyüse de karışmaz."),
            ("Kayıt kişide değil dosyada durunca", "devir kolay olur."),
            ("Ölçüm bağımsız olunca", "değerlendirme tartışılmaz."),
        ]
        self.play(FadeIn(ik_b), run_time=0.5)
        ik_nesne = []
        for i, (u, v) in enumerate(cikarim):
            y = 1.3 - i * 1.35
            rozet = VGroup(Circle(radius=0.28, color=GREEN, stroke_width=2.5, fill_color=PANEL, fill_opacity=1),
                           yazi(str(i + 1), 18, GREEN, True)).move_to([-5.5, y, 0])
            m1 = yazi(u, 20, INK)
            m2 = yazi(v, 20, GREEN, True)
            tg = VGroup(m1, m2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            sigdir(tg, 10.6)
            tg.move_to([-4.9, y, 0], aligned_edge=LEFT)
            ik_nesne.append(VGroup(rozet, tg))
            self.play(FadeIn(ik_nesne[-1], shift=RIGHT * 0.2), run_time=0.6)
            self.wait(2.4)

        # ---- 5. Kapanış
        self.play(FadeOut(VGroup(ik_b, *ik_nesne)), run_time=0.6)
        k_a = yazi("Sistem", 44, CYAN, True)
        k_b = yazi("=", 44, DIM, True)
        k_c = yazi("bir insan", 34, INK, True)
        k_d = yazi("+", 34, DIM, True)
        k_e = yazi("ajan ekibi", 34, INK, True)
        k_f = yazi("+", 34, DIM, True)
        k_g = yazi("yazılı kurallar", 34, INK, True)
        ust_sat = VGroup(k_a, k_b).arrange(RIGHT, buff=0.4).move_to([0, 0.9, 0])
        alt_sat = VGroup(k_c, k_d, k_e, k_f, k_g).arrange(RIGHT, buff=0.35).move_to([0, -0.3, 0])
        sigdir(alt_sat, 12.4)
        self.play(FadeIn(ust_sat), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in alt_sat], lag_ratio=0.35, run_time=1.8))
        self.wait(3.0)

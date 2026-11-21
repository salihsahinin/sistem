from stil import *

DURUM_RENK = {"açık": CYAN, "işlemde": AMBER, "tamam": GREEN, "bayat": RED, "bekliyor": DIM}


def sigdir(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def ok(a, b, renk, kalin=3):
    return Arrow(a, b, buff=0.05, color=renk, stroke_width=kalin, tip_length=0.2)


class Bolum6(Bolum):
    NO = 6
    BASLIK = "İş takibi ve akış grafı"

    def soyle(self, metin, bekle=2.0):
        self.alt = self.altyazi(metin, eski=getattr(self, "alt", None))
        self.wait(bekle)

    def govde(self):
        o = olgular()
        self.alt = None
        self.sahne_defter(o)
        self.sahne_turler()
        self.sahne_ornek()
        self.sahne_durumlar()
        self.sahne_harita(o)

    # 1. kayıt defteri
    def sahne_defter(self, o):
        self.soyle("Her iş, kayıt defterine bir satır olarak yazılır.", 1.9)
        panel = Rectangle(width=6.0, height=3.4, color=SLAB, stroke_width=2.5, fill_color=PANEL, fill_opacity=1).move_to([-3.2, 0.3, 0])
        bas = yazi("durum kütüğü (kayıt defteri)", 18, CYAN, True).move_to([-3.2, 1.7, 0])
        self.play(FadeIn(panel), FadeIn(bas), run_time=0.7)
        satirlar = VGroup()
        for i, s in enumerate(["+ iş A açıldı", "+ iş A bitti", "+ iş B açıldı", "+ iş C açıldı"]):
            t = yazi(s, 18, INK).move_to([-4.7, 1.0 - i * 0.55, 0], aligned_edge=LEFT)
            t.align_to([-5.9, 0, 0], LEFT).shift(RIGHT * 0.3)
            satirlar.add(t)
            self.play(FadeIn(t, shift=UP * 0.2), run_time=0.4)
            self.wait(0.05)
        self.soyle("Satır silinmez, yalnız eklenir. Defter hiçbir şeyi unutmaz.", 1.8)
        ust = yazi("bugün defterde", 18, DIM).move_to([3.6, 1.6, 0])
        sayi = yazi(str(o["kutuk_satiri"]), 54, AMBER, True).move_to([3.6, 0.8, 0])
        sat = yazi("satır", 22, INK).move_to([3.6, 0.1, 0])
        tan = sigdir(yazi("durum kütüğü: işlerin tek kayıt defteri", 18, INK), 5.2).move_to([3.6, -0.8, 0])
        self.play(FadeIn(ust), FadeIn(sayi), FadeIn(sat), run_time=0.7)
        self.wait(0.2)
        self.play(FadeIn(tan), run_time=0.4)
        self.soyle("Özlük dosyası gibi: eski not silinmez, yeni not eklenir.", 1.8)
        g = VGroup(panel, bas, satirlar, ust, sayi, sat, tan)
        self.play(FadeOut(g), run_time=0.5)

    # 2. üç tür düğüm
    def sahne_turler(self):
        self.soyle("Defterden bir harita üretilir: akış grafı. Düğüm, haritadaki tek bir noktadır.", 1.9)
        seans = VGroup(Circle(radius=0.6, color=CYAN, stroke_width=3, fill_color=PANEL, fill_opacity=1), yazi("seans", 18, INK)).move_to([-4.3, 0.8, 0])
        is_ = kutu("iş", gen=1.6, yuk=0.9, renk=INK, boy=20).move_to([0, 0.8, 0])
        hedef = VGroup(RegularPolygon(n=6, radius=0.75, color=AMBER, stroke_width=3, fill_color=PANEL, fill_opacity=1), yazi("hedef", 18, INK)).move_to([4.3, 0.8, 0])
        self.play(FadeIn(seans), FadeIn(is_), FadeIn(hedef), run_time=0.8)
        tanimlar = VGroup()
        veri = [
            (-4.3, "bir çalışma oturumu", "(bir mesai günü gibi)", CYAN),
            (0.0, "yapılacak tek parça", "(bir görev kartı gibi)", INK),
            (4.3, "işlerin hizmet ettiği amaç", "(bir proje hedefi gibi)", AMBER),
        ]
        for x, a, b, r in veri:
            t1 = sigdir(yazi(a, 17, r), 3.9).move_to([x, -0.3, 0])
            t2 = sigdir(yazi(b, 16, DIM), 3.9).move_to([x, -0.75, 0])
            tanimlar.add(t1, t2)
            self.play(FadeIn(t1), FadeIn(t2), run_time=0.5)
            self.wait(0.7)
        self.soyle("Üç tür düğüm, üç ayrı şekil ve renk. Her biri bir İK karşılığına denk gelir.", 1.8)
        self.play(FadeOut(VGroup(seans, is_, hedef, tanimlar)), run_time=0.5)

    # 3. örnek graf + kural
    def sahne_ornek(self):
        self.soyle("Küçük örnek: 1 hedef, 4 iş, 1 seans.", 1.0)
        seans = VGroup(Circle(radius=0.55, color=CYAN, stroke_width=3, fill_color=PANEL, fill_opacity=1), yazi("seans", 18, INK)).move_to([-5.0, 0, 0])
        A = kutu("iş A", gen=1.5, yuk=0.7, renk=INK, boy=18).move_to([-2.2, 1.6, 0])
        B = kutu("iş B", gen=1.5, yuk=0.7, renk=INK, boy=18).move_to([-2.2, 0.2, 0])
        C = kutu("iş C", gen=1.5, yuk=0.7, renk=INK, boy=18).move_to([-2.2, -1.2, 0])
        D = kutu("iş D", gen=1.5, yuk=0.7, renk=INK, boy=18).move_to([1.0, 0.9, 0])
        hedef = VGroup(RegularPolygon(n=6, radius=0.8, color=AMBER, stroke_width=3, fill_color=PANEL, fill_opacity=1), yazi("hedef", 18, INK)).move_to([4.8, 0.2, 0])
        self.play(FadeIn(seans), FadeIn(A), FadeIn(B), FadeIn(C), FadeIn(D), FadeIn(hedef), run_time=1.0)

        def etiket(kutu_, ad):
            return yazi(ad, 14, DURUM_RENK[ad]).move_to(kutu_.get_center() + DOWN * 0.52)

        etk = {"A": etiket(A, "işlemde"), "B": etiket(B, "işlemde"), "C": etiket(C, "işlemde"), "D": etiket(D, "bekliyor")}
        self.play(*[FadeIn(e) for e in etk.values()], run_time=0.5)

        def leg(ad, renk):
            return VGroup(Line(ORIGIN, RIGHT * 0.5, color=renk, stroke_width=4), yazi(ad, 16, renk)).arrange(RIGHT, buff=0.15)

        L = [leg("açar", CYAN), leg("bitirir", GREEN), leg("hizmet eder", AMBER), leg("girdi", INK)]
        legs = VGroup(*L).arrange(RIGHT, buff=0.5).move_to([0, -2.3, 0])

        # seans işi açar
        sa = [ok([-4.47, 0.1, 0], A.get_left(), CYAN), ok([-4.47, 0.0, 0], B.get_left(), CYAN), ok([-4.47, -0.1, 0], C.get_left(), CYAN)]
        self.play(*[GrowArrow(a) for a in sa], FadeIn(L[0]), run_time=0.8)
        self.soyle("Seans işi açar: iş kayda girer.", 1.9)
        # girdi
        gA = ok(A.get_right(), D.get_left() + UP * 0.15, INK)
        gB = ok(B.get_right(), D.get_left() + DOWN * 0.15, INK)
        self.play(GrowArrow(gA), GrowArrow(gB), FadeIn(L[3]), run_time=0.8)
        self.soyle("Bir iş başka işin girdisidir: D, A ve B bitince başlayabilir.", 2.0)
        # hizmet
        hD = ok(D.get_right(), hedef.get_left(), AMBER)
        hC = ok(C.get_right(), hedef.get_bottom(), AMBER)
        self.play(GrowArrow(hD), GrowArrow(hC), FadeIn(L[2]), run_time=0.8)
        self.soyle("İş hedefe hizmet eder: iş D ve iş C aynı amaca bağlı.", 2.0)
        # kural
        self.play(Indicate(D, color=DIM, scale_factor=1.12), run_time=0.5)
        self.soyle("Kural: bir işin bütün girdileri bitmeden o iş sıraya girmez.", 2.0)

        def durum_degis(anahtar, kutu_, yeni, bd=None):
            yn = yazi(yeni, 14, DURUM_RENK[yeni]).move_to(kutu_.get_center() + DOWN * 0.52)
            anims = [ReplacementTransform(etk[anahtar], yn), kutu_[0].animate.set_stroke(DURUM_RENK[yeni]).set_fill(DURUM_RENK[yeni], opacity=0.22)]
            etk[anahtar] = yn
            return anims

        # bitirir
        anims = durum_degis("A", A, "tamam") + durum_degis("B", B, "tamam")
        anims += [sa[0].animate.set_color(GREEN), sa[1].animate.set_color(GREEN), FadeIn(L[1])]
        self.play(*anims, run_time=1.0)
        self.soyle("Seans işi bitirir: bağlantı yeşile döner, A ve B tamam. D hâlâ bekliyor.", 2.0)
        self.play(*durum_degis("D", D, "açık"), run_time=0.9)
        self.soyle("Girdileri bitti: D bekliyor durumundan sıraya (açık) geçti.", 2.0)
        g = VGroup(seans, A, B, C, D, hedef, legs, *sa, gA, gB, hD, hC, *etk.values())
        self.play(FadeOut(g), run_time=0.5)

    # 4. dört durum
    def sahne_durumlar(self):
        self.soyle("Her iş dört durumdan birinde olur.", 1.0)
        veri = [
            ("açık", ["sıraya girdi,", "henüz başlanmadı"]),
            ("işlemde", ["biri üzerinde", "çalışıyor"]),
            ("tamam", ["bitti,", "kayıtta kapandı"]),
            ("bayat", ["uzun süredir", "kimse dokunmadı"]),
        ]
        g = VGroup()
        for i, (ad, satirlar) in enumerate(veri):
            x = -4.8 + i * 3.2
            k = kutu(ad, gen=2.7, yuk=0.9, renk=DURUM_RENK[ad], boy=22).move_to([x, 0.7, 0])
            t1 = yazi(satirlar[0], 17, INK).move_to([x, -0.2, 0])
            t2 = yazi(satirlar[1], 17, INK).move_to([x, -0.6, 0])
            g.add(k, t1, t2)
            self.play(FadeIn(k), FadeIn(t1), FadeIn(t2), run_time=0.5)
            self.wait(0.5)
        self.soyle("İK dilinde: başvuru bekliyor, görüşmede, kapandı, süresi geçti.", 1.9)
        self.play(FadeOut(g), run_time=0.5)

    # 5. bugünkü harita
    def sahne_harita(self, o):
        n = o["graf_dugum"]
        m = o["graf_kenar"]
        self.soyle("Şimdi gerçek haritaya bakalım.", 1.0)
        rng = np.random.default_rng(6)
        pts = np.column_stack([rng.uniform(-6.2, 0.2, n), rng.uniform(-2.0, 2.0, n)])
        ucu = set()
        k = 3
        while len(ucu) < m:
            k += 1
            for i in range(n):
                d = np.hypot(pts[:, 0] - pts[i, 0], pts[:, 1] - pts[i, 1])
                for j in np.argsort(d)[1:k + 1]:
                    ucu.add((min(i, int(j)), max(i, int(j))))
        ucu = sorted(ucu, key=lambda e: np.hypot(*(pts[e[0]] - pts[e[1]])))[:m]
        noktalar = VGroup()
        for i in range(n):
            r = AMBER if i % 20 == 0 else (CYAN if i % 7 == 0 else INK)
            noktalar.add(Dot([pts[i, 0], pts[i, 1], 0], radius=0.05, color=r))
        cizgiler = VGroup(*[Line([pts[a, 0], pts[a, 1], 0], [pts[b, 0], pts[b, 1], 0], stroke_width=1, color=DIM, stroke_opacity=0.55) for a, b in ucu])
        self.play(LaggedStart(*[FadeIn(d) for d in noktalar], lag_ratio=0.01), run_time=1.2)
        self.play(FadeIn(cizgiler), run_time=0.6)
        bas = yazi("bugünkü harita", 24, CYAN, True).move_to([3.9, 1.8, 0])
        s1 = yazi("%d düğüm" % n, 30, INK, True).move_to([3.9, 0.9, 0])
        s2 = yazi("%d bağlantı" % m, 30, INK, True).move_to([3.9, 0.2, 0])
        self.play(FadeIn(bas), FadeIn(s1), FadeIn(s2), run_time=0.7)
        self.soyle("Her nokta bir seans, iş ya da hedef; her çizgi bir bağlantı.", 1.8)
        ik = sigdir(yazi("İK karşılığı: iş takip panosu", 18, AMBER), 5.0).move_to([3.9, -0.8, 0])
        f1 = sigdir(yazi("Fark: pano elle güncellenmez.", 18, INK), 5.0).move_to([3.9, -1.3, 0])
        f2 = sigdir(yazi("Harita kayıttan kendiliğinden üretilir.", 18, INK), 5.0).move_to([3.9, -1.8, 0])
        self.play(FadeIn(ik), run_time=0.4)
        self.play(FadeIn(f1), FadeIn(f2), run_time=0.5)
        self.soyle("Kayıt arttıkça harita kendiliğinden büyür; kimse panoyu elle düzeltmez.", 2.0)

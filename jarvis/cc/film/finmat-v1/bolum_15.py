from stil import *


class Bolum15(Bolum):
    NO = 15
    BASLIK = "Çıkmış soru 3 ve özet"
    HAFTA = "çıkmış soru"

    def kart(self, *icerik, renk=CIZGI, pay=0.5, en=8.0):
        g = VGroup(*icerik).arrange(DOWN, buff=0.4)
        w = max(en, g.width + 2 * pay)
        h = g.height + 2 * pay
        c = RoundedRectangle(width=w, height=h, corner_radius=0.12, color=renk,
                             stroke_width=2.5).move_to(g)
        return VGroup(c, g)

    def govde(self):
        # ---- hesap ----
        e3 = 0.331
        ceyrek = (1 + e3) ** (1 / 3) - 1
        yillik = (1 + ceyrek) ** 4 - 1

        # ---- 1. soru kartı ----
        f1 = formul("E(K(0,3))", "=", sayi(e3 * 100, 1) + r"\%", boy=46)
        f1[0].set_color(MAVI)
        iid = yazi("çeyreklik getiriler: bağımsız, aynı dağılımlı", 28, DIM)
        k1 = self.kart(
            iid,
            f1,
            yazi("çeyreklik beklenen getiri = ?", 30),
            yazi("yıllık beklenen getiri = ?", 30),
        )
        k1.move_to([0, 0.1, 0])
        # kart boş beklemez: her anlatım satırı kartın bir satırını getirir
        self.anlat("Üçüncü soru bir ödevden.", bekle=0)
        self.play(Create(k1[0]), run_time=0.9)
        self.wait(0.9)
        self.anlat("Çeyreklik getiriler bağımsız ve aynı dağılımlı.", bekle=0)
        self.play(FadeIn(iid, shift=UP * 0.1), run_time=0.7)
        self.wait(2.0)
        self.anlat("Üç çeyreğin beklenen getirisi yüzde 33,1.\nÇeyreklik ve yıllık kaç?", bekle=0)
        self.play(Write(f1), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in k1[1][2:]], lag_ratio=0.3), run_time=1.0)
        self.wait(1.4)

        # ---- 2. çarpanlara ayırma ----
        self.temizle()
        f2 = formul(r"1 + E(K(0,3))", "=", r"\big(1 + E(K(1))\big)^{3}", boy=48)
        f2.move_to([0, 0.4, 0])
        self.anlat("Bölüm 6'yı hatırla: bağımsızlıkta beklenen değer\nçarpanlara ayrılır.", bekle=0)
        self.play(Write(f2), run_time=1.6)
        self.wait(1.0)
        self.anlat("Üç çeyrek, üç eşit çarpan.", bekle=0)
        self.play(Indicate(f2[2], color=TURUNCU, scale_factor=1.08), run_time=1.0)
        self.wait(0.8)

        # ---- 3. küp kök (f2 yerinde kalır, üst satıra döner) ----
        f3a = formul(sayi(1 + e3, 3), "=", r"\big(1 + E(K(1))\big)^{3}", boy=48).move_to([0, 1.1, 0])
        f3b = formul(r"E(K(1))", "=", r"\sqrt[3]{" + sayi(1 + e3, 3) + "}", "-", "1", "=",
                     r"\;\;" + sayi(ceyrek, 2), boy=48).move_to([0, -0.6, 0])
        if f3b.width > 12:
            f3b.scale_to_fit_width(12)
        self.anlat("1,331 = (1 + E(K)) üzeri 3.", bekle=0)
        self.play(TransformMatchingTex(f2, f3a), run_time=1.2)
        self.wait(0.7)
        self.anlat("Küp kök al: 1,1. Çeyreklik beklenen getiri yüzde 10.", bekle=0)
        self.play(TransformFromCopy(f3a, f3b), run_time=1.6)
        kb = kutu(f3b[-1], pay=0.12)
        self.play(Create(kb), run_time=0.8)
        self.wait(1.4)

        # ---- 4. yıllık ----
        self.temizle()
        f4 = formul(r"E(K(0,4))", "=", sayi(1 + ceyrek, 1) + "^{4}", "-", "1", "=", r"\;\;" + sayi(yillik, 4), boy=48)
        f4.move_to([0, 0.4, 0])
        self.anlat("Yıl dört çeyrek: 1,1 üzeri 4 = 1,4641.", bekle=0)
        self.play(Write(f4), run_time=1.6)
        self.wait(0.6)
        self.anlat("Yıllık beklenen getiri yüzde 46,41.\nYüzde 40 değil: getiriler çarpılır.", bekle=0)
        kb4 = kutu(f4[-1], pay=0.12)
        self.play(Create(kb4), run_time=0.8)
        self.wait(1.2)

        # ---- 5. Wiener sorusu ----
        self.temizle()
        k5 = self.kart(yazi("Wiener süreci ve rastgele yürüyüş:", 32),
                       yazi("iki benzerlik", 32, TURUNCU, True), renk=TURUNCU)
        k5.move_to([0, 0.1, 0])
        self.anlat("Son soru sözel: Wiener süreci ile rastgele yürüyüş.", bekle=0)
        self.play(FadeIn(k5, shift=UP * 0.15), run_time=1.0)
        self.wait(1.0)
        self.anlat("İki benzerlik yazın.")

        # ---- 6. benzerlikler ----
        self.temizle()
        s1 = formul("W(0)", "=", "w_N(0)", "=", "0", boy=42)
        s2 = formul(r"E(W(t))", "=", r"E(w_N(t))", "=", "0", boy=42)
        s3 = formul(r"\mathrm{Var}(W(t))", "=", r"\mathrm{Var}(w_N(t))", "=", "t", boy=42)
        s4 = yazi("ikisinde de artışlar bağımsız", 30)
        satirlar = [s1, s2, s3, s4]
        for s, y in zip(satirlar, [1.5, 0.5, -0.5, -1.5]):
            s.move_to([0, y, 0])
        sol = -max(s.width for s in satirlar) / 2
        for s in satirlar:
            s.shift(RIGHT * (sol - s.get_left()[0]))
        blok = VGroup(*satirlar)
        brace = Brace(blok, RIGHT, buff=0.2, color=DIM)
        nota = yazi("herhangi ikisi yeter", 26, DIM, egik=True).next_to(brace, RIGHT, buff=0.2)
        birlik = VGroup(blok, brace, nota)
        birlik.shift(LEFT * birlik.get_center()[0])
        print("B6 birlik genislik", birlik.width, "blok", blok.width)
        self.anlat("Bölüm 11'deki tablodan: ikisi de sıfırdan başlar.", bekle=0)
        self.play(FadeIn(s1, shift=UP * 0.12), run_time=0.9)
        self.wait(1.0)
        self.anlat("İkisinin de ortalaması sıfır, varyansı t.", bekle=0)
        self.play(FadeIn(s2, shift=UP * 0.12), run_time=0.9)
        self.wait(0.5)
        self.play(FadeIn(s3, shift=UP * 0.12), run_time=0.9)
        self.wait(0.6)
        self.anlat("İkisinde de artışlar bağımsız. Herhangi ikisi yeter.", bekle=0)
        self.play(FadeIn(s4, shift=UP * 0.12), run_time=0.9)
        self.play(GrowFromCenter(brace), FadeIn(nota), run_time=0.9)
        self.wait(0.8)

        # ---- 7. beş durak ----
        self.temizle()
        def durak(icerik, renk):
            return VGroup(icerik, SurroundingRectangle(icerik, color=renk, buff=0.16,
                                                       corner_radius=0.12, stroke_width=2.2))

        d1 = durak(yazi("arbitraj yok", 28), SARI)
        d2 = durak(yazi("replikasyon", 28), MAVI)
        d3 = durak(formul(r"p_* = \dfrac{r-d}{u-d}", boy=40, renk=MOR), MOR)
        d4 = durak(yazi("martingale", 28), YESIL)
        ogeler, oklar = [], []
        for i, d in enumerate([d1, d2, d3, d4]):
            ogeler.append(d)
            if i < 3:
                a = Arrow(LEFT * 0.28, RIGHT * 0.28, buff=0, color=CIZGI, stroke_width=3,
                          max_tip_length_to_length_ratio=0.5)
                oklar.append(a)
                ogeler.append(a)
        satir = VGroup(*ogeler).arrange(RIGHT, buff=0.1)
        if satir.width > 12.4:
            satir.scale_to_fit_width(12.4)
        satir.move_to([0, 1.9, 0])
        print("B7 satir genislik", satir.width)

        f5 = formul(r"dS = \big(m + \tfrac{1}{2}\sigma^2\big)S\,dt + \sigma S\,dW", boy=46)
        f5.move_to([0, 0.3, 0])
        kb5 = SurroundingRectangle(f5, color=TURUNCU, buff=0.18, corner_radius=0.1, stroke_width=2.5)
        x4 = d4.get_center()[0]
        bas = np.array([x4, d4.get_bottom()[1] - 0.08, 0.0])
        son = np.array([min(x4, kb5.get_right()[0] - 0.5), kb5.get_top()[1] + 0.08, 0.0])
        ok_alt = Arrow(bas, son, buff=0, color=CIZGI, stroke_width=3, max_tip_length_to_length_ratio=0.3)

        def goster(m):
            return FadeIn(m, shift=RIGHT * 0.15) if isinstance(m, VGroup) else GrowArrow(m)

        self.anlat("Toparlayalım. Her şey tek ilkeden çıktı: arbitraj yok.", bekle=0)
        self.play(goster(ogeler[0]), run_time=0.8)
        self.wait(1.0)
        self.anlat("Replikasyon bize fiyatı verdi;\np yıldız hesabı kısalttı.", bekle=0)
        self.play(LaggedStart(*[goster(m) for m in ogeler[1:5]], lag_ratio=0.25), run_time=1.6)
        self.wait(1.0)
        self.anlat("Martingale: iskontolu fiyat, risk-nötr dünyada adil oyundur.", bekle=0)
        self.play(LaggedStart(*[goster(m) for m in ogeler[5:]], lag_ratio=0.25), run_time=1.0)
        self.wait(0.8)
        self.anlat("Yani fiyat, risk-nötr beklenen değerin\nbugüne indirgenmişidir.", bekle=0)
        self.play(GrowArrow(ok_alt), run_time=0.7)
        self.play(Write(f5), Create(kb5), run_time=1.4)
        self.play(Circumscribe(satir, color=TURUNCU, time_width=1.0), run_time=1.4)
        self.wait(0.4)

        # ---- 8. ağaçtan yola ----
        # küçük üç adımlı birleşen ağaç silueti: genişlik 3, yükseklik 1.3
        dx, dyy = 1.0, 1.3 / 3
        nokta = {}
        agac = VGroup()
        for n in range(4):
            for i in range(n + 1):
                nokta[(n, i)] = np.array([n * dx, (n / 2 - i) * dyy, 0.0])
        for n in range(3):
            for i in range(n + 1):
                for j in (i, i + 1):
                    agac.add(Line(nokta[(n, i)], nokta[(n + 1, j)], color=CIZGI, stroke_width=2.5))
        for p in nokta.values():
            agac.add(Dot(p, radius=0.06, color=INK))
        agac.move_to([-3.4, -1.25, 0])

        rng = np.random.default_rng(7)
        adim = rng.choice([-1.0, 1.0], size=256)
        yol = np.concatenate([[0.0], np.cumsum(adim)])
        yol = (yol - (yol.max() + yol.min()) / 2) / (yol.max() - yol.min()) * 1.2
        xs = np.linspace(-2.0, 2.0, len(yol))
        yolcizgi = VMobject(color=MAVI, stroke_width=3)
        yolcizgi.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, yol)])
        yolcizgi.move_to([3.0, -1.25, 0])

        ok = Arrow(np.array([agac.get_right()[0] + 0.3, -1.25, 0.0]),
                   np.array([yolcizgi.get_left()[0] - 0.3, -1.25, 0.0]),
                   buff=0, color=TURUNCU, stroke_width=4)
        e_a = yazi("kesikli ağaç", 24, DIM).next_to(agac, DOWN, buff=0.12)
        e_y = yazi("sürekli süreç", 24, DIM).next_to(yolcizgi, DOWN, buff=0.12)
        print("B8 alt sinir", min(e_a.get_bottom()[1], e_y.get_bottom()[1]))
        self.anlat("Adımları küçülttük: ağaç, sürekli bir sürece dönüştü.", bekle=0)
        self.play(Create(agac), FadeIn(e_a), run_time=1.4)
        self.play(GrowArrow(ok), run_time=0.9)
        self.wait(0.3)
        self.anlat("Aynı fikir, daha küçük adımlar. Devamı: Black-Scholes.", bekle=0)
        self.play(FadeIn(e_y), Create(yolcizgi, rate_func=linear), run_time=2.5)
        self.wait(1.0)

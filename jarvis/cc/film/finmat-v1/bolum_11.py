from stil import *


class Bolum11(Bolum):
    NO = 11
    BASLIK = "Wiener süreci"
    HAFTA = "hafta 5"

    # ---------- histogram yardımcıları ----------
    def _cubuklar(self, ax, N):
        """t = 1 anında w_N(1) dağılımı: konum (2j - N)/sqrt(N), yoğunluk C(N,j) 2^-N sqrt(N)/2."""
        w = 2 / sqrt(N)
        g = VGroup()
        for j in range(N + 1):
            x = (2 * j - N) / sqrt(N)
            if abs(x) + w / 2 > 3.0001:
                continue
            h = comb(N, j) * 2.0 ** (-N) * sqrt(N) / 2
            sol_alt = ax.c2p(x - w / 2, 0)
            sag_ust = ax.c2p(x + w / 2, h)
            r = Rectangle(width=sag_ust[0] - sol_alt[0], height=max(sag_ust[1] - sol_alt[1], 0.001),
                          stroke_color=BG, stroke_width=1.2 if N < 64 else 0.6,
                          fill_color=MOR, fill_opacity=0.75)
            r.move_to([(sol_alt[0] + sag_ust[0]) / 2, (sol_alt[1] + sag_ust[1]) / 2, 0])
            g.add(r)
        return g

    def govde(self):
        # 1. Toplam olarak yürüyüş
        f1 = formul(r"w_N(t)", "=", r"\xi(1) + \xi(2) + \cdots + \xi(Nt)", boy=52)
        f1[0].set_color(MAVI)
        f1.move_to(UP * 0.8)
        not1 = formul(r"\xi(n) = \pm \tfrac{1}{\sqrt{N}}", boy=44)
        not1[0][6].set_color(YESIL)
        not1.move_to(DOWN * 0.8)
        self.anlat("Rastgele yürüyüşün t anındaki değeri bir toplamdır.", bekle=0)
        self.play(Write(f1), run_time=1.6)
        self.wait(1.0)
        self.anlat("Çok sayıda, küçük, bağımsız adımın toplamı.", bekle=0)
        self.play(FadeIn(not1, shift=UP * 0.2), run_time=0.9)
        self.wait(1.0)
        self.play(Circumscribe(f1[2], color=TURUNCU), run_time=0.9)
        self.wait(0.2)

        # 2. Merkezi limit teoremi
        self.play(FadeOut(VGroup(f1, not1), shift=UP * 0.3), run_time=0.7)
        etk2 = yazi("merkezi limit teoremi (central limit theorem)", 28, TURUNCU).move_to(UP * 2.3)
        f2 = formul(r"\dfrac{x(1) + x(2) + \cdots + x(n)}{\sqrt{n}}", r"\;\;\;\longrightarrow\;\;\;",
                    r"X \sim N(0, 1)", boy=50)
        f2[2].set_color(MOR)
        f2.move_to(UP * 0.9)
        f2b = formul(r"x(n) = \dfrac{k(n) - m\tau}{\sigma\sqrt{\tau}} = \pm 1", boy=44)
        f2b.move_to(DOWN * 0.8)
        not2 = yazi("ortalama 0, varyans 1", 26, DIM).move_to(DOWN * 1.9)
        self.anlat("Böyle toplamlar için güçlü bir teorem var:", bekle=0)
        self.play(FadeIn(etk2, shift=DOWN * 0.2), run_time=0.8)
        self.wait(1.0)
        self.anlat("merkezi limit teoremi (central limit theorem).", bekle=0)
        self.play(Write(f2[0]), run_time=1.4)
        self.play(Write(f2[1]), FadeIn(f2[2], shift=LEFT * 0.3), run_time=1.1)
        self.anlat("Bağımsız, aynı dağılımlı çok sayıda değişkenin toplamı\nnormale yaklaşır.")
        self.anlat("Bizim adımlar ölçeklenince artı-eksi 1: ortalama 0, varyans 1.", bekle=0)
        self.play(FadeIn(f2b, shift=UP * 0.2), run_time=0.9)
        self.play(FadeIn(not2), run_time=0.6)
        self.wait(0.6)
        self.play(Indicate(f2[2], color=MOR), run_time=0.8)
        self.wait(0.2)

        # 3. Histogram, N = 4
        self.temizle()
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 0.45, 0.1], x_length=9.6, y_length=4.1,
                  tips=False, axis_config={"color": CIZGI, "stroke_width": 2},
                  x_axis_config={"numbers_to_include": [-3, -2, -1, 0, 1, 2, 3], "numbers_to_exclude": [], "font_size": 24,
                                 "decimal_number_config": {"num_decimal_places": 0, "color": DIM}},
                  y_axis_config={"stroke_opacity": 0, "include_ticks": False})
        ax.move_to([-0.3, 0.05, 0])
        # y ekseni solda (x = -3): çubuklar etiketleri örtmesin; ondalık virgül
        sol = ax.c2p(-3, 0)
        yeks = VGroup(Line(ax.c2p(-3, 0), ax.c2p(-3, 0.45), color=CIZGI, stroke_width=2))
        for v in (0.1, 0.2, 0.3, 0.4):
            q = ax.c2p(-3, v)
            yeks.add(Line(q + LEFT * 0.08, q + RIGHT * 0.08, color=CIZGI, stroke_width=2))
            yeks.add(MathTex(sayi(v, 1), font_size=24, color=DIM).next_to(q, LEFT, buff=0.15))
        ax.add(yeks)
        xet = formul(r"w_N(1)", boy=30, renk=MAVI).next_to(ax.x_axis, RIGHT, buff=0.2).shift(DOWN * 0.05)
        yet = yazi("yoğunluk", 20, DIM).next_to(yeks[0], UP, buff=0.12)
        self.anlat("Görelim: t = 1 anında yürüyüş nerelerde olabilir?", bekle=0)
        self.play(Create(ax), FadeIn(xet), FadeIn(yet), run_time=1.4)
        self.wait(0.6)
        cub = self._cubuklar(ax, 4)
        etN = formul("N", "=", "4", boy=40).move_to([4.6, 2.3, 0])
        self.anlat("N = 4 için beş olası değer; yükseklik olasılığı gösterir.", bekle=0)
        self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in cub], lag_ratio=0.15),
                  FadeIn(etN), run_time=1.6)
        self.wait(1.0)

        # 4. N = 16, 64; çan eğrisi
        for N, satir in ((16, "N = 16: çubuklar sıklaşıyor."), (64, "N = 64: şekil artık çan eğrisi.")):
            self.anlat(satir, bekle=0)
            yc = self._cubuklar(ax, N)
            yetN = formul("N", "=", str(N), boy=40).move_to(etN)
            self.play(ReplacementTransform(cub, yc), TransformMatchingTex(etN, yetN), run_time=1.6)
            cub, etN = yc, yetN
            self.wait(0.3)
        egri = ax.plot(lambda x: exp(-x * x / 2) / sqrt(2 * math.pi), x_range=[-3, 3], color=TURUNCU, stroke_width=4)
        etE = formul(r"\tfrac{1}{\sqrt{2\pi}} e^{-x^2/2}", boy=34, renk=TURUNCU).move_to([4.6, 1.3, 0])
        self.anlat("Turuncu eğri standart normal yoğunluk; çubuklar tam üstüne oturuyor.", bekle=0)
        self.play(Create(egri), FadeIn(etE, shift=LEFT * 0.2), run_time=1.4)
        self.wait(1.3)

        # 5. Wiener süreci
        self.temizle()
        f5 = formul(r"w_N(t)", r"\;\xrightarrow{\;N \to \infty\;}\;", r"W(t)", "=", r"\sqrt{t}\,X", boy=56)
        f5[0].set_color(MAVI)
        f5[2].set_color(TURUNCU)
        f5[4].set_color(MOR)
        f5.move_to(UP * 0.5)
        if f5.width > 12:
            f5.scale_to_fit_width(12)
        etk5 = yazi("Wiener süreci (Wiener process), Brown hareketi", 28, TURUNCU).move_to(DOWN * 0.9)
        self.anlat("N sonsuza giderken yürüyüş bir limit sürece yakınsar.", bekle=0)
        self.play(Write(f5[0]), run_time=0.8)
        self.play(Write(f5[1]), run_time=0.8)
        self.play(FadeIn(f5[2:], shift=LEFT * 0.3), run_time=1.0)
        self.anlat("Adı Wiener süreci (Wiener process), ya da Brown hareketi.", bekle=0)
        self.play(FadeIn(etk5, shift=UP * 0.2), run_time=0.8)
        self.wait(1.9)
        self.anlat("t anındaki değeri: W(t) = kök t çarpı standart normal X.", bekle=0)
        self.play(Circumscribe(f5[2:], color=TURUNCU), run_time=1.2)
        self.wait(1.4)

        # 5T. Türetme: kök t nereden geliyor? (limit satırı üste çekilir, blok altında)
        r0 = formul(r"w_N(t)", "=", r"\dfrac{x(1) + \cdots + x(Nt)}{\sqrt{N}}", boy=42)
        r0[0].set_color(MAVI)
        r1 = formul("=", r"\sqrt{t}", r"\,\cdot\,", r"\dfrac{x(1) + \cdots + x(Nt)}{\sqrt{Nt}}", boy=42)
        r1[1].set_color(TURUNCU)
        r2 = formul(r"\longrightarrow\;", r"\sqrt{t}", r"\,X", boy=42)
        r2[1].set_color(TURUNCU)
        r2[2].set_color(MOR)
        t1 = Turetme(r0, r1, r2)
        if t1.width > 12.4:
            t1.scale_to_fit_width(12.4)
        if t1.height > 4.2:
            t1.scale_to_fit_height(4.2)
        t1.move_to([0, -0.3, 0])
        f5.save_state()
        etk5.save_state()
        self.play(f5.animate.scale(0.7).move_to([0, 2.35, 0]), FadeOut(etk5), run_time=0.7)
        self.play(FadeIn(t1.cubuk), FadeIn(t1.etiket), run_time=0.5)
        self.anlat("Kök t nereden geliyor? t anına kadar N·t adım atıldı;\nher biri artı-eksi 1 bölü kök N.", bekle=0)
        self.play(Write(r0), run_time=1.2)
        self.wait(1.8)
        self.anlat("Paydayı kök (N·t) yapmak için dışarı kök t çıkar.", bekle=0)
        self.play(Write(r1), run_time=1.2)
        self.play(Indicate(r1[1], color=TURUNCU), run_time=0.8)
        self.wait(0.6)
        self.anlat("Kalan kesir, merkezi limit teoremindeki kesrin aynısıdır:\nnormale gider.", bekle=0)
        self.play(Write(r2[0]), TransformFromCopy(r1[1], r2[1]), TransformFromCopy(r1[3], r2[2]), run_time=1.4)
        self.wait(1.4)
        self.play(FadeOut(t1), Restore(f5), Restore(etk5), run_time=0.7)

        # 6. Beş özellik tablosu
        self.temizle()
        satirlar = [
            (formul(r"W(0) = 0", boy=38), formul(r"w_N(0) = 0", boy=38)),
            (formul(r"E(W(t)) = 0", boy=38), formul(r"E(w_N(t)) = 0", boy=38)),
            (formul(r"\mathrm{Var}(W(t)) = t", boy=38), formul(r"\mathrm{Var}(w_N(t)) = t", boy=38)),
            (yazi("artışlar bağımsız", 26), yazi("artışlar bağımsız", 26)),
            (yazi("normal dağılım: N(0, t)", 26), yazi("normal değil, limitte normal", 26)),
            (yazi("her t ≥ 0 için tanımlı", 26), yazi("yalnız t = n/N anlarında", 26)),
        ]
        sx, sag = -3.2, 3.2
        ust_y, adim = 2.45, 0.7
        bas1 = formul(r"W(t)", boy=44, renk=TURUNCU).move_to([sx, ust_y, 0])
        bas2 = formul(r"w_N(t)", boy=44, renk=MAVI).move_to([sag, ust_y, 0])
        ayrac = Line([-6.0, 2.07, 0], [6.0, 2.07, 0], color=CIZGI, stroke_width=2)
        dikey = Line([0, 2.65, 0], [0, -2.3, 0], color=CIZGI, stroke_width=1.5)
        for k, (a, b) in enumerate(satirlar):
            y = 1.7 - adim * k
            a.move_to([sx, y, 0])
            b.move_to([sag, y, 0])
        self.anlat("Wiener sürecinin beş özelliği var.", bekle=0)
        self.play(FadeIn(bas1), FadeIn(bas2), Create(ayrac), Create(dikey), run_time=0.9)
        self.wait(0.9)
        self.anlat("Sıfırdan başlar; ortalaması sıfır; varyansı t.", bekle=0)
        for a, b in satirlar[:3]:
            self.play(FadeIn(a, shift=RIGHT * 0.15), FadeIn(b, shift=LEFT * 0.15), run_time=0.55)
        self.wait(0.4)
        self.anlat("Artışları bağımsızdır; değeri normal dağılır.", bekle=0)
        for a, b in satirlar[3:]:
            self.play(FadeIn(a, shift=RIGHT * 0.15), FadeIn(b, shift=LEFT * 0.15), run_time=0.55)
        self.wait(0.4)

        # 6T. Türetme: varyans neden t? (tablo soluklaşır, tek satırlık blok ortada)
        tablo = VGroup(bas1, bas2, ayrac, dikey, *[m for a, b in satirlar for m in (a, b)])
        tablo.save_state()
        v = formul(r"\mathrm{Var}(w_N(t))", "=", "Nt", r"\cdot", r"\dfrac{1}{N}", "=", "t", boy=46)
        v[0][4:9].set_color(MAVI)
        v[6].set_color(TURUNCU)
        alt_y = v.get_bottom()[1] - 0.32
        orta = v[3].get_center()[0]
        e1 = yazi("adım sayısı", 20, DIM)
        e1.move_to([orta - 0.15 - e1.width / 2, alt_y, 0])
        e2 = yazi("bir adımın varyansı", 20, DIM)
        e2.move_to([orta + 0.15 + e2.width / 2, alt_y, 0])
        satirV = VGroup(v, e1, e2)
        t2 = Turetme(satirV, baslik="varyans neden t?")
        if t2.width > 12.4:
            t2.scale_to_fit_width(12.4)
        t2.move_to([0, 0.15, 0])
        # soluk tablonun üstünde blok bir kart içinde durur: tablo yazısı blokla üst üste görünmez
        zemin = RoundedRectangle(width=t2.width + 0.8, height=t2.height + 0.6, corner_radius=0.12,
                                 fill_color=BG, fill_opacity=1.0, stroke_color=CIZGI, stroke_width=1.5)
        zemin.move_to(t2)
        self.play(tablo.animate.set_opacity(0.15), FadeIn(zemin), run_time=0.7)
        self.play(FadeIn(t2.cubuk), FadeIn(t2.etiket), run_time=0.5)
        self.anlat("Varyans neden t? N·t bağımsız adım var; her birinin varyansı 1/N.", bekle=0)
        self.play(Write(v[:5]), FadeIn(e1, shift=UP * 0.1), FadeIn(e2, shift=UP * 0.1), run_time=1.4)
        self.wait(1.3)
        self.anlat("Bağımsız adımların varyansları toplanır: N·t çarpı 1/N = t.", bekle=0)
        self.play(Write(v[5:]), run_time=1.0)
        self.play(Indicate(v[6], color=TURUNCU), run_time=0.8)
        self.wait(0.8)
        self.play(FadeOut(t2), FadeOut(zemin), Restore(tablo), run_time=0.7)

        # 7. Ortak ve farklı satırlar
        self.anlat("İlk dördünü rastgele yürüyüş de taşır.", bekle=0)
        ilk = VGroup(*[m for a, b in satirlar[:4] for m in (a, b)])
        son = VGroup(*[m for a, b in satirlar[4:] for m in (a, b)])
        self.play(ilk.animate.set_color(YESIL), run_time=1.0)
        self.wait(0.8)
        self.anlat("Fark: W(t) her an tanımlıdır ve tam normaldir.", bekle=0)
        self.play(son.animate.set_color(TURUNCU), run_time=1.0)
        cer = SurroundingRectangle(son, color=TURUNCU, buff=0.18, corner_radius=0.08, stroke_width=2.5)
        self.play(Create(cer), run_time=0.9)
        self.wait(1.8)  # fark satırları çerçeveyle okunsun

        # 8. Fiyata dönüş: lognormal
        self.temizle()
        f8 = formul(r"S(t)", "=", r"S(0)", r"\,e^{\,mt + \sigma W(t)}", boy=56)
        f8[0].set_color(MAVI)
        f8[2].set_color(MAVI)
        f8.move_to(UP * 1.3)
        k8 = kutu(f8)
        f8b = formul(r"\ln S(t) \sim N(\ln S(0) + mt,\; \sigma^{2} t)", boy=46)
        f8b.move_to(DOWN * 0.2)
        et8a = yazi("lognormal dağılım", 28, TURUNCU)
        et8b = yazi("σ: oynaklık (volatility)", 28, SARI)
        et8 = VGroup(et8a, et8b).arrange(RIGHT, buff=1.2).move_to(DOWN * 1.5)
        self.anlat("Fiyata dönelim: üste artık W(t) yazıyoruz.", bekle=0)
        self.play(Write(f8), run_time=1.3)
        self.play(Create(k8), run_time=0.7)
        self.anlat("ln S(t) normal dağılır; S(t)'nin dağılımına lognormal denir.", bekle=0)
        self.play(FadeIn(f8b, shift=UP * 0.2), run_time=1.0)
        self.play(FadeIn(et8a), run_time=0.6)
        self.wait(1.0)
        self.anlat("Sigma'ya oynaklık (volatility) denir: fiyat ne kadar sallanıyor?", bekle=0)
        self.play(FadeIn(et8b), run_time=0.6)
        self.wait(2.0)

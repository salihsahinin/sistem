from stil import *


def kes(x_listesi, artik):
    """Tek bölmeli ağaç: kareli hatayı en çok düşüren yaş eşiğini bulur.
    Dönüş: (kalan_sse, eşik, sol_yaprak, sağ_yaprak, bölmeden_önce_sse)"""
    xs = sorted(set(x_listesi))
    adaylar = [(a + b) / 2 for a, b in zip(xs[:-1], xs[1:])]
    ort = sum(artik) / len(artik)
    onceki = sum((r - ort) ** 2 for r in artik)
    en_iyi = None
    for t in adaylar:
        sol = [r for x, r in zip(x_listesi, artik) if x < t]
        sag = [r for x, r in zip(x_listesi, artik) if x >= t]
        ms = sum(sol) / len(sol)
        mg = sum(sag) / len(sag)
        sse = sum((r - ms) ** 2 for r in sol) + sum((r - mg) ** 2 for r in sag)
        if en_iyi is None or sse < en_iyi[0]:
            en_iyi = (sse, t, ms, mg, onceki)
    return en_iyi


class Bolum2(Bolum):
    NO = 2
    BASLIK = "Gradient boosting"

    def alt(self, metin, eski=None, renk=INK):
        yeni = yazi(metin, 20, renk)
        if yeni.width > 12.6:
            print("ALTYAZI SIKISTIRILDI", round(yeni.width, 2), metin)
            yeni.scale(12.6 / yeni.width)
        yeni.move_to([0, -3.0, 0])
        if eski is None:
            self.play(FadeIn(yeni), run_time=0.4)
        else:
            self.play(FadeOut(eski), FadeIn(yeni), run_time=0.4)
        return yeni

    def panel_koy(self, *ogeler):
        for o in ogeler:
            if o.width > 4.5:
                o.scale(4.5 / o.width)
        g = VGroup(*ogeler).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        g.align_to([1.9, 0, 0], LEFT).align_to([0, 2.8, 0], UP)
        if g.get_bottom()[1] < -0.6:
            print("PANEL ALTA TASTI", g.get_bottom()[1])
        eski = self.panel
        if eski is None:
            self.play(FadeIn(g), run_time=0.5)
        else:
            self.play(FadeOut(eski), FadeIn(g), run_time=0.5)
        self.panel = g

    def mse_ekle(self, adim, deger):
        if not self.mse_satirlari:
            baslik = yazi("MSE: artıkların kareleri ortalaması", 15, CYAN)
            if baslik.width > 4.5:
                baslik.scale(4.5 / baslik.width)
            baslik.align_to([1.9, 0, 0], LEFT).align_to([0, -0.75, 0], UP)
            self.mse_baslik = baslik
            self.play(FadeIn(baslik), run_time=0.3)
        satir = yazi("adım %d: %9.2f" % (adim, deger), 16, AMBER)
        satir.align_to([1.9, 0, 0], LEFT).align_to([0, -1.1 - 0.32 * adim, 0], UP)
        self.mse_satirlari.append(satir)
        self.play(FadeIn(satir), run_time=0.4)

    def govde(self):
        self.panel = None
        self.mse_satirlari = []
        xs = [r["yas"] for r in VERI]
        ys = [r["harcama"] for r in VERI]
        eta = 0.5
        F0 = sum(ys) / len(ys)
        katkilar = []  # (eşik, sol, sağ)

        def F(x):
            return F0 + sum(eta * (a if x < t else b) for t, a, b in katkilar)

        def mse():
            return sum((y - F(x)) ** 2 for x, y in zip(xs, ys)) / len(xs)

        # ---- eksenler ----
        ax = Axes(
            x_range=[20, 65, 10], y_range=[0, 90, 30], x_length=7, y_length=4.1, tips=False,
            axis_config={"color": DIM, "stroke_width": 2, "include_ticks": True, "tick_size": 0.06},
        ).move_to([-2.5, 0.1, 0])
        etiketler = VGroup()
        for v in [20, 30, 40, 50, 60]:
            etiketler.add(yazi(str(v), 14, DIM).move_to(ax.c2p(v, 0) + DOWN * 0.25))
        for v in [0, 30, 60, 90]:
            etiketler.add(yazi(str(v), 14, DIM).move_to(ax.c2p(20, v) + LEFT * 0.3))
        x_ad = yazi("yaş (yıl)", 15, DIM).move_to(ax.c2p(42.5, 0) + DOWN * 0.55)
        y_ad = yazi("harcama (TL)", 15, DIM)
        y_ad.move_to(ax.c2p(20, 90) + UP * 0.3 + RIGHT * (y_ad.width / 2 - 0.3))
        self.play(Create(ax), FadeIn(etiketler), FadeIn(x_ad), FadeIn(y_ad), run_time=1.0)

        noktalar = VGroup(*[Dot(ax.c2p(x, y), radius=0.08, color=CYAN) for x, y in zip(xs, ys)])
        self.play(LaggedStart(*[FadeIn(d, scale=1.6) for d in noktalar], lag_ratio=0.15), run_time=1.5)
        a = self.alt("Her nokta bir müşteri. x: yaş, y: harcama (TL). Hedef: harcama.")
        self.wait(2.0)

        def egri_yap(renk):
            ts = sorted(t for t, _, _ in katkilar)
            sinir = [20] + ts + [65]
            pts = []
            for xa, xb in zip(sinir[:-1], sinir[1:]):
                v = F((xa + xb) / 2)
                pts.append(ax.c2p(xa, v))
                pts.append(ax.c2p(xb, v))
            m = VMobject(color=renk, stroke_width=5)
            m.set_points_as_corners(pts)
            return m

        def artik_cizgileri():
            return VGroup(*[Line(ax.c2p(x, y), ax.c2p(x, F(x)), color=RED, stroke_width=3) for x, y in zip(xs, ys)])

        # ---- 2: ilk tahmin ve artık ----
        cur = egri_yap(AMBER)
        self.play(Create(cur), run_time=1.0)
        self.panel_koy(
            formul(r"F_0=\bar{y}=%.2f" % F0, 32),
            yazi("F0: ilk tahmin", 16),
            yazi("= tüm harcamaların ortalaması", 16),
        )
        a = self.alt("İlk tahmin F0: herkese aynı değer, harcamaların ortalaması.", a)
        self.mse_ekle(0, mse())
        self.wait(2.0)
        resid = artik_cizgileri()
        self.play(LaggedStart(*[Create(l) for l in resid], lag_ratio=0.1), run_time=1.2)
        self.panel_koy(
            formul(r"r_i=y_i-F_0(x_i)", 32),
            yazi("r: artık", 16),
            yazi("= gerçek değer - tahmin", 16),
            yazi("kırmızı dikey çizgi = artık", 16, RED),
        )
        a = self.alt("Artık: gerçek değer eksi tahmin. Her dikey çizgi bir artıktır.", a)
        self.wait(2.2)

        # ---- 3: ağaç artıkları öğrenir ----
        res = [y - F(x) for x, y in zip(xs, ys)]
        sse, t, la, lb, onceki = kes(xs, res)
        vline = DashedLine(ax.c2p(t, 0), ax.c2p(t, 90), color=AMBER, stroke_width=3)
        sol_cizgi = DashedLine(ax.c2p(20, F0 + la), ax.c2p(t, F0 + la), color=GREEN, stroke_width=3)
        sag_cizgi = DashedLine(ax.c2p(t, F0 + lb), ax.c2p(65, F0 + lb), color=GREEN, stroke_width=3)
        self.panel_koy(
            yazi("h1: artıkları öğrenen ağaç", 16, CYAN),
            yazi("tek bölme: yaş < %.1f" % t, 16),
            yazi("sol yaprak = ort. artık %+.2f" % la, 16, GREEN),
            yazi("sağ yaprak = ort. artık %+.2f" % lb, 16, GREEN),
            yazi("kareli hata toplamı:", 16),
            yazi("%.0f -> %.0f" % (onceki, sse), 16, AMBER),
        )
        a = self.alt("Küçük ağaç artıkları öğrenir. Eşik, kareli hatayı en çok düşüren yaştır.", a)
        self.play(Create(vline), run_time=0.8)
        self.play(Create(sol_cizgi), Create(sag_cizgi), run_time=0.8)
        self.wait(2.0)

        # ---- 4: güncelleme ----
        self.panel_koy(
            formul(r"F_1(x)=F_0(x)+\eta\,h_1(x)", 30),
            yazi("η: öğrenme oranı", 16, CYAN),
            yazi("= adım büyüklüğü, burada 0.5", 16),
            yazi("ağacın çıktısının yarısı eklenir", 16),
        )
        a = self.alt("Yeni tahmin = eski tahmin + η kez ağacın çıktısı. Adım temkinli.", a)
        self.wait(2.0)
        katkilar.append((t, la, lb))
        yeni = egri_yap(GREEN)
        self.play(FadeOut(resid), FadeOut(vline), FadeOut(sol_cizgi), FadeOut(sag_cizgi),
                  ReplacementTransform(cur, yeni), run_time=1.5)
        cur = yeni
        self.mse_ekle(1, mse())
        self.wait(1.0)

        # ---- 5: üç tekrar ----
        notlar = [
            "Aynı adım tekrar: yeni artık, yeni eşik, yeni ağaç.",
            "Her turda eğri noktalara biraz daha yaklaşır.",
            "Dördüncü tur: artıklar iyice küçüldü.",
        ]
        for m in (2, 3, 4):
            resid = artik_cizgileri()
            self.play(LaggedStart(*[Create(l) for l in resid], lag_ratio=0.08), run_time=0.9)
            res = [y - F(x) for x, y in zip(xs, ys)]
            sse, t, la, lb, onceki = kes(xs, res)
            vline = DashedLine(ax.c2p(t, 0), ax.c2p(t, 90), color=AMBER, stroke_width=3)
            self.panel_koy(
                formul(r"F_{%d}(x)=F_{%d}(x)+\eta\,h_{%d}(x)" % (m, m - 1, m), 28),
                yazi("yeni artıklardan eşik: yaş < %.1f" % t, 16),
                yazi("sol yaprak %+.2f, sağ yaprak %+.2f" % (la, lb), 16, GREEN),
                yazi("kareli hata toplamı:", 16),
                yazi("%.0f -> %.0f" % (onceki, sse), 16, AMBER),
            )
            a = self.alt(notlar[m - 2], a)
            self.play(Create(vline), run_time=0.6)
            self.wait(1.2)
            katkilar.append((t, la, lb))
            yeni = egri_yap(GREEN)
            self.play(FadeOut(resid), FadeOut(vline), ReplacementTransform(cur, yeni), run_time=1.2)
            cur = yeni
            self.mse_ekle(m, mse())
            self.wait(0.6)
        degerler = []
        # MSE sırasını doğrula (azalan olmalı)
        satirlar = [float(s.text.split(":")[1]) for s in self.mse_satirlari]
        assert all(p > q for p, q in zip(satirlar[:-1], satirlar[1:])), satirlar
        a = self.alt("Dört adımda MSE %.1f değerinden %.1f değerine düştü." % (satirlar[0], satirlar[-1]), a)
        self.wait(2.0)

        # ---- 6: neden gradient ----
        self.panel_koy(
            formul(r"L=\tfrac{1}{2}(y-F)^2", 32),
            yazi("L: kayıp, hatanın ölçüsü", 16, CYAN),
            formul(r"-\frac{\partial L}{\partial F}=y-F", 32),
            yazi("= artık", 16, RED),
        )
        a = self.alt("Kareli hata için kaybın eksi türevi tam olarak artıktır.", a)
        self.wait(2.2)
        a = self.alt("Gradient adı buradan gelir: her ağaç eksi türevi öğrenir.", a)
        self.wait(2.2)

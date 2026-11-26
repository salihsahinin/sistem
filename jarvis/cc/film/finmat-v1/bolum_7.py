from stil import *


class Bolum7(Bolum):
    NO = 7
    BASLIK = "Binom ağacı modeli"
    HAFTA = "hafta 3"

    def an(self, metin, *anims, rt=1.2, **kw):
        """Cümleyi göster, animasyonu oynat, kalan okuma süresini bekle."""
        bekle = max(4.0, len(metin.replace("\n", " ")) / 11.0)
        self.anlat(metin, bekle=0)
        if anims:
            self.play(*anims, run_time=rt, **kw)
        kalan = bekle - 0.4 - (rt if anims else 0)
        if kalan > 0:
            self.wait(kalan)

    def govde(self):
        # ---- 1 ----
        etiket = yazi("binom ağacı modeli (binomial tree model)", 38, TURUNCU, True).move_to([0, 0.15, 0])
        self.an("Binom ağacı modeli iki koşulla tanımlanır.", FadeIn(etiket, shift=UP * 0.2), rt=1.0)

        # ---- 2 ----
        self.play(etiket.animate.scale(0.7).move_to([0, 2.2, 0]), run_time=0.8)
        k = formul(r"K(n)=\begin{cases}", "u", "&", "p", r"\\", "d", "&", "1-p", r"\end{cases}", boy=60)
        k[1].set_color(YESIL)
        k[3].set_color(MOR)
        k[5].set_color(KIRMIZI)
        k[7].set_color(MOR)
        k.move_to([0, 0.7, 0])
        kos = VGroup(formul("-1<d<u", boy=44), formul("0<p<1", boy=44)).arrange(RIGHT, buff=1.5).move_to([0, -1.5, 0])
        self.an("Bir: tek adımlık getiriler bağımsız ve aynı dağılımlıdır.\nHer adımda p olasılıkla u, 1-p olasılıkla d.",
                FadeIn(k, shift=UP * 0.2), FadeIn(kos, shift=UP * 0.2), rt=1.4)

        # ---- 3 ----
        self.temizle(etiket, k, kos, sure=0.01)
        self.play(FadeOut(k), FadeOut(kos), FadeOut(etiket), run_time=0.6)
        dr = formul("d", "<", "r", "<", "u", boy=80)
        dr[0].set_color(KIRMIZI)
        dr[2].set_color(SARI)
        dr[4].set_color(YESIL)
        dr.move_to([0, 0.6, 0])
        not_ = yazi("bölüm 2'deki önerme", 28, DIM).next_to(dr, DOWN, buff=0.7)
        self.an("İki: risksiz getiri r her adımda aynıdır ve d < r < u.",
                FadeIn(dr, shift=UP * 0.2), FadeIn(not_, shift=UP * 0.2), rt=1.2)

        # ---- 4 ----
        self.temizle()
        S0, u, d = 100, 0.10, -0.05
        ag = Agac(binom_agac_seviyeleri(S0, u, d, 3), birlesen=True, dx=2.0, dy=1.5, boy=44)
        ag.move_to([-1.5, 0.15, 0])
        for n in range(4):
            for m in ag.dugum[n]:
                pass
        # düğüm renkleri: ilk düğüm mavi, yukarı yeşil, aşağı kırmızı
        pe = ag.dal_etiket(0, 0, "u", "p", boy=30)
        qe = ag.dal_etiket(0, 0, "d", "1-p", boy=30)
        self.anlat("Örnek: 100 dolarlık hisse, u yüzde 10, d eksi yüzde 5.", bekle=0)
        self.play(FadeIn(ag.duzey(0)), run_time=0.8)
        self.play(FadeIn(ag.duzey(1)), run_time=1.2)
        self.play(FadeIn(pe), FadeIn(qe), run_time=0.8)
        self.wait(2.4)

        # ---- 5 ----
        etiketler = VGroup()
        for i, tex in enumerate([r"p^{2}", r"2p(1-p)", r"(1-p)^{2}"]):
            e = formul(tex, boy=40, renk=MOR).next_to(ag.dugum[2][i], RIGHT, buff=0.35)
            etiketler.add(e)
        self.anlat("İkinci adımda dört yol var ama üç farklı fiyat:\nyukarı-aşağı ile aşağı-yukarı aynı yere varır.", bekle=0)
        self.play(FadeIn(ag.duzey(2)), run_time=1.2)
        d1 = ag.dal[(1, 1, "u")]
        d2 = ag.dal[(1, 0, "d")]
        self.play(d1.animate.set_color(TURUNCU).set_stroke(width=5), run_time=0.8)
        self.wait(0.6)
        self.play(d1.animate.set_color(CIZGI).set_stroke(width=2.5),
                  d2.animate.set_color(TURUNCU).set_stroke(width=5), run_time=0.8)
        self.wait(0.6)
        self.play(d2.animate.set_color(CIZGI).set_stroke(width=2.5), FadeIn(etiketler), run_time=0.8)
        self.wait(2.5)

        # ---- 6 ----
        self.anlat("Üçüncü adımda dört fiyat.\nFiyatı yolun sırası değil, kaç kez yukarı gidildiği belirler.", bekle=0)
        self.play(FadeOut(etiketler), FadeOut(pe), FadeOut(qe), run_time=0.5)
        self.play(FadeIn(ag.duzey(3)), run_time=1.4)
        self.wait(6.5)

        # ---- 7 ----
        f1 = formul("S(n)", "=", "S(0)", r"\,(1+", "u", r")^{i}", r"\,(1+", "d", r")^{n-i}", boy=40)
        f1[0].set_color(MAVI)
        f1[2].set_color(MAVI)
        f1[4].set_color(YESIL)
        f1[7].set_color(KIRMIZI)
        f2 = formul("P", "=", r"\binom{n}{i}", r"\,p^{i}", r"\,(1-p)^{n-i}", boy=40)
        f2[0].set_color(MOR)
        f2[3].set_color(MOR)
        f2[4].set_color(MOR)
        f2b = formul(r"i=0,1,\dots,n", boy=40)
        for f in (f1, f2):
            if f.width > 5.7:
                f.scale_to_fit_width(5.7)
        yigin = VGroup(f1, f2, f2b).arrange(DOWN, buff=0.55).move_to([3.35, 0.15, 0])
        self.anlat("Genel kural: n adımda i kez yukarı çıkan her yol aynı fiyata varır.", bekle=0)
        self.play(ag.animate.scale(0.86).move_to([-3.5, 0.15, 0]), run_time=1.2)
        self.play(FadeIn(f1, shift=LEFT * 0.2), run_time=1.0)
        self.wait(3.5)

        # ---- 8 ----
        self.anlat("Böyle C(n,i) yol vardır; her birinin olasılığı p üzeri i çarpı (1-p) üzeri n-i.", bekle=0)
        self.play(FadeIn(f2, shift=UP * 0.2), run_time=1.2)
        self.play(FadeIn(f2b), Create(kutu(VGroup(f1, f2), TURUNCU, 0.25)), run_time=1.0)
        self.wait(4.5)

        # ---- 9 ----
        self.temizle()
        degerler = binom_degerler(1, 0.1, -0.1, 10)
        olas = binom_olasiliklar(0.5, 10)
        ax = Axes(x_range=[0.2, 2.8, 0.2], y_range=[0, 0.28, 0.05], x_length=10.4, y_length=4.15,
                  tips=False, axis_config={"color": CIZGI, "include_ticks": False}).move_to([-0.2, 0.2, 0])
        barlar = VGroup()
        for x, y in zip(degerler, olas):
            w = abs(ax.c2p(x + 0.03, 0)[0] - ax.c2p(x - 0.03, 0)[0])
            h = ax.c2p(0, y)[1] - ax.c2p(0, 0)[1]
            b = Rectangle(width=w, height=h, color=MAVI, fill_color=MAVI, fill_opacity=0.85, stroke_width=1)
            b.move_to(ax.c2p(x, 0), aligned_edge=DOWN)
            barlar.add(b)
        xe = formul("S(10)", boy=36).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15)
        xe[0].set_color(MAVI)
        xcent = VGroup()
        for v, t in [(0.5, "0{,}5"), (1, "1"), (1.5, "1{,}5"), (2, "2"), (2.5, "2{,}5")]:
            pt = ax.c2p(v, 0)
            xcent.add(Line(pt + DOWN * 0.08, pt + UP * 0.08, color=CIZGI))
            xcent.add(formul(t, boy=28, renk=DIM).next_to(pt, DOWN, buff=0.15))
        ycent = VGroup()
        for v, t in [(0.25, "0{,}25"), (0.10, "0{,}10")]:
            pt = ax.c2p(0.2, v)
            ycent.add(Line(pt + LEFT * 0.1, pt + RIGHT * 0.1, color=CIZGI))
            ycent.add(formul(t, boy=34, renk=DIM).next_to(pt + LEFT * 0.1, LEFT, buff=0.1))
        zirve = formul(r"0{,}246", boy=40, renk=MOR).next_to(barlar[5], UP, buff=0.2)
        self.anlat("On adım sonra fiyatın dağılımı: binom dağılımı. Çan eğrisi şimdiden görünüyor.", bekle=0)
        self.play(FadeIn(ax), FadeIn(xe), FadeIn(xcent), FadeIn(ycent), run_time=1.0)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barlar], lag_ratio=0.15), run_time=2.0)
        self.play(FadeIn(zirve), Indicate(barlar[5], color=TURUNCU), run_time=1.0)
        self.wait(3.5)

from stil import *


def zaman_cizgisi(x0=-3.2, x1=3.2, y=1.0):
    """0 ve 1 noktalı yatay zaman çizgisi; (grup, nokta0, nokta1) döner."""
    cizgi = Line([-4.6, y, 0], [4.6, y, 0], color=CIZGI, stroke_width=4)
    n0 = Dot([x0, y, 0], color=INK, radius=0.12)
    n1 = Dot([x1, y, 0], color=INK, radius=0.12)
    e0 = formul("0", boy=42).next_to(n0, DOWN, buff=0.2)
    e1 = formul("1", boy=42).next_to(n1, DOWN, buff=0.2)
    return VGroup(cizgi, n0, n1, e0, e1), n0, n1


class Bolum4(Bolum):
    NO = 4
    BASLIK = "Forward sözleşmesi"
    HAFTA = "hafta 2"

    def govde(self):
        S0, r, F = 35, 0.08, 39.20
        borc_geri = S0 * (1 + r)          # 37,80
        kar = F - borc_geri               # 1,40

        # ---- 1 ----
        tanim = yazi("forward sözleşmesi (forward contract)", 30, TURUNCU, True).move_to([0, 2.4, 0])
        zg, n0, n1 = zaman_cizgisi()
        et0 = yazi("bugün: F sabitlenir", 26, INK).next_to(n0, UP, buff=0.3)
        et1 = yazi("teslim tarihi (delivery date)", 26, INK).next_to(n1, UP, buff=0.3)
        self.anlat("Forward sözleşmesi: riskli bir varlığı ileride,\nbugün sabitlenen F fiyatından alma ya da satma anlaşması.", bekle=0)
        self.play(FadeIn(tanim, shift=DOWN * 0.2), Create(zg[0]), run_time=1.2)
        self.play(FadeIn(VGroup(*zg[1:])), FadeIn(et0, shift=UP * 0.15), FadeIn(et1, shift=UP * 0.15), run_time=1.0)
        self.wait(4.5)

        # ---- 2 ----
        k1 = yazi("uzun (long): F öder, hisseyi alır", 24, YESIL)
        k2 = yazi("kısa (short): hisseyi verir, F alır", 24, KIRMIZI)
        k1.move_to([-3.3, -0.4, 0])
        k2.move_to([3.3, -0.4, 0])
        c1 = SurroundingRectangle(k1, color=YESIL, buff=0.2, corner_radius=0.08, stroke_width=2)
        c2 = SurroundingRectangle(k2, color=KIRMIZI, buff=0.2, corner_radius=0.08, stroke_width=2)
        self.anlat("Almayı kabul eden uzun pozisyondadır (long forward);\nsatmayı kabul eden kısa pozisyonda (short forward).", bekle=0)
        self.play(LaggedStart(Create(c1), FadeIn(k1), Create(c2), FadeIn(k2), lag_ratio=0.2), run_time=1.6)
        self.wait(5.1)

        # ---- 3 ----
        f1 = formul("S(1)", "-", "F", boy=46)
        f1[0].set_color(MAVI)
        f1.move_to([-3.3, -1.7, 0])
        f2 = formul("F", "-", "S(1)", boy=46)
        f2[2].set_color(MAVI)
        f2.move_to([3.3, -1.7, 0])
        f1.set_color(YESIL)
        f2.set_color(YESIL)
        self.anlat("Uzun taraf S(1) > F ise kazanır; kısa taraf S(1) < F ise.", bekle=0)
        self.play(TransformFromCopy(k1, f1), TransformFromCopy(k2, f2), run_time=1.4)
        self.play(Indicate(f1, color=YESIL), Indicate(f2, color=YESIL), run_time=1.0)
        self.wait(3.1)

        # ---- 4 ----
        self.anlat("Peki F rastgele seçilebilir mi?\nHisse 35 dolar, faiz yüzde 8, forward fiyatı 39,20 olsun.", bekle=0)
        self.temizle(sure=0.6)
        veri = VGroup(
            formul("S(0)", "=", "\\$" + sayi(S0, 0), boy=42),
            formul("r", "=", "8\\%", boy=42),
            formul("F", "=", "\\$" + sayi(F, 2), boy=42),
        )
        veri[0][0].set_color(MAVI)
        veri[1][0].set_color(SARI)
        veri[1][2].set_color(SARI)
        veri.arrange(RIGHT, buff=1.0).move_to([0, 2.3, 0])
        zg2, m0, m1 = zaman_cizgisi(y=1.15)
        self.play(FadeIn(veri, shift=DOWN * 0.15), Create(zg2[0]), run_time=1.2)
        self.play(FadeIn(VGroup(*zg2[1:])), run_time=0.8)
        self.wait(3.7)

        # ---- 5 ----
        def satir(f, ek=None, renk=INK):
            g = VGroup(f)
            if ek is not None:
                g.add(yazi(ek, 26, renk))
            return g.arrange(RIGHT, buff=0.35)

        r1 = satir(formul("+" + sayi(S0, 0), boy=40, renk=SARI), "borç", SARI)
        r2 = satir(formul("-" + sayi(S0, 0), boy=40, renk=MAVI), "hisse alımı", MAVI)
        r3 = VGroup(yazi("kısa forward", 26, KIRMIZI))
        sol = VGroup(r1, r2, r3).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        sol.move_to([-3.5, -0.4, 0])
        sol.align_to(m0, LEFT).shift(LEFT * 0.6)
        cizg = Line(sol.get_corner(DL) + DOWN * 0.12, sol.get_corner(DL) + DOWN * 0.12 + RIGHT * 3.4,
                    color=CIZGI, stroke_width=2)
        top0 = formul("0", boy=42, renk=TURUNCU).next_to(cizg, DOWN, buff=0.2).align_to(sol, LEFT)
        self.anlat("Bugün: 35 dolar borç al, hisseyi al, kısa forward sözleşmesine gir.\nCebinden para çıkmaz.", bekle=0)
        self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.1) for x in (r1, r2, r3)], lag_ratio=0.5), run_time=2.4)
        self.play(Create(cizg), FadeIn(top0), run_time=1.0)
        self.play(Circumscribe(top0, color=TURUNCU), run_time=1.0)
        self.wait(2.2)

        # ---- 6 ----
        s1 = formul("+" + sayi(F, 2), boy=40, renk=KIRMIZI)
        s2 = formul("-" + sayi(S0, 0), "\\cdot", sayi(1 + r, 2), "=", "-" + sayi(borc_geri, 2), boy=38)
        s2[0].set_color(SARI)
        s1.set_color(INK)
        s2.set_color(INK)
        sag = VGroup(s1, s2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        sag.move_to([3.1, -0.3, 0])
        e_s1 = yazi("teslim", 26, KIRMIZI).next_to(s1, RIGHT, buff=0.3)
        e_s2 = yazi("borç + faiz", 26, SARI).next_to(s2, DOWN, buff=0.15).align_to(s2, LEFT)
        self.anlat("Teslim günü: hisseyi 39,20'ye teslim et,\nborcu faiziyle 37,80 olarak öde.", bekle=0)
        self.play(FadeIn(s1, shift=DOWN * 0.1), FadeIn(e_s1), run_time=1.2)
        self.play(FadeIn(s2, shift=DOWN * 0.1), FadeIn(e_s2), run_time=1.4)
        self.wait(3.8)

        # ---- 7 ----
        sonuc = formul(sayi(F, 2), "-", sayi(borc_geri, 2), "=", sayi(kar, 2), boy=40)
        sonuc[4].set_color(YESIL)
        sonuc.move_to([3.2, -2.0, 0])
        sk = kutu(sonuc, TURUNCU)
        arb = yazi("arbitraj", 28, KIRMIZI, True).next_to(sk, LEFT, buff=0.35)
        self.anlat("Kalan 1,40 dolar risksiz kârdır.\nDemek ki bu F fiyatı piyasada yaşayamaz.", bekle=0)
        self.play(FadeIn(sonuc, shift=UP * 0.1), run_time=1.2)
        self.play(Create(sk), FadeIn(arb, shift=RIGHT * 0.15), run_time=1.0)
        self.wait(5.1)

        # ---- 8 ----
        self.anlat("Arbitrajsız forward fiyatı, bugünkü fiyatın faizle büyümüş hâlidir.", bekle=0)
        self.temizle(sure=0.8)
        son = formul("F", "=", "S(0)", "\\,(1 + r)", "=", sayi(S0, 0), "\\cdot", sayi(1 + r, 2), "=",
                     sayi(S0 * (1 + r), 2), boy=54)
        son[2].set_color(MAVI)
        son[3].set_color(SARI)
        son.scale_to_fit_width(12)
        son.move_to([0, 0.15, 0])
        self.play(Write(son), run_time=2.0)
        kk = kutu(son, TURUNCU)
        self.play(Create(kk), run_time=1.0)
        self.wait(4.5)

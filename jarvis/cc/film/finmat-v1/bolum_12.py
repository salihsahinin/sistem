from stil import *


def parca_gecis(a, b, eslesme, kopya=True):
    """a[i] -> b[j] parça eşlemesiyle dönüşüm listesi; eşlenmeyen b parçaları yazılır."""
    anim = []
    hedefler = set()
    for i, j in eslesme:
        kaynak = a[i].copy() if kopya else a[i]
        anim.append(ReplacementTransform(kaynak, b[j]))
        hedefler.add(j)
    for j in range(len(b)):
        if j not in hedefler:
            anim.append(FadeIn(b[j], shift=DOWN * 0.1))
    return anim


def sigdir(m, en=12.4):
    if m.width > en:
        m.scale_to_fit_width(en)
    return m


class Bolum12(Bolum):
    NO = 12
    BASLIK = "Stokastik diferansiyel denklem"
    HAFTA = "hafta 5"

    def govde(self):
        # ---------- 1. küçük adımda oran ----------
        self.anlat("Son adım: fiyatın küçük bir zaman adımındaki değişimini yazalım.", bekle=0)
        f1 = formul(r"\dfrac{S(t+\tau)}{S(t)}", "=", r"e^{k}", r",\qquad", "k", "=",
                    r"m\tau", "+", r"\sigma\,\xi", boy=54)
        f1[0].set_color(MAVI)
        f1[8].set_color(MOR)
        sigdir(f1)
        f1.move_to([0, 0.15, 0])
        self.play(Write(f1[:3]), run_time=1.2)
        self.play(FadeIn(f1[3:], shift=LEFT * 0.2), run_time=1.0)
        self.wait(2.0)

        # ---------- 2. Taylor açılımı ----------
        self.anlat("Küçük x için e üzeri x yaklaşık 1 + x + x kare bölü 2.", bekle=0)
        tay = formul(r"e^{x}", r"\approx", "1", "+", "x", "+", r"\tfrac{1}{2}", r"x^{2}", boy=46)
        tay.move_to([0, 0.15, 0])
        tay_c = SurroundingRectangle(tay, color=DIM, buff=0.2, corner_radius=0.08, stroke_width=1.5)
        self.play(f1.animate.scale(46 / 54).move_to([0, 1.55, 0]),
                  Write(tay), Create(tay_c), run_time=1.4)
        self.wait(1.0)
        ek = formul(r"e^{k}", r"\approx", "1", "+", "k", "+", r"\tfrac{1}{2}", r"k^{2}", boy=46)
        ek.move_to([0, -1.25, 0])
        self.play(*parca_gecis(tay, ek, [(i, i) for i in range(8)]), run_time=1.4)
        self.play(Indicate(ek[7], color=TURUNCU), run_time=0.9)
        self.wait(1.0)

        # ---------- 3. kare terimi ----------
        self.anlat("Kare terimine bakalım. Kilit nokta: ksi kare her zaman tam tau'dur,\nrastgele değildir.", bekle=0)
        self.play(FadeOut(f1), FadeOut(tay), FadeOut(tay_c), run_time=0.6)
        self.play(ek.animate.move_to([0, 1.55, 0]), run_time=0.8)
        k2 = formul(r"k^{2}", "=", r"(m\tau + \sigma\xi)^{2}", "=", r"m^{2}\tau^{2}", "+",
                    r"2m\sigma\,\tau\,\xi", "+", r"\sigma^{2}\xi^{2}", boy=46)
        sigdir(k2)
        k2.move_to([0, 0.15, 0])
        self.play(TransformFromCopy(ek[7], k2[0]), run_time=0.9)
        self.play(FadeIn(k2[1:3], shift=LEFT * 0.2), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(k2[i], shift=DOWN * 0.1) for i in range(3, 9)],
                              lag_ratio=0.15), run_time=1.4)
        xi2 = formul(r"\xi^{2} = \tau", boy=44, renk=TURUNCU)
        xi2.move_to([k2[8].get_center()[0], -1.25, 0])
        self.play(FadeIn(xi2, shift=UP * 0.15), run_time=0.8)
        self.play(Indicate(xi2, color=TURUNCU), run_time=1.0)
        self.wait(1.2)

        # ---------- 4. küçük terimleri at ----------
        self.anlat("Tau'dan hızlı küçülen terimleri atarız; geriye sigma kare tau kalır.", bekle=0)
        self.play(FadeOut(ek), k2.animate.shift(UP * 1.4), xi2.animate.shift(UP * 1.4),
                  run_time=0.8)
        n1 = formul(r"\tau^{2}", boy=34, renk=DIM).move_to([k2[4].get_center()[0], 0.15, 0])
        n2 = formul(r"\tau^{3/2}", boy=34, renk=DIM).move_to([k2[6].get_center()[0], 0.15, 0])
        ciz1 = Line(k2[4].get_corner(DL), k2[4].get_corner(UR), color=KIRMIZI, stroke_width=3)
        ciz2 = Line(k2[6].get_corner(DL), k2[6].get_corner(UR), color=KIRMIZI, stroke_width=3)
        self.play(FadeIn(n1, shift=UP * 0.1), FadeIn(n2, shift=UP * 0.1), run_time=0.8)
        self.play(k2[4].animate.set_opacity(0.35), k2[6].animate.set_opacity(0.35),
                  Create(ciz1), Create(ciz2), run_time=1.0)
        kk = formul(r"k^{2}", r"\approx", r"\sigma^{2}\tau", boy=50)
        kk.move_to([0, -1.25, 0])
        self.play(TransformFromCopy(k2[0], kk[0]), FadeIn(kk[1]),
                  TransformFromCopy(k2[8], kk[2]), run_time=1.3)
        self.play(Circumscribe(kk, color=TURUNCU), run_time=1.0)
        self.wait(1.0)

        # ---------- 5. yerine koy ----------
        self.anlat("Yerine koy: klasik analizde olmayan fazladan bir terim doğar: yarım sigma kare.", bekle=0)
        self.temizle(kk)
        r5a = formul(r"\dfrac{S(t+\tau)}{S(t)}", r"\approx", "1", "+", r"m\tau", "+",
                     r"\sigma\xi", "+", r"\tfrac{1}{2}\sigma^{2}\tau", boy=50)
        r5a[0].set_color(MAVI)
        r5a[6].set_color(MOR)
        r5a[8].set_color(TURUNCU)
        sigdir(r5a)
        r5a.move_to([0, 0.85, 0])
        self.play(FadeIn(r5a[:8], shift=DOWN * 0.1), ReplacementTransform(kk, r5a[8]), run_time=1.3)
        self.wait(0.6)
        r5b = formul("=", "1", "+", r"\big(", "m", "+", r"\tfrac{1}{2}\sigma^{2}", r"\big)\tau",
                     "+", r"\sigma\xi", boy=50)
        r5b[6].set_color(TURUNCU)
        r5b[9].set_color(MOR)
        r5b.move_to([0, -0.55, 0])
        r5b.shift(RIGHT * (r5a[1].get_center()[0] - r5b[0].get_center()[0]))
        self.play(*parca_gecis(r5a, r5b, [(1, 0), (2, 1), (3, 2), (4, 4), (6, 9), (8, 6)]),
                  run_time=1.5)
        self.play(Circumscribe(r5b[6], color=TURUNCU), run_time=1.0)
        self.wait(1.0)

        # ---------- 6. fiyat farkı ----------
        self.anlat("Fiyat farkı olarak yaz; ksi, yürüyüşün artışıdır.", bekle=0)
        self.play(FadeOut(r5a), r5b.animate.move_to([0, 0.85, 0]), run_time=0.8)
        ortak = [r"\big(m+", r"\tfrac{1}{2}\sigma^{2}", r"\big)", r"S(t)"]
        r6 = formul(r"S(t+\tau) - S(t)", r"\approx", *ortak, r"\,\tau", "+", r"\sigma", r"S(t)",
                    r"\,\big(w(t+\tau) - w(t)\big)", boy=44)
        r7 = formul(r"dS(t)", "=", *ortak, r"\,dt", "+", r"\sigma", r"S(t)", r"\,dW(t)", boy=56)
        for f in (r6, r7):
            f[0].set_color(MAVI)
            f[3].set_color(TURUNCU)
            f[5].set_color(MAVI)
            f[9].set_color(MAVI)
            f[10].set_color(MOR)
            sigdir(f)
        r6.move_to([0, -0.55, 0])
        self.play(*parca_gecis(r5b, r6, [(6, 3), (9, 10)]), run_time=1.5)
        self.wait(1.4)

        # ---------- 7. limit ----------
        self.anlat("Limitte tau dt olur, yürüyüşün artışı dW olur.", bekle=0)
        self.play(FadeOut(r5b), run_time=0.5)
        r7.move_to(r6)
        self.play(*parca_gecis(r6, r7, [(i, i) for i in range(11)], kopya=False), run_time=1.6)
        self.play(r7.animate.move_to([0, 0.9, 0]), run_time=0.8)
        k7 = kutu(r7, pay=0.25)
        ad = yazi("stokastik diferansiyel denklem (stochastic differential equation)", 28, TURUNCU)
        sigdir(ad)
        ad.move_to([0, 2.2, 0])
        self.play(Create(k7), FadeIn(ad, shift=DOWN * 0.1), run_time=1.0)
        self.wait(1.5)

        # ---------- 8. terimlerin anlamı ve çözüm ----------
        self.anlat("Birinci terim sürüklenme, ikinci terim rastgele sarsıntı. Çözümü zaten biliyoruz.",
                   bekle=0)
        b1 = Brace(r7[2:7], DOWN, buff=0.5, color=DIM)
        b2 = Brace(r7[8:11], DOWN, buff=0.5, color=DIM)
        e1 = yazi("sürüklenme (drift)", 26, DIM).next_to(b1, DOWN, buff=0.12)
        e2 = yazi("oynaklık × rastgele artış", 26, DIM).next_to(b2, DOWN, buff=0.12)
        self.play(GrowFromCenter(b1), FadeIn(e1), run_time=0.9)
        self.play(GrowFromCenter(b2), FadeIn(e2), run_time=0.9)
        coz = formul(r"S(t)", "=", r"S(0)", r"\,e^{\,mt + \sigma W(t)}", boy=50)
        coz[0].set_color(MAVI)
        coz[2].set_color(MAVI)
        coz.move_to([0, -1.6, 0])
        self.play(Write(coz), run_time=1.3)
        self.wait(2.0)

        # ---------- 9. Black-Scholes'a köprü ----------
        self.anlat("Bu denklem, dersin ikinci yarısındaki Black-Scholes modelinin başlangıç noktasıdır.",
                   bekle=0)
        self.play(Indicate(r7, color=TURUNCU, scale_factor=1.06),
                  Indicate(coz, color=TURUNCU, scale_factor=1.06), run_time=1.5)
        self.play(Circumscribe(VGroup(r7, coz), color=TURUNCU), run_time=1.3)
        self.wait(2.5)

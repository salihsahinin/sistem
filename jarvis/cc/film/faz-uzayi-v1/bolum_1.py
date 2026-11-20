from stil import *


class Bolum1(Bolum):
    NO = 1
    BASLIK = "Durum nedir?"

    def govde(self):
        # ---------- 1. Konum: sarkaç ve açı ----------
        a1 = self.altyazi("Bir sistemin şu anki hali nasıl yazılır?")
        self.wait(2.0)

        mil = np.array([0, 1.9, 0])
        th = 0.6
        sk = sarkac(th, mil=mil)
        duse = DashedLine(mil, mil + np.array([0, -2.4, 0]), color=DIM, stroke_width=2)
        yay = Arc(radius=0.9, start_angle=-PI / 2, angle=th, arc_center=mil, color=CYAN, stroke_width=4)
        ort = -PI / 2 + th / 2
        th_et = formul(r"\theta", 32, CYAN).move_to(mil + 1.25 * np.array([math.cos(ort), math.sin(ort), 0]))
        self.play(Create(duse), FadeIn(sk), run_time=1.0)
        self.play(Create(yay), FadeIn(th_et), run_time=1.0)
        tan1 = yazi("θ: ipin düşeyle yaptığı açı (konum)", 22, CYAN).move_to([0, -1.8, 0])
        self.play(FadeIn(tan1), run_time=0.6)
        self.wait(2.0)
        self.play(FadeOut(a1), FadeOut(VGroup(sk, duse, yay, th_et, tan1)), run_time=0.6)

        # ---------- 2. İki sarkaç, aynı konum, farklı gelecek ----------
        TH0 = 0.8
        milA = np.array([-3.0, 1.9, 0])
        milB = np.array([3.0, 1.9, 0])
        cA = cozum(TH0, 0.0, 4.0)
        cB = cozum(TH0, -1.2, 4.0)
        t = ValueTracker(0.0)

        def indeks(c):
            i = min(int(round(t.get_value() * 60)), len(c) - 1)
            return c[i][1]

        sA = always_redraw(lambda: sarkac(indeks(cA), mil=milA, boy=2.0, renk=GREEN))
        sB = always_redraw(lambda: sarkac(indeks(cB), mil=milB, boy=2.0, renk=RED))
        e1 = formul(r"\theta = %.1f" % TH0, 30, INK).move_to([-3.0, -1.5, 0])
        e2 = formul(r"\theta = %.1f" % TH0, 30, INK).move_to([3.0, -1.5, 0])
        a2 = self.altyazi("İki sarkaç. Fotoğrafta ikisi de aynı konumda.")
        self.play(FadeIn(sA), FadeIn(sB), FadeIn(e1), FadeIn(e2), run_time=1.0)
        self.wait(2.2)
        n1 = yazi("durgun bırakıldı: ω0 = %.0f" % cA[0][2], 18, GREEN).move_to([-3.0, -2.2, 0])
        n2 = yazi("sola itildi: ω0 = %.1f" % cB[0][2], 18, RED).move_to([3.0, -2.2, 0])
        self.play(FadeIn(n1), FadeIn(n2), run_time=0.6)
        self.wait(1.2)
        self.play(t.animate.set_value(4.0), run_time=4.0, rate_func=linear)
        a2 = self.altyazi("Konum aynı, gelecek farklı. Konum tek başına yetmez.", eski=a2)
        self.wait(2.0)
        sA.clear_updaters()
        sB.clear_updaters()
        self.play(FadeOut(a2), FadeOut(VGroup(sA, sB, e1, e2, n1, n2)), run_time=0.6)

        # ---------- 3. Hız ----------
        a3 = self.altyazi("Konumun yanına ikinci bir bilgi gerekir: hız.")
        mil3 = np.array([-3.6, 1.7, 0])
        th3 = 0.8
        sk3 = sarkac(th3, mil=mil3, boy=2.0)
        uc = mil3 + 2.0 * np.array([math.sin(th3), -math.cos(th3), 0])
        teget = np.array([math.cos(th3), math.sin(th3), 0])
        ok = Arrow(uc, uc + 0.9 * teget, buff=0, color=CYAN, stroke_width=5, max_tip_length_to_length_ratio=0.3)
        self.play(FadeIn(sk3), run_time=0.8)
        self.play(GrowArrow(ok), run_time=0.6)
        f3 = formul(r"\omega = \dfrac{d\theta}{dt}", 44, CYAN).move_to([2.2, 0.9, 0])
        tan3 = yazi("ω: açının değişme hızı (hız)", 22, CYAN).move_to([2.2, -0.3, 0])
        self.play(Write(f3), run_time=1.2)
        self.play(FadeIn(tan3), run_time=0.6)
        self.wait(2.4)
        self.play(FadeOut(a3), FadeOut(VGroup(sk3, ok, f3, tan3)), run_time=0.6)

        # ---------- 4. Durum tanımı ----------
        d1 = yazi("Durum: geleceği belirlemek için", 26, INK, True)
        d2 = yazi("gereken en az bilgi.", 26, INK, True)
        dm = VGroup(d1, d2).arrange(DOWN, buff=0.15).move_to([0, 1.3, 0])
        kutu = SurroundingRectangle(dm, color=AMBER, buff=0.3, corner_radius=0.1, stroke_width=3)
        self.play(FadeIn(dm), Create(kutu), run_time=1.2)
        self.wait(2.0)
        s1 = yazi("Sarkaç için durum =", 24, INK)
        s2 = formul(r"(\theta,\ \omega)", 44, CYAN)
        s3 = yazi("iki sayı", 24, AMBER)
        sat = VGroup(s1, s2, s3).arrange(RIGHT, buff=0.35).move_to([0, -0.6, 0])
        self.play(FadeIn(s1), run_time=0.6)
        self.play(Write(s2), run_time=0.8)
        self.play(FadeIn(s3), run_time=0.6)
        self.wait(2.4)
        self.play(FadeOut(VGroup(dm, kutu, sat)), run_time=0.6)

        # ---------- 5. Faz düzlemi: iki nokta ----------
        a5 = self.altyazi("İki sayı, düzlemde bir nokta eder.")
        ek, et = faz_eksen()
        grup_ek = VGroup(ek, et).shift(LEFT * 1.8 + UP * 0.1)
        kon = yazi("konum", 15, DIM).next_to(et[0], DOWN, buff=0.05)
        hiz = yazi("hız", 15, DIM).next_to(et[1], RIGHT, buff=0.08)
        self.play(Create(ek), FadeIn(et), FadeIn(kon), FadeIn(hiz), run_time=1.5)
        self.wait(2.0)
        dA = Dot(ek.c2p(TH0, 0.0), radius=0.11, color=GREEN)
        dB = Dot(ek.c2p(TH0, -1.2), radius=0.11, color=RED)
        gA = DashedLine(ek.c2p(TH0, 0.0), ek.c2p(TH0, -1.2), color=DIM, stroke_width=2)
        lA = formul(r"(%.1f,\ %.0f)" % (TH0, cA[0][2]), 30, GREEN).next_to(dA, UP, buff=0.18)
        lB = formul(r"(%.1f,\ %.1f)" % (TH0, cB[0][2]), 30, RED).next_to(dB, RIGHT, buff=0.2)
        self.play(FadeIn(dA, scale=2), FadeIn(lA), run_time=0.8)
        self.wait(1.0)
        self.play(Create(gA), FadeIn(dB, scale=2), FadeIn(lB), run_time=1.0)
        a5 = self.altyazi("Aynı konum, ama iki ayrı nokta.", eski=a5)
        self.wait(2.0)

        # ---------- 6. Faz uzayı tanımı ----------
        f1 = yazi("Faz uzayı:", 26, AMBER, True)
        f2 = yazi("sistemin olabileceği", 22, INK)
        f3t = yazi("tüm durumların kümesi.", 22, INK)
        f4 = yazi("Her nokta bir durum.", 22, CYAN)
        fg = VGroup(f1, f2, f3t, f4).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([4.3, 0.2, 0])
        fk = SurroundingRectangle(fg, color=AMBER, buff=0.25, corner_radius=0.1, stroke_width=3)
        self.play(FadeIn(fg), Create(fk), run_time=1.2)
        self.wait(3.0)

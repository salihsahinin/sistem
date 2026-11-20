from stil import *


class Bolum3(Bolum):
    NO = 3
    BASLIK = "Kural: her noktada bir ok"

    def alt(self, metin, eski=None, renk=INK):
        """altyazi ile aynı, ama uzun cümleyi güvenli alana sığdırır."""
        yeni = yazi(metin, 20, renk)
        if yeni.width > 12.4:
            yeni.scale_to_fit_width(12.4)
        yeni.move_to([0, -3.0, 0])
        if eski is None:
            self.play(FadeIn(yeni), run_time=0.4)
        else:
            self.play(FadeOut(eski), FadeIn(yeni), run_time=0.4)
        return yeni

    def govde(self):
        # ---------- 1. Hareket kuralı ----------
        kural = formul(r"\theta' = \omega, \qquad \omega' = -\sin\theta", 46).move_to([0, 0.9, 0])
        self.play(Write(kural), run_time=1.6)
        self.wait(0.8)
        m1 = yazi("Üstteki çizgi (') zamana göre değişim hızı demektir.", 20).move_to([0, -0.2, 0])
        self.play(FadeIn(m1), run_time=0.5)
        self.wait(1.8)
        m2 = yazi("Kural, durumu verince değişimi verir.", 22, CYAN).move_to([0, -1.0, 0])
        self.play(FadeIn(m2), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(m1), FadeOut(m2),
                  kural.animate.scale(0.5).move_to([4.9, 3.0, 0]), run_time=1.0)

        # ---------- 2. Faz düzlemi ve tek örnek ok ----------
        ek, et = faz_eksen((-7, 7, 1), (-3, 3, 1), gen=11.5, yuk=4.2)
        VGroup(ek, et).shift(UP * 0.15)
        pt = lambda th, om: ek.c2p(th, om)
        etk = VGroup()
        for v, tex in [(-math.pi, r"-\pi"), (0, "0"), (math.pi, r"\pi")]:
            e = formul(tex, 24, DIM).next_to(pt(v, 0), DOWN, buff=0.12)
            e.set_z_index(5)
            etk.add(e)
        self.play(Create(ek), FadeIn(et), FadeIn(etk), run_time=1.5)
        a = self.alt("Her durum bu düzlemde bir nokta: konum yatay, hız düşey.")
        self.wait(1.6)

        th0, om0 = 1.0, 0.5
        d = turev((th0, om0))
        nokta = Dot(pt(th0, om0), radius=0.09, color=AMBER).set_z_index(6)
        ok0 = Arrow(pt(th0, om0), pt(th0 + d[0], om0 + d[1]), buff=0, color=AMBER,
                    stroke_width=5, max_tip_length_to_length_ratio=0.3).set_z_index(6)
        a = self.alt("Örnek bir durum seç ve kuralı bu duruma uygula.", a)
        self.play(FadeIn(nokta, scale=2), run_time=0.6)
        self.wait(1.0)
        hesap1 = formul(r"(\theta,\omega)=(%g,\ %g)" % (th0, om0), 28, AMBER)
        hesap2 = formul(r"(\theta',\omega')=(\omega,\,-\sin\theta)=(%.1f,\ %.2f)" % (d[0], d[1]), 26, INK)
        hesap = VGroup(hesap1, hesap2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.5, 1.65, 0])
        self.play(FadeIn(hesap1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeIn(hesap2), GrowArrow(ok0), run_time=1.2)
        self.wait(2.2)

        # ---------- 3. Ok ızgarası ----------
        sx = 11.5 / 14
        sy = 4.2 / 6
        oklar = VGroup()
        for th in np.arange(-6, 6.01, 1.0):
            for om in np.arange(-2.5, 2.51, 0.5):
                v = turev((th, om))
                hiz = float(np.hypot(*v))
                ekr = np.array([v[0] * sx, v[1] * sy, 0.0])
                n = np.hypot(ekr[0], ekr[1])
                if n < 1e-9:
                    continue
                p = pt(th, om)
                renk = interpolate_color(ManimColor(DIM), ManimColor(AMBER), min(hiz / 2.4, 1.0))
                oklar.add(Arrow(p, p + ekr / n * 0.34, buff=0, color=renk, stroke_width=2.5,
                                max_tip_length_to_length_ratio=0.4, max_stroke_width_to_length_ratio=12))
        oklar.set_z_index(1)
        self.play(FadeOut(hesap), FadeOut(kural), run_time=0.6)
        a = self.alt("Aynı hesabı her noktada yap: her noktaya bir ok.", a)
        self.play(LaggedStart(*[FadeIn(o) for o in oklar], lag_ratio=0.01), run_time=2.0)
        self.wait(0.6)
        a = self.alt("Vektör alanı: her duruma bir ok, yani bir sonraki adımın yönü.", a, AMBER)
        self.wait(2.5)

        # ---------- 4. Okları izleyen yörünge ----------
        self.play(FadeOut(nokta), FadeOut(ok0), run_time=0.5)
        T = 9.2
        sol = cozum(2.2, 0.0, T)
        P = np.array([pt(r[1], r[2]) for r in sol])
        iz_say = ValueTracker(0)

        def idx():
            return min(int(iz_say.get_value()), len(P) - 1)

        iz = always_redraw(lambda: VMobject().set_points_as_corners(P[: max(2, idx() + 1)])
                           .set_stroke(AMBER, 3.5).set_z_index(3))
        nk = always_redraw(lambda: Dot(P[idx()], radius=0.1, color=AMBER).set_z_index(6))

        def bas():
            i = idx()
            r = sol[i]
            v = turev((r[1], r[2]))
            e = np.array([v[0] * sx, v[1] * sy, 0.0])
            return Arrow(P[i], P[i] + e / max(np.hypot(e[0], e[1]), 1e-9) * 0.6, buff=0, color=INK,
                         stroke_width=4, max_tip_length_to_length_ratio=0.4).set_z_index(6)

        yon = always_redraw(bas)
        a = self.alt("Bir nokta bırak: örnek başlangıç (2.2, 0).", a)
        self.add(iz, nk, yon)
        self.wait(1.2)
        a = self.alt("Yörünge, okları izleyen yoldur.", a, AMBER)
        self.play(iz_say.animate.set_value(len(P) - 1), run_time=5.5, rate_func=linear)
        self.wait(1.5)
        self.play(FadeOut(yon), run_time=0.4)

        # ---------- 5. Yörüngeler kesişmez ----------
        a = self.alt("Kural: iki yörünge kesişmez.", a, CYAN)
        self.wait(2.0)
        sol2 = cozum(1.4, 0.0, 6.6)
        iz2 = VMobject().set_points_as_corners(np.array([pt(r[1], r[2]) for r in sol2]))
        iz2.set_stroke(GREEN, 3.5).set_z_index(3)
        self.play(Create(iz2), run_time=2.0, rate_func=linear)
        self.wait(0.8)
        a = self.alt("Bir noktadan tek ok çıkar. Tek ok, tek gelecek demektir.", a)
        self.wait(3.0)

        # ---------- 6. Faz portresi ----------
        iz.clear_updaters()
        nk.clear_updaters()
        self.play(oklar.animate.set_opacity(0.12), FadeOut(iz), FadeOut(nk), FadeOut(iz2), run_time=1.2)

        kapali = VGroup()
        for a0, kay in [(0.5, 0), (1.0, 0), (1.5, 0), (2.0, 0), (2.5, 0), (2.9, 0),
                        (0.4, 2 * math.pi), (0.7, 2 * math.pi), (0.4, -2 * math.pi), (0.7, -2 * math.pi)]:
            s = np.linspace(0, 2 * math.pi, 400)
            th = a0 * np.cos(s)
            om = np.sign(np.sin(s)) * np.sqrt(np.maximum(0, 2 * (np.cos(th) - math.cos(a0))))
            m = VMobject().set_points_as_corners(np.array([pt(x + kay, y) for x, y in zip(th, om)]))
            m.set_stroke(GREEN, 3)
            kapali.add(m)
        ayirici = VGroup(
            ek.plot(lambda x: 2 * math.cos(x / 2), x_range=[-7, 7, 0.05], color=RED, stroke_width=5),
            ek.plot(lambda x: -2 * math.cos(x / 2), x_range=[-7, 7, 0.05], color=RED, stroke_width=5))
        acik = VGroup()
        for E in [1.4, 2.0, 3.0]:
            for isr in (1, -1):
                acik.add(ek.plot(lambda x, E=E, isr=isr: isr * math.sqrt(2 * (E + math.cos(x))),
                                 x_range=[-7, 7, 0.05], color=CYAN, stroke_width=3))
        e1 = yazi("kapalı eğriler (E < 1): salınım", 15, GREEN)
        e2 = yazi("ayırıcı eğri (separatrix)", 15, RED)
        e3 = yazi("açık eğriler (E > 1): tam tur", 15, CYAN)
        lej = VGroup(e1, e2, e3).arrange(RIGHT, buff=0.5).move_to([0, 2.75, 0])
        if lej.width > 12.4:
            lej.scale_to_fit_width(12.4)
        lej.move_to([0, 2.75, 0])

        a = self.alt("Çok sayıda yörünge çizince üç aile görünür.", a)
        self.wait(1.2)
        self.play(LaggedStart(*[Create(m) for m in kapali], lag_ratio=0.15), FadeIn(e1), run_time=3.0)
        self.wait(1.5)
        self.play(*[Create(m) for m in ayirici], FadeIn(e2), run_time=2.0)
        self.wait(1.5)
        self.play(LaggedStart(*[Create(m) for m in acik], lag_ratio=0.15), FadeIn(e3), run_time=3.0)
        self.wait(2.0)

        # ---------- 7. Sabit noktalar ----------
        portre = VGroup(kapali, ayirici, acik)
        a = self.alt("Sabit nokta: okun sıfır olduğu durum.", a, AMBER)
        self.play(portre.animate.set_stroke(opacity=0.25), run_time=0.8)
        d0 = Dot(pt(0, 0), radius=0.1, color=AMBER).set_z_index(7)
        d1 = Dot(pt(math.pi, 0), radius=0.1, color=AMBER).set_z_index(7)
        d2 = Dot(pt(-math.pi, 0), radius=0.1, color=AMBER).set_z_index(7)
        self.play(FadeIn(d0, scale=2), FadeIn(d1, scale=2), FadeIn(d2, scale=2), run_time=0.8)
        self.wait(1.0)

        def kutu(satirlar, renk=INK):
            t = VGroup(*[yazi(s, 15, renk) for s in satirlar]).arrange(DOWN, buff=0.08)
            r = BackgroundRectangle(t, color=BG, fill_opacity=0.9, buff=0.1)
            g = VGroup(r, t)
            g.set_z_index(8)
            return g

        l0 = kutu(["denge: sarkaç aşağıda", "durur (kararlı)"]).next_to(d0, DOWN, buff=0.25)
        l1 = kutu(["tepe: sarkaç yukarıda", "dengede (kararsız)"]).next_to(d1, UP, buff=0.25)
        l2 = kutu(["tepe: sarkaç yukarıda", "dengede (kararsız)"]).next_to(d2, UP, buff=0.25)
        self.play(FadeIn(l0), run_time=0.6)
        self.wait(2.2)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.6)
        self.wait(2.4)

        # ---------- 8. Faz portresi tanımı ----------
        self.play(FadeOut(l0), FadeOut(l1), FadeOut(l2), portre.animate.set_stroke(opacity=1.0), run_time=1.0)
        a = self.alt("Faz portresi: bütün yörüngelerin tek resimde görünümü.", a, AMBER)
        self.wait(4.0)

from stil import *


def sigdir(m, maks=12.4):
    """Genişlik güvenli alanı aşarsa küçült."""
    if m.width > maks:
        m.scale_to_fit_width(maks)
    return m


class Bolum2(Bolum):
    NO = 2
    BASLIK = "Yörünge: durum zamanla hareket eder"

    def govde(self):
        MIL = np.array([-3.8, 1.6, 0.0])
        BOY = 2.0
        MERKEZ = np.array([2.8, -0.2, 0.0])

        # ---- hesap: denklemden ----
        SURE = 13.5
        sol = cozum(1.0, 0.0, SURE)
        ts, ths, oms = sol[:, 0], sol[:, 1], sol[:, 2]

        def th_t(t):
            return float(np.interp(t, ts, ths))

        def om_t(t):
            return float(np.interp(t, ts, oms))

        # ---- sahne: eksenler ----
        ek, et = faz_eksen()
        faz = VGroup(ek, et).move_to(MERKEZ + np.array([0.0, 0.0, 0.0]))
        # eksen merkezi ile grup merkezi farklı olabilir: eksenin orijinini MERKEZ'e oturt
        faz.shift(MERKEZ - ek.c2p(0, 0))

        def p(th, om):
            return ek.c2p(th, om)

        hatirlat = yazi("Önceki bölüm: durum = (θ, ω). Yatay eksen konum θ, düşey eksen hız ω.",
                        16, DIM).move_to([0, 2.8, 0])
        sigdir(hatirlat)

        zaman = ValueTracker(0.0)
        sark = always_redraw(lambda: sarkac(th_t(zaman.get_value()), mil=MIL, boy=BOY))
        nokta = always_redraw(lambda: Dot(p(th_t(zaman.get_value()), om_t(zaman.get_value())),
                                           radius=0.1, color=RED))

        def iz_yap():
            n = int(round(zaman.get_value() * 60)) + 1
            n = max(2, min(n, len(ts)))
            m = VMobject(color=CYAN, stroke_width=3)
            m.set_points_as_corners([p(a, b) for a, b in zip(ths[:n:2], oms[:n:2])] + [p(ths[n - 1], oms[n - 1])])
            return m

        iz = always_redraw(iz_yap)

        self.play(FadeIn(faz), FadeIn(hatirlat), run_time=0.8)
        self.add(sark, iz, nokta)

        # ---- 1-2: tek zaman değişkeni, iki yüzey ----
        a1 = self.altyazi("Sarkaç sallanırken durumu değişir.")
        self.wait(1.0)
        self.play(zaman.animate(rate_func=linear, run_time=3.2).set_value(4.5))
        a2 = yazi("Sağdaki nokta her an sarkacın durumunu gösterir.", 20, INK).move_to([0, -3.0, 0])
        self.play(
            AnimationGroup(
                zaman.animate(rate_func=linear, run_time=9.0 / 1.4).set_value(SURE),
                Succession(FadeOut(a1, run_time=0.4), FadeIn(a2, run_time=0.4)),
            )
        )
        self.wait(1.0)
        iz.clear_updaters()
        sark.clear_updaters()
        nokta.clear_updaters()

        # ---- 3: iki özel an ----
        i_dip = int(np.argmax(ths <= 0.0))
        uc_nokta = p(1.0, 0.0)
        dip_nokta = p(float(ths[i_dip]), float(oms[i_dip]))
        m_uc = Dot(uc_nokta, radius=0.1, color=AMBER)
        m_dip = Dot(dip_nokta, radius=0.1, color=AMBER)

        t_uc = yazi("uçta hız sıfır", 19, AMBER).move_to([5.0, 0.75, 0])
        ok_uc = Arrow(t_uc.get_bottom(), uc_nokta, buff=0.12, color=AMBER, stroke_width=3,
                      max_tip_length_to_length_ratio=0.2)
        t_dip = yazi("dipte hız en büyük", 19, AMBER).move_to([2.8, -1.75, 0])
        ok_dip = Arrow(t_dip.get_top(), dip_nokta, buff=0.12, color=AMBER, stroke_width=3,
                       max_tip_length_to_length_ratio=0.2)

        self.play(FadeIn(m_uc), FadeIn(t_uc), GrowArrow(ok_uc), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(m_dip), FadeIn(t_dip), GrowArrow(ok_dip), run_time=0.8)
        self.wait(2.0)

        # ---- 4: tanım kutusu ----
        t1 = yazi("Yörünge:", 20, AMBER, True)
        t2 = yazi("durum noktasının zaman", 18, INK)
        t3 = yazi("içinde çizdiği eğri.", 18, INK)
        blok = VGroup(t1, t2, t3).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        kutu = RoundedRectangle(corner_radius=0.12, width=blok.width + 0.5, height=blok.height + 0.4,
                                color=AMBER, stroke_width=2, fill_color=PANEL, fill_opacity=0.9)
        tanim = VGroup(kutu, blok)
        blok.move_to(kutu)
        tanim.move_to([-3.6, -1.6, 0])
        self.play(FadeIn(tanim), run_time=0.6)
        self.wait(2.8)

        # ---- 5: eğri kapanıyor ----
        a3 = self.altyazi("Eğri kapanıyor. Kapalı eğri, kendini tekrar eden hareket demektir.", eski=a2)
        parla = iz.copy().set_color(WHITE).set_stroke(width=6)
        self.play(ShowPassingFlash(parla, time_width=0.7), run_time=1.8)
        self.wait(2.2)

        # ---- 6: yön ----
        om_ust = float(oms[i_dip]) * -1.0
        y_ust = p(0, om_ust)
        y_alt = p(0, -om_ust)
        ok_ust = Arrow(y_ust + LEFT * 0.5 + UP * 0.15, y_ust + RIGHT * 0.5 + UP * 0.15, buff=0, color=GREEN,
                       stroke_width=5, max_tip_length_to_length_ratio=0.4)
        ok_alt = Arrow(y_alt + RIGHT * 0.5 + DOWN * 0.15, y_alt + LEFT * 0.5 + DOWN * 0.15, buff=0, color=GREEN,
                       stroke_width=5, max_tip_length_to_length_ratio=0.4)
        a4 = yazi("Üst yarıda ω pozitif, yani θ artar: nokta sağa gider.", 20, INK).move_to([0, -3.0, 0])
        self.play(GrowArrow(ok_ust), GrowArrow(ok_alt), FadeOut(a3), FadeIn(a4), run_time=1.0)
        self.wait(3.5)

        # ---- 7: dört genlik, enerji ----
        eski = [sark, nokta, iz, m_uc, m_dip, t_uc, ok_uc, t_dip, ok_dip, tanim, ok_ust, ok_alt, hatirlat]
        self.play(*[FadeOut(m) for m in eski], run_time=0.8)

        def kapali(th0):
            """E = omega^2/2 - cos(theta) sabit: omega = ±sqrt(2(cos theta - cos th0))."""
            s_ust = np.linspace(0, np.pi, 80)
            s_alt = np.linspace(np.pi, 2 * np.pi, 80)
            pts = []
            for s in s_ust:
                th = th0 * math.cos(s)
                pts.append(p(th, -math.sqrt(max(0.0, 2 * (math.cos(th) - math.cos(th0))))))
            for s in s_alt:
                th = th0 * math.cos(s)
                pts.append(p(th, math.sqrt(max(0.0, 2 * (math.cos(th) - math.cos(th0))))))
            m = VMobject(stroke_width=4)
            m.set_points_as_corners(pts + [pts[0]])
            return m

        genlikler = [0.5, 1.0, 1.5, 2.0]
        renkler = [GREEN, CYAN, AMBER, RED]

        baslik = yazi("Başlangıçta açı θ, hız ω = 0:", 18, DIM).move_to([-6.3, 2.3, 0], aligned_edge=LEFT)
        self.play(FadeIn(baslik), run_time=0.5)
        a5 = self.altyazi("Daha büyük salınım, daha dıştaki eğri.", eski=a4)
        for k, (g, r) in enumerate(zip(genlikler, renkler)):
            egri = kapali(g).set_color(r)
            cizgi = Line(LEFT * 0.4, RIGHT * 0.4, color=r, stroke_width=5)
            etik = yazi("θ = %.1f" % g, 19, r)
            satir = VGroup(cizgi, etik).arrange(RIGHT, buff=0.25)
            satir.move_to([-5.3, 1.65 - 0.5 * k, 0], aligned_edge=LEFT)
            self.play(Create(egri), FadeIn(satir), run_time=1.0)
        self.wait(1.8)

        fe = formul(r"E = \frac{\omega^2}{2} - \cos\theta", 34, INK).move_to([-3.8, -0.75, 0])
        self.play(FadeIn(fe), run_time=0.6)
        c1 = yazi("Her eğri üzerinde", 19, INK)
        c2 = yazi("E sabittir (enerji).", 19, AMBER, True)
        cc = VGroup(c1, c2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-3.8, -1.75, 0])
        self.play(FadeIn(cc), run_time=0.6)
        self.wait(3.5)

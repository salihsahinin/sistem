from stil import *


class Bolum1(Bolum):
    NO = 1
    BASLIK = "Piyasa ve model"
    HAFTA = "hafta 1"

    def okuma(self, metin):
        """Cümlenin okuma süresini (anlat ile aynı formül) döndürür."""
        return max(2.4, len(metin.replace("\n", " ")) / 15.0)

    def govde(self):
        # ---- 1 ----
        c1 = "Bu filmde tek bir soruyu izleyeceğiz: belirsiz bir geleceğe bugün nasıl fiyat biçilir?"
        self.anlat(c1, bekle=0)
        merkez = np.array([-3.0, 0.2, 0.0])
        nokta = Dot(merkez, color=MAVI, radius=0.1)
        deger = formul("100", boy=36, renk=MAVI).next_to(nokta, LEFT, buff=0.25)
        self.play(FadeIn(nokta, scale=0.5), Write(deger), run_time=1.0)
        rng = np.random.RandomState(7)
        yollar = VGroup()
        for _ in range(6):
            pts = [merkez]
            y = merkez[1]
            for k in range(1, 9):
                y += rng.normal(0, 0.28)
                y = float(np.clip(y, -1.9, 2.3))
                pts.append(np.array([merkez[0] + k * 0.75, y, 0.0]))
            yollar.add(VMobject(stroke_color=MAVI, stroke_width=2.5, stroke_opacity=0.5)
                       .set_points_as_corners(pts))
        self.play(LaggedStart(*[Create(p) for p in yollar], lag_ratio=0.15), run_time=2.0)
        self.wait(max(0.5, self.okuma(c1) - 3.0 + 2.5))

        # ---- 2 ----
        c2 = "Piyasada iki tür menkul kıymet (security) vardır."
        self.anlat(c2, bekle=0)
        self.play(FadeOut(yollar), FadeOut(nokta), FadeOut(deger), run_time=0.8)
        ust = yazi("menkul kıymet (security)", 28, INK, True).move_to([0, 2.2, 0])
        ok_sol = Arrow([-0.6, 1.9, 0], [-3.0, 1.2, 0], color=SARI, buff=0.05, stroke_width=4)
        ok_sag = Arrow([0.6, 1.9, 0], [3.0, 1.2, 0], color=MAVI, buff=0.05, stroke_width=4)
        self.play(FadeIn(ust, shift=DOWN * 0.2), run_time=0.8)
        self.play(GrowArrow(ok_sol), GrowArrow(ok_sag), run_time=1.0)
        self.wait(max(0.5, self.okuma(c2) - 2.6 + 2.0))

        # ---- 3 ----
        c3 = "Risksiz olanın yarınki değeri bugünden bellidir: banka mevduatı, tahvil (bond)."
        self.anlat(c3, bekle=0)
        et_sol = yazi("risksiz (risk-free)", 26, SARI, True).move_to([-3.2, 0.85, 0])
        f_sol = formul("A(0)", r"\to", "A(1)", boy=40)
        f_sol[0].set_color(SARI)
        f_sol[2].set_color(SARI)
        f_sol.move_to([-3.2, -0.05, 0])
        alt_sol = yazi("mevduat · tahvil", 22, DIM).move_to([-3.2, -0.85, 0])
        self.play(FadeIn(et_sol, shift=DOWN * 0.15), run_time=0.8)
        self.play(Write(f_sol), run_time=1.2)
        self.play(FadeIn(alt_sol), run_time=0.6)
        self.wait(max(0.5, self.okuma(c3) - 3.0 + 2.0))

        # ---- 4 ----
        c4 = "Riskli olanın yarınki değeri belli değildir: hisse senedi (stock), döviz, altın, emtia."
        self.anlat(c4, bekle=0)
        et_sag = yazi("riskli (risky)", 26, MAVI, True).move_to([3.2, 0.85, 0])
        s0 = formul("S(0)", boy=40).set_color(MAVI).move_to([2.5, -0.05, 0])
        ok_u = Arrow(s0.get_right() + RIGHT * 0.1, [4.4, 0.45, 0], color=YESIL, buff=0, stroke_width=4)
        ok_d = Arrow(s0.get_right() + RIGHT * 0.1, [4.4, -0.55, 0], color=KIRMIZI, buff=0, stroke_width=4)
        alt_sag = yazi("hisse · döviz · altın · emtia", 22, DIM).move_to([3.2, -0.85, 0])
        self.play(FadeIn(et_sag, shift=DOWN * 0.15), run_time=0.8)
        self.play(Write(s0), run_time=0.8)
        self.play(GrowArrow(ok_u), GrowArrow(ok_d), run_time=1.0)
        self.play(FadeIn(alt_sag), run_time=0.6)
        self.wait(max(0.5, self.okuma(c4) - 3.2 + 2.0))

        # ---- 5 ----
        c5 = "Gerçek dünya karmaşık. Matematik modeli kurmak için altı sadeleştirme kabul ederiz."
        self.anlat(c5, bekle=0)
        self.temizle(sure=0.8)
        maddeler = [
            ("rastgelelik", "randomness"),
            ("fiyatlar pozitif", "positivity"),
            ("bölünebilirlik, likidite, açığa satış", "divisibility, liquidity, short selling"),
            ("ödeme gücü", "solvency"),
            ("kesikli fiyat birimi", "discrete unit prices"),
            ("arbitraj yok", "no-arbitrage"),
        ]
        ogeler = []
        for i, (tr, en) in enumerate(maddeler):
            no = VGroup(Circle(radius=0.27, color=CIZGI, stroke_width=2.5),
                        yazi(str(i + 1), 22, INK, True))
            metin = VGroup(yazi(tr, 22, INK, True), yazi("(%s)" % en, 20, DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            if metin.width > 5.4:
                metin.scale_to_fit_width(5.4)
            g = VGroup(no, metin).arrange(RIGHT, buff=0.3)
            sutun, satir = divmod(i, 3)
            g.move_to([0, 1.55 - satir * 1.45, 0]).align_to([-6.3 + sutun * 6.4, 0, 0], LEFT)
            ogeler.append(g)
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.3) for g in ogeler], lag_ratio=0.15), run_time=2.5)
        self.wait(max(0.5, self.okuma(c5) - 2.5 + 2.0))

        # ---- 6 ----
        c6 = "Altıncısı dersin belkemiği: sıfır sermayeyle, risksiz kâr yoktur. Buna arbitraj yok ilkesi denir."
        self.anlat(c6, bekle=0)
        cerceve = kutu(ogeler[5], pay=0.2)
        self.play(*[g.animate.set_opacity(0.2) for g in ogeler[:5]], Create(cerceve), run_time=1.5)
        self.play(Indicate(ogeler[5], color=TURUNCU, scale_factor=1.05), run_time=1.0)
        self.wait(max(1.0, self.okuma(c6) - 2.5 + 1.0))

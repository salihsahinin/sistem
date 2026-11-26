from stil import *


class Bolum6(Bolum):
    NO = 6
    BASLIK = "Getiri ve logaritmik getiri"
    HAFTA = "hafta 2-3"

    # ---- yardımcılar: cümle ekrandayken animasyon oynat, kalan okuma süresini tamamla ----
    def basla(self, metin):
        self.anlat(metin, bekle=0)
        self._t0 = self.time
        self._need = max(2.4, len(metin.replace("\n", " ")) / 15.0)

    def bitir(self, ek=0.0):
        kalan = self._need - (self.time - self._t0)
        self.wait(max(kalan, 0) + ek)

    def govde(self):
        S = [100, 110, 99]
        K1 = S[1] / S[0] - 1          # 0,10
        K2 = S[2] / S[1] - 1          # -0,10
        carp1, carp2 = 1 + K1, 1 + K2  # 1,10 ve 0,90
        K02 = S[2] / S[0] - 1          # -0,01
        k1, k2, k02 = log(carp1), log(carp2), log(S[2] / S[0])

        # ---------------- 1 ----------------
        self.basla("Çok adımlı dünyaya geçelim. Hissenin n anından m anına getirisi K(n,m) ile gösterilir.")
        xs = [-4.0, 0.0, 4.0]
        ys = [(s - 100) * 0.14 - 1.0 for s in S]
        pts = [np.array([x, y, 0.0]) for x, y in zip(xs, ys)]
        eksen = Arrow(np.array([-5.6, -1.9, 0]), np.array([5.6, -1.9, 0]), buff=0, color=CIZGI,
                      stroke_width=2.5, max_tip_length_to_length_ratio=0.05)
        ez = yazi("zaman", 22, DIM).next_to(eksen, DOWN, buff=0.08).align_to(eksen, RIGHT)
        noktalar = VGroup(*[Dot(p, radius=0.11, color=MAVI) for p in pts])
        cizgi = VGroup(Line(pts[0], pts[1], color=MAVI, stroke_width=3),
                       Line(pts[1], pts[2], color=MAVI, stroke_width=3))
        etik = VGroup(*[formul("S(%d)=%d" % (i, s), boy=38, renk=MAVI).next_to(pts[i], UP, buff=0.2)
                        for i, s in enumerate(S)])
        etik[2].next_to(pts[2], DOWN, buff=0.2)
        etik[0].next_to(pts[0], LEFT, buff=0.2).shift(UP * 0.25)
        self.play(Create(eksen), FadeIn(ez), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(n, scale=0.6) for n in noktalar], lag_ratio=0.2),
                  LaggedStart(*[Create(c) for c in cizgi], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(e) for e in etik], lag_ratio=0.2), run_time=1.6)
        f1 = formul(r"K(n,m)", "=", r"\dfrac{S(m) - S(n)}{S(n)}", tex_to_color_map={"S": MAVI}, boy=46).move_to([-1.6, 2.0, 0])
        t1 = yazi("getiri (rate of return)", 26, TURUNCU).move_to([4.2, 2.0, 0])
        self.play(Write(f1), FadeIn(t1), run_time=1.5)
        self.bitir(1.0)

        # ---------------- 2 ----------------
        self.basla("Tek adımlık getiri K(n) ile yazılır. Fiyat her adımda 1 + K ile çarpılır.")
        f2 = formul(r"S(n)", "=", r"S(n-1)", r"\,(1 + K(n))", tex_to_color_map={"S": MAVI}, boy=46).move_to([0, 2.2, 0])
        self.play(FadeOut(t1), ReplacementTransform(f1, f2), run_time=1.4)
        c1 = formul(r"\times " + sayi(carp1), boy=42, renk=YESIL).move_to([-2.6, 0.2, 0])
        c2 = formul(r"\times " + sayi(carp2), boy=42, renk=KIRMIZI).move_to([2.9, 0.2, 0])
        self.play(FadeIn(c1, shift=UP * 0.2), FadeIn(c2, shift=UP * 0.2), run_time=1.0)
        self.bitir(1.0)

        # ---------------- 3 ----------------
        self.basla("Yüzde 10 artış, sonra yüzde 10 düşüş: toplam getiri sıfır değil, eksi yüzde 1.")
        f3a = formul(sayi(carp1), r"\cdot", sayi(carp2), "=", sayi(abs(carp1 * carp2), 2), boy=46).move_to([0, 2.35, 0])
        f3b = formul(r"K(0,2)", "=", "-" + sayi(abs(K02), 2), boy=46).move_to([0, 1.5, 0])
        f3a[0].set_color(YESIL)
        f3a[2].set_color(KIRMIZI)
        f3b[2].set_color(KIRMIZI)
        self.play(ReplacementTransform(f2, f3a), run_time=1.2)
        ref = DashedLine(pts[0] + LEFT * 0.3, pts[2] + RIGHT * 0.8, color=DIM, stroke_width=2)
        ref.set_y(pts[0][1])
        self.play(Create(ref), Write(f3b), run_time=1.2)
        self.play(Circumscribe(f3b, color=TURUNCU), run_time=1.0)
        self.bitir(1.5)

        # ---------------- 4 ----------------
        self.basla("Getiriler toplanmaz, çarpılır.")
        self.temizle()
        f4 = formul(r"1 + K(n,m)", "=", r"(1 + K(n+1))", r"(1 + K(n+2))", r"\cdots", r"(1 + K(m))")
        f4.scale_to_fit_width(12)
        f4.move_to([0, 0.15, 0])
        self.play(Write(f4), run_time=1.6)
        kb = kutu(f4)
        self.play(Create(kb), run_time=0.8)
        self.bitir(2.0)

        # ---------------- 5 ----------------
        self.basla("İspat tek satır: her kesrin paydası bir öncekinin payını götürür.")
        self.temizle()
        f5 = formul(r"\dfrac{S(n+1)}{S(n)}", r"\cdot", r"\dfrac{S(n+2)}{S(n+1)}", r"\cdot", r"\cdots",
                    r"\cdot", r"\dfrac{S(m)}{S(m-1)}", "=", r"\dfrac{S(m)}{S(n)}",
                    tex_to_color_map={"S": MAVI})
        f5.scale_to_fit_width(12)
        f5.move_to([0, 0.15, 0])
        self.play(Write(f5), run_time=1.6)

        def yarim(parca, ust):
            cy = parca.get_center()[1]
            g = VGroup(*[m for m in parca if (m.get_center()[1] > cy + 0.05) == ust and abs(m.get_center()[1] - cy) > 0.05])
            y = g.get_center()[1]
            return Line([g.get_left()[0] - 0.05, y, 0], [g.get_right()[0] + 0.05, y, 0], color=KIRMIZI, stroke_width=5)

        def ust_cizgi(parca):
            return yarim(parca, True)

        def alt_cizgi(parca):
            return yarim(parca, False)

        ciftler = [(ust_cizgi(f5[0]), alt_cizgi(f5[2])), (ust_cizgi(f5[2]), alt_cizgi(f5[6]))]
        for a, b in ciftler:
            self.play(Create(a), Create(b), run_time=0.9)
        self.bitir(1.5)

        # ---------------- 6 ----------------
        self.basla("Çarpımı toplama çeviren araç logaritmadır. Logaritmik getiri k(n,m):")
        self.temizle()
        f6 = formul(r"k(n,m)", "=", r"\ln \dfrac{S(m)}{S(n)}", tex_to_color_map={"S": MAVI}, boy=54).move_to([0, 1.5, 0])
        t6 = yazi("logaritmik getiri (logarithmic return)", 28, TURUNCU).next_to(f6, DOWN, buff=0.25)
        f6b = formul(r"1 + K(n,m)", "=", r"e^{k(n,m)}", boy=50).move_to([0, -0.9, 0])
        self.play(Write(f6), FadeIn(t6), run_time=1.4)
        self.play(TransformFromCopy(f6, f6b), run_time=1.4)
        self.bitir(1.0)

        # ---------------- 7 ----------------
        self.basla("Temettü yoksa logaritmik getiriler düz toplanır.")
        self.temizle()
        f7 = formul(r"k(n,m)", "=", r"k(n+1)", "+", r"k(n+2)", "+", r"\cdots", "+", r"k(m)")
        f7.scale_to_fit_width(12).move_to([0, 1.7, 0])
        self.play(Write(f7), run_time=1.4)
        self.play(Create(kutu(f7)), run_time=0.8)
        e1 = formul(r"\ln %s + \ln %s = \ln %s" % (sayi(carp1), sayi(carp2), sayi(carp1 * carp2)), boy=46).move_to([0, 0.1, 0])
        e2 = formul(r"%s - %s = -%s" % (sayi(k1, 4), sayi(abs(k2), 4), sayi(abs(k02), 4)), boy=46).move_to([0, -1.2, 0])
        self.play(FadeIn(e1, shift=UP * 0.2), run_time=1.0)
        self.play(TransformFromCopy(e1, e2), run_time=1.2)
        self.bitir(1.5)

        # ---------------- 8 ----------------
        self.basla("Temettü (dividend) ödenirse, paya eklenir: k(n) = ln((S(n) + div(n)) / S(n-1)).")
        self.temizle()
        t8 = yazi("temettü (dividend) varsa", 28, TURUNCU).move_to([0, 1.8, 0])
        f8 = formul(r"k(n)", "=", r"\ln \dfrac{S(n) + \mathrm{div}(n)}{S(n-1)}",
                    tex_to_color_map={"S": MAVI}, boy=56).move_to([0, 0.2, 0])
        self.play(FadeIn(t8), Write(f8), run_time=1.6)
        self.bitir(1.5)

        # ---------------- 9 ----------------
        self.basla("Tek adımlık getiriler bağımsızsa, beklenen değer de çarpım olarak ayrılır.")
        self.temizle()
        f9a = formul(r"1 + E(K(n,m))", "=", r"(1 + E(K(n+1)))", r"\cdots", r"(1 + E(K(m)))")
        f9a.scale_to_fit_width(12.4).move_to([0, 1.0, 0])
        f9b = formul(r"E(k(n,m))", "=", r"E(k(n+1))", "+", r"\cdots", "+", r"E(k(m))")
        f9b.scale_to_fit_width(11).move_to([0, -0.6, 0])
        self.play(Write(f9a), run_time=1.6)
        self.play(TransformFromCopy(f9a, f9b), run_time=1.4)
        self.bitir(1.5)

from stil import *


class Bolum6(Bolum):
    NO = 6
    BASLIK = "Getiri ve logaritmik getiri"
    HAFTA = "hafta 2-3"
    EK = 0.0  # satır başına ek okuma payı (süre ayarı)

    # ---- yardımcılar: cümle ekrandayken animasyon oynat, kalan okuma süresini tamamla ----
    def basla(self, metin):
        self.anlat(metin, bekle=0)
        self._t0 = self.time
        L = len(metin.replace("\n", " "))
        self._need = max(2.6 if L > 50 else 1.8, L / 22.0)

    def bitir(self, ek=None):
        ek = self.EK if ek is None else ek
        kalan = max(self._need - (self.time - self._t0), 0) + ek
        if kalan > 0.01:
            self.wait(kalan)

    def govde(self):
        S = [100, 110, 99]
        K1 = S[1] / S[0] - 1          # 0,10
        K2 = S[2] / S[1] - 1          # -0,10
        carp1, carp2 = 1 + K1, 1 + K2  # 1,10 ve 0,90
        K02 = S[2] / S[0] - 1          # -0,01
        k1, k2, k02 = log(carp1), log(carp2), log(S[2] / S[0])

        # ---------------- 1 ----------------
        self.basla("Şimdi çok adımlı dünyaya geçelim: fiyat her gün değişiyor.")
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
        self.bitir()
        self.basla("n anından m anına getiri: fiyat farkı bölü başlangıç fiyatı.")
        f1 = formul(r"K(n,m)", "=", r"\dfrac{S(m) - S(n)}{S(n)}", tex_to_color_map={"S": MAVI}, boy=46).move_to([-1.6, 2.0, 0])
        t1 = yazi("getiri (rate of return)", 26, TURUNCU).move_to([4.2, 2.0, 0])
        self.play(Write(f1), run_time=1.3)
        self.bitir()
        self.basla("Bunu K(n,m) ile gösteriyoruz.")
        self.play(FadeIn(t1), run_time=0.6)
        self.bitir()

        # ---------------- 2 ----------------
        self.basla("Tek adımlık getiriye kısaca K(n) denir.")
        f2 = formul(r"S(n)", "=", r"S(n-1)", r"\,(1 + K(n))", tex_to_color_map={"S": MAVI}, boy=46).move_to([0, 2.2, 0])
        self.play(FadeOut(t1), ReplacementTransform(f1, f2), run_time=1.2)
        self.bitir()
        self.basla("Fiyat her adımda (1 + K) ile çarpılır.")
        c1 = formul(r"\times " + sayi(carp1), boy=42, renk=YESIL).move_to([-2.6, 0.2, 0])
        c2 = formul(r"\times " + sayi(carp2), boy=42, renk=KIRMIZI).move_to([2.9, 0.2, 0])
        self.play(FadeIn(c1, shift=UP * 0.2), FadeIn(c2, shift=UP * 0.2), run_time=1.0)
        self.bitir()

        # ---------------- 3 ----------------
        self.basla("Örnek: 100 dolar, önce yüzde 10 artıyor: 110.")
        f3a = formul(sayi(carp1), r"\cdot", sayi(carp2), "=", sayi(abs(carp1 * carp2), 2), boy=46).move_to([0, 2.35, 0])
        f3b = formul(r"K(0,2)", "=", "-" + sayi(abs(K02), 2), boy=46).move_to([0, 1.5, 0])
        f3a[0].set_color(YESIL)
        f3a[2].set_color(KIRMIZI)
        f3b[2].set_color(KIRMIZI)
        self.play(ReplacementTransform(f2, f3a), run_time=1.1)
        self.bitir()
        self.basla("Sonra yüzde 10 düşüyor: 99. Başladığımız yere dönmedik.")
        ref = DashedLine(pts[0] + LEFT * 0.3, pts[2] + RIGHT * 0.8, color=DIM, stroke_width=2)
        ref.set_y(pts[0][1])
        self.play(Create(ref), run_time=0.9)
        self.bitir()
        self.basla("Toplam getiri sıfır değil, eksi yüzde 1.")
        self.play(Write(f3b), run_time=0.9)
        self.play(Circumscribe(f3b, color=TURUNCU), run_time=0.9)
        self.bitir()

        # ---------------- 4 ----------------
        self.basla("Çünkü getiriler toplanmaz, çarpılır.")
        self.temizle()
        self.bitir()
        self.basla("1 + toplam getiri, tek adımlık (1 + K) çarpanlarının çarpımıdır.")
        f4 = formul(r"1 + K(n,m)", "=", r"(1 + K(n+1))", r"(1 + K(n+2))", r"\cdots", r"(1 + K(m))")
        f4.scale_to_fit_width(12)
        f4.move_to([0, 0.15, 0])
        self.play(Write(f4), run_time=1.4)
        kb = kutu(f4)
        self.play(Create(kb), run_time=0.7)
        self.bitir()

        # ---------------- 5 ----------------
        self.basla("İspat tek satır: her çarpan, ardışık iki fiyatın oranıdır.")
        self.temizle()
        f5 = formul(r"\dfrac{S(n+1)}{S(n)}", r"\cdot", r"\dfrac{S(n+2)}{S(n+1)}", r"\cdot", r"\cdots",
                    r"\cdot", r"\dfrac{S(m)}{S(m-1)}", "=", r"\dfrac{S(m)}{S(n)}",
                    tex_to_color_map={"S": MAVI})
        f5.scale_to_fit_width(12)
        f5.move_to([0, 0.15, 0])
        self.play(Write(f5), run_time=1.4)
        self.bitir()

        def yarim(parca, ust):
            cy = parca.get_center()[1]
            g = VGroup(*[m for m in parca if (m.get_center()[1] > cy + 0.05) == ust and abs(m.get_center()[1] - cy) > 0.05])
            y = g.get_center()[1]
            return Line([g.get_left()[0] - 0.05, y, 0], [g.get_right()[0] + 0.05, y, 0], color=KIRMIZI, stroke_width=5)

        def ust_cizgi(parca):
            return yarim(parca, True)

        def alt_cizgi(parca):
            return yarim(parca, False)

        self.basla("Her kesrin paydası bir öncekinin payını götürür.")
        ciftler = [(ust_cizgi(f5[0]), alt_cizgi(f5[2])), (ust_cizgi(f5[2]), alt_cizgi(f5[6]))]
        for a, b in ciftler:
            self.play(Create(a), Create(b), run_time=0.8)
        self.bitir()
        self.basla("Geriye yalnız son fiyat bölü ilk fiyat kalır.")
        esx = f5.get_part_by_tex("=").get_center()[0]
        sag = VGroup(*[m for m in f5 if m.get_center()[0] > esx + 0.1])
        self.play(Circumscribe(sag, color=TURUNCU), run_time=0.9)
        self.bitir()

        # ---------------- 6 ----------------
        self.basla("Çarpımı toplama çeviren araç logaritmadır.")
        self.bitir()  # önceki görsel cümle okunurken ekranda kalır
        self.temizle()
        self.basla("Logaritmik getiri (logarithmic return): k = ln(S(m) / S(n)).")
        f6 = formul(r"k(n,m)", "=", r"\ln \dfrac{S(m)}{S(n)}", tex_to_color_map={"S": MAVI}, boy=54).move_to([0, 1.5, 0])
        t6 = yazi("logaritmik getiri (logarithmic return)", 28, TURUNCU).next_to(f6, DOWN, buff=0.25)
        f6b = formul(r"1 + K(n,m)", "=", r"e^{k(n,m)}", boy=50).move_to([0, -0.9, 0])
        self.play(Write(f6), FadeIn(t6), run_time=1.3)
        self.bitir()
        self.basla("İki getiri arasındaki köprü: 1 + K = e üzeri k.")
        self.play(TransformFromCopy(f6, f6b), run_time=1.2)
        self.bitir()

        # ---------------- 7 ----------------
        self.basla("Artık adımlar düz toplanır.")
        self.temizle()
        f7 = formul(r"k(n,m)", "=", r"k(n+1)", "+", r"k(n+2)", "+", r"\cdots", "+", r"k(m)")
        f7.scale_to_fit_width(12).move_to([0, 1.7, 0])
        self.play(Write(f7), run_time=1.2)
        self.bitir()

        # ---- T: nereden geliyor? (yer açma: f7 geçici söner; blok bitince son satır f7'ye dönüşür, kutulanır) ----
        renk = {"S": MAVI}
        r0 = formul(r"k(n,m)", "=", r"\ln\dfrac{S(m)}{S(n)}", "=",
                    r"\ln\Big(\dfrac{S(n+1)}{S(n)}\cdots\dfrac{S(m)}{S(m-1)}\Big)",
                    tex_to_color_map=renk, boy=44)
        r1 = formul("=", r"\ln\dfrac{S(n+1)}{S(n)}", "+", r"\cdots", "+", r"\ln\dfrac{S(m)}{S(m-1)}",
                    tex_to_color_map=renk, boy=44)
        r2 = formul("=", r"k(n+1)", "+", r"\cdots", "+", r"k(m)", boy=44)
        for i in (1, 3, 5):
            r2[i].set_color(TURUNCU)
        t = Turetme(r0, r1, r2)
        # alt satırların "=" işareti ilk satırın ilk "=" işaretinin altına gelir
        es0 = r0[1].get_center()[0]          # r0: "k(n,m)", "=", ...
        for r in (r1, r2):
            r.shift(RIGHT * (es0 - r[0].get_center()[0]))   # r1, r2 "=" ile başlar
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        if t.height > 5.0:
            t.scale_to_fit_height(5.0)
        t.move_to([0, 0.15, 0])

        self.play(FadeOut(f7), FadeIn(t.cubuk), FadeIn(t.etiket), run_time=0.5)
        self.basla("Nereden geliyor? Toplam oran, tek adımlık oranların çarpımıydı.")
        self.play(Write(r0), run_time=1.4)
        self.bitir()
        self.basla("Logaritma çarpımı toplama çevirir: ln(ab) = ln a + ln b.")
        self.play(TransformFromCopy(r0, r1), run_time=1.3)
        self.bitir()
        self.basla("Her terim, bir adımın logaritmik getirisidir.")
        self.play(TransformFromCopy(r1, r2), run_time=1.2)
        self.play(Indicate(VGroup(r2[1], r2[3], r2[5]), color=TURUNCU), run_time=0.8)
        self.bitir(1.3)
        self.play(FadeOut(t.cubuk), FadeOut(t.etiket), FadeOut(r0), FadeOut(r1),
                  ReplacementTransform(r2, f7), run_time=1.1)
        self.play(Create(kutu(f7)), run_time=0.7)

        self.basla("Sayılarla: 0,0953 - 0,1054 = -0,0101. Bu da ln 0,99.")
        e1 = formul(r"\ln %s + \ln %s = \ln %s" % (sayi(carp1), sayi(carp2), sayi(carp1 * carp2)), boy=46).move_to([0, 0.1, 0])
        e2 = formul(r"%s - %s = -%s" % (sayi(k1, 4), sayi(abs(k2), 4), sayi(abs(k02), 4)), boy=46).move_to([0, -1.2, 0])
        self.play(FadeIn(e1, shift=UP * 0.2), run_time=0.8)
        self.play(TransformFromCopy(e1, e2), run_time=1.1)
        self.bitir()

        # ---------------- 8 ----------------
        self.basla("Hisse temettü (dividend) öderse, o da kazancın parçasıdır.")
        self.temizle()
        t8 = yazi("temettü (dividend) varsa", 28, TURUNCU).move_to([0, 1.8, 0])
        f8 = formul(r"k(n)", "=", r"\ln \dfrac{S(n) + \mathrm{div}(n)}{S(n-1)}",
                    tex_to_color_map={"S": MAVI}, boy=56).move_to([0, 0.2, 0])
        self.play(FadeIn(t8), run_time=0.6)
        self.bitir()
        self.basla("Logaritmik getiride paya eklenir.")
        self.play(Write(f8), run_time=1.4)
        self.bitir()

        # ---------------- 9 ----------------
        self.basla("Son bir özellik: tek adımlık getiriler bağımsız olsun.")
        self.bitir()  # önceki görsel cümle okunurken ekranda kalır
        self.temizle()
        self.basla("O zaman beklenen değer de çarpanlara ayrılır.")
        f9a = formul(r"1 + E(K(n,m))", "=", r"(1 + E(K(n+1)))", r"\cdots", r"(1 + E(K(m)))")
        f9a.scale_to_fit_width(12.4).move_to([0, 1.0, 0])
        f9b = formul(r"E(k(n,m))", "=", r"E(k(n+1))", "+", r"\cdots", "+", r"E(k(m))")
        f9b.scale_to_fit_width(11).move_to([0, -0.6, 0])
        self.play(Write(f9a), run_time=1.4)
        self.bitir()
        self.basla("Logaritmik getirilerin beklenen değeri ise düz toplanır.")
        self.play(TransformFromCopy(f9a, f9b), run_time=1.3)
        self.bitir(0.5)

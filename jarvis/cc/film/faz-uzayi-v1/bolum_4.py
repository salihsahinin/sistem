from stil import *

C = 0.25
BASLANGIC = [(2.5, 0.0), (-2.0, 1.5), (1.0, -2.0), (-1.0, -1.0)]
RENKLER = [AMBER, CYAN, GREEN, RED]


def sigdir(m, en=12.4):
    if m.width > en:
        m.scale_to_fit_width(en)
    return m


def iz_noktalar(ek, dizi, bitis, adim=4):
    pts = [ek.c2p(dizi[i, 1], dizi[i, 2]) for i in range(0, bitis + 1, adim)]
    pts.append(ek.c2p(dizi[bitis, 1], dizi[bitis, 2]))
    if len(pts) < 2:
        pts.append(pts[0] + RIGHT * 0.001)
    return pts


def iz(ek, dizi, bitis=None, renk=AMBER, adim=4, kalinlik=3):
    bitis = len(dizi) - 1 if bitis is None else bitis
    m = VMobject(color=renk, stroke_width=kalinlik)
    m.set_points_as_corners(iz_noktalar(ek, dizi, bitis, adim))
    return m


class Bolum4(Bolum):
    NO = 4
    BASLIK = "Sürtünme, çekici ve boyut"

    def govde(self):
        # ---------- 1. sürtünmeli kural ----------
        kural = formul(r"\theta'=\omega, \qquad \omega'=-\sin\theta-c\,\omega", 34).move_to([0, 2.6, 0])
        tanim_c = sigdir(yazi("c: sürtünme katsayısı; hız ne kadar büyükse fren o kadar büyük.", 18, DIM)).move_to([0, 2.05, 0])
        self.play(FadeIn(kural), run_time=0.8)
        self.play(FadeIn(tanim_c), run_time=0.6)
        self.wait(2.5)

        # ---------- 2. sarkaç + faz düzlemi ----------
        ek, et = faz_eksen(gen=5.0, yuk=3.2)
        grup_ek = VGroup(ek, et).shift([3.0, -0.5, 0])
        mil = np.array([-3.4, 0.3, 0])
        sol = cozum(2.5, 0.0, 30, surtunme=C)
        t = ValueTracker(0)

        def idx():
            return min(int(round(t.get_value() * 60)), len(sol) - 1)

        sark = always_redraw(lambda: sarkac(sol[idx(), 1], mil=mil, boy=1.6))
        yol = always_redraw(lambda: iz(ek, sol, idx(), renk=AMBER))
        nokta = always_redraw(lambda: Dot(ek.c2p(sol[idx(), 1], sol[idx(), 2]), radius=0.09, color=AMBER))
        self.play(FadeIn(grup_ek), FadeIn(sark), run_time=0.8)
        self.add(yol, nokta)
        a1 = self.altyazi("Sürtünme enerjiyi azaltır.")
        self.play(t.animate.set_value(15), run_time=5, rate_func=linear)
        a2 = self.altyazi("Eğri artık kapanmaz; içe doğru sarılır.", eski=a1)
        self.play(t.animate.set_value(30), run_time=5, rate_func=linear)
        self.wait(1.2)
        self.remove(yol, nokta)
        yor1 = iz(ek, sol, renk=AMBER)
        self.add(yor1)

        # ---------- 3. dört başlangıç, çekici ----------
        grup = VGroup(ek, et, yor1)
        self.play(FadeOut(sark), FadeOut(kural), FadeOut(tanim_c), FadeOut(a2),
                  grup.animate.shift(LEFT * 3.0), run_time=1.0)
        spiraller = []
        baslar = []
        for (th0, om0), r in zip(BASLANGIC[1:], RENKLER[1:]):
            d = cozum(th0, om0, 30, surtunme=C)
            spiraller.append(iz(ek, d, renk=r))
            baslar.append(Dot(ek.c2p(th0, om0), radius=0.07, color=r))
        self.play(*[Create(s) for s in spiraller], FadeIn(VGroup(*baslar)), run_time=3.5)
        orijin = Dot(ek.c2p(0, 0), radius=0.1, color=INK)
        etiket = VGroup(formul(r"(0,\,0)", 28, INK).move_to(ek.c2p(2.9, 1.7)),
                        Arrow(ek.c2p(2.5, 1.5), ek.c2p(0.15, 0.1), color=INK, stroke_width=2, buff=0, max_tip_length_to_length_ratio=0.1))
        self.play(FadeIn(orijin), FadeIn(etiket), run_time=0.6)
        kutu_t = sigdir(yazi("Çekici: yörüngelerin sonunda vardığı durum.", 22, GREEN, True))
        kutu = SurroundingRectangle(kutu_t, color=GREEN, buff=0.2, stroke_width=2)
        kutu_g = VGroup(kutu, kutu_t).move_to([0, 2.5, 0])
        self.play(Create(kutu), FadeIn(kutu_t), run_time=0.8)
        a3 = self.altyazi("Dört farklı başlangıç, aynı son: (0, 0).")
        self.wait(2.5)

        # ---------- 4. karşılaştırma ----------
        eski_hepsi = VGroup(ek, et, yor1, *spiraller, *baslar, orijin, etiket, kutu_g)
        self.play(FadeOut(eski_hepsi), FadeOut(a3), run_time=0.6)
        ekA, etA = faz_eksen(gen=4.6, yuk=2.8)
        ekB, etB = faz_eksen(gen=4.6, yuk=2.8)
        VGroup(ekA, etA).shift([-3.4, -0.1, 0])
        VGroup(ekB, etB).shift([3.4, -0.1, 0])
        baslikA = yazi("sürtünmesiz", 20, CYAN, True).move_to([-3.4, 1.85, 0])
        baslikB = yazi("sürtünmeli", 20, AMBER, True).move_to([3.4, 1.85, 0])
        self.play(FadeIn(VGroup(ekA, etA, ekB, etB, baslikA, baslikB)), run_time=0.8)
        solA = cozum(2.5, 0.0, 30, surtunme=0.0)
        solB = cozum(2.5, 0.0, 30, surtunme=C)
        yA = iz(ekA, solA, renk=CYAN)
        yB = iz(ekB, solB, renk=AMBER)
        self.play(Create(yA), Create(yB), run_time=4, rate_func=linear)
        notA = yazi("enerji korunur", 20, CYAN).move_to([-3.4, -2.2, 0])
        notB = yazi("enerji azalır", 20, AMBER).move_to([3.4, -2.2, 0])
        self.play(FadeIn(notA), FadeIn(notB), run_time=0.6)
        a4 = self.altyazi("Solda eğri kapanır, sağda sarmal çekiciye iner.")
        self.wait(2.5)

        # ---------- 5. büzülme ----------
        self.play(FadeOut(VGroup(ekA, etA, ekB, etB, baslikA, baslikB, yA, yB, notA, notB)), FadeOut(a4), run_time=0.6)
        ek5, et5 = faz_eksen(gen=5.6, yuk=3.4)
        VGroup(ek5, et5).shift([0, -0.1, 0])
        orijin5 = Dot(ek5.c2p(0, 0), radius=0.07, color=INK)
        self.play(FadeIn(VGroup(ek5, et5, orijin5)), run_time=0.6)
        N = 24
        trajler = []
        for k in range(N):
            a = 2 * math.pi * k / N
            trajler.append(cozum(2 + 0.4 * math.cos(a), 0.5 + 0.4 * math.sin(a), 16, surtunme=C))
        t5 = ValueTracker(0)

        def idx5():
            return min(int(round(t5.get_value() * 60)), len(trajler[0]) - 1)

        def bulut():
            i = idx5()
            pts = [ek5.c2p(tr[i, 1], tr[i, 2]) for tr in trajler]
            halka = Polygon(*pts, color=AMBER, stroke_width=2, fill_color=AMBER, fill_opacity=0.18)
            noktalar = VGroup(*[Dot(p, radius=0.045, color=AMBER) for p in pts])
            return VGroup(halka, noktalar)

        bu = always_redraw(bulut)
        self.add(bu)
        a5 = self.altyazi("Sürtünme varken bir durum kümesi zamanla küçülür.")
        self.wait(1.2)
        self.play(t5.animate.set_value(16), run_time=8, rate_func=linear)
        self.wait(1.2)
        self.remove(bu)
        son_bulut = bulut()
        self.add(son_bulut)

        # ---------- 6. boyut ----------
        self.play(FadeOut(VGroup(ek5, et5, orijin5)), FadeOut(a5), FadeOut(son_bulut), run_time=0.6)
        tanim = sigdir(yazi("Faz uzayının boyutu: durumu yazmak için gereken sayı adedi.", 20, GREEN, True)).move_to([0, 2.3, 0])
        self.play(FadeIn(tanim), run_time=0.8)
        self.wait(1.8)
        x1, x2, x3 = -6.2, -1.9, -0.2
        satirlar = [
            ("sistem", "boyut", "durumu yazan sayılar", DIM),
            ("sarkaç", "2", "(θ, ω)", INK),
            ("çift sarkaç", "4", "iki açı + iki hız", INK),
            ("uzayda tek parçacık", "6", "3 konum + 3 hız", INK),
            ("N parçacık", "6N", "N: parçacık sayısı", AMBER),
        ]
        tablo = VGroup()
        y = 1.3
        for a, b, c, r in satirlar:
            for xs, s, kalin in ((x1, a, False), (x2, b, True), (x3, c, False)):
                m = yazi(s, 20, r, kalin)
                m.move_to([xs, y, 0], aligned_edge=LEFT)
                tablo.add(m)
            y -= 0.62
        cizgi = Line([-6.3, 0.98, 0], [6.3, 0.98, 0], color=SLAB, stroke_width=2)
        self.play(FadeIn(VGroup(*tablo[0:3])), Create(cizgi), run_time=0.8)
        for i in range(1, 5):
            self.play(FadeIn(VGroup(*tablo[3 * i:3 * i + 3])), run_time=0.6)
            self.wait(1.5)
        self.wait(1.0)

        # ---------- 7. özet ----------
        self.play(FadeOut(tablo), FadeOut(tanim), FadeOut(cizgi), run_time=0.6)
        ozet = [
            ("Nokta = durum", CYAN),
            ("Eğri = geçmiş ve gelecek", AMBER),
            ("Ok alanı = kural", GREEN),
            ("Çekici = uzun vadeli son", RED),
        ]
        grup_o = VGroup(*[yazi(s, 30, r, True) for s, r in ozet]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, 0, 0])
        for m in grup_o:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.2)
        self.wait(1.0)

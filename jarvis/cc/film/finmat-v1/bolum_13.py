from stil import *


class Bolum13(Bolum):
    NO = 13
    BASLIK = "Çıkmış soru 1: üç adımlı ağaç"
    HAFTA = "çıkmış soru"

    def govde(self):
        S0, u, d, r, p = 110, 0.2, -0.1, 0.1, 0.4
        seviyeler = binom_agac_seviyeleri(S0, u, d, 3)
        son = seviyeler[3]          # 190,08; 142,56; 106,92; 80,19
        s2 = seviyeler[2][2]        # 89,1
        pstar = risk_notr(u, d, r)
        p3 = p ** 3
        p2 = comb(3, 2) * p ** 2 * (1 - p)
        toplam = p3 + p2
        beklenen = s2 * (1 + r)

        # ---- 1. soru kartı ----
        kart_f = formul(r"S(0) = \$%d,\; u = %s,\; d = %s,\; r = %s,\; p = %s" % (
            S0, sayi(u, 1), sayi(d, 1), sayi(r, 1), sayi(p, 1)), boy=44)
        kart_f.scale_to_fit_width(min(kart_f.width, 12.0))
        kart_k = SurroundingRectangle(kart_f, color=CIZGI, buff=0.25, corner_radius=0.1, stroke_width=1.8)
        kart = VGroup(kart_f, kart_k)
        sik_a = VGroup(yazi("a)", 30, TURUNCU, True), yazi("ağacı çiz", 30)).arrange(RIGHT, buff=0.2)
        sik_b = VGroup(yazi("b)", 30, TURUNCU, True), formul(r"P(S(3) > 110)", boy=40)).arrange(RIGHT, buff=0.2)
        sik_c = VGroup(yazi("c)", 30, TURUNCU, True),
                       formul(r"E_*\big(S(3) \mid S(2) = %s\big)" % sayi(s2, 1), boy=40)).arrange(RIGHT, buff=0.2)
        sikler = VGroup(sik_a, sik_b, sik_c).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        ic = VGroup(kart, sikler).arrange(DOWN, buff=0.7).move_to([0, 0.15, 0])
        sikler.shift(RIGHT * (-sikler.get_center()[0]))
        self.anlat("Şimdi çıkmış sorular. İlki 2021 vizesinden.", bekle=2.2)
        self.anlat("Üç adımlı binom ağacı: S(0) = 110, u = 0,2, d = -0,1.", bekle=0)
        self.play(Create(kart_k), Write(kart_f), run_time=1.5)
        self.wait(1.2)
        self.anlat("Faiz r = 0,1; gerçek yükselme olasılığı p = 0,4. Üç şık var.", bekle=0)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in sikler], lag_ratio=0.15), run_time=1.5)
        self.wait(1.5)

        # ---- 2. ağaç ----
        self.anlat("a şıkkı: ağacı çiz.", bekle=0)
        self.play(FadeOut(sikler), run_time=0.6)
        kf_t = kart_f.copy().scale(34 / 44).move_to([0, 2.5, 0])
        kk_t = SurroundingRectangle(kf_t, color=CIZGI, buff=0.12, corner_radius=0.08, stroke_width=1.4)
        self.play(kart_f.animate.scale(34 / 44).move_to([0, 2.5, 0]), ReplacementTransform(kart_k, kk_t),
                  run_time=1.2)
        a = Agac(seviyeler, boy=34, dx=2.05, dy=1.3)
        a.move_to([0, -0.2, 0])
        a.shift(RIGHT * (-6.4 - a.get_left()[0]))
        e_u = a.dal_etiket(0, 0, "u", r"\times 1{,}2", boy=32, renk=YESIL)
        e_d = a.dal_etiket(0, 0, "d", r"\times 0{,}9", boy=32, renk=KIRMIZI)
        self.play(FadeIn(a.duzey(0)), run_time=0.8)
        self.anlat("Yukarı gidince fiyat 1,2 ile, aşağı gidince 0,9 ile çarpılır.", bekle=0)
        self.play(FadeIn(a.duzey(1), shift=RIGHT * 0.15), FadeIn(e_u), FadeIn(e_d), run_time=0.8)
        self.wait(1.4)
        self.anlat("110'dan 132 ve 99. Sonra 158,4; 118,8; 89,1.", bekle=0)
        self.play(FadeIn(a.duzey(2), shift=RIGHT * 0.15), run_time=0.8)
        self.play(FadeIn(a.duzey(3), shift=RIGHT * 0.15), run_time=0.8)
        self.wait(1.4)

        # sağ panel yardımcıları: y 1.9 ile -2.2 arası eşit aralık, sol kenar x 1.3
        def yay(bloklar):
            g = VGroup(*bloklar)
            for bl in bloklar:
                if bl.width > 5.2:
                    bl.scale_to_fit_width(5.2)
            top_h = sum(bl.height for bl in bloklar)
            bf = max(0.2, (4.1 - top_h) / (len(bloklar) - 1))
            g.arrange(DOWN, aligned_edge=LEFT, buff=bf)
            g.shift(RIGHT * (1.3 - g.get_left()[0]) + UP * (1.9 - g.get_top()[1]))
            return g

        # ---- 3. dört fiyat ----
        self.anlat("Üçüncü adımda dört fiyat: 190,08; 142,56; 106,92; 80,19.", bekle=0)
        for m in a.dugum[3]:
            self.play(Indicate(m, color=TURUNCU, scale_factor=1.3), run_time=0.9)
        self.wait(1.0)

        # ---- 4. b şıkkı: seçim ----
        self.anlat("b şıkkı: S(3)'ün 110'dan büyük olma olasılığı.", bekle=0)
        self.play(FadeOut(e_u), FadeOut(e_d), run_time=0.5)
        self.wait(1.8)
        self.anlat("110'u geçen yalnız ilk iki fiyat.", bekle=0)
        self.play(a.dugum[3][0].animate.set_color(YESIL), a.dugum[3][1].animate.set_color(YESIL),
                  a.dugum[3][2].animate.set_opacity(0.3), a.dugum[3][3].animate.set_opacity(0.3),
                  run_time=1.2)
        self.wait(1.4)

        # ---- 5. olasılıklar ----
        self.anlat("190,08'e tek yol çıkar: üç kez yukarı. Olasılık p küp = 0,064.", bekle=0)
        f1 = formul(r"P(S(3) = %s)" % sayi(son[0]),
                    r"= p^{3} = %s^{3} = %s" % (sayi(p, 1), sayi(p3, 3)), boy=38)
        f2 = formul(r"P(S(3) = %s)" % sayi(son[1]),
                    r"= \binom{3}{2}p^{2}(1-p)",
                    r"= 3 \cdot %s \cdot %s = %s" % (sayi(p ** 2, 2), sayi(1 - p, 1), sayi(p2, 3)), boy=38)
        top0 = formul(r"P(S(3) > 110) = %s + %s" % (sayi(p3, 3), sayi(p2, 3)), boy=40)
        top1 = formul(r"= %s \approx %s" % (sayi(toplam, 3), sayi(toplam, 2)), boy=40)
        for f in (f1, f2):
            f.arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            f[0].set_color(YESIL)
        top = VGroup(top0, top1).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        sag = yay([f1, f2, top])
        self.play(Write(f1), run_time=2.0)
        self.wait(0.6)
        self.anlat("142,56 için iki yukarı, bir aşağı gerekir.", bekle=0)
        self.play(Write(f2[0]), run_time=0.8)
        self.wait(1.2)
        self.anlat("Bunun üç farklı sırası var: 3 çarpı p kare çarpı (1-p) = 0,288.", bekle=0)
        self.play(Write(f2[1]), run_time=0.9)
        self.play(Write(f2[2]), run_time=1.0)
        self.wait(1.0)

        # ---- 6. toplam ----
        self.anlat("Topla: 0,064 + 0,288 = 0,352.", bekle=0)
        self.play(FadeIn(top), run_time=1.0)
        self.wait(0.9)
        self.anlat("İki basamakla cevap 0,35.", bekle=0)
        kb = kutu(top1, pay=0.1)
        self.play(Create(kb), run_time=1.0)
        self.wait(0.9)

        # ---- 7. c şıkkı ----
        self.anlat("c şıkkı: yıldıza dikkat. Risk-nötr beklenen değer soruluyor.", bekle=0)
        self.play(FadeOut(VGroup(sag, top, kb)),
                  a.dugum[3][0].animate.set_color(INK), a.dugum[3][1].animate.set_color(INK),
                  a.dugum[3][2].animate.set_opacity(1), a.dugum[3][3].animate.set_opacity(1),
                  run_time=1.0)
        self.wait(1.6)
        vurgu = VGroup(a.dugum[2][2], a.dal[(2, 2, "u")], a.dal[(2, 2, "d")], a.dugum[3][2], a.dugum[3][3])
        self.anlat("S(2) = 89,1 verilmiş. Martingale özelliği: bugünkü fiyat çarpı 1 + r.", bekle=0)
        self.play(a.dugum[2][2].animate.set_color(TURUNCU),
                  a.dal[(2, 2, "u")].animate.set_color(TURUNCU), a.dal[(2, 2, "d")].animate.set_color(TURUNCU),
                  Indicate(a.dugum[2][2], color=TURUNCU, scale_factor=1.3), run_time=1.5)
        g0 = formul(r"E_*\big(S(3) \mid S(2) = %s\big)" % sayi(s2, 1),
                    r"= %s \cdot (1 + %s)" % (sayi(s2, 1), sayi(r, 1)), boy=40)
        g0.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        g1 = formul(r"= %s" % sayi(beklenen), boy=44)
        g = VGroup(g0, g1).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        h1 = formul(r"p_* = \dfrac{%s + %s}{%s + %s} = \dfrac{2}{3}" % (
            sayi(r, 1), sayi(-d, 1), sayi(u, 1), sayi(-d, 1)), boy=36)
        h1[0].set_color(MOR)
        h2 = formul(r"\tfrac{2}{3} \cdot %s + \tfrac{1}{3} \cdot %s" % (sayi(son[2]), sayi(son[3])),
                    r"= %s" % sayi(pstar * son[2] + (1 - pstar) * son[3]), boy=36)
        h2.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        yay([g, h1, h2])
        self.play(Write(g0[0]), run_time=1.5)
        self.anlat("89,1 çarpı 1,1 = 98,01.", bekle=0)
        self.play(Write(g0[1]), run_time=1.5)
        self.play(Write(g1), run_time=1.0)
        kb2 = kutu(g1, pay=0.1)
        self.play(Create(kb2), run_time=0.8)
        self.wait(0.6)

        # ---- 8. sağlama ----
        self.anlat("Sağlama, uzun yoldan: p yıldız = 0,2 bölü 0,3 = 2/3.", bekle=0)
        self.play(Write(h1), run_time=1.5)
        self.wait(1.1)
        self.anlat("2/3 çarpı 106,92 artı 1/3 çarpı 80,19: yine 98,01.", bekle=0)
        self.play(Write(h2), run_time=1.5)
        self.wait(1.1)
        self.anlat("Tuzak: yıldızlı beklentide gerçek olasılık 0,4 kullanılmaz.", bekle=0)
        self.play(Circumscribe(h2[1], color=TURUNCU), run_time=1.2)
        self.wait(3.0)

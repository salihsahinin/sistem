from yardim import *


class Bolum1(Soru):
    NO = 1
    BASLIK = "Üç adımlı binom ağacı · vize 2021, soru 4"
    HAFTA = "hafta 3-4"

    def govde(self):
        S0, u, d, r, p = 110, 0.2, -0.1, 0.1, 0.4
        sev = binom_agac_seviyeleri(S0, u, d, 3)
        s1u, s1d = sev[1]
        s2a, s2b, s2c = sev[2]
        f0, f1, f2, f3 = sev[3]
        SOL, UST, GEN, YUK = 0.35, 2.0, 6.15, 4.3

        # ---------- soru kartı ----------
        kf = formul(r"S(0) = \$110,\quad u = 0{,}2,\quad d = -0{,}1,\quad r = 0{,}1,\quad p = 0{,}4", boy=42)
        a_ = VGroup(yazi("a)", 28, TURUNCU, True), yazi("Üç adımlı fiyat ağacını çiz.", 28)).arrange(RIGHT, buff=0.25)
        b_ = VGroup(yazi("b)", 28, TURUNCU, True), formul(r"P\big(S(3) > 110\big) = \,?", boy=40)).arrange(RIGHT, buff=0.25)
        c_ = VGroup(yazi("c)", 28, TURUNCU, True),
                    formul(r"E_*\big(S(3) \mid S(2) = 89{,}1\big) = \,?", boy=40)).arrange(RIGHT, buff=0.25)
        sik = VGroup(a_, b_, c_).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        VGroup(kf, sik).arrange(DOWN, buff=0.7).move_to([0, 0.3, 0])
        cer = SurroundingRectangle(kf, color=CIZGI, buff=0.25, corner_radius=0.1, stroke_width=1.8)
        self.adim(VGroup(kf, cer), "Soru 1: 2021 vizesinin dördüncü sorusu. Üç adımlı binom ağacı.",
                  "S(0): hissenin bugünkü fiyatı, 110 dolar.",
                  "u: fiyat yükselirse getiri, yüzde 20. d: düşerse getiri, eksi yüzde 10.",
                  "r: bankanın bir adımlık faizi, yüzde 10. p: yükselme olasılığı, 0,4.")
        self.adim(sik, "Üç şık var: ağacı çiz, bir olasılık bul, bir koşullu beklenen değer bul.")
        self.sil(sik, cer)
        self.play(kf.animate.scale(0.66).move_to([0, 2.62, 0]), run_time=0.7)

        # ---------- a) ağaç ----------
        a = Agac(sev, boy=30, dx=1.75, dy=1.1)
        a.move_to([0, -0.35, 0])
        a.shift(RIGHT * (-6.5 - a.get_left()[0]))
        ku = yf("yukarı:", r"\times\,(1+u) = \times\,1{,}2", YESIL)
        kd = yf("aşağı:", r"\times\,(1+d) = \times\,0{,}9", KIRMIZI)
        h1 = formul(r"110 \cdot 1{,}2 = %s" % kisa(s1u), boy=34)
        h2 = formul(r"110 \cdot 0{,}9 = %s" % kisa(s1d), boy=34)
        h3 = formul(r"132 \cdot 1{,}2 = %s" % kisa(s2a), boy=34)
        h4 = formul(r"132 \cdot 0{,}9 = 99 \cdot 1{,}2 = %s" % kisa(s2b), boy=34)
        h5 = formul(r"99 \cdot 0{,}9 = %s" % kisa(s2c), boy=34)
        sutun(ku, kd, h1, h2, h3, h4, h5, sol=SOL, ust=UST, gen=GEN, yuk=YUK)
        D, L = a.dugum, a.dal
        self.play(FadeIn(a.duzey(0)), run_time=0.5)
        self.adim(VGroup(ku, kd), "a şıkkı. Kural tek: yükselirse fiyat 1 + u ile çarpılır, düşerse 1 + d ile.",
                  "Burada 1 + u = 1,2 ve 1 + d = 0,9.")
        self.adim(h1, "Birinci adım. Yükselirse: 110 çarpı 1,2 = 132.", ek=[FadeIn(D[1][0]), Create(L[(0, 0, "u")])])
        self.adim(h2, "Düşerse: 110 çarpı 0,9 = 99.", ek=[FadeIn(D[1][1]), Create(L[(0, 0, "d")])])
        self.adim(h3, "İkinci adım. 132'den yukarı: 132 çarpı 1,2 = 158,4.",
                  ek=[FadeIn(D[2][0]), Create(L[(1, 0, "u")])])
        self.adim(h4, "132'den aşağı: 118,8. 99'dan yukarı da 118,8: aynı düğüm.",
                  "Çünkü çarpmada sıra önemsiz: önce yukarı sonra aşağı = önce aşağı sonra yukarı.",
                  ek=[FadeIn(D[2][1]), Create(L[(1, 0, "d")]), Create(L[(1, 1, "u")])])
        self.adim(h5, "99'dan aşağı: 99 çarpı 0,9 = 89,1.", ek=[FadeIn(D[2][2]), Create(L[(1, 1, "d")])])
        self.sil(h1, h2, h3, h4, h5)
        h6 = formul(r"158{,}4 \cdot 1{,}2 = %s" % kisa(f0), boy=34)
        h7 = formul(r"158{,}4 \cdot 0{,}9 = %s" % kisa(f1), boy=34)
        h8 = formul(r"118{,}8 \cdot 0{,}9 = %s" % kisa(f2), boy=34)
        h9 = formul(r"89{,}1 \cdot 0{,}9 = %s" % kisa(f3), boy=34)
        gen = formul(r"S(3) = S(0)\,(1+u)^{i}\,(1+d)^{3-i}", boy=36, renk=TURUNCU)
        gen_n = yazi("i = yukarı adım sayısı", 22, DIM)
        orn = formul(r"i = 2:\quad 110 \cdot 1{,}2^{2} \cdot 0{,}9 = %s" % kisa(f1), boy=32)
        sutun(h6, h7, h8, h9, gen, gen_n, orn, sol=SOL, ust=kd.get_bottom()[1] - 0.32, gen=GEN, yuk=3.3)
        self.adim(h6, "Üçüncü adım. 158,4'ten yukarı: 190,08.", ek=[FadeIn(D[3][0]), Create(L[(2, 0, "u")])])
        self.adim(h7, "158,4'ten aşağı: 142,56. 118,8'den yukarı da aynı sayı.",
                  ek=[FadeIn(D[3][1]), Create(L[(2, 0, "d")]), Create(L[(2, 1, "u")])])
        self.adim(h8, "118,8'den aşağı: 106,92.", ek=[FadeIn(D[3][2]), Create(L[(2, 1, "d")]), Create(L[(2, 2, "u")])])
        self.adim(h9, "89,1'den aşağı: 80,19. Ağaç tamam: a şıkkının cevabı bu çizim.",
                  ek=[FadeIn(D[3][3]), Create(L[(2, 2, "d")])])
        self.adim(VGroup(gen, gen_n), "Kısa yol: son fiyatı yalnız yukarı adım sayısı belirler.",
                  "S(3) = S(0) çarpı 1,2 üzeri i çarpı 0,9 üzeri (3 − i).")
        self.adim(orn, "Örnek: iki yukarı, bir aşağı. 110 · 1,44 · 0,9 = 142,56. Ağaçtaki sayıyla aynı.")
        self.sil(ku, kd, h6, h7, h8, h9, gen, gen_n, orn)

        # ---------- b) olasılık ----------
        tb = formul(r"\text{b)}\quad P\big(S(3) > 110\big) = \,?", boy=36, renk=TURUNCU)
        b1 = formul(r"P(190{,}08) = p^{3} = 0{,}4^{3} = 0{,}064", boy=34)
        yol = yazi("yukarı-yukarı-aşağı · yukarı-aşağı-yukarı · aşağı-yukarı-yukarı", 21, MOR)
        b2 = fy(r"0{,}4 \cdot 0{,}4 \cdot 0{,}6 = 0{,}096", "tek bir yolun olasılığı")
        b3 = formul(r"P(142{,}56) = \binom{3}{2}\,p^{2}(1-p) = 3 \cdot 0{,}096 = 0{,}288", boy=34)
        b4 = formul(r"P\big(S(3) > 110\big) = 0{,}064 + 0{,}288 = 0{,}352 \approx 0{,}35", boy=34)
        sutun(tb, b1, yol, b2, b3, b4, sol=SOL, ust=UST, gen=GEN, yuk=YUK, aralik=0.36)
        self.adim(tb, "b şıkkı: üçüncü adımda fiyatın 110'dan büyük olma olasılığı.")
        self.anlat("Son sütuna bak. 110'u geçen iki fiyat var: 190,08 ve 142,56.", bekle=0)
        self.play(D[3][0].animate.set_color(YESIL), D[3][1].animate.set_color(YESIL),
                  D[3][2].animate.set_opacity(0.35), D[3][3].animate.set_opacity(0.35), run_time=0.8)
        self.wait(2.6)
        self.anlat("Bu ikisinin olasılığını ayrı ayrı bulup toplayacağız.")

        def parlat(anahtarlar, bekle=0.9):
            self.play(*[L[k].animate.set_stroke(SARI, 6) for k in anahtarlar], run_time=0.45)
            self.wait(bekle)
            self.play(*[L[k].animate.set_stroke(CIZGI, 2.5) for k in anahtarlar], run_time=0.3)

        self.anlat("190,08'e tek yol var: üç kez yukarı.", bekle=0)
        parlat([(0, 0, "u"), (1, 0, "u"), (2, 0, "u")], 1.6)
        self.adim(b1, "Adımlar bağımsızdır; olasılıklar çarpılır: 0,4 · 0,4 · 0,4 = 0,064.")
        self.adim(yol, "142,56 için iki yukarı, bir aşağı gerekir.",
                  "Aşağı adım birinci, ikinci ya da üçüncü sırada olabilir: üç ayrı yol.")
        parlat([(0, 0, "u"), (1, 0, "u"), (2, 0, "d")])
        parlat([(0, 0, "u"), (1, 0, "d"), (2, 1, "u")])
        parlat([(0, 0, "d"), (1, 1, "u"), (2, 1, "u")])
        self.adim(b2, "Her yolun olasılığı aynı: iki yukarı, bir aşağı. 0,4 · 0,4 · 0,6 = 0,096.")
        self.adim(b3, "Üç yol var: 3 · 0,096 = 0,288.",
                  "3 sayısı kombinasyondur: 3 adımdan 2'sini yukarı seçmenin sayısı, C(3, 2) = 3.")
        self.adim(b4, "Topla: 0,064 + 0,288 = 0,352.")
        kb = self.cerceve(b4)
        self.anlat("Soru iki ondalık basamak istiyor: cevap 0,35.")
        self.sil(b1, yol, b2, b3)
        g1 = formul(r"P(i \;\text{yukar\i}) = \binom{3}{i}\,p^{i}\,(1-p)^{3-i}", boy=34, renk=MOR)
        g2 = fy(r"0{,}064 + 0{,}288 + 0{,}432 + 0{,}216 = 1", "sağlama")
        hedef = VGroup(b4.copy(), g1, g2)
        sutun(*hedef, sol=SOL, ust=tb.get_bottom()[1] - 0.45, gen=GEN, yuk=3.2, aralik=0.5)
        self.play(VGroup(b4, kb).animate.shift(hedef[0].get_center() - b4.get_center()), run_time=0.7)
        self.adim(g1, "Genel kalıp binom dağılımıdır: C(3, i) · p üzeri i · (1 − p) üzeri (3 − i).",
                  "i yukarı adım sayısı. i = 1 için 0,432; i = 0 için 0,216 çıkar.")
        self.adim(g2, "Sağlama: dört uç fiyatın olasılıkları toplamı 1 etmeli. Ediyor.")
        self.sil(tb, b4, kb, g1, g2)
        self.play(*[m.animate.set_color(INK).set_opacity(1) for sat in D for m in sat], run_time=0.5)

        # ---------- c) koşullu risk-nötr beklenen değer ----------
        tc = formul(r"\text{c)}\quad E_*\big(S(3) \mid S(2) = 89{,}1\big) = \,?", boy=36, renk=TURUNCU)
        c2 = formul(r"p_* = \dfrac{r - d}{u - d}", boy=36, renk=MOR)
        c3 = formul(r"p_* = \dfrac{0{,}1 - (-0{,}1)}{0{,}2 - (-0{,}1)} = \dfrac{0{,}2}{0{,}3} = \dfrac{2}{3}", boy=34)
        c4 = formul(r"E_* = \tfrac{2}{3} \cdot 106{,}92 + \tfrac{1}{3} \cdot 80{,}19", boy=34)
        c5 = formul(r"= 71{,}28 + 26{,}73 = 98{,}01", boy=34)
        sutun(tc, c2, c3, c4, c5, sol=SOL, ust=UST, gen=GEN, yuk=YUK, aralik=0.34)
        self.adim(tc, "c şıkkı. Okunuşu: S(2) = 89,1 bilindiğine göre S(3)'ün risk-nötr beklenen değeri.")
        odak = [D[2][2], D[3][2], D[3][3], L[(2, 2, "u")], L[(2, 2, "d")]]
        self.anlat("Koşul şunu söyler: ikinci adımda 89,1 düğümündeyiz.", bekle=0)
        self.play(a.animate.set_opacity(0.22), run_time=0.5)
        self.play(*[x.animate.set_opacity(1) for x in odak], D[2][2].animate.set_color(SARI), run_time=0.6)
        self.wait(1.8)
        self.anlat("Buradan yalnız iki yere gidilir: yukarı 106,92, aşağı 80,19.")
        self.anlat("Yıldız işareti: gerçek olasılık p = 0,4 kullanılmaz. Risk-nötr olasılık p yıldız kullanılır.")
        self.adim(c2, "Formülü: p yıldız = (r − d) bölü (u − d).")
        eu = a.dal_etiket(2, 2, "u", r"\tfrac{2}{3}", boy=30)
        ed = a.dal_etiket(2, 2, "d", r"\tfrac{1}{3}", boy=30)
        self.adim(c3, "Yerine koy. Eksi ile eksi artı eder: pay 0,2; payda 0,3.",
                  "p yıldız = 2/3. Aşağı olasılığı 1 − 2/3 = 1/3.", ek=[FadeIn(eu), FadeIn(ed)])
        self.adim(c4, "Beklenen değer: her sonucu olasılığıyla çarp, topla.")
        self.adim(c5, "2/3 · 106,92 = 71,28. 1/3 · 80,19 = 26,73. Toplam 98,01.")
        kc = self.cerceve(c5)
        self.wait(1.2)
        self.sil(c2, c3, c4, c5, kc)
        k1 = formul(r"E_*\big(S(n+1) \mid S(n)\big) = S(n)\,(1+r)", boy=34, renk=MOR)
        k2 = formul(r"89{,}1 \cdot 1{,}1 = 98{,}01", boy=36)
        k3 = yf("yıldız yoksa:", r"0{,}4 \cdot 106{,}92 + 0{,}6 \cdot 80{,}19 = 90{,}88", DIM, boy=30, yboy=22)
        v1 = formul(r"P_*\big(S(3) > 110\big) = p_*^{3} + 3\,p_*^{2}(1-p_*)", boy=32)
        v2 = formul(r"= \tfrac{8}{27} + \tfrac{12}{27} = \tfrac{20}{27} \approx 0{,}74", boy=32)
        sutun(k1, k2, k3, v1, v2, sol=SOL, ust=tc.get_bottom()[1] - 0.4, gen=GEN, yuk=3.5, aralik=0.36)
        self.adim(k1, "Kısa yol. Risk-nötr dünyada hisse de ortalamada banka kadar kazandırır.",
                  "Yani beklenen sonraki fiyat = şimdiki fiyat çarpı (1 + r).")
        self.adim(k2, "89,1 · 1,1 = 98,01. Aynı sonuç, tek satır.")
        kk = self.cerceve(k2)
        self.anlat("Sınavda kısa yolu yaz; vaktin varsa uzun yolla sağla.")
        self.adim(k3, "Yıldız olmasaydı gerçek p = 0,4 ile hesaplardın: 90,88. Yıldıza dikkat.")
        self.play(a.animate.set_opacity(1), FadeOut(eu), FadeOut(ed), run_time=0.5)
        self.adim(v1, "Varyant: 2021 finalinde P ile P yıldız karşılaştırması soruldu.",
                  "P yıldız için b şıkkındaki hesabın aynısı; p yerine p yıldız = 2/3 yaz.")
        self.adim(v2, "8/27 + 12/27 = 20/27, yaklaşık 0,74.",
                  "Gerçek olasılık 0,35 idi. Burada P yıldız daha büyük, çünkü p yıldız, p'den büyük.")

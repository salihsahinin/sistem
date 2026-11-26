from fractions import Fraction

from stil import *

# Girdi (senaryo bölüm 8)
U = 0.10
D = -0.05
R = 0.05
P_YILDIZ = risk_notr(U, D, R)
P_KESIR = Fraction(P_YILDIZ).limit_denominator(100)

# Sınama girdisi (bölüm 5'teki opsiyon: S0 = 100, Su = 130, Sd = 90, A0 = 100, A1 = 108, X = 100)
S5, SU5, SD5, X5, A05, A15 = 100, 130, 90, 100, 100, 108
U5 = SU5 / S5 - 1
D5 = SD5 / S5 - 1
R5 = A15 / A05 - 1
P5 = risk_notr(U5, D5, R5)
C_UP5 = max(SU5 - X5, 0)
C_DN5 = max(SD5 - X5, 0)
PAY5 = P5 * C_UP5 + (1 - P5) * C_DN5
C05 = PAY5 / (1 + R5)


class Bolum8(Bolum):
    NO = 8
    BASLIK = "Risk-nötr olasılık"
    HAFTA = "hafta 3"

    def govde(self):
        # ---------- 1. soru ----------
        f1 = formul(r"E(S(n))", "=", r"\;?", boy=50)
        f1[0].set_color(MAVI)
        f1.move_to([0, 0.4, 0])
        self.anlat("Ağaçta n adım ilerledik. Ortalamada fiyat nereye varır?", bekle=0)
        self.wait(2.3)
        self.anlat("Yani beklenen fiyat E(S(n)) nedir?", bekle=0)
        self.play(Write(f1), run_time=1.2)
        self.wait(0.9)

        # ---------- 2. çarpanlara dağılma ----------
        f2 = formul(r"E(S(n))", "=",
                    r"E\big(S(0)(1+K(1))(1+K(2))\cdots(1+K(n))\big)", boy=50)
        f2[0].set_color(MAVI)
        if f2.width > 12.4:
            f2.scale_to_fit_width(12.4)
        f2.move_to([0, 0.4, 0])
        f3 = formul(r"E(S(n))", "=", r"S(0)\,(1+", r"E(K(1))", r")^{n}", boy=50)
        f3[0].set_color(MAVI)
        f3[2].set_color(MAVI)
        f3[3].set_color(MOR)
        f3.move_to([0, 0.4, 0])
        self.anlat("Fiyat, (1 + K) çarpanlarının çarpımıydı.", bekle=0)
        self.play(TransformMatchingTex(f1, f2), run_time=1.3)
        self.wait(0.9)
        self.anlat("Getiriler bağımsız; beklenen değer çarpanlara dağılır.", bekle=0)
        self.play(TransformMatchingTex(f2, f3), run_time=1.3)
        self.wait(1.2)
        k3 = kutu(f3)
        self.anlat("Sonuç: S(0) çarpı (1 + E(K)) üzeri n.", bekle=0)
        self.play(Create(k3), run_time=0.8)
        self.wait(1.3)

        # ---------- 3. banka ile kıyas ----------
        banka = formul(r"S(0)\,(1+", "r", r")^{n}", boy=50, renk=SARI)
        banka.move_to([0, -0.6, 0])
        banka_et = yazi("banka", 28, DIM).next_to(banka, LEFT, buff=0.5)
        hisse_et = yazi("hisse", 28, DIM).next_to(VGroup(f3, k3).copy().shift(UP * 0.6), LEFT, buff=0.3)
        self.anlat("Aynı parayı bankaya koysaydık: S(0) çarpı (1 + r) üzeri n.", bekle=0)
        self.play(VGroup(f3, k3).animate.shift(UP * 0.6),
                  TransformFromCopy(f3[2], banka[0]), FadeIn(banka[1:], shift=UP * 0.2),
                  FadeIn(banka_et), FadeIn(hisse_et), run_time=1.3)
        self.wait(1.4)
        self.anlat("İki formül aynı biçimde. Fark tek sayıda: E(K) ile r.", bekle=0)
        self.play(Indicate(f3[3], color=MOR, scale_factor=1.25),
                  Indicate(banka[1], color=SARI, scale_factor=1.4), run_time=1.3)
        self.wait(1.4)

        # ---------- 4. denge noktası ----------
        self.temizle()
        ek = formul(r"E(K(1))", "=", "p", r"\,u", "+", "(1-p)", r"\,d", boy=48)
        ek[0].set_color(MOR)
        ek[2].set_color(MOR)
        ek[3].set_color(YESIL)
        ek[5].set_color(MOR)
        ek[6].set_color(KIRMIZI)
        ek.move_to([0, 2.2, 0])

        dogru = NumberLine(x_range=[D, U, 0.05], length=11, color=CIZGI,
                           stroke_width=4, include_tip=False, tick_size=0.1)
        dogru.move_to([0, -0.3, 0])

        def x_of(k):
            return dogru.n2p(k)

        uc_d = Dot(x_of(D), radius=0.11, color=KIRMIZI)
        uc_u = Dot(x_of(U), radius=0.11, color=YESIL)
        cent_r = Line(x_of(R) + DOWN * 0.25, x_of(R) + UP * 0.25, color=SARI, stroke_width=5)
        et_d = formul("d", "=", sayi(D), boy=36, renk=KIRMIZI).next_to(x_of(D), DOWN, buff=0.4)
        et_u = formul("u", "=", sayi(U), boy=36, renk=YESIL).next_to(x_of(U), DOWN, buff=0.4)
        et_r = formul("r", "=", sayi(R), boy=36, renk=SARI).next_to(x_of(R), DOWN, buff=0.4)
        et_0 = formul("0", boy=36, renk=DIM).next_to(x_of(0), DOWN, buff=0.4)

        p = ValueTracker(0.5)

        def ek_deger():
            v = p.get_value()
            return v * U + (1 - v) * D

        nokta = always_redraw(lambda: Dot(x_of(ek_deger()) + UP * 0.5, radius=0.15, color=MOR))
        cubuk = always_redraw(lambda: DashedLine(x_of(ek_deger()) + UP * 0.35, x_of(ek_deger()),
                                                 color=MOR, stroke_width=2))
        nokta_et = formul("E(K)", boy=38, renk=MOR)
        nokta_et.add_updater(lambda m: m.next_to(nokta, UP, buff=0.1))

        p_et = formul("p", "=", boy=44)
        p_et[0].set_color(MOR)
        p_et.move_to([-0.6, 1.2, 0])
        p_sayi = always_redraw(lambda: yazi(sayi_d(p.get_value(), 2), 44, MOR).next_to(p_et, RIGHT, buff=0.2))
        p_grup = VGroup(p_et, p_sayi)

        self.anlat("E(K) tek adımda: p·u + (1-p)·d.", bekle=0)
        self.play(Write(ek), run_time=1.2)
        self.wait(0.6)
        self.anlat("Bu, d ile u arasında bir denge noktasıdır; ağırlığı p belirler.", bekle=0)
        self.play(Create(dogru), FadeIn(uc_d), FadeIn(uc_u),
                  LaggedStart(FadeIn(et_d), FadeIn(et_0), FadeIn(et_r), FadeIn(et_u), lag_ratio=0.15),
                  Create(cent_r), run_time=1.3)
        self.play(FadeIn(nokta), FadeIn(cubuk), FadeIn(nokta_et), FadeIn(p_grup), run_time=0.7)
        self.play(p.animate.set_value(0.0), run_time=1.0)
        self.play(p.animate.set_value(1.0), run_time=1.4)
        self.play(p.animate.set_value(0.5), run_time=0.8)

        # ---------- 5. p büyük / küçük ----------
        buyuk = formul(r"E(K)", ">", "r", boy=44, renk=YESIL).move_to([0, -1.7, 0])
        kucuk = formul(r"E(K)", "<", "r", boy=44, renk=KIRMIZI).move_to([0, -1.7, 0])
        self.anlat("p büyükse nokta u'ya yaklaşır: hisse ortalamada bankayı yener.", bekle=0)
        self.play(p.animate.set_value(0.9), run_time=1.2)
        self.play(FadeIn(buyuk, shift=UP * 0.2), run_time=0.6)
        self.wait(0.9)
        self.anlat("p küçükse nokta d'ye kayar: banka kazanır.", bekle=0)
        self.play(FadeOut(buyuk), p.animate.set_value(0.3), run_time=1.2)
        self.play(FadeIn(kucuk, shift=UP * 0.2), run_time=0.6)
        self.wait(0.7)

        # ---------- 6. sınır durum: p yıldız ----------
        tanim = yazi("risk-nötr olasılık (risk-neutral probability)", 28, MOR).move_to([0, -1.9, 0])
        self.anlat("Arada özel bir p var: nokta tam r'nin üstüne oturur.", bekle=0)
        self.play(FadeOut(kucuk), p.animate.set_value(P_YILDIZ), run_time=1.5)
        self.wait(1.1)
        p_et_y = formul(r"p_*", "=", boy=44)
        p_et_y[0].set_color(MOR)
        p_et_y.move_to(p_et, aligned_edge=RIGHT)
        self.anlat("Orada hissenin beklenen getirisi faize eşittir: E(K) = r.", bekle=0)
        self.play(ReplacementTransform(p_et, p_et_y), Flash(nokta.get_center(), color=SARI, line_length=0.25),
                  cent_r.animate.set_stroke(width=8), run_time=1.0)
        p_et = p_et_y
        p_sayi.clear_updaters()
        self.wait(1.6)
        self.anlat("Bu olasılığa risk-nötr olasılık denir; p yıldız ile gösterilir.", bekle=0)
        self.play(FadeIn(tanim, shift=UP * 0.2), Indicate(cent_r, color=SARI), run_time=1.0)
        self.wait(1.8)

        # ---------- 7. denklemi çöz ----------
        self.temizle(sure=0.6)
        nokta_et.clear_updaters()
        d1 = formul(r"p_*", r"\,u", "+", r"(1 - p_*)", r"\,d", "=", "r", boy=54)
        d1[0].set_color(MOR)
        d1[1].set_color(YESIL)
        d1[3].set_color(MOR)
        d1[4].set_color(KIRMIZI)
        d1[6].set_color(SARI)
        d1.move_to([0, 1.2, 0])
        d2 = formul(r"p_*", "=", r"\dfrac{r - d}{u - d}", boy=54)
        d2[0].set_color(MOR)
        d2.move_to([0, 1.2, 0])
        sayisal = formul(r"\dfrac{%s - (%s)}{%s - (%s)}" % (sayi(R), sayi(D), sayi(U), sayi(D)),
                         "=", r"\dfrac{%d}{%d}" % (P_KESIR.numerator, P_KESIR.denominator), boy=46)
        sayisal[2].set_color(MOR)
        sayisal.move_to([0, -1.0, 0])
        self.anlat("Bulmak kolay: p·u + (1-p)·d = r denklemini çöz.", bekle=0)
        self.play(Write(d1), run_time=1.0)
        self.wait(0.8)

        # ---------- T1. türetme: p yıldız formülü nereden geliyor ----------
        t0 = formul(r"p_*", r"\,u", "+", "d", "-", r"p_*", r"\,d", "=", "r", boy=44)
        t1 = formul(r"p_*", r"\,(u - d)", "=", "r - d", boy=44)
        t2 = formul(r"p_*", "=", r"\dfrac{r - d}{u - d}", boy=44)
        for m in (t0[0], t0[5], t1[0], t2[0]):
            m.set_color(MOR)
        t0[1].set_color(YESIL)
        t0[3].set_color(KIRMIZI)
        t0[6].set_color(KIRMIZI)
        t0[8].set_color(SARI)
        tb = Turetme(t0, t1, t2)
        if tb.width > 12.4:
            tb.scale_to_fit_width(12.4)
        d1_ust = d1.copy().move_to([0, 2.35, 0])
        tb.move_to([0, 0, 0])
        tb.shift(UP * (d1_ust.get_bottom()[1] - 0.35 - tb.get_top()[1]))
        self.play(d1.animate.move_to(d1_ust), FadeIn(tb.cubuk), FadeIn(tb.etiket), run_time=0.5)
        self.anlat("Nereden geliyor? Parantezi aç: p·u + d - p·d = r.", bekle=0)
        self.play(TransformFromCopy(d1, t0), run_time=1.2)
        self.wait(1.4)
        self.anlat("p'li terimleri bir araya topla: p çarpı (u - d) = r - d.", bekle=0)
        self.play(Indicate(t0[0], color=MOR, scale_factor=1.3),
                  Indicate(t0[5], color=MOR, scale_factor=1.3), run_time=0.7)
        self.play(TransformMatchingTex(t0.copy(), t1), run_time=1.2)
        self.wait(1.0)
        self.anlat("İki yanı (u - d)'ye böl.", bekle=0)
        self.play(TransformMatchingTex(t1.copy(), t2), run_time=1.2)
        self.wait(0.9)
        self.play(FadeOut(d1), FadeOut(tb.cubuk), FadeOut(tb.etiket), FadeOut(t0), FadeOut(t1),
                  ReplacementTransform(t2, d2), run_time=1.0)
        k7 = kutu(d2)
        self.play(Create(k7), run_time=0.6)

        self.anlat("p yıldız = (r - d) / (u - d). Örnekte 2/3.", bekle=0)
        self.play(FadeIn(sayisal, shift=UP * 0.2), run_time=0.8)
        self.play(Circumscribe(sayisal[2], color=TURUNCU), run_time=1.0)
        self.wait(0.8)

        # ---------- 8. hesap aracı ----------
        sol = VGroup(d2, k7)
        gercek = VGroup(formul("p", boy=44, renk=DIM), yazi("gerçek olasılık", 30, DIM)).arrange(RIGHT, buff=0.3)
        fiyat = VGroup(formul(r"p_*", boy=44, renk=MOR), yazi("fiyatlama aracı", 30, MOR)).arrange(RIGHT, buff=0.3)
        gercek.move_to([2.6, 0.65, 0]).align_to(np.array([0.8, 0, 0]), LEFT)
        fiyat.move_to([2.6, -0.25, 0]).align_to(np.array([0.8, 0, 0]), LEFT)
        self.anlat("Dikkat: bu, hissenin gerçek yükselme olasılığı değildir.", bekle=0)
        self.play(FadeOut(sayisal), sol.animate.move_to([-2.6, 0.2, 0]), run_time=1.0)
        self.play(FadeIn(gercek, shift=LEFT * 0.2), run_time=0.8)
        self.wait(1.0)
        self.anlat("Fiyatlama için kullanılan bir hesap aracıdır.", bekle=0)
        self.play(FadeIn(fiyat, shift=LEFT * 0.2), run_time=0.8)
        self.wait(1.1)
        self.anlat("Bölüm 5'te p'nin kaybolmasının sebebi bu: fiyatı p yıldız belirler.", bekle=0)
        self.play(Indicate(fiyat, color=MOR, scale_factor=1.15), run_time=1.2)
        self.wait(1.7)

        # ---------- T2. sınama: bölüm 5'teki opsiyon ----------
        self.temizle(sure=0.6)
        s0 = formul(r"u = %s,\quad d = %s,\quad r = %s" % (sayi(U5), sayi(D5), sayi(R5)), boy=44)
        s1 = formul(r"p_*", "=", r"\dfrac{%s - (%s)}{%s - (%s)}" % (sayi(R5), sayi(D5), sayi(U5), sayi(D5)),
                    "=", sayi(P5), boy=44)
        s2 = formul("C(0)", "=", r"\dfrac{p_*\cdot %d + (1-p_*)\cdot %d}{1 + r}" % (C_UP5, C_DN5),
                    "=", r"\dfrac{%s}{%s}" % (sayi(PAY5, 1), sayi(1 + R5)), "=", sayi(C05), boy=44)
        s1[0].set_color(MOR)
        s1[4].set_color(MOR)
        s2[0].set_color(TURUNCU)
        s2[6].set_color(TURUNCU)
        s2[6].shift(RIGHT * 0.2)  # kutu eşittir işaretine binmesin
        sb =Turetme(s0, s1, s2, baslik="sınama: bölüm 5'teki opsiyon")
        if sb.width > 12.4:
            sb.scale_to_fit_width(12.4)
        sb.move_to([0, 0.15, 0])
        self.play(FadeIn(sb.cubuk), FadeIn(sb.etiket), run_time=0.5)
        self.anlat("Sınayalım. Bölüm 5'teki opsiyonda\nu yüzde 30, d eksi yüzde 10, r yüzde 8.", bekle=0)
        self.play(Write(s0), run_time=1.2)
        self.wait(1.7)
        self.anlat("p yıldız = 0,18 bölü 0,40 = 0,45.", bekle=0)
        self.play(Write(s1), run_time=1.2)
        self.play(Indicate(s1[4], color=MOR, scale_factor=1.3), run_time=0.7)
        self.wait(0.5)
        k_s = kutu(s2[6])
        self.anlat("Getiri tablosunun risk-nötr ortalaması 13,5; bugüne indir: 12,50.", bekle=0)
        self.play(Write(s2), run_time=1.4)
        self.play(Create(k_s), run_time=0.6)
        self.wait(1.0)
        self.anlat("Replikasyonla bulduğumuz fiyatın aynısı. Genel kural budur.", bekle=0)
        self.play(Indicate(s2[6], color=TURUNCU, scale_factor=1.3), run_time=1.0)
        self.wait(2.4)  # sonuç bölüm sonuna kadar ekranda kalır

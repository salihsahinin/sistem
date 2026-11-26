from stil import *


def i0(x):
    return "%d" % round(x)


class Bolum9(Bolum):
    NO = 9
    BASLIK = "Martingale özelliği"
    HAFTA = "hafta 4"

    def govde(self):
        # ---------- girdi ve hesaplar ----------
        S0, u, d, r = 100, 0.4, -0.1, 0.1
        ps = risk_notr(u, d, r)                      # 0,4 = 2/5
        sev = binom_degerler(S0, u, d, 2)            # 196, 126, 81
        s140 = S0 * (1 + u)
        yukari = s140 * (1 + u)                      # 196
        asagi = s140 * (1 + d)                       # 126
        beklenen = ps * yukari + (1 - ps) * asagi    # 154
        kisa = s140 * (1 + r)                        # 154
        iskonto2 = beklenen / (1 + r) ** 2           # 127,27
        iskonto1 = s140 / (1 + r)                    # 127,27

        # ---------- 1. beklenen fiyat banka hesabı gibi ----------
        self.anlat("Risk-nötr dünyada hissenin beklenen fiyatı tam banka hesabı gibi büyür.", bekle=0)
        f1 = formul(r"E_{*}", r"\big(", "S(n)", r"\big)", "=", r"S(0)\,", r"(1+", "r", r")^{n}", boy=52)
        f1[0].set_color(MOR)
        f1[2].set_color(MAVI)
        f1[5].set_color(MAVI)
        f1[7].set_color(SARI)
        f1.move_to([0, 0.6, 0])
        self.play(Write(f1), run_time=1.8)
        self.wait(3.0)

        # ---------- 2. koşullu beklenen değer ----------
        self.anlat("Daha güçlüsü de doğru: bugünkü fiyat biliniyorsa,\nyarınki beklenen fiyat bugünkü çarpı 1 + r.", bekle=0)
        f2 = formul(r"E_{*}", r"\big(", r"S(n+1)", r"\mid", r"S(n)", r"\big)", "=", r"S(n)\,", r"(1+", "r", ")", boy=52)
        f2.scale_to_fit_width(min(f2.width, 12))
        f2[0].set_color(MOR)
        f2[2].set_color(MAVI)
        f2[4].set_color(MAVI)
        f2[7].set_color(MAVI)
        f2[9].set_color(SARI)
        f2.move_to([0, 0.6, 0])
        et2 = yazi("koşullu beklenen değer (conditional expectation)", 28, DIM).next_to(f2, DOWN, buff=0.6)
        self.play(ReplacementTransform(f1, f2), run_time=1.6)
        self.play(FadeIn(et2, shift=UP * 0.15), run_time=0.8)
        self.wait(3.2)

        # ---------- 3. ispat ----------
        self.anlat("İspat: fiyat x ise yarın ya x(1+u) ya x(1+d).\nRisk-nötr ortalaması x(1+r).", bekle=0)
        self.temizle(sure=0.6)
        kx = formul("x", boy=42).move_to([-2.2, 1.5, 0])
        ku = formul(r"x(1+u)", boy=42, renk=YESIL).move_to([1.2, 2.2, 0])
        kd = formul(r"x(1+d)", boy=42, renk=KIRMIZI).move_to([1.2, 0.8, 0])
        du = Line(kx.get_right() + RIGHT * 0.15, ku.get_left() + LEFT * 0.15, color=CIZGI, stroke_width=2.5)
        dd = Line(kx.get_right() + RIGHT * 0.15, kd.get_left() + LEFT * 0.15, color=CIZGI, stroke_width=2.5)
        pu = formul(r"p_{*}", boy=32, renk=MOR).move_to(du.get_center() + UP * 0.38)
        pd = formul(r"1-p_{*}", boy=32, renk=MOR).move_to(dd.get_center() + DOWN * 0.38)
        self.play(FadeIn(kx), run_time=0.6)
        self.play(Create(du), Create(dd), run_time=0.9)
        self.play(FadeIn(ku), FadeIn(kd), FadeIn(pu), FadeIn(pd), run_time=0.9)
        self.wait(1.0)
        e3 = formul(r"p_{*}", r"\,x(1+", "u", ")", "+", r"(1-p_{*})", r"\,x(1+", "d", ")", "=", r"x\,(1+", "r", ")", boy=44)
        e3[0].set_color(MOR)
        e3[2].set_color(YESIL)
        e3[5].set_color(MOR)
        e3[7].set_color(KIRMIZI)
        e3[11].set_color(SARI)
        if e3.width > 11.8:
            e3.scale_to_fit_width(11.8)
        e3.move_to([0, -0.3, 0])
        self.play(TransformFromCopy(VGroup(pu, ku, pd, kd), e3), run_time=1.6)
        self.wait(1.2)
        g3 = formul(r"p_{*}", r"\,u", "+", r"(1-p_{*})", r"\,d", "=", "r", boy=38)
        g3[0].set_color(MOR)
        g3[1].set_color(YESIL)
        g3[3].set_color(MOR)
        g3[4].set_color(KIRMIZI)
        g3[6].set_color(SARI)
        g3.move_to([0, -1.5, 0])
        gt = yazi("gerekçe: risk-nötr olasılığın tanımı", 24, DIM).next_to(g3, RIGHT, buff=0.5)
        grup = VGroup(g3, gt).move_to([0, -1.5, 0])
        self.play(FadeIn(grup, shift=UP * 0.15), run_time=1.0)
        self.wait(1.8)

        # ---------- 4. sayılarla ----------
        self.anlat("Sayılarla: u yüzde 40, d eksi yüzde 10, r yüzde 10.\nRisk-nötr olasılık 2/5.", bekle=0)
        self.temizle(sure=0.7)
        ag = Agac(binom_agac_seviyeleri(S0, u, d, 2), boy=40, dx=2.5, dy=1.9, renk=MAVI)
        ag.move_to([0, 0.2, 0])
        ag.shift(RIGHT * (-6.3 - ag.get_left()[0]))
        etik = {}
        for (n, i, y), cizgi in ag.dal.items():
            tx = r"\tfrac{2}{5}" if y == "u" else r"\tfrac{3}{5}"
            m = ag.dal_etiket(n, i, y, tx, boy=30)
            if n == 1:
                m.move_to(cizgi.point_from_proportion(0.33) + (UP if y == "u" else DOWN) * 0.3)
            m.set_stroke(BG, width=7, background=True)
            etik[(n, i, y)] = m
        self.play(LaggedStart(*[FadeIn(ag.duzey(n)) for n in range(3)], lag_ratio=0.5), run_time=2.4)
        self.play(LaggedStart(*[FadeIn(m) for m in etik.values()], lag_ratio=0.15), run_time=1.4)
        pf = formul(r"p_{*}", "=", r"\dfrac{0{,}1-(-0{,}1)}{0{,}4-(-0{,}1)}", "=", r"\dfrac{2}{5}", boy=44)
        pf[0].set_color(MOR)
        pf[4].set_color(MOR)
        pf.scale_to_fit_width(min(pf.width, 6.3))
        pf.move_to([3.2, 1.6, 0])
        self.play(Write(pf), run_time=1.6)
        self.wait(1.5)

        # ---------- 5. hisse 140 ----------
        self.anlat("Hisse 140'a çıktı diyelim. Bir sonraki adımın beklenen değeri:\n2/5 çarpı 196 artı 3/5 çarpı 126.", bekle=0)
        self.play(FadeOut(pf), run_time=0.6)
        vurgu = [ag.dugum[1][0], ag.dugum[2][0], ag.dugum[2][1],
                 ag.dal[(1, 0, "u")], ag.dal[(1, 0, "d")], etik[(1, 0, "u")], etik[(1, 0, "d")]]
        tum = list(ag.dugum[0]) + list(ag.dugum[1]) + list(ag.dugum[2]) + list(ag.dal.values()) + list(etik.values())
        soluk = [m for m in tum if m not in vurgu]
        self.play(*[m.animate.set_opacity(0.18) for m in soluk],
                  ag.dal[(1, 0, "u")].animate.set_color(TURUNCU),
                  ag.dal[(1, 0, "d")].animate.set_color(TURUNCU),
                  run_time=1.2)
        self.play(Indicate(ag.dugum[1][0], color=TURUNCU, scale_factor=1.3), run_time=1.0)
        f5 = formul(r"\tfrac{2}{5}", r"\cdot", i0(yukari), "+", r"\tfrac{3}{5}", r"\cdot", i0(asagi), "=", i0(beklenen), boy=44)
        f5[0].set_color(MOR)
        f5[4].set_color(MOR)
        f5[2].set_color(MAVI)
        f5[6].set_color(MAVI)
        f5.scale_to_fit_width(min(f5.width, 6.3))
        f5.move_to([3.2, 0.9, 0])
        self.play(FadeIn(f5[0]), FadeIn(f5[1]), FadeIn(f5[3]), FadeIn(f5[4]), FadeIn(f5[5]), run_time=0.8)
        self.play(TransformFromCopy(ag.dugum[2][0], f5[2]), TransformFromCopy(ag.dugum[2][1], f5[6]), run_time=1.4)
        self.play(FadeIn(f5[7]), FadeIn(f5[8]), run_time=0.8)
        self.wait(1.2)

        # ---------- 6. kısa yol ----------
        self.anlat("Aynı sonuç kısa yoldan: 140 çarpı 1,1 = 154.", bekle=0)
        f6 = formul(i0(s140), r"\cdot", "1{,}1", "=", i0(kisa), boy=44)
        f6[0].set_color(MAVI)
        f6[2].set_color(SARI)
        f6.scale_to_fit_width(min(f6.width, 6.3))
        f6.move_to([3.2, -0.5, 0])
        self.play(Write(f6), run_time=1.4)
        self.play(Indicate(f5[8], color=TURUNCU), Indicate(f6[4], color=TURUNCU), run_time=1.2)
        self.wait(1.4)

        # ---------- 7. iskonto ----------
        self.anlat("Şimdi her fiyatı bugüne indirgeyelim:\nn adım sonraki fiyatı (1+r) üzeri n'ye böl.", bekle=0)
        self.play(FadeOut(f5), FadeOut(f6),
                  *[m.animate.set_opacity(1) for m in soluk],
                  ag.dal[(1, 0, "u")].animate.set_color(CIZGI),
                  ag.dal[(1, 0, "d")].animate.set_color(CIZGI),
                  run_time=1.0)
        f7 = formul(r"\tilde{S}(n)", "=", r"\dfrac{S(n)}{(1+r)^{n}}", boy=44)
        f7[0].set_color(MAVI)
        f7.move_to([3.2, 1.7, 0])
        et7 = yazi("iskontolu fiyat (discounted price)", 26, DIM).next_to(f7, DOWN, buff=0.45)
        self.play(Write(f7), run_time=1.4)
        self.play(FadeIn(et7, shift=UP * 0.15), run_time=0.8)
        self.wait(2.2)

        # ---------- 8. iskontolu fiyat martingale ----------
        self.anlat("İskontolu fiyatın beklenen değeri hiç değişmez:\nyarının ortalaması bugünün kendisidir.", bekle=0)
        self.play(FadeOut(et7), f7.animate.scale(0.8).move_to([3.2, 1.9, 0]), run_time=0.9)
        f8 = formul(r"E_{*}", r"\big(", r"\tilde{S}(n+1)", r"\mid", r"S(n)", r"\big)", "=", r"\tilde{S}(n)", boy=44)
        f8[0].set_color(MOR)
        f8[2].set_color(MAVI)
        f8[4].set_color(MAVI)
        f8[7].set_color(MAVI)
        f8.scale_to_fit_width(min(f8.width, 6.0))
        f8.move_to([3.2, 0.3, 0])
        self.play(Write(f8), run_time=1.6)
        k8 = kutu(f8)
        self.play(Create(k8), run_time=0.8)
        f8b = formul(r"\dfrac{%s}{1{,}1^{2}}" % i0(beklenen), "=", r"\dfrac{%s}{1{,}1}" % i0(s140), "=", sayi(iskonto2), boy=42)
        f8b.scale_to_fit_width(min(f8b.width, 6.3))
        f8b.move_to([3.2, -1.3, 0])
        self.play(FadeIn(f8b, shift=UP * 0.15), run_time=1.2)
        self.wait(2.0)

        # ---------- 9. martingale ----------
        self.anlat("Bu özelliğe martingale denir: adil oyun.\np yıldızın diğer adı martingale olasılığıdır.", bekle=0)
        self.play(FadeOut(f8b), FadeOut(f7), run_time=0.7)
        et9 = VGroup(yazi("martingale: iskontolu fiyat", 26, TURUNCU),
                     yazi("ortalamada yerinde sayar", 26, TURUNCU)).arrange(DOWN, buff=0.1)
        et9.move_to([3.2, -0.95, 0])
        self.play(FadeIn(et9, shift=UP * 0.15), run_time=1.0)
        self.wait(1.4)
        ps_f = formul(r"p_{*}", boy=44, renk=MOR)
        ps_t = VGroup(yazi("martingale olasılığı", 26, MOR),
                      yazi("(martingale probability)", 22, DIM)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        ps_g = VGroup(ps_f, ps_t).arrange(RIGHT, buff=0.4).move_to([3.2, -2.0, 0])
        self.play(FadeIn(ps_g, shift=UP * 0.15), run_time=1.0)
        self.wait(2.0)

from stil import *


def i0(x):
    return "%d" % round(x)


def blok_yerlestir(t):
    """Türetme bloğunu güvenli alanın ortasına koyar; taşarsa küçültür."""
    if t.width > 12.4:
        t.scale_to_fit_width(12.4)
    if t.height > 5.2:
        t.scale_to_fit_height(5.2)
    t.move_to([0, 0.15, 0])
    return t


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
        self.anlat("p yıldızı gerçek olasılığın yerine koyalım: risk-nötr dünya.", bekle=2.6)
        self.anlat("Orada hissenin beklenen fiyatı tam banka hesabı gibi büyür.", bekle=0)
        f1 = formul(r"E_{*}", r"\big(", "S(n)", r"\big)", "=", r"S(0)\,", r"(1+", "r", r")^{n}", boy=52)
        f1[0].set_color(MOR)
        f1[2].set_color(MAVI)
        f1[5].set_color(MAVI)
        f1[7].set_color(SARI)
        f1.move_to([0, 0.6, 0])
        self.play(Write(f1), run_time=1.6)
        self.wait(1.2)

        # ---------- 2. koşullu beklenen değer ----------
        self.anlat("Daha güçlüsü de doğru.", bekle=1.8)
        self.anlat("Bugünkü fiyatı biliyorsan,\nyarınki beklenen fiyat bugünkü çarpı 1 + r.", bekle=0)
        f2 = formul(r"E_{*}", r"\big(", r"S(n+1)", r"\mid", r"S(n)", r"\big)", "=", r"S(n)\,", r"(1+", "r", ")", boy=52)
        f2.scale_to_fit_width(min(f2.width, 12))
        f2[0].set_color(MOR)
        f2[2].set_color(MAVI)
        f2[4].set_color(MAVI)
        f2[7].set_color(MAVI)
        f2[9].set_color(SARI)
        f2.move_to([0, 0.6, 0])
        et2 = yazi("koşullu beklenen değer (conditional expectation)", 28, DIM).next_to(f2, DOWN, buff=0.6)
        self.play(ReplacementTransform(f1, f2), run_time=1.5)
        self.wait(1.3)
        self.anlat("Buna koşullu beklenen değer (conditional expectation) denir.", bekle=0)
        self.play(FadeIn(et2, shift=UP * 0.15), run_time=0.8)
        self.wait(1.5)

        # ---------- 3. ispat ----------
        self.anlat("İspat: bugünkü fiyat x olsun.", bekle=0)
        self.temizle(sure=0.6)
        kx = formul("x", boy=42).move_to([-2.2, 1.5, 0])
        ku = formul(r"x(1+u)", boy=42, renk=YESIL).move_to([1.2, 2.2, 0])
        kd = formul(r"x(1+d)", boy=42, renk=KIRMIZI).move_to([1.2, 0.8, 0])
        du = Line(kx.get_right() + RIGHT * 0.15, ku.get_left() + LEFT * 0.15, color=CIZGI, stroke_width=2.5)
        dd = Line(kx.get_right() + RIGHT * 0.15, kd.get_left() + LEFT * 0.15, color=CIZGI, stroke_width=2.5)
        pu = formul(r"p_{*}", boy=32, renk=MOR).move_to(du.get_center() + UP * 0.38)
        pd = formul(r"1-p_{*}", boy=32, renk=MOR).move_to(dd.get_center() + DOWN * 0.38)
        self.play(FadeIn(kx), run_time=0.6)
        self.wait(0.7)
        self.anlat("Yarın ya x(1+u) ya x(1+d).", bekle=0)
        self.play(Create(du), Create(dd), run_time=0.8)
        self.play(FadeIn(ku), FadeIn(kd), FadeIn(pu), FadeIn(pd), run_time=0.8)
        self.wait(0.4)
        self.anlat("Risk-nötr ortalaması x(1+r) eder; p yıldız tam bunu sağlar.", bekle=0)
        e3 = formul(r"p_{*}", r"\,x(1+", "u", ")", "+", r"(1-p_{*})", r"\,x(1+", "d", ")", "=", r"x\,(1+", "r", ")", boy=44)
        e3[0].set_color(MOR)
        e3[2].set_color(YESIL)
        e3[5].set_color(MOR)
        e3[7].set_color(KIRMIZI)
        e3[11].set_color(SARI)
        if e3.width > 11.8:
            e3.scale_to_fit_width(11.8)
        e3.move_to([0, -0.3, 0])
        self.play(TransformFromCopy(VGroup(pu, ku, pd, kd), e3), run_time=1.5)
        self.wait(0.8)

        # ---------- T1. ortalama denklemi nereden geliyor ----------
        ispat = VGroup(kx, ku, kd, du, dd, pu, pd, e3)
        t1a = formul(r"p_{*}\,x(1+u)+(1-p_{*})\,x(1+d)", "=", r"x\,\big(1+", r"p_{*}u+(1-p_{*})d", r"\big)", boy=44)
        t1b = formul(r"p_{*}u+(1-p_{*})d", "=", "r", boy=44, renk=TURUNCU)
        t1b[2].set_color(SARI)
        # son satır kendi başına okunur: "o hâlde x(1 + ...) = x(1 + r)" (önceki satırın devamı gibi durmasın)
        t1c = formul(r"\Rightarrow\;\; x\,\big(1+p_{*}u+(1-p_{*})d\big)", "=", r"x\,(1+", "r", ")", boy=44)
        t1c[3].set_color(SARI)
        t1 = blok_yerlestir(Turetme(t1a, t1b, t1c))
        self.play(FadeOut(ispat), run_time=0.6)
        self.play(FadeIn(t1.cubuk), FadeIn(t1.etiket), run_time=0.5)
        self.anlat("Nereden geliyor? x'i paranteze al; olasılıkların toplamı 1 eder.", bekle=0)
        self.play(Write(t1a), run_time=1.3)
        self.wait(1.0)
        self.anlat("İçeride kalan toplam, p yıldızın tanımı gereği r'dir.", bekle=0)
        self.play(t1a[3].animate.set_color(TURUNCU), run_time=0.6)
        self.play(TransformFromCopy(t1a[3], t1b[0]), FadeIn(t1b[1]), FadeIn(t1b[2]), run_time=1.2)
        self.play(Indicate(t1a[3], color=TURUNCU), run_time=0.8)
        self.wait(0.4)
        self.anlat("Sonuç: x çarpı (1 + r).", bekle=0)
        self.play(Write(t1c), run_time=1.0)
        self.wait(1.2)
        self.play(FadeOut(t1), FadeIn(ispat), run_time=0.7)

        # ---------- 4. sayılarla ----------
        self.anlat("Sayılarla görelim: u yüzde 40, d eksi yüzde 10, r yüzde 10.", bekle=0)
        self.temizle(sure=0.6)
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
        self.play(LaggedStart(*[FadeIn(ag.duzey(n)) for n in range(3)], lag_ratio=0.5), run_time=2.2)
        self.play(LaggedStart(*[FadeIn(m) for m in etik.values()], lag_ratio=0.15), run_time=1.2)
        self.anlat("Risk-nötr olasılık: 0,2 bölü 0,5 = 2/5.", bekle=0)
        pf = formul(r"p_{*}", "=", r"\dfrac{0{,}1-(-0{,}1)}{0{,}4-(-0{,}1)}", "=", r"\dfrac{2}{5}", boy=44)
        pf[0].set_color(MOR)
        pf[4].set_color(MOR)
        pf.scale_to_fit_width(min(pf.width, 6.3))
        pf.move_to([3.2, 1.6, 0])
        self.play(Write(pf), run_time=1.5)
        self.wait(1.0)

        # ---------- 5. hisse 140 ----------
        self.anlat("Hisse ilk adımda 140'a çıktı diyelim.", bekle=0)
        self.play(FadeOut(pf), run_time=0.6)
        vurgu = [ag.dugum[1][0], ag.dugum[2][0], ag.dugum[2][1],
                 ag.dal[(1, 0, "u")], ag.dal[(1, 0, "d")], etik[(1, 0, "u")], etik[(1, 0, "d")]]
        tum = list(ag.dugum[0]) + list(ag.dugum[1]) + list(ag.dugum[2]) + list(ag.dal.values()) + list(etik.values())
        soluk = [m for m in tum if m not in vurgu]
        self.play(*[m.animate.set_opacity(0.18) for m in soluk],
                  ag.dal[(1, 0, "u")].animate.set_color(TURUNCU),
                  ag.dal[(1, 0, "d")].animate.set_color(TURUNCU),
                  run_time=1.1)
        self.play(Indicate(ag.dugum[1][0], color=TURUNCU, scale_factor=1.3), run_time=0.9)
        self.anlat("Buradan ya 196'ya ya 126'ya gider.", bekle=1.8)
        self.anlat("Beklenen değer: 2/5 çarpı 196 artı 3/5 çarpı 126 = 154.", bekle=0)
        f5 = formul(r"\tfrac{2}{5}", r"\cdot", i0(yukari), "+", r"\tfrac{3}{5}", r"\cdot", i0(asagi), "=", i0(beklenen), boy=44)
        f5[0].set_color(MOR)
        f5[4].set_color(MOR)
        f5[2].set_color(MAVI)
        f5[6].set_color(MAVI)
        f5.scale_to_fit_width(min(f5.width, 6.3))
        f5.move_to([3.2, 0.9, 0])
        self.play(FadeIn(f5[0]), FadeIn(f5[1]), FadeIn(f5[3]), FadeIn(f5[4]), FadeIn(f5[5]), run_time=0.7)
        self.play(TransformFromCopy(ag.dugum[2][0], f5[2]), TransformFromCopy(ag.dugum[2][1], f5[6]), run_time=1.2)
        self.play(FadeIn(f5[7]), FadeIn(f5[8]), run_time=0.7)
        self.wait(0.6)

        # ---------- 6. kısa yol ----------
        self.anlat("Kısa yoldan: 140 çarpı 1,1 = 154. Aynı sonuç.", bekle=0)
        f6 = formul(i0(s140), r"\cdot", "1{,}1", "=", i0(kisa), boy=44)
        f6[0].set_color(MAVI)
        f6[2].set_color(SARI)
        f6.scale_to_fit_width(min(f6.width, 6.3))
        f6.move_to([3.2, -0.5, 0])
        self.play(Write(f6), run_time=1.3)
        self.play(Indicate(f5[8], color=TURUNCU), Indicate(f6[4], color=TURUNCU), run_time=1.1)
        self.wait(0.8)

        # ---------- 7. iskonto ----------
        self.anlat("Şimdi paranın zaman değerini temizleyelim.", bekle=0)
        self.play(FadeOut(f5), FadeOut(f6),
                  *[m.animate.set_opacity(1) for m in soluk],
                  ag.dal[(1, 0, "u")].animate.set_color(CIZGI),
                  ag.dal[(1, 0, "d")].animate.set_color(CIZGI),
                  run_time=1.0)
        self.wait(0.9)
        self.anlat("n adım sonraki fiyatı (1+r) üzeri n'ye böl: iskontolu fiyat.", bekle=0)
        f7 = formul(r"\tilde{S}(n)", "=", r"\dfrac{S(n)}{(1+r)^{n}}", boy=44)
        f7[0].set_color(MAVI)
        f7.move_to([3.2, 1.7, 0])
        et7 = yazi("iskontolu fiyat (discounted price)", 26, DIM).next_to(f7, DOWN, buff=0.45)
        self.play(Write(f7), run_time=1.3)
        self.play(FadeIn(et7, shift=UP * 0.15), run_time=0.7)
        self.wait(1.0)

        # ---------- 8. iskontolu fiyat martingale ----------
        self.anlat("İskontolu fiyatın beklenen değeri hiç değişmez.", bekle=0)
        self.play(FadeOut(et7), f7.animate.scale(0.8).move_to([3.2, 1.9, 0]), run_time=0.8)
        f8 = formul(r"E_{*}", r"\big(", r"\tilde{S}(n+1)", r"\mid", r"S(n)", r"\big)", "=", r"\tilde{S}(n)", boy=44)
        f8[0].set_color(MOR)
        f8[2].set_color(MAVI)
        f8[4].set_color(MAVI)
        f8[7].set_color(MAVI)
        f8.scale_to_fit_width(min(f8.width, 6.0))
        f8.move_to([3.2, 0.3, 0])
        self.play(Write(f8), run_time=1.4)
        self.anlat("Yarının ortalaması, bugünün kendisidir.", bekle=0)
        k8 = kutu(f8)
        self.play(Create(k8), run_time=0.7)
        self.wait(1.2)

        # ---------- T2. iskontolu martingale nereden geliyor ----------
        sahne8 = VGroup(ag, *etik.values(), f7, f8, k8)
        t2a = formul(r"E_{*}\big(\tilde{S}(n+1)\mid S(n)\big)", "=",
                     r"\dfrac{E_{*}\big(S(n+1)\mid S(n)\big)}{(1+r)^{n+1}}", boy=42)
        t2b = formul("=", r"\dfrac{S(n)\,(1+r)}{(1+r)^{n+1}}", boy=42)
        t2c = formul("=", r"\dfrac{S(n)}{(1+r)^{n}}", "=", r"\tilde{S}(n)", boy=42)
        t2c[3].set_color(MAVI)
        t2 = blok_yerlestir(Turetme(t2a, t2b, t2c))
        self.play(FadeOut(sahne8), run_time=0.6)
        self.play(FadeIn(t2.cubuk), FadeIn(t2.etiket), run_time=0.5)
        self.anlat("Nereden geliyor? Payda sabit bir sayıdır; beklentinin dışına çıkar.", bekle=0)
        self.play(Write(t2a), run_time=1.3)
        self.wait(1.1)
        self.anlat("Paydaki beklentiyi az önce bulduk: S(n) çarpı (1 + r).", bekle=0)
        self.play(t2a[2].animate.set_color(TURUNCU), run_time=0.5)
        self.play(TransformFromCopy(t2a[2], t2b[1]), FadeIn(t2b[0]), run_time=1.2)
        self.wait(1.0)
        self.anlat("Bir (1 + r) sadeleşir; geriye bugünkü iskontolu fiyat kalır.", bekle=0)
        self.play(TransformFromCopy(t2b, t2c[:2]), run_time=1.1)
        self.play(Write(t2c[2:]), run_time=0.7)
        self.play(Indicate(t2c[3], color=TURUNCU), run_time=0.8)
        self.wait(0.5)
        self.play(FadeOut(t2), FadeIn(sahne8), run_time=0.7)

        f8b = formul(r"\dfrac{%s}{1{,}1^{2}}" % i0(beklenen), "=", r"\dfrac{%s}{1{,}1}" % i0(s140), "=", sayi(iskonto2), boy=42)
        f8b.scale_to_fit_width(min(f8b.width, 6.3))
        f8b.move_to([3.2, -1.3, 0])
        self.anlat("Sağlama: 154 bölü 1,21 ile 140 bölü 1,1 aynı: 127,27.", bekle=0)
        self.play(FadeIn(f8b, shift=UP * 0.15), run_time=1.1)
        self.wait(1.2)

        # ---------- 9. martingale ----------
        self.anlat("Bu özelliğe martingale denir: adil oyun.", bekle=0)
        self.play(FadeOut(f8b), FadeOut(f7), run_time=0.6)
        et9 = VGroup(yazi("martingale: iskontolu fiyat", 26, TURUNCU),
                     yazi("ortalamada yerinde sayar", 26, TURUNCU)).arrange(DOWN, buff=0.1)
        et9.move_to([3.2, -0.95, 0])
        self.play(FadeIn(et9, shift=UP * 0.15), run_time=0.9)
        self.wait(0.6)
        self.anlat("Ortalamada ne kazanırsın ne kaybedersin.", bekle=1.8)
        self.anlat("Bu yüzden p yıldızın diğer adı martingale olasılığıdır.", bekle=0)
        ps_f = formul(r"p_{*}", boy=44, renk=MOR)
        ps_t = VGroup(yazi("martingale olasılığı", 26, MOR),
                      yazi("(martingale probability)", 22, DIM)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        ps_g = VGroup(ps_f, ps_t).arrange(RIGHT, buff=0.4).move_to([3.2, -2.0, 0])
        self.play(FadeIn(ps_g, shift=UP * 0.15), run_time=0.9)
        self.wait(1.4)

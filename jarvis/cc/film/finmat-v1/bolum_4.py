from stil import *


def zaman_cizgisi(x0=-3.2, x1=3.2, y=1.0):
    """0 ve 1 noktalı yatay zaman çizgisi; (grup, nokta0, nokta1) döner."""
    cizgi = Line([-4.6, y, 0], [4.6, y, 0], color=CIZGI, stroke_width=4)
    n0 = Dot([x0, y, 0], color=INK, radius=0.12)
    n1 = Dot([x1, y, 0], color=INK, radius=0.12)
    e0 = formul("0", boy=42).next_to(n0, DOWN, buff=0.2)
    e1 = formul("1", boy=42).next_to(n1, DOWN, buff=0.2)
    return VGroup(cizgi, n0, n1, e0, e1), n0, n1


class Bolum4(Bolum):
    NO = 4
    BASLIK = "Forward sözleşmesi"
    HAFTA = "hafta 2"

    def govde(self):
        S0, r, F = 35, 0.08, 39.20
        borc_geri = S0 * (1 + r)          # 37,80
        kar = F - borc_geri               # 1,40

        # ---- 1 ----
        tanim = yazi("forward sözleşmesi (forward contract)", 30, TURUNCU, True).move_to([0, 2.4, 0])
        zg, n0, n1 = zaman_cizgisi()
        et0 = yazi("bugün: F sabitlenir", 26, INK).next_to(n0, UP, buff=0.3)
        et1 = yazi("teslim tarihi (delivery date)", 26, INK).next_to(n1, UP, buff=0.3)
        self.anlat("İki kişi bugün anlaşıyor: alışveriş ileride yapılacak.", bekle=0)
        self.play(Create(zg[0]), run_time=1.0)
        self.wait(1.8)
        self.anlat("Ama fiyat bugünden sabit. Bu fiyata F diyelim.", bekle=0)
        self.play(FadeIn(VGroup(*zg[1:])), FadeIn(et0, shift=UP * 0.15), FadeIn(et1, shift=UP * 0.15), run_time=1.0)
        self.wait(1.1)
        self.anlat("Bu anlaşmaya forward sözleşmesi (forward contract) denir.", bekle=0)
        self.play(FadeIn(tanim, shift=DOWN * 0.2), run_time=0.8)
        self.wait(2.0)

        # ---- 2 ----
        k1 = yazi("uzun (long): F öder, hisseyi alır", 24, YESIL)
        k2 = yazi("kısa (short): hisseyi verir, F alır", 24, KIRMIZI)
        k1.move_to([-3.3, -0.4, 0])
        k2.move_to([3.3, -0.4, 0])
        c1 = SurroundingRectangle(k1, color=YESIL, buff=0.2, corner_radius=0.08, stroke_width=2)
        c2 = SurroundingRectangle(k2, color=KIRMIZI, buff=0.2, corner_radius=0.08, stroke_width=2)
        self.anlat("Almayı kabul eden taraf uzun pozisyondadır (long forward).", bekle=0)
        self.play(Create(c1), FadeIn(k1), run_time=0.8)
        self.wait(2.0)
        self.anlat("Satmayı kabul eden taraf kısa pozisyondadır (short forward).", bekle=0)
        self.play(Create(c2), FadeIn(k2), run_time=0.8)
        self.wait(2.0)
        self.anlat("Sözleşmeye girerken kimse kimseye para ödemez.", bekle=2.1)

        # ---- 3 ----
        f1 = formul("S(1)", "-", "F", boy=46)
        f1[0].set_color(MAVI)
        f1.move_to([-3.3, -1.7, 0])
        f2 = formul("F", "-", "S(1)", boy=46)
        f2[2].set_color(MAVI)
        f2.move_to([3.3, -1.7, 0])
        f1.set_color(YESIL)
        f2.set_color(YESIL)
        self.anlat("Teslim günü hisse F'den pahalıysa uzun taraf kazanır: S(1) - F.", bekle=0)
        self.play(TransformFromCopy(k1, f1), run_time=1.0)
        self.play(Indicate(f1, color=YESIL), run_time=0.8)
        self.wait(1.0)
        self.anlat("Ucuzsa kısa taraf kazanır: F - S(1).", bekle=0)
        self.play(TransformFromCopy(k2, f2), run_time=1.0)
        self.play(Indicate(f2, color=YESIL), run_time=0.8)
        self.wait(0.6)

        # ---- 4 ----
        self.anlat("Peki F'yi kim belirler? Rastgele seçilebilir mi?", bekle=0)
        self.temizle(sure=0.6)
        self.wait(1.4)
        veri = VGroup(
            formul("S(0)", "=", "\\$" + sayi(S0, 0), boy=42),
            formul("r", "=", "8\\%", boy=42),
            formul("F", "=", "\\$" + sayi(F, 2), boy=42),
        )
        veri[0][0].set_color(MAVI)
        veri[1][0].set_color(SARI)
        veri[1][2].set_color(SARI)
        veri.arrange(RIGHT, buff=1.0).move_to([0, 2.3, 0])
        zg2, m0, m1 = zaman_cizgisi(y=1.15)
        self.anlat("Deneyelim: hisse 35 dolar, faiz yüzde 8, forward fiyatı 39,20.", bekle=0)
        self.play(FadeIn(veri, shift=DOWN * 0.15), Create(zg2[0]), run_time=1.0)
        self.play(FadeIn(VGroup(*zg2[1:])), run_time=0.6)
        self.wait(1.6)

        # ---- 5 ----
        def satir(f, ek=None, renk=INK):
            g = VGroup(f)
            if ek is not None:
                g.add(yazi(ek, 26, renk))
            return g.arrange(RIGHT, buff=0.35)

        r1 = satir(formul("+" + sayi(S0, 0), boy=40, renk=SARI), "borç", SARI)
        r2 = satir(formul("-" + sayi(S0, 0), boy=40, renk=MAVI), "hisse alımı", MAVI)
        r3 = VGroup(yazi("kısa forward", 26, KIRMIZI))
        sol = VGroup(r1, r2, r3).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        sol.move_to([-3.5, -0.4, 0])
        sol.align_to(m0, LEFT).shift(LEFT * 0.6)
        cizg = Line(sol.get_corner(DL) + DOWN * 0.12, sol.get_corner(DL) + DOWN * 0.12 + RIGHT * 3.4,
                    color=CIZGI, stroke_width=2)
        top0 = formul("0", boy=42, renk=TURUNCU).next_to(cizg, DOWN, buff=0.2).align_to(sol, LEFT)
        self.anlat("Bugün 35 dolar borç al ve hisseyi al.", bekle=0)
        self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.1) for x in (r1, r2)], lag_ratio=0.5), run_time=1.2)
        self.wait(0.8)
        self.anlat("Aynı anda kısa forward sözleşmesine gir:\nhisseyi 39,20'ye satacaksın.", bekle=0)
        self.play(FadeIn(r3, shift=DOWN * 0.1), run_time=0.6)
        self.wait(2.2)
        self.anlat("Cebinden hiç para çıkmadı.", bekle=0)
        self.play(Create(cizg), FadeIn(top0), run_time=0.8)
        self.play(Circumscribe(top0, color=TURUNCU), run_time=0.8)
        self.wait(0.5)

        # ---- 6 ----
        s1 = formul("+" + sayi(F, 2), boy=40, renk=KIRMIZI)
        s2 = formul("-" + sayi(S0, 0), "\\cdot", sayi(1 + r, 2), "=", "-" + sayi(borc_geri, 2), boy=38)
        s2[0].set_color(SARI)
        s1.set_color(INK)
        s2.set_color(INK)
        sag = VGroup(s1, s2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        sag.move_to([3.1, -0.3, 0])
        e_s1 = yazi("teslim", 26, KIRMIZI).next_to(s1, RIGHT, buff=0.3)
        e_s2 = yazi("borç + faiz", 26, SARI).next_to(s2, DOWN, buff=0.15).align_to(s2, LEFT)
        self.anlat("Teslim günü hisseyi ver, 39,20 doları al.", bekle=0)
        self.play(FadeIn(s1, shift=DOWN * 0.1), FadeIn(e_s1), run_time=1.0)
        self.wait(1.0)
        self.anlat("Borç faiziyle 35 çarpı 1,08 = 37,80 oldu; onu öde.", bekle=0)
        self.play(FadeIn(s2, shift=DOWN * 0.1), FadeIn(e_s2), run_time=1.2)
        self.wait(1.8)

        # ---- 7 ----
        sonuc = formul(sayi(F, 2), "-", sayi(borc_geri, 2), "=", sayi(kar, 2), boy=40)
        sonuc[4].set_color(YESIL)
        sonuc.move_to([3.2, -2.0, 0])
        sk = kutu(sonuc, TURUNCU)
        arb = yazi("arbitraj", 28, KIRMIZI, True).next_to(sk, LEFT, buff=0.35)
        self.anlat("Elinde 1,40 dolar kaldı. Risk yok, sermaye yok.", bekle=0)
        self.play(FadeIn(sonuc, shift=UP * 0.1), run_time=1.0)
        self.wait(1.2)
        self.anlat("Bu arbitrajdır; demek ki 39,20 piyasada yaşayamaz.", bekle=0)
        self.play(Create(sk), FadeIn(arb, shift=RIGHT * 0.15), run_time=0.8)
        self.wait(2.2)

        # ---- 8 ----
        self.anlat("Kârı sıfırlayan tek fiyat: borcun büyüdüğü değer.", bekle=0)
        self.temizle(sure=0.8)
        self.wait(1.2)
        son = formul("F", "=", "S(0)", "\\,(1 + r)", "=", sayi(S0, 0), "\\cdot", sayi(1 + r, 2), "=",
                     sayi(S0 * (1 + r), 2), boy=54)
        son[2].set_color(MAVI)
        son[3].set_color(SARI)
        son.scale_to_fit_width(12)
        son.move_to([0, 0.15, 0])
        self.anlat("Arbitrajsız forward fiyatı: F = S(0)(1 + r) = 37,80.", bekle=0)
        self.play(Write(son), run_time=1.6)
        kk = kutu(son, TURUNCU)
        self.play(Create(kk), run_time=0.8)
        self.wait(1.2)

        # ---- T: nereden geliyor? (sonuç formülü üstte kalır, blok ortada) ----
        def kosul(isaret):
            m = formul("F", isaret, "S(0)", "(1+r)", boy=42)
            m[2].set_color(MAVI)
            m[3].set_color(SARI)
            return m

        def kar_satiri(*parca):
            m = formul(*parca, boy=42)
            for i, p in enumerate(parca):
                if p == "S(0)":
                    m[i].set_color(MAVI)
                elif p == "(1+r)":
                    m[i].set_color(SARI)
            m[-1].set_color(YESIL)
            return m

        q1 = kosul(">")
        p1 = kar_satiri("\\Rightarrow\\;", "F", "-", "S(0)", "(1+r)", ">", "0")
        a1 = yazi("borçla hisse al, kısa forward", 24, DIM)
        q2 = kosul("<")
        p2 = kar_satiri("\\Rightarrow\\;", "S(0)", "(1+r)", "-", "F", ">", "0")
        a2 = yazi("açığa sat, faize yatır, uzun forward", 24, DIM)
        q3 = formul("\\Rightarrow\\;", "F", "=", "S(0)", "\\,(1+r)", boy=44)
        q3[3].set_color(MAVI)
        q3[4].set_color(SARI)

        def sira(q, p, a):
            ust = VGroup(q, p).arrange(RIGHT, buff=0.45)
            a.next_to(ust, DOWN, buff=0.14).align_to(ust, LEFT)
            return VGroup(ust, a)

        sat1 = sira(q1, p1, a1)
        sat2 = sira(q2, p2, a2)
        t = Turetme(sat1, sat2, q3, aralik=0.4)
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        t.move_to([0, -0.35, 0])
        kq3 = kutu(q3, TURUNCU)

        son_grup = VGroup(son, kk)
        self.play(son_grup.animate.scale(0.72).move_to([0, 2.3, 0]), run_time=0.8)
        self.play(FadeIn(t.cubuk), FadeIn(t.etiket), run_time=0.5)

        self.anlat("Nereden geliyor? F fazla yüksekse az önceki strateji kâr bırakır.", bekle=0)
        self.play(Write(q1), run_time=1.0)
        self.play(FadeIn(p1, shift=RIGHT * 0.1), FadeIn(a1), run_time=1.0)
        self.wait(1.4)

        self.anlat("F fazla düşükse strateji ters döner:\naçığa sat, faize yatır, uzun forward al.", bekle=0)
        self.play(TransformMatchingTex(q1.copy(), q2), run_time=1.0)
        self.play(FadeIn(p2, shift=RIGHT * 0.1), FadeIn(a2), run_time=1.0)
        self.wait(1.6)

        self.anlat("İki yönde de kâr kalmaması için tek seçenek eşitliktir.", bekle=0)
        self.play(TransformMatchingTex(q2.copy(), q3), run_time=1.2)
        self.play(Create(kq3), Indicate(son[:4], color=TURUNCU), run_time=0.8)
        self.wait(1.2)

        self.play(FadeOut(t), FadeOut(kq3), run_time=0.6)
        self.play(son_grup.animate.scale(1 / 0.72).move_to([0, 0.15, 0]), run_time=0.8)

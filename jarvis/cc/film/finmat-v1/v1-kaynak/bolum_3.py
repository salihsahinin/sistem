from stil import *


class Bolum3(Bolum):
    NO = 3
    BASLIK = "Portföy, getiri, risk"
    HAFTA = "hafta 1"

    def govde(self):
        # ---------- girdi ve hesap ----------
        A0, A1, S0 = 100, 115, 70
        S1u, S1d = 95, 60
        pu, pd = 0.65, 0.35
        x, y = 40, 42
        V0 = x * S0 + y * A0
        Vu = x * S1u + y * A1
        Vd = x * S1d + y * A1
        Ku = (Vu - V0) / V0
        Kd = (Vd - V0) / V0
        EK = pu * Ku + pd * Kd
        sig = sqrt(pu * (Ku - EK) ** 2 + pd * (Kd - EK) ** 2)
        Kt = A1 / A0 - 1

        # ---------- 1 ----------
        self.anlat("Portföy: x adet hisse ve y adet tahvil. Değeri V ile gösterilir.", bekle=0)
        f1 = formul("V(n)", "=", "x", r"\,S(n)", "+", "y", r"\,A(n)", boy=46)
        f1[2].set_color(MAVI); f1[3].set_color(MAVI)
        f1[5].set_color(SARI); f1[6].set_color(SARI)
        f1.move_to([0, 0.9, 0])
        tan = yazi("portföy (portfolio)", 28, DIM).next_to(f1, DOWN, buff=0.45)
        self.play(Write(f1), run_time=1.6)
        self.play(FadeIn(tan, shift=UP * 0.15), run_time=0.8)
        self.wait(1.5)

        # ---------- 2 ----------
        self.anlat("Örnek: 40 hisse, 42 tahvil. Bugünkü değer 7000 dolar.", bekle=0)
        self.play(FadeOut(tan), f1.animate.move_to([0, 1.2, 0]), run_time=0.8)
        f2 = formul("V(0)", "=", "%d" % x, r"\cdot", "%d" % S0, "+", "%d" % y, r"\cdot", "%d" % A0,
                    "=", "%d" % V0, boy=46)
        f2[2].set_color(MAVI); f2[4].set_color(MAVI)
        f2[6].set_color(SARI); f2[8].set_color(SARI)
        f2.move_to([0, -0.4, 0])
        self.play(Write(f2), run_time=1.6)
        kb = kutu(f2[10])
        self.play(Create(kb), run_time=0.8)
        self.wait(2.6)

        # ---------- 3 ----------
        self.temizle(sure=0.6)
        self.anlat("Yarın iki olasılık var; portföyün de iki değeri olur.", bekle=0)
        ag = Agac([["%d" % V0], ["%d" % Vu, "%d" % Vd]], birlesen=False, dx=3.2, dy=2.4, boy=42)
        ag.move_to([-3.8, 0.2, 0])
        ag.dugum[0][0].set_color(INK)
        pm_u = ag.dal_etiket(0, 0, "u", r"0{,}65", boy=30)
        pm_d = ag.dal_etiket(0, 0, "d", r"0{,}35", boy=30)
        self.play(FadeIn(ag.dugum[0][0]), run_time=0.6)
        self.play(LaggedStart(*[Create(ag.dal[(0, 0, "u")]), Create(ag.dal[(0, 0, "d")])], lag_ratio=0.15),
                  FadeIn(ag.dugum[1][0]), FadeIn(ag.dugum[1][1]), run_time=1.2)
        self.play(FadeIn(pm_u), FadeIn(pm_d), run_time=0.8)
        acu = formul("%d" % x, r"\cdot", "%d" % S1u, "+", "%d" % y, r"\cdot", "%d" % A1, boy=34, renk=INK)
        acd = formul("%d" % x, r"\cdot", "%d" % S1d, "+", "%d" % y, r"\cdot", "%d" % A1, boy=34, renk=INK)
        for a_ in (acu, acd):
            a_[2].set_color(MAVI); a_[5].set_color(SARI)
        acu.next_to(ag.dugum[1][0], RIGHT, buff=0.35)
        acd.next_to(ag.dugum[1][1], RIGHT, buff=0.35)
        self.play(FadeIn(acu, shift=LEFT * 0.15), FadeIn(acd, shift=LEFT * 0.15), run_time=1.0)
        self.wait(1.6)

        # ---------- 4 ----------
        self.anlat("Getiri (return): kazancın başlangıç değerine oranı.", bekle=0)
        self.play(FadeOut(acu), FadeOut(acd), run_time=0.6)
        fk = formul("K_V", "=", r"\dfrac{V(1)-V(0)}{V(0)}", boy=46).move_to([3.7, 0.2, 0])
        tk = yazi("getiri (return)", 26, DIM).next_to(fk, DOWN, buff=0.4)
        self.play(Write(fk), run_time=1.4)
        self.play(FadeIn(tk), run_time=0.6)
        kud = formul("0{,}23", boy=38, renk=YESIL).next_to(ag.dugum[1][0], RIGHT, buff=0.35)
        kdd = formul("0{,}03", boy=38, renk=INK).next_to(ag.dugum[1][1], RIGHT, buff=0.35)
        self.play(TransformFromCopy(fk[2], kud), TransformFromCopy(fk[2], kdd), run_time=1.4)
        self.wait(2.0)

        # ---------- 5 ----------
        self.temizle(sure=0.6)
        self.anlat("Beklenen getiri: iki değerin olasılıklarla tartılmış ortalaması.", bekle=0)
        fe = formul(r"E(K_V)", "=", r"0{,}65", r"\cdot", sayi(Ku, 4), "+", r"0{,}35", r"\cdot", sayi(Kd, 4),
                    "=", sayi(EK, 4), boy=46)
        fe[2].set_color(MOR); fe[6].set_color(MOR)
        fe[4].set_color(YESIL); fe[8].set_color(YESIL)
        fe.scale_to_fit_width(min(fe.width, 12.4)).move_to([0, 0.9, 0])
        self.play(Write(fe), run_time=1.8)
        self.wait(1.0)
        fy = formul(r"E(K_V)", r"\approx", r"\%16", boy=64).move_to([0, -0.8, 0])
        self.play(TransformFromCopy(fe[10], fy[2]), FadeIn(fy[0]), FadeIn(fy[1]), run_time=1.2)
        kb5 = kutu(fy)
        self.play(Create(kb5), run_time=0.8)
        self.wait(3.0)

        # ---------- 6 ----------
        self.temizle(sure=0.6)
        self.anlat("Risk: getirinin standart sapması. Getiri ortalamadan ne kadar saçılıyor?", bekle=0)
        ol = 33.3  # birim başına ekran uzunluğu (0..0,30 -> -5..5)
        X = lambda v: -5 + v * ol
        eks = Line([X(0), 1.2, 0], [X(0.30), 1.2, 0], color=CIZGI, stroke_width=3)
        tik = VGroup()
        for v, t in ((0, "0"), (0.15, "0{,}15"), (0.30, "0{,}30")):
            c = Line([X(v), 1.08, 0], [X(v), 1.32, 0], color=CIZGI, stroke_width=3)
            l = formul(t, boy=30, renk=DIM).next_to(c, DOWN, buff=0.2)
            tik.add(c, l)
        self.play(Create(eks), FadeIn(tik), run_time=1.2)
        nd = Dot([X(Kd), 1.2, 0], radius=0.1 + 0.4 * pd, color=MAVI)
        nu = Dot([X(Ku), 1.2, 0], radius=0.1 + 0.4 * pu, color=YESIL)
        etd = formul("0{,}03", boy=36, renk=MAVI).next_to(nd, UP, buff=0.3)
        etu = formul("0{,}23", boy=36, renk=YESIL).next_to(nu, UP, buff=0.3)
        self.play(FadeIn(nd, scale=0.5), FadeIn(nu, scale=0.5), FadeIn(etd), FadeIn(etu), run_time=1.0)
        cent = Line([X(EK), 1.1, 0], [X(EK), 1.75, 0], color=MOR, stroke_width=5)
        cet = formul(r"E(K_V)", boy=36, renk=MOR).next_to(cent, UP, buff=0.12)
        self.play(Create(cent), FadeIn(cet), run_time=1.0)
        ok1 = DoubleArrow([X(Kd) + 0.3, 0.3, 0], [X(EK) - 0.05, 0.3, 0], color=KIRMIZI, buff=0,
                          stroke_width=3, tip_length=0.15)
        ok2 = DoubleArrow([X(EK) + 0.05, 0.3, 0], [X(Ku) - 0.3, 0.3, 0], color=YESIL, buff=0,
                          stroke_width=3, tip_length=0.15)
        self.play(GrowFromCenter(ok1), GrowFromCenter(ok2), run_time=1.2)
        self.wait(1.6)

        # ---------- 7 ----------
        self.anlat("Bu portföyde risk yaklaşık yüzde 9,5.", bekle=0)
        fs = formul(r"\sigma_V", "=", r"\sqrt{0{,}65\,(%s - %s)^2 + 0{,}35\,(%s - %s)^2}" %
                    (sayi(Ku, 4), sayi(EK, 4), sayi(Kd, 4), sayi(EK, 4)), boy=44)
        fs.scale_to_fit_width(12).move_to([0, -0.5, 0])
        fr = formul(r"\sigma_V", r"\approx", sayi(sig, 3), boy=60).move_to([0, -1.7, 0])
        self.play(Write(fs), run_time=2.0)
        self.play(TransformFromCopy(fs[0], fr[0]), FadeIn(fr[1]), FadeIn(fr[2]), run_time=1.2)
        kb7 = kutu(fr)
        self.play(Create(kb7), run_time=0.8)
        self.wait(2.0)

        # ---------- 8 ----------
        self.anlat("Tamamı tahvil olsaydı risk sıfır, getiri yüzde 15 olurdu. Risk, getirinin bedelidir.", bekle=0)
        self.play(FadeOut(fs), FadeOut(fr), FadeOut(kb7), FadeOut(ok1), FadeOut(ok2), FadeOut(cent), FadeOut(cet),
                  FadeOut(etd), FadeOut(etu), run_time=0.8)
        hedef = Dot([X(Kt), 1.2, 0], radius=0.24, color=SARI)
        self.play(Transform(nd, hedef.copy()), Transform(nu, hedef.copy()), run_time=1.6)
        s0 = formul(r"\sigma", "=", "0", boy=48).move_to([0, -0.6, 0])
        gt = formul(r"\%15", boy=44, renk=SARI).next_to(hedef, UP, buff=0.3)
        self.play(FadeIn(gt), Write(s0), run_time=1.2)
        self.wait(5.5)

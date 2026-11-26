from stil import *


class Bolum5(Bolum):
    NO = 5
    BASLIK = "Opsiyon fiyatlama: replikasyon"
    HAFTA = "hafta 2"

    def govde(self):
        # ---------- girdi ve hesap ----------
        A0, A1 = 100, 108
        S0, Su, Sd = 100, 130, 90
        X = 100
        Cu, Cd = max(Su - X, 0), max(Sd - X, 0)
        x = (Cu - Cd) / (Su - Sd)
        y = (Cu - x * Su) / A1
        C0 = x * S0 + y * A0

        # ---------- 1 ----------
        tanim = yazi("alım opsiyonu (call option)", 40, TURUNCU, True).move_to([0, 1.2, 0])
        xf = formul("X", "=", "%d" % X, boy=64)
        xf[0].set_color(TURUNCU)
        xf.move_to([0, -0.2, 0])
        xet = yazi("kullanım fiyatı (strike price)", 30, DIM).next_to(xf, DOWN, buff=0.4)
        self.anlat("Forward bir zorunluluktu. Şimdi bir hak tanımlayalım.")
        self.anlat("Alım opsiyonu (call option): hisseyi ileride\nX fiyatından alma hakkı.", bekle=0)
        self.play(FadeIn(tanim, shift=DOWN * 0.2), run_time=1.0)
        self.wait(1.6)
        self.anlat("X'e kullanım fiyatı (strike price) denir. Burada X = 100.", bekle=0)
        self.play(Write(xf), run_time=1.0)
        self.play(FadeIn(xet, shift=UP * 0.15), run_time=0.8)
        self.wait(1.0)

        # ---------- 2 ----------
        self.temizle()
        sol = Agac([[S0], [Su, Sd]], birlesen=False, dx=2.4, dy=2.3, boy=46, renk=MAVI)
        sag = Agac([["C(0)=?"], [Cu, Cd]], birlesen=False, dx=2.4, dy=2.3, boy=46, renk=TURUNCU)
        sol.move_to([-3.9, 0.1, 0])
        sag.move_to([3.5, 0.1, 0])
        et1 = yazi("hisse S", 28, MAVI).next_to(sol, UP, buff=0.35)
        et2 = yazi("opsiyon C", 28, TURUNCU).next_to(sag, UP, buff=0.35)
        et1.align_to(et2, UP)
        self.anlat("Yarın hisse 130 olursa: 100'e alır, 130'a satarsın.\nKazanç 30.", bekle=0)
        self.play(FadeIn(sol), FadeIn(et1), run_time=1.0)
        self.play(FadeIn(sag), FadeIn(et2), run_time=1.0)
        d_up = sol.dugum[1][0]
        c_up = sag.dugum[1][0]
        ok = Arrow(d_up.get_right() + RIGHT * 0.25, c_up.get_left() + LEFT * 0.25,
                   color=CIZGI, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.1)
        ok_et = formul("%d-%d" % (Su, X), boy=42, renk=YESIL).next_to(ok, UP, buff=0.15)
        self.play(GrowArrow(ok), FadeIn(ok_et), run_time=1.2)
        self.anlat("Hisse 90 olursa hakkı kullanmazsın. Kazanç 0.")
        self.anlat("Opsiyonun yarınki değeri 30 ya da 0:\nbuna getiri tablosu (payoff) denir.", bekle=0)
        self.play(Indicate(c_up, color=YESIL, scale_factor=1.3), run_time=1.0)
        self.wait(2.2)

        # ---------- 3 ----------
        self.anlat("Soru: bu hakka bugün kaç dolar ödenir?", bekle=0)
        self.play(Indicate(sag.dugum[0][0], color=KIRMIZI, scale_factor=1.5), run_time=1.2)
        self.wait(1.0)
        self.anlat("İlginç olan şu: yukarı çıkma olasılığını bile bilmiyoruz.", bekle=0)
        self.play(Indicate(sag.dugum[0][0], color=KIRMIZI, scale_factor=1.5), run_time=1.2)
        self.wait(1.6)

        # ---------- 4 ----------
        agaclar = VGroup(sol, sag, et1, et2)
        self.anlat("Fikir: opsiyonu taklit eden bir portföy kur.", bekle=0)
        self.play(FadeOut(ok), FadeOut(ok_et), run_time=0.6)
        self.play(agaclar.animate.scale(0.9).move_to([0, 1.5, 0]), run_time=1.5)
        rep = formul("x\\,S(1)", "+", "y\\,A(1)", "=", "C(1)", boy=52)
        rep[0].set_color(MAVI)
        rep[2].set_color(SARI)
        rep[4].set_color(TURUNCU)
        rep.move_to([0, -1.1, 0])
        rep_et = yazi("replikasyon (replicating portfolio)", 28, TURUNCU).next_to(rep, DOWN, buff=0.5)
        self.anlat("x hisse ve y tahvil; yarın her iki durumda\nda opsiyon kadar etsin.", bekle=0)
        self.play(Write(rep), run_time=1.5)
        self.wait(1.5)
        self.anlat("Buna replikasyon (replicating portfolio) denir.", bekle=0)
        self.play(FadeIn(rep_et, shift=UP * 0.15), run_time=0.8)
        self.wait(1.2)

        # ---------- 5 ----------
        self.anlat("Yukarı durumda: 130x + 108y = 30.", bekle=0)
        e1 = formul("%d\\,x" % Su, "+", "%d\\,y" % A1, "=", "%d" % Cu, boy=48)
        e2 = formul("%d\\,x" % Sd, "+", "%d\\,y" % A1, "=", "%d" % Cd, boy=48)
        for e in (e1, e2):
            e[0].set_color(MAVI)
            e[2].set_color(SARI)
        eqs = VGroup(e1, e2).arrange(DOWN, buff=0.4)
        eqs.move_to([0, -1.65, 0])
        self.play(FadeOut(rep_et), ReplacementTransform(rep, e1), run_time=1.2)
        self.wait(0.8)
        self.anlat("Aşağı durumda: 90x + 108y = 0.", bekle=0)
        self.play(FadeIn(e2, shift=UP * 0.2), run_time=0.8)
        self.wait(1.2)
        self.anlat("İki denklem, iki bilinmeyen.")

        # ---------- 6 ----------
        self.anlat("Taraf tarafa çıkar: 40x = 30, yani x = 0,75.", bekle=0)
        fark = formul("%d\\,x" % (Su - Sd), "=", "%d" % (Cu - Cd), boy=56)
        fark[0].set_color(MAVI)
        fark.move_to([0, -1.2, 0])
        self.play(ReplacementTransform(eqs, fark), run_time=1.5)
        self.wait(0.3)
        xs = formul("x", "=", sayi(x, 2), boy=52)
        xs[0].set_color(MAVI)
        xs[2].set_color(MAVI)
        ys = formul("y", "=", "-" + sayi(abs(y), 3), boy=52)
        ys[0].set_color(SARI)
        ys[2].set_color(SARI)
        res = VGroup(xs, ys).arrange(RIGHT, buff=1.2).move_to([0, -2.1, 0])
        self.play(TransformFromCopy(fark, xs), run_time=1.2)
        self.wait(0.5)
        self.anlat("İkinci denklemden y = -0,625. Eksi işareti borç demek.", bekle=0)
        self.play(FadeIn(ys, shift=UP * 0.2), run_time=1.0)
        self.wait(1.8)

        # ---------- 7 ----------
        self.anlat("Yani 0,75 hisse al, 62,5 dolar borçlan.", bekle=0)
        self.play(FadeOut(fark), FadeOut(xs), FadeOut(ys), run_time=0.8)
        self.wait(1.4)
        self.anlat("Sağlama: bu portföy yarın tam 30 ya da tam 0 ediyor.", bekle=0)
        v1 = formul(sayi(x, 2), "\\cdot", "%d" % Su, "-", sayi(abs(y), 3), "\\cdot", "%d" % A1, "=", "%d" % Cu,
                    boy=44)
        v2 = formul(sayi(x, 2), "\\cdot", "%d" % Sd, "-", sayi(abs(y), 3), "\\cdot", "%d" % A1, "=", "%d" % Cd,
                    boy=44)
        for v in (v1, v2):
            v[0].set_color(MAVI)
            v[4].set_color(SARI)
        vs = VGroup(v1, v2).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, -1.65, 0])
        n1 = Dot(radius=0.11, color=YESIL).next_to(v1, RIGHT, buff=0.35)
        n2 = Dot(radius=0.11, color=YESIL).next_to(v2, RIGHT, buff=0.35)
        self.play(Write(v1), run_time=1.2)
        self.play(FadeIn(n1, scale=0.5), Indicate(sag.dugum[1][0], color=YESIL), run_time=0.8)
        self.play(Write(v2), run_time=1.2)
        self.play(FadeIn(n2, scale=0.5), Indicate(sag.dugum[1][1], color=YESIL), run_time=0.8)
        self.wait(1.5)

        # ---------- 8 ----------
        self.anlat("Yarın her durumda aynı değerdeler.", bekle=0)
        self.play(FadeOut(vs), FadeOut(n1), FadeOut(n2), run_time=0.8)
        self.wait(1.1)
        h1 = formul("C(0)", "=", "x\\,S(0)", "+", "y\\,A(0)", boy=40)
        h1[0].set_color(TURUNCU)
        h1[2].set_color(MAVI)
        h1[4].set_color(SARI)
        h2 = formul("=", sayi(x, 2), "\\cdot", "%d" % S0, "-", sayi(abs(y), 3), "\\cdot", "%d" % A0, "=",
                    sayi(C0, 2), boy=46)
        h2[1].set_color(MAVI)
        h2[5].set_color(SARI)
        hs = VGroup(h1, h2).arrange(DOWN, buff=0.4).move_to([0, -1.5, 0])
        self.anlat("O hâlde bugün de aynı fiyatta olmalılar;\nyoksa arbitraj doğar.", bekle=0)
        self.play(Write(h1), run_time=1.5)
        self.wait(1.4)
        self.anlat("Portföyün bugünkü maliyeti: 75 - 62,5 = 12,50.", bekle=0)
        self.play(TransformFromCopy(h1, h2), run_time=1.5)
        self.wait(1.1)

        # ---------- 9 ----------
        self.anlat("Opsiyonun fiyatı 12,50 dolar.", bekle=0)
        kok_eski = sag.dugum[0][0]
        kok_yeni = MathTex(("%.2f" % C0).rstrip("0").rstrip(".").replace(".", "{,}"),
                           font_size=kok_eski.font_size, color=TURUNCU)
        kok_yeni.move_to(kok_eski.get_center())
        self.play(ReplacementTransform(kok_eski, kok_yeni), run_time=1.2)
        kb = kutu(kok_yeni)
        hk = kutu(h2)
        self.play(Create(kb), Create(hk), run_time=1.0)
        self.anlat("Dikkat: olasılık p hesaba hiç girmedi.", bekle=0)
        self.play(Indicate(kok_yeni, color=TURUNCU), run_time=1.0)
        self.wait(1.0)

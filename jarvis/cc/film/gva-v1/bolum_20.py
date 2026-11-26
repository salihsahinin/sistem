from stil import *
from skimage.feature import graycomatrix, graycoprops

K20A = '''
from skimage.feature import (
    graycomatrix, graycoprops)
gri = cv2.imread("tugla.png",
                 cv2.IMREAD_GRAYSCALE)
glcm = graycomatrix(
    gri,
    distances=[1],
    angles=[0, np.pi / 4,
            np.pi / 2, 3 * np.pi / 4],
    levels=256,
    symmetric=True,
    normed=True)
'''

K20B = '''
# girdi: glcm, graycoprops (K20a sonucu)
for ozellik in ["contrast", "homogeneity",
                "energy", "correlation"]:
    degerler = graycoprops(glcm, ozellik)
    print(ozellik, degerler.round(2))
'''

A = np.array([[0, 0, 1, 1], [0, 0, 1, 1], [0, 2, 2, 2], [2, 2, 3, 3]], dtype=np.uint8)
B = np.array([[0, 1, 0, 1], [1, 0, 1, 0], [2, 2, 3, 2], [0, 2, 3, 2]], dtype=np.uint8)


def ozellikler(m):
    s = graycomatrix(m, [1], [0], levels=4, symmetric=True, normed=True)
    return {p: float(graycoprops(s, p)[0, 0]) for p in ["contrast", "homogeneity", "ASM", "energy", "correlation"]}


def cubuk_hist(m, renk=MOR, yuk=1.5):
    """4 kutulu histogram (np.bincount): çubuk, altında ton, üstünde sayı."""
    h = np.bincount(m.ravel(), minlength=4)
    g = VGroup()
    taban = Line([-1.25, 0, 0], [1.25, 0, 0], color=CIZGI, stroke_width=2)
    g.add(taban)
    for i, v in enumerate(h):
        x = -0.9 + i * 0.6
        r = Rectangle(width=0.42, height=yuk * v / h.max(), stroke_width=0, fill_color=renk, fill_opacity=0.9)
        r.move_to([x, 0, 0], aligned_edge=DOWN)
        e = Text(str(i), font=MONO, font_size=18, color=DIM).next_to([x, 0, 0], DOWN, buff=0.1)
        s = Text(str(int(v)), font=MONO, font_size=18, color=renk).next_to(r, UP, buff=0.06)
        g.add(r, e, s)
    return g


class Bolum20(Bolum):
    NO = 20
    BASLIK = "Doku ve GLCM"
    HAFTA = "hafta 7"

    def govde(self):
        self.ekran1()
        self.ekran2()
        self.ekran3()
        self.ekran4()
        self.ekran5()

    # ---------- 20.1 doku nedir ----------
    def ekran1(self):
        tug = goruntu(cv2.imread(os.path.join(VERI, "tugla.png"), cv2.IMREAD_GRAYSCALE), yuk=4.2)
        cim = goruntu(cv2.imread(os.path.join(VERI, "cim.png"), cv2.IMREAD_GRAYSCALE), yuk=4.2)
        tug.move_to([-3.3, 0.4, 0])
        cim.move_to([3.3, 0.4, 0])
        e1, e2 = etiket(tug, "tuğla", boy=22), etiket(cim, "çim", boy=22)
        self.anlat("Doku (texture), yoğunlukların uzayda nasıl dağıldığı ve tekrar ettiğidir.", bekle=0)
        self.play(FadeIn(tug), FadeIn(cim), FadeIn(e1), FadeIn(e2), run_time=1.0)
        self.wait(2.4)
        self.anlat("Tek pikselden değil, komşu pikseller arasındaki ilişkiden anlaşılır.")
        self.temizle()

        f = formul(r"\mu = \sum_i i\,p(i)", r"\qquad", r"\sigma^2 = \sum_i (i-\mu)^2 p(i)", r"\qquad",
                   r"H = -\sum_i p(i) \log_2 p(i)", boy=40)
        if f.width > 12.4:
            f.scale_to_fit_width(12.4)
        f.move_to(ORTA)
        self.anlat("Ortalama, varyans ve entropi histogramdan hesaplanır.", bekle=0)
        self.play(Write(f), run_time=1.4)
        self.wait(1.6)
        self.temizle()

        ga = PikselIzgara(A, hucre=0.75, boy=22, vmax=3).move_to([-3.2, 1.2, 0])
        gb = PikselIzgara(B, hucre=0.75, boy=22, vmax=3).move_to([3.2, 1.2, 0])
        la = yazi("A", 30, MAVI, kalin=True).next_to(ga, LEFT, buff=0.35)
        lb = yazi("B", 30, MAVI, kalin=True).next_to(gb, LEFT, buff=0.35)
        ha = cubuk_hist(A, yuk=1.15).scale(1.15)
        hb = cubuk_hist(B, yuk=1.15).scale(1.15)
        ha.move_to([-3.2, 0, 0]).align_to(np.array([0, -2.4, 0]), DOWN)
        hb.move_to([3.2, 0, 0]).align_to(np.array([0, -2.4, 0]), DOWN)
        esit = formul("=", boy=60, renk=MOR).move_to([0, -1.55, 0])
        self.anlat("Bu iki görüntünün histogramı aynı, dokusu farklı.", bekle=0)
        self.play(FadeIn(ga), FadeIn(gb), FadeIn(la), FadeIn(lb), run_time=1.0)
        self.play(FadeIn(ha, shift=UP * 0.2), FadeIn(hb, shift=UP * 0.2), FadeIn(esit), run_time=1.0)
        self.wait(1.6)
        self.anlat("Histogram konumu bilmez; komşuluğu sayan bir araç gerekir.", bekle=0)
        self.play(Indicate(esit, color=KIRMIZI, scale_factor=1.3), run_time=1.0)
        self.wait(1.9)
        self.temizle()

    # ---------- 20.2 GLCM'yi elle kurmak ----------
    def ekran2(self):
        h = 0.9
        ga = PikselIzgara(A, hucre=h, boy=24, vmax=3).move_to([-3.4, -0.1, 0])
        ca = SurroundingRectangle(ga, color=MAVI, buff=0.04, stroke_width=3)
        la = yazi("A", 26, MAVI, kalin=True).next_to(ga, LEFT, buff=0.3)
        P = graycomatrix(A, [1], [0], levels=4)[:, :, 0, 0].astype(int)
        gl = PikselIzgara(np.zeros((4, 4)), hucre=h, boy=24, ton=False).move_to([3.3, -0.1, 0])
        bas = VGroup()
        for k in range(4):
            bas.add(Text(str(k), font=MONO, font_size=20, color=DIM).next_to(gl.hucre[0][k], UP, buff=0.12))
            bas.add(Text(str(k), font=MONO, font_size=20, color=DIM).next_to(gl.hucre[k][0], LEFT, buff=0.15))
        ii = formul("i", boy=34, renk=DIM).next_to(VGroup(*[gl.hucre[k][0] for k in range(4)]), LEFT, buff=0.55)
        jj = formul("j", boy=34, renk=DIM).next_to(VGroup(*[gl.hucre[0][k] for k in range(4)]), UP, buff=0.5)
        lg = yazi("GLCM", 24, YESIL, kalin=True).next_to(ii, LEFT, buff=0.3)
        dt = formul(r"d = 1,\ \theta = 0", boy=36, renk=SARI).move_to([-0.05, 2.45, 0])
        self.anlat("GLCM (gray-level co-occurrence matrix), piksel çiftlerini sayar.", bekle=0)
        self.play(FadeIn(ga), Create(ca), FadeIn(la), run_time=0.9)
        self.play(FadeIn(gl), FadeIn(bas), FadeIn(ii), FadeIn(jj), FadeIn(lg), run_time=0.9)
        self.wait(1.6)
        self.anlat("d = 1 ve θ = 0: her pikseli hemen sağındaki komşusuyla eşleştiriyoruz.", bekle=0)
        self.play(Write(dt), run_time=0.9)
        self.wait(2.2)

        sayac = np.zeros((4, 4), dtype=int)
        cift = [(r, c) for r in range(4) for c in range(3)]
        cer = ga.pencere(0, 0, 1, 2, SARI)
        gk = SurroundingRectangle(gl.hucre[A[0, 0]][A[0, 1]], color=SARI, buff=0, stroke_width=4)

        def okk(r, c):
            p0 = ga.hucre[r][c].get_center() + DOWN * 0.3
            p1 = ga.hucre[r][c + 1].get_center() + DOWN * 0.3
            return Arrow(p0 + LEFT * 0.12, p1 + RIGHT * 0.12, buff=0, color=SARI, stroke_width=4,
                         max_tip_length_to_length_ratio=0.25)

        oka = okk(0, 0)

        def adim(n, sure):
            r, c = cift[n]
            i, j = int(A[r, c]), int(A[r, c + 1])
            sayac[i, j] += 1
            yeni = Text(str(sayac[i, j]), font=MONO, font_size=24, color=YESIL).move_to(gl.hucre[i][j])
            anim = [Transform(gl.sayi[i][j], yeni)]
            if n == 0:
                anim += [Create(cer), GrowArrow(oka), Create(gk)]
            else:
                anim += [cer.animate.move_to(ga.pencere(r, c, 1, 2)), Transform(oka, okk(r, c)),
                         gk.animate.move_to(gl.hucre[i][j])]
            self.play(*anim, run_time=sure)

        self.anlat("Sol üstte 0'ın sağında 0 var: (0, 0) hücresi bir artar.", bekle=0)
        adim(0, 0.8)
        self.wait(1.9)
        self.anlat("Sonra 0 ile 1: (0, 1) hücresi; sonra 1 ile 1: (1, 1) hücresi.", bekle=0)
        adim(1, 0.8)
        self.wait(0.6)
        adim(2, 0.8)
        self.wait(1.4)
        self.anlat("On iki çiftin hepsi sayılınca GLCM tamamlanır; toplam 12.", bekle=0)
        for n in range(3, 12):
            adim(n, 0.25)
        assert (sayac == P).all()
        top = yazi("toplam %d" % P.sum(), 22, TURUNCU).next_to(gl, DOWN, buff=0.22)
        self.play(FadeOut(cer), FadeOut(oka), FadeOut(gk), FadeIn(top), run_time=0.6)
        self.wait(1.6)

        # türetme: simetrik ve normalize
        self.play(FadeOut(ga), FadeOut(ca), FadeOut(la), FadeOut(dt), FadeOut(top),
                  FadeOut(bas), FadeOut(ii), FadeOut(jj), FadeOut(lg), run_time=0.6)
        self.play(gl.animate.scale(0.72).move_to([-4.95, 0.55, 0]), run_time=0.9)
        Ps = P + P.T
        gs = PikselIzgara(Ps, hucre=0.65, boy=20, ton=False, renk=YESIL)
        gs.move_to([-1.95, 0.55, 0])
        ep = VGroup(formul("P", boy=40), yazi("toplam %d" % P.sum(), 22, DIM)).arrange(DOWN, buff=0.1)
        ep.next_to(gl, DOWN, buff=0.25)
        es = VGroup(formul(r"P_{sym}", boy=40), yazi("toplam %d" % Ps.sum(), 22, DIM)).arrange(DOWN, buff=0.1)
        es.next_to(gs, DOWN, buff=0.25)
        t = Turetme(formul(r"P_{sym} = P + P^{T}", boy=40),
                    formul(r"P_{norm}(i,j) = P_{sym}(i,j) / %d" % Ps.sum(), boy=40),
                    formul(r"\sum_i \sum_j P(i,j) = 1", boy=40), aralik=0.5)
        if t.width > 5.9:
            t.scale_to_fit_width(5.9)
        t.move_to([3.5, 0.15, 0]).align_to(np.array([0.55, 0, 0]), LEFT)
        self.anlat("symmetric=True, çifti ters sırada da sayar: matrise transpozu eklenir.", bekle=0)
        self.play(FadeIn(ep), FadeIn(t.cubuk), FadeIn(t.etiket), Write(t.satir[0]), run_time=1.0)
        self.play(TransformFromCopy(gl, gs), FadeIn(es), run_time=1.0)
        self.wait(1.7)
        self.anlat("normed=True, her hücreyi toplama böler; hücreler olasılık gibi okunur.", bekle=0)
        self.play(Write(t.satir[1]), run_time=0.9)
        self.play(FadeIn(t.satir[2], shift=RIGHT * 0.2), run_time=0.7)
        self.wait(2.4)
        self.temizle()
        self.Ps = Ps

    # ---------- 20.3 kontrast ve homojenlik ----------
    def ekran3(self):
        Ps = self.Ps
        N = Ps.sum()
        Pn = Ps / N
        W = np.array([[(i - j) ** 2 for j in range(4)] for i in range(4)])
        gp = PikselIzgara(Pn, hucre=0.72, boy=20, ton=False, bicim="%.2f", renk=MOR).move_to([-4.85, 1.25, 0])
        gw = PikselIzgara(W, hucre=0.72, boy=22, ton=False, renk=SARI).move_to([-1.75, 1.25, 0])
        lp = yazi("P normalize", 20, DIM).next_to(gp, DOWN, buff=0.12)
        lw = yazi("(i - j)² ağırlık", 20, DIM).next_to(gw, DOWN, buff=0.12)
        t = Turetme(formul(r"\text{contrast} = \sum_{i,j} P(i,j)\,(i-j)^2", boy=34),
                    yazi("köşegenden uzak çift = büyük sıçrama", 22),
                    formul(r"\text{homogeneity} = \sum_{i,j} \frac{P(i,j)}{1+(i-j)^2}", boy=34),
                    yazi("köşegene yakın çift = benzer komşu", 22), aralik=0.38)
        if t.width > 5.8:
            t.scale_to_fit_width(5.8)
        if t.height > 5.1:
            t.scale_to_fit_height(5.1)
        t.move_to([3.5, 0.15, 0]).align_to(np.array([0.6, 0, 0]), LEFT)
        self.anlat("Kontrast, her hücreyi köşegene uzaklığının karesiyle tartar.", bekle=0)
        self.play(FadeIn(gp), FadeIn(gw), FadeIn(lp), FadeIn(lw), run_time=0.9)
        self.play(FadeIn(t.cubuk), FadeIn(t.etiket), Write(t.satir[0]), run_time=1.0)
        self.wait(1.3)
        self.anlat("Komşular çok farklıysa çift köşegenden uzağa düşer; kontrast büyür.", bekle=0)
        self.play(FadeIn(t.satir[1]), run_time=0.8)
        self.play(*[Indicate(gw.sayi[i][j], color=SARI) for i, j in [(0, 3), (3, 0)]], run_time=1.0)
        self.wait(1.4)

        # elle hesap: köşegen dışı sıfır olmayan hücreler
        hucre = []
        for i in range(4):
            for j in range(i + 1, 4):
                if Ps[i, j]:
                    hucre += [(i, j), (j, i)]
        parca = []
        for n, (i, j) in enumerate(hucre):
            if n:
                parca.append("+")
            parca += [str(Ps[i, j]), r"\cdot", str(W[i, j])]
        pay = formul(*parca, boy=34)
        cizgi = Line(LEFT, RIGHT, color=INK, stroke_width=2).set_width(pay.width + 0.15)
        payda = formul(str(N), boy=34)
        kesir = VGroup(pay, cizgi, payda).arrange(DOWN, buff=0.12)
        pay_top = int((Ps * W).sum())
        con = pay_top / N
        sat2 = formul("=", r"%d / %d" % (pay_top, N), "=", sayi(con), boy=34)
        sat2[3].set_color(YESIL)
        hesap = VGroup(kesir, sat2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        sat2.align_to(cizgi, LEFT).shift(RIGHT * 0.6)
        if hesap.width > 6.3:
            hesap.scale_to_fit_width(6.3)
        if hesap.height > 1.75:
            hesap.scale_to_fit_height(1.75)
        hesap.move_to([-3.3, 0, 0]).align_to(np.array([0, -2.45, 0]), DOWN)
        self.anlat("Bu görüntüde köşegen dışı hücrelerden kontrast 14 bölü 24, yani 0,58.", bekle=0)
        self.play(Create(cizgi), FadeIn(payda), run_time=0.6)
        cp = SurroundingRectangle(gp.hucre[0][0], color=SARI, buff=0, stroke_width=3)
        cw = SurroundingRectangle(gw.hucre[0][0], color=SARI, buff=0, stroke_width=3)
        for n, (i, j) in enumerate(hucre):
            b = 4 * n
            ilk = [pay[b - 1]] if n else []
            ap = cp.copy().move_to(gp.hucre[i][j])
            aw = cw.copy().move_to(gw.hucre[i][j])
            if n == 0:
                cp.move_to(gp.hucre[i][j])
                cw.move_to(gw.hucre[i][j])
                yer = [Create(cp), Create(cw)]
            else:
                yer = [cp.animate.move_to(ap), cw.animate.move_to(aw)]
            self.play(*yer, *[FadeIn(m) for m in ilk], FadeIn(pay[b]), FadeIn(pay[b + 1]),
                      TransformFromCopy(gw.sayi[i][j], pay[b + 2]), run_time=0.45)
        self.play(FadeOut(cp), FadeOut(cw), Write(sat2), run_time=0.8)
        sk = SurroundingRectangle(sat2[3], color=YESIL, buff=0.1, stroke_width=3)
        self.play(Create(sk), run_time=0.6)
        self.wait(1.4)

        oz = ozellikler(A)
        assert abs(oz["contrast"] - con) < 1e-9
        sonuc = VGroup(formul(r"\text{contrast} = ", sayi(oz["contrast"]), boy=40),
                       formul(r"\text{homogeneity} = ", sayi(oz["homogeneity"]), boy=40)).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT).move_to([-3.3, -1.55, 0])
        sonuc[0][1].set_color(YESIL)
        sonuc[1][1].set_color(YESIL)
        self.anlat("Homojenlik tersini yapar: köşegene yakın çiftleri ödüllendirir; burada 0,81.", bekle=0)
        self.play(Write(t.satir[2]), FadeIn(t.satir[3]), run_time=1.2)
        self.play(FadeOut(hesap), FadeOut(sk), FadeIn(sonuc), run_time=0.9)
        self.wait(1.9)
        self.temizle()

        # enerji, korelasyon ve B karşılaştırması
        fa = formul(r"\text{ASM} = \sum_{i,j} P(i,j)^2 = ", sayi(oz["ASM"]), boy=40)
        fe = formul(r"\text{energy} = \sqrt{\text{ASM}} = ", sayi(oz["energy"]), boy=40)
        fc = formul(r"\text{correlation} = ", sayi(oz["correlation"]), boy=40)
        for f in (fa, fe, fc):
            f[1].set_color(YESIL)
        sol = VGroup(fa, fe, fc).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        if sol.width > 6.4:
            sol.scale_to_fit_width(6.4)
        sol.move_to([-3.2, 0.15, 0])
        self.anlat("ASM olasılıkların kareler toplamıdır; energy onun kareköküdür.", bekle=0)
        self.play(Write(fa), run_time=1.0)
        self.play(Write(fe), run_time=1.0)
        self.wait(1.6)
        self.anlat("Korelasyon satır ve sütun yoğunlukları arasındaki ilişkiyi ölçer.", bekle=0)
        self.play(Write(fc), run_time=1.0)
        self.wait(1.7)

        ob = ozellikler(B)
        ga = PikselIzgara(A, hucre=0.6, boy=18, vmax=3).move_to([1.85, 1.25, 0])
        gb = PikselIzgara(B, hucre=0.6, boy=18, vmax=3).move_to([4.95, 1.25, 0])
        sat = []
        for g, ad, o in ((ga, "A", oz), (gb, "B", ob)):
            s = VGroup(yazi(ad, 24, MAVI, kalin=True),
                       yazi("kontrast " + sayi_d(o["contrast"]), 20, YESIL),
                       yazi("homojenlik " + sayi_d(o["homogeneity"]), 20, YESIL)).arrange(DOWN, buff=0.14)
            s.next_to(g, DOWN, buff=0.25)
            sat.append(s)
        self.anlat("Histogramı aynı olan B görüntüsünde kontrast farklı çıkar; GLCM komşuluğu görür.", bekle=0)
        self.play(FadeIn(ga), FadeIn(gb), FadeIn(sat[0]), run_time=0.9)
        self.play(FadeIn(sat[1]), run_time=0.8)
        kb = SurroundingRectangle(sat[1][1], color=TURUNCU, buff=0.08, stroke_width=2.5)
        self.play(Create(kb), run_time=0.6)
        self.wait(2.2)
        self.temizle()

    # ---------- 20.4 graycomatrix kodu ----------
    def ekran4(self):
        k = kod(K20A, boy=20).scale_to_fit_width(6.3)
        if k.height > 5.15:
            k.scale_to_fit_height(5.15)
        k.move_to(SOL)
        ad, _ = kos(K20A)
        gri = goruntu(ad["gri"], yuk=2.6).move_to([3.45, 1.4, 0])
        eg = etiket(gri, "gri (tugla.png)", boy=20)
        alt = np.array([3.45, -1.45, 0])
        self.anlat("graycomatrix GLCM'yi kurar; ilk parametre gri görüntüdür.", bekle=0)
        self.play(FadeIn(k), run_time=0.9)
        v = satir_vurgu(k, 4, 5)
        self.play(Create(v), FadeIn(gri), FadeIn(eg), run_time=0.9)
        self.wait(1.3)

        l1 = yazi("1 piksel uzaklık", 26, SARI).move_to(alt)
        self.anlat("distances=[1] bir piksel uzaklıktaki çiftleri sayar.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 6)), FadeIn(l1), run_time=0.8)
        self.wait(1.7)

        # dört yön küçük ızgarada
        s = 0.5
        kare = VGroup(*[Square(side_length=s, stroke_color=CIZGI, stroke_width=1.5) for _ in range(9)])
        kare.arrange_in_grid(3, 3, buff=0).move_to(alt + LEFT * 0.2 + DOWN * 0.25)
        mer = kare[4].copy().set_fill(MAVI, opacity=0.8)
        yon = VGroup()
        for aci, hedef in ((0, kare[5]), (45, kare[2]), (90, kare[1]), (135, kare[0])):
            a = Arrow(kare[4].get_center(), hedef.get_center(), buff=0.05, color=SARI, stroke_width=4,
                      max_tip_length_to_length_ratio=0.3)
            yv = np.array([np.cos(np.radians(aci)), np.sin(np.radians(aci)), 0])
            e = yazi("%d°" % aci, 20, SARI).move_to(hedef.get_center() + yv * 0.55)
            yon.add(a, e)
        yg = VGroup(kare, mer, yon)
        self.anlat("angles dört yön verir ve radyan cinsindendir: 0, π/4, π/2, 3π/4.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 7, 8)), FadeOut(l1), FadeIn(kare), FadeIn(mer), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(m) for m in yon], lag_ratio=0.25), run_time=1.4)
        self.wait(1.4)

        l3 = yazi("8 bit: 0-255", 26, SARI).move_to(alt)
        self.anlat("levels=256 sekiz bitlik görüntü içindir.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 9)), FadeOut(yg), FadeIn(l3), run_time=0.8)
        self.wait(1.6)

        l4 = VGroup(VGroup(yazi("symmetric:", 22, SARI), formul(r"P + P^{T}", boy=36)).arrange(RIGHT, buff=0.2),
                    VGroup(yazi("normed:", 22, SARI), formul(r"P / \sum P", boy=36)).arrange(RIGHT, buff=0.2)
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(alt)
        self.anlat("symmetric ve normed az önce elle yaptığımız iki adımdır.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 10, 11)), FadeOut(l3), FadeIn(l4), run_time=0.8)
        self.wait(1.7)
        self.temizle()

        # K20b: özellikler, tuğla ve çim
        kb = kod(K20B, boy=20).scale_to_fit_width(6.3).move_to(SOL)
        _, m1 = kos(K20B, glcm=ad["glcm"], graycoprops=ad["graycoprops"])
        ad2, _ = kos(K20A.replace("tugla.png", "cim.png"))
        _, m2 = kos(K20B, glcm=ad2["glcm"], graycoprops=ad2["graycoprops"])
        c1 = cikti(m1, boy=20, baslik="tugla")
        c2 = cikti(m2, boy=20, baslik="cim")
        cc = VGroup(c1, c2).arrange(DOWN, buff=0.45)
        if cc.width > 6.0:
            cc.scale_to_fit_width(6.0)
        if cc.height > 5.1:
            cc.scale_to_fit_height(5.1)
        cc.move_to(SAG)
        self.anlat("graycoprops her uzaklık ve açı için ayrı değer döner: burada dört sayı.", bekle=0)
        self.play(FadeIn(kb), run_time=0.8)
        v2 = satir_vurgu(kb, 3, 4)
        self.play(Create(v2), FadeIn(c1), run_time=0.9)
        self.wait(1.7)
        self.anlat("Tuğla ile çimin değerleri farklıdır; doku bu sayılarla ayrılır.", bekle=0)
        self.play(FadeIn(c2), run_time=0.9)
        self.play(Create(kutu(c1[1], TURUNCU, 0.08)), Create(kutu(c2[1], TURUNCU, 0.08)), run_time=0.8)
        self.wait(1.9)
        self.temizle()

    # ---------- 20.5 sınav notları ----------
    def ekran5(self):
        n = VGroup(sinav_notu("energy = kök ASM, ASM ile aynı değil", boy=28),
                   sinav_notu("açılar radyan: np.pi / 4", boy=28),
                   sinav_notu("karşılaştırırken aynı d ve θ kullan", boy=28)).arrange(DOWN, buff=0.6)
        n.move_to(ORTA)
        self.anlat("Enerji ile ASM'yi karıştırmayın: enerji ASM'nin köküdür.", bekle=0)
        self.play(FadeIn(n[0], shift=UP * 0.2), run_time=0.8)
        self.wait(1.9)
        self.anlat("Açı derece değil radyan yazılır.", bekle=0)
        self.play(FadeIn(n[1], shift=UP * 0.2), run_time=0.8)
        self.wait(1.7)
        self.anlat("İki görüntü yalnız aynı uzaklık ve açıyla karşılaştırılır.", bekle=0)
        self.play(FadeIn(n[2], shift=UP * 0.2), run_time=0.8)
        self.wait(1.9)
        self.anlat("Yüksek kontrast tek başına kusur kanıtı değildir; ışık da etkiler.")
        self.wait(1.0)

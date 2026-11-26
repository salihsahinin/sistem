"""Bölüm 06: Geometrik dönüşüm: eşleme ve öteleme (hafta 3-4, hedef 70 sn)."""
from stil import *

KOD_A = '''
import cv2
import numpy as np
goruntu = cv2.imread("ornek.jpg")
h, w = goruntu.shape[:2]
dx = 30
dy = -10
M = np.float32([
    [1, 0, dx],
    [0, 1, dy]
])
sonuc = cv2.warpAffine(goruntu, M, (w, h))
'''

KOD_B = '''
sonuc = cv2.warpAffine(
    goruntu,
    M,
    (w, h),
    borderMode=cv2.BORDER_REPLICATE
)
'''


def oku(ad, gri=False):
    return cv2.imread(os.path.join(VERI, ad), cv2.IMREAD_GRAYSCALE if gri else cv2.IMREAD_COLOR)


def gri_renk(v):
    g = float(np.clip(v / 255.0, 0, 1))
    return rgb_to_color([g, g, g])


class Bolum6(Bolum):
    NO = 6
    BASLIK = "Geometrik dönüşüm: eşleme ve öteleme"
    HAFTA = "hafta 3-4"

    # ---- yardımcılar ----
    def ac(self, metin, *adimlar):
        """Cümleyi verir; adımlar [(animasyon listesi, run_time)] sırayla oynar; kalan süreyi bekler."""
        self.anlat(metin, bekle=0)
        gecen = 0.0
        for anims, rt in adimlar:
            if anims:
                self.play(*anims, run_time=rt)
                gecen += rt
        hedef = max(1.8, len(metin.replace("\n", " ")) / 17.0)
        if hedef - gecen > 0.05:
            self.wait(hedef - gecen)

    def degis(self, *yeni, rt=0.7):
        """Eski içerik söner, yenisi aynı anda gelir (boş ekran yok)."""
        tut = set(self.sabit.get_family())
        if self._alt is not None:
            tut |= set(self._alt.get_family())
        git = [m for m in self.mobjects if m not in tut and not (set(m.get_family()) & tut)]
        self.play(*[FadeOut(m) for m in git], *[FadeIn(y) for y in yeni], run_time=rt)

    def govde(self):
        gim = oku("goruntu.jpg")

        # ---------- Ekran 1: tanım ----------
        f = formul(r"\begin{bmatrix}x'\\y'\end{bmatrix}", "=",
                   r"T\left(\begin{bmatrix}x\\y\end{bmatrix}\right)", boy=56)
        f[0].set_color(YESIL)
        f[2].set_color(MAVI)
        f[2][0].set_color(SARI)
        f.move_to([0, 0.95, 0])
        etk = ["öteleme", "ölçekleme", "döndürme", "aynalama", "kaydırma (shear)", "affine", "perspektif"]
        tags = VGroup()
        for e in etk:
            t = yazi(e, 20, INK)
            tags.add(VGroup(SurroundingRectangle(t, color=CIZGI, buff=0.14, corner_radius=0.08, stroke_width=2), t))
        tags.arrange(RIGHT, buff=0.16)
        if tags.width > 12.4:
            tags.scale_to_fit_width(12.4)
        tags.move_to([0, -0.85, 0])
        self.ac("Geometrik dönüşüm piksellerin değerini değil, yerini değiştirir.",
                ([FadeIn(f, shift=UP * 0.2)], 1.0))
        self.ac("Genel biçim: yeni koordinat, eski koordinatın bir T fonksiyonudur.",
                ([LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in tags], lag_ratio=0.15)], 1.6))

        # ---------- Ekran 2: koordinat sistemi ----------
        g = goruntu(gim, yuk=3.6).move_to([-2.6, 0.15, 0])
        im = g[0]
        sol_ust = g.get_corner(UL)
        ox = sol_ust + np.array([-0.18, 0.18, 0])
        xo = Arrow(ox, ox + RIGHT * 4.3, buff=0, color=SARI, stroke_width=4, max_tip_length_to_length_ratio=0.08)
        yo = Arrow(ox, ox + DOWN * 3.9, buff=0, color=SARI, stroke_width=4, max_tip_length_to_length_ratio=0.08)
        xe = yazi("x", 24, SARI, True).next_to(xo.get_end(), RIGHT, buff=0.1)
        ye = yazi("y", 24, SARI, True).next_to(yo.get_end(), DOWN, buff=0.08)
        orj = yazi("orijin (0, 0)", 20, SARI).move_to([-5.5, 2.55, 0])
        k = g.width / 512.0
        nok = np.array([g.get_left()[0] + 100 * k, g.get_top()[1] - 50 * k, 0])
        nokta = Dot(nok, radius=0.09, color=TURUNCU)
        cx = DashedLine(nok, [nok[0], ox[1], 0], color=TURUNCU, stroke_width=2.5, dash_length=0.08)
        cy = DashedLine(nok, [ox[0], nok[1], 0], color=TURUNCU, stroke_width=2.5, dash_length=0.08)
        y1 = yazi("çizim: (x, y) = (100, 50)", 28, TURUNCU, True)
        y2 = Text("dizi: goruntu[50, 100]", font=MONO, font_size=28, color=INK)
        y3 = yazi("dizide önce y gelir", 22, KIRMIZI)
        yy = VGroup(y1, y2, y3).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([3.7, 0.15, 0])
        self.degis(g, xo, yo, xe, ye, orj)
        self.ac("Orijin sol üst köşededir; x sağa, y aşağı doğru artar.", ([], 1.2))
        self.ac("Çizimde nokta (x, y) yazılır; dizide ise goruntu[y, x].",
                ([FadeIn(nokta), Create(cx), Create(cy), FadeIn(y1)], 1.0),
                ([FadeIn(y2)], 0.8), ([FadeIn(y3)], 0.6))

        # ---------- Ekran 3: ileri ve ters eşleme ----------
        kam = oku("kamera.png", gri=True)
        src = kam[200:204, 200:204]
        hed_deger = np.kron(src, np.ones((2, 2), dtype=src.dtype))
        iz = PikselIzgara(src, hucre=0.8, boy=22).move_to([-4.7, 0.15, 0])
        hed = PikselIzgara(hed_deger, hucre=0.6, boy=18).move_to([4.1, 0.15, 0])
        for i in range(8):
            for j in range(8):
                hed.hucre[i][j].set_fill(PANEL, opacity=1)
                hed.sayi[i][j].set_opacity(0)
        e_kay = yazi("kaynak 4 x 4", 20, MAVI).next_to(iz, DOWN, buff=0.22)
        e_hed = yazi("hedef 8 x 8 (2 kat büyütme)", 20, YESIL).move_to([-0.6, -2.15, 0])
        mod1 = yazi("ileri eşleme (forward mapping)", 22, TURUNCU, True).move_to([-0.6, 2.4, 0])
        fo1 = formul(r"x'=2x,\quad y'=2y", boy=34).move_to([-0.6, 1.7, 0])
        mod2 = yazi("ters eşleme (inverse mapping)", 22, TURUNCU, True).move_to([-0.6, 2.4, 0])
        fo2 = formul(r"(x,y)=\lfloor (x',y')/2\rfloor", boy=34).move_to([-0.6, 1.7, 0])

        def yay(a, b, renk):
            return Arrow(a, b, buff=0.06, color=renk, stroke_width=3,
                         max_tip_length_to_length_ratio=0.1).set_opacity(0.9)

        def halka(c, renk):
            return SurroundingRectangle(c, color=renk, buff=0, stroke_width=4)

        ileri = [(1, 3, 2, 6), (2, 3, 4, 6), (3, 3, 6, 6)]
        ok_il = [yay(iz.hucre[a][b].get_right(), hed.get_left() * RIGHT + hed.hucre[c][d].get_center() * UP, MAVI)
                 for a, b, c, d in ileri]
        ha_il = VGroup(*[halka(iz.hucre[a][b], MAVI) for a, b, c, d in ileri],
                       *[halka(hed.hucre[c][d], MAVI) for a, b, c, d in ileri])
        carpi = VGroup()
        for i in range(8):
            for j in range(8):
                if i % 2 or j % 2:
                    c = hed.hucre[i][j]
                    carpi.add(Cross(Square(side_length=0.3).move_to(c), stroke_color=KIRMIZI, stroke_width=3))
        bos = yazi("boş (değer yok)", 22, KIRMIZI).move_to([-0.6, -1.6, 0])
        ters = [(3, 7), (5, 7), (6, 7)]
        ok_te = [yay(hed.get_left() * RIGHT + hed.hucre[i][j].get_center() * UP,
                     iz.hucre[i // 2][j // 2].get_right(), YESIL) for i, j in ters]
        ha_te = VGroup(*[halka(hed.hucre[i][j], YESIL) for i, j in ters],
                       *[halka(iz.hucre[i // 2][j // 2], YESIL) for i, j in ters])

        self.degis(iz, hed, e_kay, e_hed)
        self.ac("Dönüşümü uygulamanın iki yolu vardır.", ([], 0.2))
        self.ac("İleri eşlemede her kaynak piksel yeni yerine gönderilir.",
                ([FadeIn(mod1), FadeIn(fo1)], 0.7),
                ([GrowArrow(a) for a in ok_il], 0.6), ([FadeIn(ha_il)], 0.3))
        doldur = []
        for (a, b, c, d) in [(i, j, 2 * i, 2 * j) for i in range(4) for j in range(4)]:
            doldur.append(AnimationGroup(hed.hucre[c][d].animate.set_fill(gri_renk(src[a, b]), 1),
                                         hed.sayi[c][d].animate.set_opacity(1)))
        self.ac("Büyütmede bazı hedef hücreler hiç piksel almaz: boşluk kalır.",
                ([LaggedStart(*doldur, lag_ratio=0.05)], 1.2),
                ([LaggedStart(*[FadeIn(c) for c in carpi], lag_ratio=0.02), FadeIn(bos)], 1.0))
        self.ac("Ters eşlemede her hedef hücre için kaynağa geri bakılır.",
                ([FadeOut(VGroup(*ok_il)), FadeOut(ha_il), FadeOut(bos), FadeOut(mod1), FadeOut(fo1), FadeIn(mod2), FadeIn(fo2)], 0.7),
                ([GrowArrow(a) for a in ok_te], 0.6), ([FadeIn(ha_te)], 0.3))
        dol2 = []
        for i in range(8):
            for j in range(8):
                if i % 2 or j % 2:
                    dol2.append(AnimationGroup(hed.hucre[i][j].animate.set_fill(gri_renk(hed_deger[i, j]), 1),
                                               hed.sayi[i][j].animate.set_opacity(1)))
        self.ac("Böylece her hedef hücre bir değer alır; OpenCV bu yolu kullanır.",
                ([FadeOut(carpi), FadeOut(VGroup(*ok_te)), FadeOut(ha_te), LaggedStart(*dol2, lag_ratio=0.02)], 1.4),
                ([Create(kutu(hed, YESIL, 0.1))], 0.8))

        # ---------- Ekran 4: öteleme formülü ----------
        f1 = formul(r"x'=x+d_x,\quad y'=y+d_y", boy=56).move_to([0, 1.75, 0])
        f2 = formul(r"\begin{bmatrix}x'\\y'\\1\end{bmatrix}", "=",
                    r"\begin{bmatrix}1&0&d_x\\0&1&d_y\\0&0&1\end{bmatrix}",
                    r"\begin{bmatrix}x\\y\\1\end{bmatrix}", boy=52)
        if f2.width > 12.4:
            f2.scale_to_fit_width(12.4)
        f2.move_to([0, -0.35, 0])
        f2[0].set_color(YESIL)
        f2[3].set_color(MAVI)
        mt = f2[2]
        ust, alt = mt.get_top()[1], mt.get_bottom()[1]
        yar = alt + (ust - alt) * 0.36
        cer = Rectangle(width=mt.width - 0.3, height=ust - yar + 0.06, color=SARI, stroke_width=4)
        cer.move_to([mt.get_center()[0], (ust + yar) / 2 - 0.0, 0])
        eM = yazi("M: 2 x 3", 24, SARI, True).next_to(cer, UP, buff=0.1)
        self.degis(f1)
        self.ac("Öteleme en basit dönüşümdür: x'e dx, y'ye dy eklenir.", ([], 0.2))
        self.ac("Homojen koordinatla bu bir matris çarpımı olur.", ([FadeIn(f2, shift=UP * 0.15)], 1.0))
        self.ac("OpenCV matrisin ilk iki satırını ister: 2 x 3'lük M.", ([Create(cer), FadeIn(eM)], 0.9))

        # ---------- Ekran 5: kod ve çıktı ----------
        ad, _ = kos(KOD_A)
        gor, son = ad["goruntu"], ad["sonuc"]
        kd = kod(KOD_A).scale_to_fit_width(6.3).move_to([-3.45, 0.15, 0])
        g1 = goruntu(gor, yuk=3.1).move_to([1.75, 0.3, 0])
        g2 = goruntu(son, yuk=3.1).move_to([4.95, 0.3, 0])
        l1 = Text("goruntu", font=MONO, font_size=22, color=MAVI).next_to(g1, UP, buff=0.12)
        l2 = Text("sonuc", font=MONO, font_size=22, color=YESIL).next_to(g2, UP, buff=0.12)
        pk = g2.width / 512.0
        sol_s = Rectangle(width=30 * pk, height=g2.height, color=KIRMIZI, stroke_width=2,
                          fill_color=KIRMIZI, fill_opacity=0.35)
        sol_s.move_to(g2.get_left() + RIGHT * 15 * pk)
        alt_s = Rectangle(width=g2.width, height=10 * pk, color=KIRMIZI, stroke_width=2,
                          fill_color=KIRMIZI, fill_opacity=0.35)
        alt_s.move_to(g2.get_bottom() + UP * 5 * pk)
        cekirdek = Group(kd, g1, g2, l1, l2)
        dk = 0.15 - cekirdek.get_center()[1]
        for m in (kd, g1, g2, l1, l2, sol_s, alt_s):
            m.shift(UP * dk)
        sd = yazi("sıfırla doldu", 22, KIRMIZI, True).next_to(g2, DOWN, buff=0.3)
        oksd = Arrow(sd.get_top() + UP * 0.05, g2.get_corner(DL) + np.array([0.1, 0.05, 0]), buff=0.05,
                     color=KIRMIZI, stroke_width=3, max_tip_length_to_length_ratio=0.2)
        self.degis(kd, g1, l1)
        v = satir_vurgu(kd, 6, 9)
        self.ac("warpAffine M'yi görüntüye uygular; (w, h) çıktı boyutudur.",
                ([Create(v)], 0.6),
                ([Transform(v, satir_vurgu(kd, 10)), FadeIn(g2, shift=RIGHT * 0.3), FadeIn(l2)], 0.9))
        self.ac("Dışarı taşan kısım kesilir, boş kalan yer sıfırla dolar.",
                ([FadeIn(sol_s), FadeIn(alt_s), FadeIn(sd), GrowArrow(oksd)], 0.9))

        # ---------- Ekran 6: elle hesap ----------
        px_s = [int(x) for x in son[90, 130]]
        px_g = [int(x) for x in gor[100, 100]]
        tit = yazi("hedef piksel: (x', y') = (130, 90)", 24, TURUNCU, True)
        fx = formul(r"x=x'-d_x=130-30=100", boy=46)
        fy = formul(r"y=y'-d_y=90-(-10)=100", boy=46)
        sol = VGroup(tit, fx, fy).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        if sol.width > 6.5:
            sol.scale_to_fit_width(6.5)
        sol.move_to([-3.25, 0.95, 0])
        i1 = goruntu(son, yuk=2.9).move_to([1.8, 0.9, 0])
        i2 = goruntu(gor, yuk=2.9).move_to([5.0, 0.9, 0])
        n1 = Text("sonuc", font=MONO, font_size=20, color=YESIL).next_to(i1, UP, buff=0.1)
        n2 = Text("goruntu", font=MONO, font_size=20, color=MAVI).next_to(i2, UP, buff=0.1)

        def nok_yeri(gg, x, y):
            kk = gg.width / 512.0
            return np.array([gg.get_left()[0] + (x + 0.5) * kk, gg.get_top()[1] - (y + 0.5) * kk, 0])

        p1 = Circle(radius=0.13, color=YESIL, stroke_width=5).move_to(nok_yeri(i1, 130, 90))
        p2 = Circle(radius=0.13, color=MAVI, stroke_width=5).move_to(nok_yeri(i2, 100, 100))
        okp = Arrow(p2.get_center(), p1.get_center(), buff=0.16, color=TURUNCU, stroke_width=4,
                    max_tip_length_to_length_ratio=0.2)
        v1 = Text("[%d, %d, %d]" % tuple(px_s), font=MONO, font_size=30, color=INK)
        v2 = Text("[%d, %d, %d]" % tuple(px_g), font=MONO, font_size=30, color=INK)
        t1 = Text("sonuc[90, 130]", font=MONO, font_size=20, color=YESIL)
        t2 = Text("goruntu[100, 100]", font=MONO, font_size=20, color=MAVI)
        c1 = VGroup(t1, v1).arrange(DOWN, buff=0.12).move_to([-2.5, -1.55, 0])
        c2 = VGroup(t2, v2).arrange(DOWN, buff=0.12).move_to([2.5, -1.55, 0])
        esit = formul(r"=", boy=50).move_to([0, -1.6, 0])
        kb = SurroundingRectangle(VGroup(c1, esit, c2), color=YESIL, buff=0.3, corner_radius=0.1, stroke_width=3)
        self.degis(tit)
        self.ac("Hedefte (130, 90) pikseli, kaynakta (100, 100) pikselinden gelir.",
                ([FadeIn(fx, shift=UP * 0.1)], 0.6), ([FadeIn(fy, shift=UP * 0.1)], 0.6),
                ([FadeIn(i1), FadeIn(i2), FadeIn(n1), FadeIn(n2)], 0.7),
                ([Create(p2), Create(p1), GrowArrow(okp)], 0.7),
                ([FadeIn(c1), FadeIn(esit), FadeIn(c2), Create(kb)], 0.8))

        # ---------- Ekran 7: sınırlar ----------
        M2 = np.float32([[1, 0, 120], [0, 1, -60]])
        h_, w_ = gor.shape[:2]
        kd2 = kod(KOD_B).scale_to_fit_height(2.0).move_to([0, 1.7, 0])
        modlar = ["BORDER_CONSTANT", "BORDER_REPLICATE", "BORDER_REFLECT"]
        kolon = Group()
        ust_kenar = kd2.get_bottom()[1] - 0.12
        for m, xc in zip(modlar, (-4.3, 0.0, 4.3)):
            a2, _ = kos(KOD_B.replace("BORDER_REPLICATE", m), goruntu=gor, M=M2, w=w_, h=h_)
            gg = goruntu(a2["sonuc"], yuk=2.6)
            gg.move_to([xc, -0.85, 0])
            lb = Text(m, font=MONO, font_size=20, color=SARI).next_to(gg, DOWN, buff=0.1)
            kolon.add(Group(gg, lb))
        sn = sinav_notu("dy = -10: görüntü yukarı gider, y aşağı artar")
        if sn.width > 11.5:
            sn.scale_to_fit_width(11.5)
        sn.move_to([0, 1.7, 0])
        self.degis(kd2)
        v2c = satir_vurgu(kd2, 4)
        self.ac("borderMode boş kalan kenarın nasıl doldurulacağını seçer.", ([Create(v2c)], 0.7))
        self.ac("Sabit, tekrar ve yansıma üç farklı kenar üretir.",
                ([FadeIn(kolon[0], shift=UP * 0.2)], 0.7), ([FadeIn(kolon[1], shift=UP * 0.2)], 0.7),
                ([FadeIn(kolon[2], shift=UP * 0.2)], 0.7))
        self.play(FadeOut(kd2), FadeOut(v2c), FadeIn(sn, shift=UP * 0.1), run_time=0.6)
        self.wait(3.2)

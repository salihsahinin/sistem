"""Bölüm 09: Yoğunluk dönüşümleri (hafta 3-4, hedef 105 sn)."""
from stil import *

KOD_A = '''
import cv2
import numpy as np
gri = cv2.imread("ornek.jpg",
                 cv2.IMREAD_GRAYSCALE)
beta = 30
sonuc = np.clip(
    gri.astype(np.int16) + beta,
    0,
    255
).astype(np.uint8)
'''

KOD_B = '''
import numpy as np
a = np.array([250], dtype=np.uint8)
print(a + 20)
genis = a.astype(np.int16)
sonuc = np.clip(genis + 20, 0, 255)
print(sonuc.astype(np.uint8))
'''

KOD_C = '''
alpha = 1.2
beta = 25
sonuc = np.clip(
    alpha * gri.astype(np.float32) + beta,
    0,
    255
).astype(np.uint8)
'''

KOD_C1 = "cv2.convertScaleAbs(gri, alpha=1.2, beta=25)"

KOD_D = '''
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
negative = 255 - img
img_float = img.astype(np.float32)
log_img = np.log1p(img_float)
log_img = cv2.normalize(
    log_img, None, 0, 255, cv2.NORM_MINMAX
)
log_img = log_img.astype(np.uint8)
'''

KOD_E = '''
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg")
gamma = 0.7
table = np.array([
    ((i / 255.0) ** gamma) * 255
    for i in range(256)
]).astype(np.uint8)
corrected = cv2.LUT(img, table)
'''

KOD_F = '''
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
normalized = cv2.normalize(
    img,
    None,
    alpha=0,
    beta=255,
    norm_type=cv2.NORM_MINMAX
)
print(img.min(), img.max())
print(normalized.min(), normalized.max())
'''


def kodp(metin, merkez, hmax=3.6):
    k = kod(metin).scale_to_fit_width(6.3)
    if k.height > hmax:
        k.scale_to_fit_height(hmax)
    return k.move_to(merkez)


def hist_yer(h, cx, taban):
    """Histogramı taban çizgisinin ortası (cx, taban) olacak biçimde yerleştirir."""
    h.shift(np.array([cx, taban, 0.0]) - h[1].get_center())
    return h


class Bolum9(Bolum):
    NO = 9
    BASLIK = "Yoğunluk dönüşümleri"
    HAFTA = "hafta 3-4"

    def ac(self, metin, *adimlar):
        self.anlat(metin, bekle=0)
        gecen = 0.0
        for anims, rt in adimlar:
            if anims:
                self.play(*anims, run_time=rt)
                gecen += rt
        hedef = max(1.8, len(metin.replace("\n", " ")) / 17.0) * self.TEMPO
        if hedef - gecen > 0.05:
            self.wait(hedef - gecen)

    TEMPO = 1.08

    def gec(self, metin, *yeni, rt=0.8):
        """Cümle gelir; eski içerik söner, yenisi aynı play içinde gelir; kalan süre beklenir."""
        self.anlat(metin, bekle=0)
        self.degis(*yeni, rt=rt)
        hedef = max(1.8, len(metin.replace("\n", " ")) / 17.0) * self.TEMPO
        if hedef - rt > 0.05:
            self.wait(hedef - rt)

    def degis(self, *yeni, rt=0.7):
        tut = set(self.sabit.get_family())
        if self._alt is not None:
            tut |= set(self._alt.get_family())
        git = [m for m in self.mobjects if m not in tut and not (set(m.get_family()) & tut)]
        self.play(*[FadeOut(m) for m in git], *[FadeIn(y) for y in yeni], run_time=rt)

    def govde(self):
        self.ekran1()
        self.ekran2()
        self.ekran3()
        self.ekran4()
        self.ekran5()
        self.ekran6()
        self.ekran7()

    @staticmethod
    def etk(m, metin, boy=18, renk=INK):
        """Görüntünün sol alt köşesine okunur etiket (kenarlıklı)."""
        t = Text(metin, font=MONO, font_size=boy, color=renk)
        t.set_stroke(BG, 5, background=True)
        t.move_to(m.get_corner(DL) + np.array([0.1 + t.width / 2, 0.08 + t.height / 2, 0.0]))
        return t

    # ---------------------------------------------------------------- 1
    def ekran1(self):
        f = formul(r"g(x,y)=T\big(f(x,y)\big)", boy=56).move_to([0, 1.5, 0])
        y0, bo = -1.85, 4.0

        def py(v):
            return y0 + bo * v / 255.0

        xf, xg = -4.7, 4.7
        af = Line([xf, py(0), 0], [xf, py(255), 0], color=MAVI, stroke_width=4)
        ag = Line([xg, py(0), 0], [xg, py(255), 0], color=YESIL, stroke_width=4)
        tk = VGroup()
        for x, kol, yon in ((xf, MAVI, LEFT), (xg, YESIL, RIGHT)):
            for v in (0, 255):
                tk.add(Text(str(v), font=MONO, font_size=18, color=kol).next_to([x, py(v), 0], yon, buff=0.12))
        bf = yazi("girdi f", 22, MAVI).move_to([xf, -2.3, 0])
        bg = yazi("çıktı g", 22, YESIL).move_to([xg, -2.3, 0])
        kt = RoundedRectangle(width=3.0, height=2.2, corner_radius=0.12, stroke_color=SARI, stroke_width=3,
                              fill_color=PANEL, fill_opacity=1).move_to([0, -0.45, 0])
        tt = formul("T", boy=72, renk=SARI).move_to(kt.get_center() + UP * 0.45)
        bt = formul(r"\beta=30", boy=44, renk=SARI).move_to(kt.get_center() + DOWN * 0.6)
        fv, gv = 100, 130
        pf = np.array([xf, py(fv), 0])
        pg = np.array([xg, py(gv), 0])
        a1 = Arrow(pf + RIGHT * 0.15, kt.get_left(), buff=0.1, color=CIZGI, stroke_width=3)
        a2 = Arrow(kt.get_right(), pg + LEFT * 0.15, buff=0.1, color=CIZGI, stroke_width=3)
        nokta = Dot(pf, radius=0.13, color=MAVI)
        lf = Text(str(fv), font=MONO, font_size=24, color=MAVI).next_to(pf, LEFT, buff=0.18)
        lg = Text(str(gv), font=MONO, font_size=24, color=YESIL).next_to(pg, RIGHT, buff=0.18)

        self.ac("Yoğunluk dönüşümü her pikselin değerini bir T kuralıyla değiştirir.",
                ([FadeIn(f)], 0.8),
                ([FadeIn(af), FadeIn(ag), FadeIn(tk), FadeIn(bf), FadeIn(bg), FadeIn(kt), FadeIn(tt), FadeIn(bt)], 1.0),
                ([FadeIn(nokta), FadeIn(lf), FadeIn(a1), FadeIn(a2)], 0.7))
        self.anlat("Geometri değişmez; yalnız parlaklık ve kontrast değişir.", bekle=0)
        self.play(nokta.animate.move_to(kt.get_left() + RIGHT * 0.1), run_time=0.9)
        self.play(nokta.animate.move_to(kt.get_right() + LEFT * 0.1).set_color(YESIL), run_time=0.9)
        self.play(nokta.animate.move_to(pg), FadeIn(lg), run_time=0.9)
        self.wait(0.5)

    # ---------------------------------------------------------------- 2
    def ekran2(self):
        k = kodp(KOD_A, SOL)
        ad, _ = kos(KOD_A)
        gri, sonuc = ad["gri"], ad["sonuc"]
        x1, x2 = 1.85, 4.95
        g1 = goruntu(gri, yuk=2.8).move_to([x1, 0.95, 0])
        g2 = goruntu(sonuc, yuk=2.8).move_to([x2, 0.95, 0])
        e1 = self.etk(g1, "gri")
        e2 = self.etk(g2, "sonuc")
        h1 = hist_yer(histogram(gri, gen=2.8, yuk=1.0), x1, -1.95)
        h2 = hist_yer(histogram(gri, gen=2.8, yuk=1.0), x2, -1.95)
        h2son = hist_yer(histogram(sonuc, gen=2.8, yuk=1.0), x2, -1.95)
        v = satir_vurgu(k, 4)
        self.gec("Parlaklık için her piksele sabit β eklenir.", k, g1, e1, h1)
        self.play(Create(v), run_time=0.5)
        self.ac("Kodda önce int16'ya çevrilir, β eklenir, sonra np.clip ile sınırlanır.",
                ([Transform(v, satir_vurgu(k, 5, 9))], 0.6),
                ([FadeIn(g2, shift=RIGHT * 0.3), FadeIn(e2), FadeIn(h2)], 1.0))
        self.anlat("Histogram bütünüyle 30 birim sağa kayar.", bekle=0)
        self.play(Transform(h2[0], h2son[0]), run_time=1.4)
        self.wait(1.6)

    # ---------------------------------------------------------------- 3
    def ekran3(self):
        k = kodp(KOD_B, SOL + UP * 0.75, hmax=2.9)
        ad, metin = kos(KOD_B)
        satirlar = metin.split("\n")
        C = np.array([3.45, 0.95, 0.0])
        r = 1.45

        def ang(v):
            return PI / 2 - TAU * v / 256.0

        def pt(v):
            return C + r * np.array([np.cos(ang(v)), np.sin(ang(v)), 0])

        halka = Circle(radius=r, color=CIZGI, stroke_width=3).move_to(C)
        isar = VGroup()
        for v in (0, 64, 128, 192):
            a = ang(v)
            d = np.array([np.cos(a), np.sin(a), 0])
            isar.add(Line(C + d * (r - 0.1), C + d * (r + 0.1), color=CIZGI, stroke_width=3))
            isar.add(Text(str(v), font=MONO, font_size=18, color=DIM).move_to(C + d * (r - 0.4)))
        merkez = yazi("uint8: 0-255", 18, DIM).move_to(C)
        baslangic = Dot(pt(250), radius=0.11, color=MAVI)
        l250 = Text("250", font=MONO, font_size=20, color=MAVI).move_to(pt(250) + np.array([-0.45, 0.2, 0]))
        c1 = cikti(satirlar[0], boy=22).move_to([3.45, -1.7, 0])
        cfull = cikti(metin, boy=22)
        cfull.align_to(c1, UP)
        cfull.align_to(c1, LEFT)
        f1 = formul("250+20=270", r"\to", "270-256=", "14", boy=44)
        f1[3].set_color(KIRMIZI)
        f1.scale_to_fit_width(min(f1.width, 6.0)).move_to([3.45, -0.8, 0])
        sn = sinav_notu("uint8: 250 + 20 = 14; önce int16, sonra clip", boy=22)
        sn.scale_to_fit_width(6.3).move_to(SOL + DOWN * 2.05)
        v = satir_vurgu(k, 1)

        self.gec("Neden önce int16? Çünkü uint8 255'ten büyük sayı tutamaz.", k, halka, isar, merkez, baslangic, l250)
        self.play(Create(v), run_time=0.4)
        self.wait(1.0)
        self.anlat("250'ye 20 eklersen 270 olmaz; sayı başa sarar ve 14 olur.", bekle=0)
        yay = Arc(radius=r, start_angle=ang(250), angle=-TAU * 20 / 256.0, arc_center=C,
                  color=KIRMIZI, stroke_width=7)
        self.play(Transform(v, satir_vurgu(k, 2)), run_time=0.4)
        self.play(MoveAlongPath(baslangic, yay), Create(yay), run_time=1.6)
        baslangic.set_color(KIRMIZI)
        l14 = Text("14", font=MONO, font_size=22, color=KIRMIZI).move_to(C + (pt(14) - C) / r * (r + 0.3))
        self.play(FadeIn(l14), FadeIn(c1), run_time=0.5)
        self.wait(0.6)
        self.ac("Bu taşmadır (overflow); parlak piksel birden koyulaşır.",
                ([FadeIn(f1)], 0.8))
        self.anlat("Geniş tipte topla, clip ile 255'te durdur, sonra uint8'e dön.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 3, 5)), FadeIn(sn), run_time=0.7)
        d2 = Dot(pt(250), radius=0.11, color=YESIL)
        yay2 = Arc(radius=r, start_angle=ang(250), angle=-TAU * 5 / 256.0, arc_center=C,
                   color=YESIL, stroke_width=7)
        self.play(FadeIn(d2), run_time=0.3)
        self.play(MoveAlongPath(d2, yay2), Create(yay2), run_time=0.9)
        self.play(Transform(c1, cfull), run_time=0.6)
        self.wait(3.0)

    # ---------------------------------------------------------------- 4
    def ekran4(self):
        gri = cv2.imread(os.path.join(VERI, "ornek.jpg"), cv2.IMREAD_GRAYSCALE)
        k = kodp(KOD_C, [3.45, 0.55, 0.0], hmax=2.9)
        kos(KOD_C, gri=gri)
        k1 = kod(KOD_C1, boy=20).scale_to_fit_width(6.0).move_to([3.45, -1.5, 0])
        et = yazi("aynı işlem, mutlak değer + uint8", 20, DIM).move_to([3.45, -2.1, 0])
        ax = Axes(x_range=[0, 255, 85], y_range=[0, 255, 85], x_length=4.6, y_length=4.0,
                  axis_config={"color": CIZGI, "include_numbers": True, "font_size": 18, "include_tip": False,
                               "decimal_number_config": {"num_decimal_places": 0}})
        ax.move_to([-3.45, 0.15, 0])
        ft = formul(r"g=\alpha f+\beta", boy=44).move_to(ax.c2p(175, 50))
        fl = formul("f", boy=30, renk=MAVI).next_to(ax.c2p(255, 0), RIGHT, buff=0.25)
        gl = formul("g", boy=30, renk=YESIL).next_to(ax.c2p(0, 255), UP, buff=0.1)

        def egri(a, b):
            xs = (255 - b) / a
            xe = min(255.0, xs)
            g = ax.plot(lambda x: a * x + b, x_range=[0, xe], color=YESIL, stroke_width=6, use_smoothing=False)
            r = ax.plot(lambda x: 255.0, x_range=[xe if xe < 255 else 254.0, 255.0], color=KIRMIZI,
                        stroke_width=6, use_smoothing=False)
            if xe >= 255:
                r.set_stroke(opacity=0)
            return VGroup(g, r)

        def okuma(a, b):
            return formul(r"\alpha=%s\quad\beta=%d" % (sayi(a, 1), b), boy=40, renk=SARI).move_to([3.45, 2.3, 0])

        e = egri(1, 0)
        ok_ = okuma(1, 0)
        self.gec("Kontrast için çarpım kullanılır: g = αf + β.", ax, fl, gl, ft, k, ok_, e, rt=0.9)
        self.play(Transform(e, egri(1, 30)), ReplacementTransform(ok_, (ok2 := okuma(1, 30))), run_time=1.2)
        ok_ = ok2
        self.wait(0.5)
        self.anlat("α büyükse farklar açılır; α küçükse farklar daralır.", bekle=0)
        self.play(Transform(e, egri(1.5, 0)), ReplacementTransform(ok_, (ok3 := okuma(1.5, 0))), run_time=1.3)
        ok_ = ok3
        self.wait(1.2)
        self.anlat("Çok yüksek kontrastta açık bölgeler 255'te doyar ve ayrıntı kaybolur.", bekle=0)
        self.play(Indicate(e[1], color=KIRMIZI, scale_factor=1.15), run_time=1.0)
        self.play(Transform(e, egri(1.2, 25)), ReplacementTransform(ok_, (ok4 := okuma(1.2, 25))), run_time=1.3)
        self.wait(1.2)
        self.ac("convertScaleAbs aynı işi yapar, ama mutlak değer alıp uint8'e çevirir.",
                ([FadeIn(k1), FadeIn(et)], 0.8))

    # ---------------------------------------------------------------- 5
    def ekran5(self):
        k = kodp(KOD_D, SOL, hmax=4.6)
        ad, _ = kos(KOD_D)
        img, neg, lg = ad["img"], ad["negative"], ad["log_img"]
        w = 2.3
        xa, xb = 2.2, 4.7
        ya, yb = 1.4, -0.9
        g0 = goruntu(img, yuk=w).move_to([xa, ya, 0])
        g1 = goruntu(neg, yuk=w).move_to([xb, ya, 0])
        g2 = goruntu(lg, yuk=w).move_to([xb, yb, 0])
        e0, e1_, e2_ = self.etk(g0, "img"), self.etk(g1, "negative"), self.etk(g2, "log_img")
        cx = xa
        f1 = formul(r"I'=255-I", boy=40).scale_to_fit_width(2.2).move_to([cx, yb + 0.7, 0])
        e1 = formul(r"40\to %d" % (255 - 40), boy=40, renk=TURUNCU).move_to([cx, yb - 0.05, 0])
        e2 = formul(r"200\to %d" % (255 - 200), boy=40, renk=TURUNCU).move_to([cx, yb - 0.75, 0])
        f2 = formul(r"s=c\log(1+r)", boy=40)
        f2.scale_to_fit_width(2.3).move_to([cx, yb, 0])
        v = satir_vurgu(k, 4)

        self.gec("Negatif açığı koyu, koyuyu açık yapar: 255 eksi I.", k, g0, g1, e0, e1_, f1, rt=0.9)
        self.play(Create(v), run_time=0.4)
        self.wait(0.8)
        self.ac("40 olan piksel 215, 200 olan piksel 55 olur.",
                ([FadeIn(e1)], 0.6), ([FadeIn(e2)], 0.6))
        self.ac("Log dönüşümü koyu tonları açar, parlak tonları sıkıştırır.",
                ([Transform(v, satir_vurgu(k, 6, 10))], 0.6),
                ([FadeOut(f1), FadeOut(e1), FadeOut(e2), FadeIn(g2, shift=RIGHT * 0.3), FadeIn(e2_), FadeIn(f2)], 0.9))
        self.ac("np.log1p, sıfırda logaritma sorununu önler.",
                ([Transform(v, satir_vurgu(k, 6))], 0.6))
        self.ac("Sonra normalize ile değerler yeniden 0-255'e taşınır.",
                ([Transform(v, satir_vurgu(k, 7, 9))], 0.6))

    # ---------------------------------------------------------------- 6
    def ekran6(self):
        k = kodp(KOD_E, [3.45, 1.5, 0.0], hmax=2.5)
        ad, _ = kos(KOD_E)
        img, cor = ad["img"], ad["corrected"]
        g1 = goruntu(img, yuk=2.4).move_to([2.0, -1.2, 0])
        g2 = goruntu(cor, yuk=2.4).move_to([4.9, -1.2, 0])
        e1, e2 = self.etk(g1, "img"), self.etk(g2, "corrected")
        ax = Axes(x_range=[0, 255, 85], y_range=[0, 255, 85], x_length=3.7, y_length=4.0,
                  axis_config={"color": CIZGI, "include_numbers": True, "font_size": 16, "include_tip": False,
                               "decimal_number_config": {"num_decimal_places": 0}})
        ax.move_to([-4.4, 0.15, 0])
        fgam = formul(r"I'=I^{\gamma}", boy=48).move_to([-1.0, 1.7, 0])
        tanim = [
            ("doğru", INK, lambda x: x),
            ("negatif", MAVI, lambda x: 255 - x),
            ("log", MOR, lambda x: 255 * np.log1p(x) / np.log1p(255)),
            ("gamma 0,7", SARI, lambda x: 255 * (x / 255.0) ** 0.7),
        ]
        egriler = VGroup(*[ax.plot(fn, x_range=[0, 255, 3], color=ren, stroke_width=4, use_smoothing=False)
                           for _, ren, fn in tanim])
        efsane = VGroup()
        for ad_, ren, _ in tanim:
            efsane.add(VGroup(Line(ORIGIN, RIGHT * 0.35, color=ren, stroke_width=5), yazi(ad_, 20, INK))
                       .arrange(RIGHT, buff=0.12))
        efsane.arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([-1.0, 0.35, 0])
        n1 = yazi("γ < 1: aydınlatır", 20, SARI).move_to([-1.0, -1.0, 0])
        n2 = yazi("γ > 1: karartır", 20, SARI).move_to([-1.0, -1.5, 0])
        n1.align_to(efsane, LEFT)
        n2.align_to(efsane, LEFT)

        self.gec("Gamma doğrusal olmayan dönüşümdür: I üzeri γ.", ax, fgam, efsane)
        self.play(LaggedStart(*[Create(c) for c in egriler], lag_ratio=0.4), run_time=2.2)
        self.wait(0.3)
        self.ac("γ 1'den küçükse orta tonlar aydınlanır, büyükse kararır.",
                ([FadeIn(n1), FadeIn(n2)], 0.6),
                ([FadeIn(k)], 0.8))
        self.ac("cv2.LUT 256 değerlik hazır tabloyu her piksele uygular.",
                ([FadeIn(g1), FadeIn(e1), FadeIn(g2), FadeIn(e2)], 0.9))

    # ---------------------------------------------------------------- 7
    def ekran7(self):
        k = kodp(KOD_F, SOL + UP * 0.55, hmax=3.7)
        ad, metin = kos(KOD_F)
        img, nor = ad["img"], ad["normalized"]
        imin, imax = int(img.min()), int(img.max())
        x1, x2 = 1.85, 4.95
        g1 = goruntu(img, yuk=2.8).move_to([x1, 0.95, 0])
        g2 = goruntu(nor, yuk=2.8).move_to([x2, 0.95, 0])
        e1, e2 = self.etk(g1, "img"), self.etk(g2, "normalized")
        h1 = hist_yer(histogram(img, gen=2.8, yuk=1.0), x1, -1.95)
        h2 = hist_yer(histogram(img, gen=2.8, yuk=1.0), x2, -1.95)
        h2son = hist_yer(histogram(nor, gen=2.8, yuk=1.0), x2, -1.95)
        c = cikti(metin, boy=22).move_to(SOL + DOWN * 1.95)
        c.align_to(k, LEFT)

        f = formul("I'", "=a+", r"\frac{I-I_{min}}{I_{max}-I_{min}}", "(b-a)", boy=56)
        f[0].set_color(YESIL)
        f[2].set_color(MAVI)
        f.scale_to_fit_width(min(f.width, 11.5)).move_to([0, 1.5, 0])

        def x(v):
            return -5 + 10 * v / 255.0

        b1 = Rectangle(width=x(imax) - x(imin), height=0.45, stroke_color=MAVI, stroke_width=3,
                       fill_color=MAVI, fill_opacity=0.35).move_to([(x(imin) + x(imax)) / 2, -0.55, 0])
        b2 = Rectangle(width=10, height=0.45, stroke_color=YESIL, stroke_width=3,
                       fill_color=YESIL, fill_opacity=0.35).move_to([0, -1.75, 0])
        d1 = DashedLine([x(imin), -0.78, 0], [x(0), -1.52, 0], color=MOR, stroke_width=3)
        d2 = DashedLine([x(imax), -0.78, 0], [x(255), -1.52, 0], color=MOR, stroke_width=3)
        t = [Text(str(imin), font=MONO, font_size=20, color=MAVI).next_to(b1, UP, buff=0.1).align_to(b1, LEFT),
             Text(str(imax), font=MONO, font_size=20, color=MAVI).next_to(b1, UP, buff=0.1).align_to(b1, RIGHT),
             Text("0", font=MONO, font_size=20, color=YESIL).next_to(b2, DOWN, buff=0.1).align_to(b2, LEFT),
             Text("255", font=MONO, font_size=20, color=YESIL).next_to(b2, DOWN, buff=0.1).align_to(b2, RIGHT)]
        olcek = VGroup(b1, b2, d1, d2, *t)
        v = satir_vurgu(k, 3, 9)

        self.gec("Min-max normalizasyon en küçüğü a'ya, en büyüğü b'ye taşır.", f, olcek)
        self.wait(1.0)
        self.anlat("Bu görüntüde 70-159 aralığı 0-255'e yayılır.", bekle=0)
        self.play(FadeOut(f), FadeOut(olcek), FadeIn(k), FadeIn(g1), FadeIn(e1), FadeIn(h1),
                  FadeIn(g2), FadeIn(e2), FadeIn(h2), run_time=0.9)
        self.play(Create(v), run_time=0.4)
        self.play(Transform(h2[0], h2son[0]), FadeIn(c), run_time=1.5)
        self.wait(0.8)
        self.ac("Tek bir aşırı piksel min ve maksı bozabilir.",
                ([Indicate(h1, color=TURUNCU, scale_factor=1.12)], 1.2))
        self.ac("Normalizasyon olmayan ayrıntıyı ortaya çıkarmaz.",
                ([Indicate(g2, color=TURUNCU, scale_factor=1.08)], 1.2))

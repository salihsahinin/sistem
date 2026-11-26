"""Bölüm 14: Kenar algılama (hafta 5-6). Hedef süre 120 sn."""
from stil import *

HIZ = 15.5   # okuma hızı: karakter / saniye (süre ayarı için tek düğme)

K14A = '''
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
gx = cv2.Sobel(img, cv2.CV_32F,
               dx=1, dy=0, ksize=3)
gy = cv2.Sobel(img, cv2.CV_32F,
               dx=0, dy=1, ksize=3)
magnitude = cv2.magnitude(gx, gy)
display_magnitude = cv2.normalize(
    magnitude, None, 0, 255,
    cv2.NORM_MINMAX).astype("uint8")
abs_gx = cv2.convertScaleAbs(gx)
'''

K14B = '''
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
sonuc = []
for k in (3, 5, 7):
    gx = cv2.Sobel(img, cv2.CV_32F,
                   1, 0, ksize=k)
    sonuc.append(cv2.convertScaleAbs(gx))
'''

K14C = '''
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
sobel_x = cv2.Sobel(img, cv2.CV_32F,
                    1, 0, ksize=3)
scharr_x = cv2.Scharr(img, cv2.CV_32F,
                      1, 0)
'''

K14D = '''
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
lap = cv2.Laplacian(img, cv2.CV_32F,
                    ksize=3)
lap_display = cv2.convertScaleAbs(lap)
blur = cv2.GaussianBlur(img, (5, 5), 1.2)
log_result = cv2.Laplacian(
    blur, cv2.CV_32F, ksize=3)
display = cv2.convertScaleAbs(log_result)
'''

K14E = '''
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
edges = cv2.Canny(img,
                  threshold1=80,
                  threshold2=160)
blur = cv2.GaussianBlur(img, (5, 5), 1.0)
edges2 = cv2.Canny(blur,
                   threshold1=60,
                   threshold2=150)
'''


def egri(vals, gen, yuk, renk, lo, hi, x0, taban):
    """Değer dizisini poliline çevirir: x0 orta, taban en alt y."""
    n = len(vals)
    pts = [[x0 - gen / 2 + gen * i / (n - 1), taban + yuk * (v - lo) / (hi - lo), 0.0]
           for i, v in enumerate(vals)]
    m = VMobject(stroke_color=renk, stroke_width=3.5)
    m.set_points_as_corners(pts)
    return m


def sig(m, gen):
    if m.width > gen:
        m.scale_to_fit_width(gen)
    return m


class Bolum14(Bolum):
    NO = 14
    BASLIK = "Kenar algılama"
    HAFTA = "hafta 5-6"

    def anlat(self, metin, bekle=None, **kw):
        if bekle is None:
            bekle = max(1.8, len(metin.replace("\n", " ")) / HIZ)
        return super().anlat(metin, bekle=bekle, **kw)

    def etk(self, m, metin, boy=20, renk=DIM, pay=0.12):
        return yazi(metin, boy, renk).next_to(m, DOWN, buff=pay)

    # ------------------------------------------------------------------
    def govde(self):
        self.e1()
        self.e2()
        self.e3()
        self.e4()
        self.e5()
        self.e6()
        self.e7()

    # ---------------- 14.1 kenar = hızlı değişim ----------------
    def e1(self):
        kam = cv2.imread(os.path.join(VERI, "kamera.png"), cv2.IMREAD_GRAYSCALE)
        g = goruntu(kam, yuk=4.7).move_to([-3.45, 0.15, 0])
        m = g[0]
        satir, c0, c1 = 374, 200, 360
        yy = m.get_top()[1] - (satir + 0.5) / 512 * m.height
        xl = m.get_left()[0]
        xs = lambda c: xl + c / 512 * m.width
        ince = Line([xl, yy, 0], [m.get_right()[0], yy, 0], color=SARI, stroke_width=2, stroke_opacity=0.6)
        kal = Line([xs(c0), yy, 0], [xs(c1), yy, 0], color=SARI, stroke_width=6)

        p = kam[satir, c0:c1].astype(int)
        d = np.diff(p)
        k = int(np.abs(d).argmax())
        gen, x0 = 6.0, 3.45
        pr = egri(p, gen, 1.6, MAVI, p.min(), p.max(), x0, 0.6)
        mx = float(np.abs(d).max())
        df = egri(d, gen, 1.7, TURUNCU, -mx, mx, x0, -1.95)
        ax1 = Line([x0 - gen / 2, 0.6, 0], [x0 + gen / 2, 0.6, 0], color=CIZGI, stroke_width=1.5)
        ax2 = Line([x0 - gen / 2, -1.1, 0], [x0 + gen / 2, -1.1, 0], color=CIZGI, stroke_width=1.5)
        l1 = yazi("yoğunluk profili", 20, MAVI).move_to([x0 - gen / 2 + 1.15, 2.45, 0])
        l2 = yazi("fark: np.diff", 20, TURUNCU).move_to([x0 - gen / 2 + 1.0, 0.2, 0])
        t0 = yazi("sütun 200", 20, DIM).next_to(ax2.get_start(), DOWN, buff=1.05)
        t1 = yazi("360", 20, DIM).next_to(ax2.get_end(), DOWN, buff=1.05).shift(LEFT * 0.25)
        xp = x0 - gen / 2 + gen * k / (len(d) - 1)
        isaret = DashedLine([xp, 2.2, 0], [xp, -1.95, 0], color=SARI, stroke_width=2.5)
        kenar = yazi("kenar", 20, INK, True).move_to([xp, -2.25, 0])
        nokta = Circle(radius=0.12, color=TURUNCU, stroke_width=3).move_to([xs(c0 + k + 1), yy, 0])

        self.play(FadeIn(g), run_time=0.8)
        self.anlat("Kenar, yoğunluğun hızlı değiştiği yerdir.")
        self.anlat("Sarı satır boyunca parlaklık bir anda düşer; türev orada tepe yapar.", bekle=0)
        self.play(FadeIn(ince), Create(kal), run_time=0.8)
        self.play(FadeIn(ax1), FadeIn(l1), Create(pr), run_time=1.2)
        self.play(FadeIn(ax2), FadeIn(l2), FadeIn(t0), FadeIn(t1), Create(df), run_time=1.2)
        self.play(Create(isaret), FadeIn(kenar), Create(nokta), run_time=0.8)
        self.wait(0.6)
        self.wait(0.7)
        self.temizle()

        f1 = formul(r"\nabla I = \left[\frac{\partial I}{\partial x},\ \frac{\partial I}{\partial y}\right]^T", boy=44)
        f2 = formul(r"G = \sqrt{G_x^2 + G_y^2}", boy=44)
        f1.scale_to_fit_width(min(f1.width, 6.6))
        f1.move_to([-2.6, 1.1, 0])
        f2.move_to([-2.6, -0.9, 0])
        f1.set_x(-2.6)
        f2.set_x(-2.6)
        gx = cv2.Sobel(kam, cv2.CV_32F, 1, 0, ksize=3)
        gy = cv2.Sobel(kam, cv2.CV_32F, 0, 1, ksize=3)
        mag = cv2.normalize(cv2.magnitude(gx, gy), None, 0, 255, cv2.NORM_MINMAX).astype("uint8")
        hg = goruntu(mag, yuk=4.3).move_to([4.0, 0.15, 0])
        he = self.etk(hg, "kenar haritası", renk=YESIL)
        self.anlat("Gradyan, yatay ve dikey değişimi birlikte tutan vektördür.", bekle=0)
        self.play(Write(f1), run_time=1.4)
        self.wait(1.5)
        self.anlat("Büyüklüğü G, Gx ve Gy'nin karelerinin toplamının köküdür.", bekle=0)
        self.play(Write(f2), run_time=1.2)
        self.wait(1.8)
        self.anlat("Kenar haritası sınır adayı verir; nesneyi tanımaz.", bekle=0)
        self.play(FadeIn(hg), FadeIn(he), run_time=0.8)
        self.wait(2.0)
        self.wait(0.7)
        self.temizle()

    # ---------------- 14.2 Sobel elle hesap ----------------
    def e2(self):
        kam = cv2.imread(os.path.join(VERI, "kamera.png"), cv2.IMREAD_GRAYSCALE)
        A = kam[373:376, 276:279].astype(int)
        Kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
        Ky = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
        gx = int((A * Kx).sum())
        gy = int((A * Ky).sum())
        G = math.sqrt(gx * gx + gy * gy)

        iz = PikselIzgara(A, hucre=0.8, boy=22).move_to([-5.2, 0.35, 0])
        kx = PikselIzgara(Kx, hucre=0.8, ton=False, renk=SARI, boy=20).move_to([-2.5, 0.35, 0])
        ky = PikselIzgara(Ky, hucre=0.8, ton=False, renk=SARI, boy=20).move_to([-2.5, 0.35, 0])
        li = yazi("girdi", 20, MAVI).next_to(iz, DOWN, buff=0.2)
        lkx = formul("K_x", boy=34, renk=SARI).next_to(kx, DOWN, buff=0.2)
        lky = formul("K_y", boy=34, renk=SARI).next_to(ky, DOWN, buff=0.2)
        pen = iz.pencere(0, 0)

        def satirlar(K, ad):
            """Üç satır MathTex + terim bölüğü (çekirdek parçası, girdi parçası)."""
            satir_list, esle = [], {}
            for r in range(3):
                parcalar, idx = [], {}
                if r == 0:
                    parcalar.append(ad + "=")
                else:
                    parcalar.append("+")
                for c in range(3):
                    if c > 0:
                        parcalar.append("+")
                    idx[c] = len(parcalar)
                    parcalar += ["(%d)" % K[r, c], r"\cdot", "%d" % A[r, c]]
                mt = MathTex(*parcalar, font_size=34, color=INK)
                for c in range(3):
                    i0 = idx[c]
                    mt[i0].set_color(SARI)
                    mt[i0 + 2].set_color(MAVI)
                    esle[(r, c)] = (mt[i0], mt[i0 + 2], mt[i0 + 1])
                satir_list.append(mt)
            vg = VGroup(*satir_list).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
            vg.scale_to_fit_width(min(vg.width, 7.2))
            vg.move_to([2.85, 1.35, 0])
            return vg, esle

        sx, ex = satirlar(Kx, "G_x")
        sy, ey = satirlar(Ky, "G_y")

        rx = formul("G_x=%d" % gx, boy=44, renk=TURUNCU).move_to([0.9, -0.5, 0])
        ry = formul("G_y=%d" % gy, boy=44, renk=TURUNCU).move_to([4.7, -0.5, 0])
        bx, by = kutu(rx, YESIL), kutu(ry, YESIL)
        fg = formul(r"G=\sqrt{(%d)^2+(%d)^2}\approx %d" % (gx, gy, round(G)), boy=44, renk=TURUNCU)
        fg.move_to([2.8, -1.75, 0])
        bg = kutu(fg, YESIL)

        def getir(es, sg):
            anim = []
            for (r, c), (kp, vp, nokta) in es.items():
                anim.append(TransformFromCopy(kx.sayi[r][c] if sg == "x" else ky.sayi[r][c], kp))
                anim.append(TransformFromCopy(iz.sayi[r][c], vp))
            return anim

        self.anlat("Sobel çekirdeği Kx sağ sütunu ekler, sol sütunu çıkarır; ortadaki satır 2 kat sayılır.", bekle=0)
        self.play(FadeIn(iz), FadeIn(li), run_time=0.7)
        self.play(FadeIn(kx), FadeIn(lkx), Create(pen), run_time=0.8)
        self.wait(0.4)
        # sabit parçalar (işaretler, çarpı) gelir, sayılar ızgaradan taşınır
        sabit = [m for (r, c), (a, b, n) in ex.items() for m in (n,)]
        diger = [m for mt in sx for m in mt if all(m is not x for t in ex.values() for x in t[:3])]
        self.play(LaggedStart(FadeIn(VGroup(*sabit)), FadeIn(VGroup(*diger)), lag_ratio=0.3),
                  *getir(ex, "x"), run_time=2.0)
        self.wait(0.5)
        self.anlat("Bu pencerede Gx = -450: soldan sağa parlaklık düşüyor.", bekle=0)
        self.play(FadeIn(rx), Create(bx), run_time=0.8)
        self.wait(1.8)
        self.anlat("Ky alt satırdan üst satırı çıkarır; Gy = -124.", bekle=0)
        self.play(FadeOut(sx), Transform(kx, ky), Transform(lkx, lky), run_time=0.8)
        sabit = [n for (a, b, n) in ey.values()]
        diger = [m for mt in sy for m in mt if all(m is not x for t in ey.values() for x in t[:3])]
        self.play(FadeIn(VGroup(*sabit)), FadeIn(VGroup(*diger)), *getir(ey, "y"), run_time=1.6)
        self.play(FadeIn(ry), Create(by), run_time=0.7)
        self.wait(0.6)
        self.anlat("Büyüklük kök içinde 450 kare artı 124 kare, yaklaşık 467.", bekle=0)
        self.play(FadeOut(sy), run_time=0.5)
        self.play(Write(fg), run_time=1.2)
        self.play(Create(bg), run_time=0.6)
        self.wait(1.2)
        neg = yazi("negatif değer", 20, KIRMIZI).next_to(VGroup(rx, ry), UP, buff=0.3).set_x(2.8)
        self.anlat("Negatif sonuç önemlidir: uint8'de saklanırsa kaybolur.", bekle=0)
        self.play(bx.animate.set_color(KIRMIZI), by.animate.set_color(KIRMIZI), FadeIn(neg), run_time=0.8)
        self.wait(2.0)
        self.wait(0.7)
        self.temizle()

    # ---------------- 14.3 OpenCV Sobel ----------------
    def e3(self):
        ad, _ = kos(K14A)
        k = kod(K14A).scale_to_fit_width(6.3).move_to([-3.35, 0.7, 0])
        im = [ad["img"], ad["abs_gx"], cv2.convertScaleAbs(ad["gy"]), ad["display_magnitude"]]
        isim = ["img", "abs_gx", "cv2.convertScaleAbs(gy)", "display_magnitude"]
        gs = []
        for n in range(4):
            gg = goruntu(im[n], yuk=3.8).move_to([3.5, 0.6, 0])
            ee = Text(isim[n], font=MONO, font_size=22, color=DIM)
            if ee.width > 3.8:
                ee.scale_to_fit_width(3.8)
            ee.next_to(gg, DOWN, buff=0.15)
            gs.append(Group(gg, ee))
        nota = sinav_notu("Sobel çıktısı float olmalı:\ncv2.CV_32F").move_to([-3.35, -1.95, 0])

        def goster(n, onceki=None):
            a = [FadeIn(gs[n])]
            if onceki is not None:
                a.append(FadeOut(gs[onceki]))
            return a

        self.anlat("dx=1, dy=0 yatay türevi; dx=0, dy=1 dikey türevi verir.", bekle=0)
        self.play(FadeIn(k), run_time=0.8)
        v = satir_vurgu(k, 0, 1)
        self.play(Create(v), *goster(0), run_time=0.7)
        self.wait(0.6)
        self.play(Transform(v, satir_vurgu(k, 2, 3)), *goster(1, 0), run_time=0.8)
        self.wait(0.8)
        self.play(Transform(v, satir_vurgu(k, 4, 5)), *goster(2, 1), run_time=0.8)
        self.wait(0.8)
        self.anlat("cv2.CV_32F negatif ve kesirli değerleri korur.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 2, 2)), FadeIn(nota), run_time=0.8)
        self.wait(2.4)
        self.anlat("cv2.magnitude iki türevden büyüklüğü hesaplar.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 6)), run_time=0.6)
        self.wait(1.8)
        self.anlat("Ekranda göstermek için normalize ya da convertScaleAbs ile 8 bite indirilir.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 7, 9)), *goster(3, 2), run_time=0.8)
        self.wait(2.8)
        self.wait(0.7)
        self.temizle()

    # ---------------- 14.4 ksize şeridi ve Scharr ----------------
    def e4(self):
        ad, _ = kos(K14B)
        kc = (slice(30, 250), slice(290, 510))
        k = kod(K14B).scale_to_fit_width(6.3).move_to([0, 0.15, 0])
        xs = [-3.9, 0.0, 3.9]
        gs = [goruntu(ad["sonuc"][i][kc], yuk=3.4).move_to([xs[i], 0.35, 0]) for i in range(3)]
        es = [Text("ksize=%d" % (3 + 2 * i), font=MONO, font_size=22, color=SARI).next_to(gs[i], DOWN, buff=0.15)
              for i in range(3)]
        self.anlat("ksize büyüdükçe türev daha geniş komşulukta alınır;\nbüyük her zaman iyi değildir.", bekle=0)
        self.play(FadeIn(k), run_time=0.8)
        v = satir_vurgu(k, 3, 6)
        self.play(Create(v), run_time=0.5)
        self.wait(1.6)
        self.temizle()
        self.play(LaggedStart(*[AnimationGroup(FadeIn(gs[i]), FadeIn(es[i])) for i in range(3)], lag_ratio=0.4),
                  run_time=1.8)
        self.wait(2.6)
        self.wait(0.7)
        self.temizle()

        ad, _ = kos(K14C)
        kc2 = (slice(20, 280), slice(300, 500))
        k = kod(K14C).scale_to_fit_width(6.3).move_to([-3.35, 0.15, 0])
        g1 = goruntu(cv2.convertScaleAbs(ad["sobel_x"])[kc2], yuk=3.5).move_to([1.75, 0.3, 0])
        g2 = goruntu(cv2.convertScaleAbs(ad["scharr_x"])[kc2], yuk=3.5).move_to([4.7, 0.3, 0])
        e1 = Text("sobel_x", font=MONO, font_size=22, color=DIM).next_to(g1, DOWN, buff=0.15)
        e2 = Text("scharr_x", font=MONO, font_size=22, color=DIM).next_to(g2, DOWN, buff=0.15)
        self.anlat("Scharr, 3x3 çekirdekte yön doğruluğu daha iyi bir türevdir.", bekle=0)
        self.play(FadeIn(k), run_time=0.7)
        v = satir_vurgu(k, 2, 3)
        self.play(Create(v), FadeIn(g1), FadeIn(e1), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 4, 5)), FadeIn(g2), FadeIn(e2), run_time=0.8)
        self.wait(1.6)
        self.anlat("Sobel'de ksize=-1 vermek Scharr çekirdeğini kullanır.")
        self.wait(0.7)
        self.temizle()

    # ---------------- 14.5 Laplacian ve LoG ----------------
    def e5(self):
        ad, _ = kos(K14D)
        kc = (slice(150, 350), slice(100, 360))
        k = kod(K14D).scale_to_fit_width(6.3).move_to([-3.35, 0.15, 0])
        f1 = formul(r"\nabla^2 I = \frac{\partial^2 I}{\partial x^2} + \frac{\partial^2 I}{\partial y^2}", boy=34)
        sig(f1, 6.1).move_to([3.4, 2.0, 0])
        f2 = formul(r"\mathrm{LoG}(I) = \nabla^2 (G_\sigma * I)", boy=34)
        sig(f2, 6.1).move_to([3.4, 0.95, 0])
        g1 = goruntu(ad["lap_display"][kc], yuk=2.2).move_to([1.9, -0.8, 0])
        g2 = goruntu(ad["display"][kc], yuk=2.2).move_to([5.0, -0.8, 0])
        e1 = self.etk(g1, "Laplacian")
        e2 = self.etk(g2, "LoG")
        self.anlat("Laplacian ikinci türevdir: değişimin nasıl değiştiğini ölçer.", bekle=0)
        self.play(FadeIn(k), Write(f1), run_time=1.2)
        v = satir_vurgu(k, 2, 3)
        self.play(Create(v), FadeIn(g1), FadeIn(e1), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 4)), run_time=0.5)
        self.wait(1.4)
        self.anlat("İkinci türev gürültüye çok duyarlıdır.")
        self.anlat("LoG önce Gaussian ile yumuşatır, sonra Laplacian alır.", bekle=0)
        self.play(Write(f2), Transform(v, satir_vurgu(k, 5)), run_time=1.0)
        self.play(Transform(v, satir_vurgu(k, 6, 7)), run_time=0.5)
        self.play(Transform(v, satir_vurgu(k, 8)), FadeIn(g2), FadeIn(e2), run_time=0.8)
        self.wait(1.4)
        self.wait(0.7)
        self.temizle()

    # ---------------- 14.6 Canny ----------------
    def e6(self):
        adimlar = ["Gaussian\nyumuşatma", "gradyan\nbüyüklüğü\nve yönü", "ince olmayanı\nbastırma",
                   "çift eşik", "zayıfı güçlüye\nbağlama"]
        kutular = VGroup()
        for i, a in enumerate(adimlar):
            t = yazi(a, 20, INK)
            r = RoundedRectangle(width=2.15, height=2.0, corner_radius=0.1, stroke_color=CIZGI, stroke_width=2.5,
                                 fill_color=PANEL, fill_opacity=1)
            t.move_to(r)
            n = yazi(str(i + 1), 20, MOR, True).move_to(r.get_corner(UL) + [0.22, -0.22, 0])
            kutular.add(VGroup(r, t, n))
        kutular.arrange(RIGHT, buff=0.42).move_to([0, 0.15, 0])
        oklar = VGroup(*[Arrow(kutular[i].get_right(), kutular[i + 1].get_left(), buff=0.04, color=CIZGI,
                               stroke_width=3, max_tip_length_to_length_ratio=0.5) for i in range(4)])

        self.anlat("Canny beş adımlı bir algoritmadır, yalnız gradyan değildir.", bekle=0)
        self.play(LaggedStart(*[FadeIn(kutular[i]) for i in range(5)], lag_ratio=0.25),
                  FadeIn(oklar), run_time=1.6)
        self.wait(1.4)
        self.anlat("Önce yumuşatır, sonra gradyanı bulur ve kalın kenarları inceltir.", bekle=0)
        for i in range(3):
            self.play(kutular[i][0].animate.set_stroke(SARI, 4), run_time=0.45)
            self.wait(0.7)
        self.wait(0.3)
        self.wait(0.7)
        self.temizle()

        ad, _ = kos(K14E)
        k = kod(K14E).scale_to_fit_width(6.3).move_to([-3.35, 0.15, 0])
        g1 = goruntu(ad["edges"], yuk=2.6).move_to([1.95, 1.1, 0])
        g2 = goruntu(ad["edges2"], yuk=2.6).move_to([5.05, 1.1, 0])
        e1 = self.etk(g1, "doğrudan")
        e2 = self.etk(g2, "önce blur")
        # çift eşik şeması
        ax = Line([0.9, -2.35, 0], [0.9, -0.8, 0], color=CIZGI, stroke_width=2.5)
        y1, y2 = -2.35 + 1.55 * 80 / 255, -2.35 + 1.55 * 160 / 255
        c1 = Line([0.9, y1, 0], [2.6, y1, 0], color=MOR, stroke_width=3.5)
        c2 = Line([0.9, y2, 0], [2.6, y2, 0], color=MOR, stroke_width=3.5)
        t1 = Text("threshold1=80", font=MONO, font_size=18, color=MOR).next_to(c1, RIGHT, buff=0.15)
        t2 = Text("threshold2=160", font=MONO, font_size=18, color=MOR).next_to(c2, RIGHT, buff=0.15)
        zg = yazi("güçlü", 20, YESIL).move_to([1.75, (y2 - 0.8) / 2, 0])
        zz = yazi("zayıf", 20, TURUNCU).move_to([1.75, (y1 + y2) / 2, 0])
        za = yazi("atılır", 20, KIRMIZI).move_to([1.75, (y1 - 2.35) / 2, 0])
        sema = VGroup(ax, c1, c2, t1, t2, zg, zz, za)

        self.anlat("threshold2 üstü güçlü kenardır; threshold1 altı atılır.", bekle=0)
        self.play(FadeIn(k), run_time=0.8)
        v = satir_vurgu(k, 0, 1)
        self.play(Create(v), run_time=0.4)
        self.play(Transform(v, satir_vurgu(k, 2, 4)), FadeIn(g1), FadeIn(e1), run_time=0.8)
        self.play(FadeIn(sema), run_time=0.9)
        self.wait(1.2)
        self.anlat("Arada kalan zayıf kenar, güçlü bir kenara bağlıysa korunur.", bekle=0)
        self.play(Indicate(zz, color=TURUNCU, scale_factor=1.25), run_time=1.0)
        self.wait(2.2)
        self.anlat("Eşikler düşükse gürültü kenar olur; yüksekse gerçek kenar kaybolur.", bekle=0)
        self.play(Indicate(c1, color=KIRMIZI), Indicate(c2, color=KIRMIZI), run_time=1.0)
        self.wait(2.4)
        self.anlat("Önce blur uygulamak gereksiz küçük kenarları azaltır.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 5, 8)), FadeIn(g2), FadeIn(e2), run_time=0.8)
        self.wait(2.0)
        self.wait(0.7)
        self.temizle()

    # ---------------- 14.7 karşılaştırma tablosu ----------------
    def e7(self):
        baslik = ["yöntem", "türev", "dikkat"]
        satirlar = [
            ["Sobel, Scharr", "birinci türev", "yön ve çekirdek boyutu"],
            ["Laplacian", "ikinci türev", "gürültüye duyarlı"],
            ["LoG", "Gaussian + ikinci türev", "sigma seçimi"],
            ["Canny", "çok aşamalı", "iki eşik ve ön işleme"],
        ]
        xl = [-6.0, -2.2, 1.6]
        ys = [1.9, 0.95, 0.15, -0.65, -1.45]

        def sat(veri, y, renk, kalin=False):
            g = VGroup()
            for j, s in enumerate(veri):
                t = yazi(s, 24, renk if (j or renk == DIM) else MAVI, kalin)
                t.move_to([xl[j] + t.width / 2, y, 0])
                g.add(t)
            return g

        hd = sat(baslik, ys[0], DIM, True)
        cz = Line([-6.0, 1.4, 0], [6.3, 1.4, 0], color=CIZGI, stroke_width=1.5)
        rows = [sat(satirlar[i], ys[i + 1], INK) for i in range(4)]
        self.anlat("Sobel ve Scharr gradyan bileşenlerini verir.", bekle=0)
        self.play(FadeIn(hd), Create(cz), run_time=0.7)
        self.play(FadeIn(rows[0]), run_time=0.6)
        self.play(FadeIn(rows[1]), run_time=0.5)
        self.play(FadeIn(rows[2]), run_time=0.5)
        self.wait(0.5)
        self.anlat("Canny bu bilgiyi kullanıp ince, tutarlı bir kenar haritası üretir.", bekle=0)
        self.play(FadeIn(rows[3]), run_time=0.7)
        self.play(Create(kutu(rows[3], TURUNCU, 0.14)), run_time=0.6)
        self.wait(2.2)

from stil import *

K15A = '''
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
_, binary = cv2.threshold(
    img,
    127,
    255,
    cv2.THRESH_BINARY
)
'''

K15B = '''
img = cv2.imread("sayfa.png",
                 cv2.IMREAD_GRAYSCALE)
_, global_ = cv2.threshold(
    img, 127, 255, cv2.THRESH_BINARY)
adaptive = cv2.adaptiveThreshold(
    img,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    21,
    5
)
'''

K15C = '''
img = cv2.imread("madeni.png",
                 cv2.IMREAD_GRAYSCALE)
blur = cv2.GaussianBlur(img, (5, 5), 0)
threshold_value, otsu = cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
print("Otsu eşiği:", threshold_value)
'''

SATIR = np.array([[30, 90, 127, 128, 160, 200, 250, 60]], dtype=np.uint8)
TURLER = [("cv2.THRESH_BINARY", cv2.THRESH_BINARY), ("cv2.THRESH_BINARY_INV", cv2.THRESH_BINARY_INV),
          ("cv2.THRESH_TRUNC", cv2.THRESH_TRUNC), ("cv2.THRESH_TOZERO", cv2.THRESH_TOZERO),
          ("cv2.THRESH_TOZERO_INV", cv2.THRESH_TOZERO_INV)]


class Bolum15(Bolum):
    NO = 15
    BASLIK = "Eşikleme"
    HAFTA = "hafta 5-6"

    def govde(self):
        self.ekran1()
        self.temizle()
        self.ekran2()
        self.temizle()
        self.ekran3()
        self.temizle()
        self.ekran4()
        self.temizle()
        self.ekran5()

    # ---------- 15.1 tanım + kod ----------
    def ekran1(self):
        ad, _ = kos(K15A)
        img, binary = ad["img"], ad["binary"]
        g1 = goruntu(img, yuk=3.0).move_to([1.9, 0.75, 0])
        g2 = goruntu(binary, yuk=3.0).move_to([5.0, 0.75, 0])
        e1 = yazi("img", 20, MAVI).next_to(g1, DOWN, buff=0.12)
        e2 = yazi("binary", 20, YESIL).next_to(g2, DOWN, buff=0.12)
        f = formul(r"I'(x,y)=\begin{cases} 255, & I(x,y) > T \\ 0, & I(x,y) \le T \end{cases}", boy=40)
        f.scale_to_fit_width(6.2)
        f.move_to([-3.35, 1.55, 0])
        k = kod(K15A).scale_to_fit_width(6.3).move_to([-3.35, -0.85, 0])
        n = sinav_notu("threshold iki değer döner: eşik ve görüntü")
        n.scale_to_fit_width(6.3).move_to([3.45, -1.75, 0])

        self.anlat("Eşikleme (thresholding) her pikseli bir T değeriyle karşılaştırır.", bekle=0)
        self.play(FadeIn(g1), FadeIn(e1), run_time=1.0)
        self.wait(2.0)
        self.anlat("Binary eşiklemede T'den büyükse 255, değilse 0 olur.", bekle=0)
        self.play(FadeIn(f), run_time=0.8)
        self.wait(2.2)
        self.anlat("127 eşik, 255 eşik üstüne yazılacak en büyük değerdir.", bekle=0)
        self.play(FadeIn(k), run_time=0.8)
        v = satir_vurgu(k, 4, 5)
        self.play(FadeIn(v), FadeIn(g2, shift=RIGHT * 0.3), FadeIn(e2), run_time=1.0)
        self.wait(1.4)
        self.anlat("cv2.threshold iki şey döner; ilki eşik, ikincisi görüntüdür.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 2)), FadeIn(n), run_time=0.8)
        self.wait(4.2)

    # ---------- 15.2 beş tür tek satırda ----------
    def ekran2(self):
        h = 0.75
        x0 = 2.4
        yg = 2.1
        gir = PikselIzgara(SATIR, hucre=h, boy=24).move_to([x0, yg, 0])
        for kk in gir.hucre[0]:
            kk.set_stroke(MAVI, 3)
        gir.hucre[0][2].set_stroke(MAVI, 3)
        et_g = VGroup(yazi("girdi,", 22, MAVI), formul(r"T=127", boy=34, renk=MOR)).arrange(RIGHT, buff=0.2)
        et_g.move_to([-0.85 - et_g.width / 2, yg, 0])
        isaret = VGroup(*[Triangle(color=MOR, fill_color=MOR, fill_opacity=1, stroke_width=1).scale(0.1)
                          .rotate(PI).move_to(gir.hucre[0][j].get_top() + UP * 0.14)
                          for j in range(8) if SATIR[0, j] > 127])
        yler = [1.15, 0.37, -0.41, -1.19, -1.97]
        satirlar = []
        for (ad_, tur), y in zip(TURLER, yler):
            _, o = cv2.threshold(SATIR, 127, 255, tur)
            iz = PikselIzgara(o, hucre=h, boy=24).move_to([x0, y, 0])
            for kk in iz.hucre[0]:
                kk.set_stroke(YESIL, 1.5)
            ad_m = Text(ad_, font=MONO, font_size=20, color=SARI)
            ad_m.move_to([-0.85 - ad_m.width / 2, y, 0])
            degisen = [j for j in range(8) if o[0, j] != SATIR[0, j]]
            cerc = VGroup(*[SurroundingRectangle(iz.hucre[0][j], color=YESIL, buff=0, stroke_width=5)
                            for j in degisen])
            satirlar.append((iz, ad_m, cerc))

        self.anlat("Aynı sekiz pikseli beş eşik türünden geçirelim; T = 127.", bekle=0)
        self.play(FadeIn(gir), FadeIn(et_g), run_time=1.0)
        self.play(FadeIn(isaret), run_time=0.6)
        self.wait(1.0)
        iz, am, cerc = satirlar[0]
        self.anlat("BINARY: eşik üstü 255, altı 0.", bekle=0)
        self.play(FadeIn(am), FadeIn(iz), run_time=0.8)
        self.play(FadeIn(cerc), run_time=0.5)
        self.wait(0.7)
        iz, am, cerc = satirlar[1]
        self.anlat("BINARY_INV tersidir: eşik üstü 0, altı 255.", bekle=0)
        self.play(FadeIn(am), FadeIn(iz), run_time=0.8)
        self.play(FadeIn(cerc), run_time=0.5)
        self.wait(1.1)
        iz, am, cerc = satirlar[2]
        self.anlat("TRUNC eşik üstünü 127'ye kırpar, altına dokunmaz; ikili maske üretmez.", bekle=0)
        self.play(FadeIn(am), FadeIn(iz), run_time=0.8)
        self.play(FadeIn(cerc), run_time=0.5)
        self.wait(2.4)
        self.anlat("TOZERO eşik üstünü korur, altını sıfırlar; TOZERO_INV tersini yapar.", bekle=0)
        for iz, am, cerc in satirlar[3:]:
            self.play(FadeIn(am), FadeIn(iz), run_time=0.7)
            self.play(FadeIn(cerc), run_time=0.4)
        self.wait(1.4)
        kolon = VGroup(gir.hucre[0][2], *[s[0].hucre[0][2] for s in satirlar])
        vur = SurroundingRectangle(kolon, color=TURUNCU, buff=0.03, stroke_width=5)
        self.anlat("127'ye eşit piksel eşik üstü sayılmaz: koşul büyüktür, eşit değil.", bekle=0)
        self.play(Create(vur), run_time=0.9)
        self.wait(4.5)

    # ---------- 15.3 adaptive threshold ----------
    def ekran3(self):
        ad, _ = kos(K15B)
        img, gl, adp = ad["img"], ad["global_"], ad["adaptive"]
        a1 = goruntu(img, yuk=3.05).move_to([-3.3, 0.5, 0])
        a2 = goruntu(gl, yuk=3.05).move_to([3.3, 0.5, 0])
        l1 = yazi("sayfa.png", 20, MAVI).next_to(a1, DOWN, buff=0.12)
        l2 = yazi("global", 20, YESIL).next_to(a2, DOWN, buff=0.12)
        self.anlat("Aydınlatma değişiyorsa tek bir T bütün görüntüye uymaz.", bekle=0)
        self.play(FadeIn(a1), FadeIn(l1), run_time=0.8)
        self.play(FadeIn(a2, shift=RIGHT * 0.3), FadeIn(l2), run_time=0.8)
        self.wait(1.6)
        self.temizle()

        k = kod(K15B).scale_to_fit_width(6.3).move_to([-3.35, 0.15, 0])
        s1 = goruntu(img, yuk=3.05).move_to([3.35, 0.7, 0])
        s2 = goruntu(adp, yuk=3.05).move_to([3.35, 0.7, 0])
        w = s1[0].width
        kare = Square(side_length=w / 384 * 21, color=SARI, stroke_width=3).move_to(
            s1[0].get_center() + np.array([-w * 0.3, 0.2, 0]))
        etk = formul(r"T=\text{yerel ortalama}-C", boy=34, renk=SARI).scale_to_fit_width(5.4)
        etk.move_to([3.35, -1.6, 0])
        self.anlat("Adaptive threshold her piksel için eşiği yakın çevresinden hesaplar.", bekle=0)
        self.play(FadeIn(k), FadeIn(s1), run_time=0.8)
        self.play(FadeIn(kare), FadeIn(etk), run_time=0.6)
        self.play(kare.animate.shift(RIGHT * w * 0.35), run_time=1.0)
        self.play(kare.animate.shift(RIGHT * w * 0.25 + DOWN * 0.8), run_time=1.0)
        self.wait(0.5)
        self.anlat("21 komşuluk boyutudur ve tek sayı olmalıdır; 5 eşikten çıkarılan sabit C'dir.", bekle=0)
        v = satir_vurgu(k, 9, 10)
        self.play(FadeIn(v), run_time=0.5)
        self.play(FadeOut(kare), FadeOut(s1), run_time=0.5)
        self.play(FadeIn(s2), run_time=0.8)
        self.wait(2.3)
        self.anlat("MEAN_C komşuluk ortalamasını, GAUSSIAN_C ağırlıklı ortalamayı kullanır.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 7)), run_time=0.6)
        self.wait(4.2)

    # ---------- 15.4 Otsu ----------
    def ekran4(self):
        ad, metin = kos(K15C)
        blur, otsu, tv = ad["blur"], ad["otsu"], float(ad["threshold_value"])
        k = kod(K15C).scale_to_fit_width(6.3).move_to([-3.35, 0.95, 0])
        c = cikti(metin).next_to(k, DOWN, buff=0.4, aligned_edge=LEFT)
        gen = 6.2
        hist = histogram(blur, gen=gen, yuk=2.8).move_to([3.35, 0.0, 0])
        cx0 = hist[1].get_start()[0]
        cy0 = hist[1].get_start()[1]
        xl = cx0 + gen * tv / 256
        for r in hist[0]:
            if r.get_center()[0] > xl:
                r.set_fill("#E6D1FA", 0.9)
        cizgi = Line([xl, cy0 - 0.05, 0], [xl, cy0 + 2.9, 0], color=TURUNCU, stroke_width=4)
        tv_et = yazi("T = %d" % int(tv), 22, TURUNCU, True).next_to(cizgi, UP, buff=0.08)
        c0 = yazi("sınıf 0", 20, MOR).move_to([(cx0 + xl) / 2, cy0 - 0.4, 0])
        c1 = yazi("sınıf 1", 20, "#E6D1FA").move_to([(xl + cx0 + gen) / 2, cy0 - 0.4, 0])
        f = formul(r"\sigma_B^2(T)=\omega_0(T)\,\omega_1(T)\,[\mu_0(T)-\mu_1(T)]^2", boy=36)
        f.scale_to_fit_width(6.2).move_to([3.35, 2.35, 0])
        o1 = goruntu(blur, yuk=3.0).move_to([1.9, 0.6, 0])
        o2 = goruntu(otsu, yuk=3.0).move_to([5.0, 0.6, 0])
        t1 = yazi("blur", 20, MAVI).next_to(o1, DOWN, buff=0.12)
        t2 = yazi("otsu", 20, YESIL).next_to(o2, DOWN, buff=0.12)

        self.anlat("Otsu eşiği histogramdan kendisi seçer.", bekle=0)
        self.play(FadeIn(k), FadeIn(hist), run_time=1.0)
        self.wait(1.0)
        self.anlat("Eşik histogramı iki sınıfa ayırır; sınıflar arası varyansı en büyük yapan T seçilir.", bekle=0)
        self.play(FadeIn(f), run_time=0.8)
        self.play(Create(cizgi), FadeIn(tv_et), FadeIn(c0), FadeIn(c1), run_time=1.0)
        self.wait(2.0)
        self.anlat("Burada eşik parametresine 0 yazılır; seçilen eşik ilk dönüş değeridir.", bekle=0)
        v = satir_vurgu(k, 4, 7)
        self.play(FadeIn(v), FadeIn(c), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 8)), run_time=0.6)
        self.wait(2.2)
        self.anlat("Otsu, iki tepeli histogramda iyi çalışır; aydınlatma değişiyorsa zorlanır.", bekle=0)
        self.play(FadeOut(hist), FadeOut(f), FadeOut(cizgi), FadeOut(tv_et), FadeOut(c0), FadeOut(c1),
                  run_time=0.5)
        self.play(FadeIn(o1), FadeIn(t1), FadeIn(o2), FadeIn(t2), run_time=0.8)
        self.wait(3.5)

    # ---------- 15.5 karşılaştırma ----------
    def ekran5(self):
        xs = [-6.1, -2.9, 1.7]
        bas = ["yöntem", "eşik nasıl seçilir", "uygun örnek"]
        veri = [["global", "kullanıcı belirler", "homojen aydınlatma"],
                ["adaptive", "yerel hesaplanır", "gölgeli belge"],
                ["Otsu", "histogramdan otomatik", "iki sınıf belirgin"]]
        ys = [2.2, 1.1, 0.0, -1.1]
        satirlar = []
        for r, (y, satir) in enumerate(zip(ys, [bas] + veri)):
            g = VGroup()
            for c, (x, s) in enumerate(zip(xs, satir)):
                renk = DIM if r == 0 else (TURUNCU if c == 0 else INK)
                t = yazi(s, 28, renk, kalin=(r == 0 or c == 0))
                t.move_to([x, y, 0], aligned_edge=LEFT)
                g.add(t)
            satirlar.append(g)
        cizgiler = VGroup(*[Line([-6.3, y, 0], [6.3, y, 0], color=CIZGI, stroke_width=2)
                            for y in [1.65, 0.55, -0.55]])
        n = sinav_notu("siyah-beyaz maske doğru demek değildir")
        n.move_to([0, -2.1, 0])

        self.anlat("Global, adaptive ve Otsu eşiği farklı yerden alır.", bekle=0)
        self.play(FadeIn(satirlar[0]), FadeIn(cizgiler), run_time=0.7)
        for g in satirlar[1:]:
            self.play(FadeIn(g, shift=UP * 0.1), run_time=0.6)
            self.wait(0.5)
        self.wait(0.4)
        self.anlat("Maske siyah-beyaz göründü diye doğru sayılmaz; nesnenin bütünlüğüne bakılır.", bekle=0)
        self.play(FadeIn(n), run_time=0.7)
        self.wait(5.0)

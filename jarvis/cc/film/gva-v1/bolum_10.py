"""Bölüm 10: Histogram, eşitleme, CLAHE (hafta 5-6). Hedef süre 100 sn."""
from stil import *

K10A = '''
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
hist = cv2.calcHist(
    [img],    # görüntü listesi
    [0],      # kanal
    None,     # maske yok
    [256],    # bölme sayısı
    [0, 256]  # değer aralığı
)
cdf = hist.ravel().cumsum()
print(cdf[-1])
'''

K10B = '''
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
equalized = cv2.equalizeHist(img)
print(img.min(), img.max())
print(equalized.min(), equalized.max())
'''

K10C = '''
clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(8, 8)
)
result = clahe.apply(img)
'''

PAY = 1.11


def yuvarla(x):
    return int(math.floor(x + 0.5))


def yarim(x):
    return math.floor(x * 100 + 0.5) / 100


class Bolum10(Bolum):
    NO = 10
    BASLIK = "Histogram, eşitleme, CLAHE"
    HAFTA = "hafta 5-6"

    def an(self, metin, *adim, ek=0.0):
        """Cümleyi verir; adımlar (animasyon listesi, süre) sırayla oynar; kalan süre beklenir."""
        self.anlat(metin, bekle=0)
        t = 0.0
        for a, s in adim:
            self.play(*a, run_time=s)
            t += s
        d = max(1.8, len(metin.replace("\n", " ")) / 17.0) * PAY
        if d > t:
            self.wait(d - t)
        if ek:
            self.wait(ek)

    def govde(self):
        img = cv2.imread(os.path.join(VERI, "dusuk_kontrast.png"), cv2.IMREAD_GRAYSCALE)

        # ---------------- Ekran 1: tanım ve mekanizma ----------------
        g = goruntu(img, yuk=3.8).move_to([-3.45, 0.45, 0])
        h = histogram(img, gen=5.6, yuk=3.4)
        h.shift(np.array([3.45, -1.2, 0]) - h[1].get_center())
        bars = h[0]
        eks = VGroup(h[1], h[2], h[3])
        ax0, ax1 = h[1].get_start(), h[1].get_end()
        f1 = formul(r"h(k)=\#\{(x,y)\mid I(x,y)=k\}", boy=40).move_to([0, -2.05, 0])
        rng = np.random.default_rng(3)
        gc, gw = g[0].get_center(), g[0].width
        kareler, hedef = [], []
        for _ in range(44):
            yp, xp = int(rng.integers(0, 512)), int(rng.integers(0, 512))
            kare = Square(0.1, stroke_width=0, fill_color=MOR, fill_opacity=1)
            kare.move_to(gc + np.array([(xp / 512 - 0.5) * gw, (0.5 - yp / 512) * gw, 0]))
            kareler.append(kare)
            hedef.append(np.array([ax0[0] + (int(img[yp, xp]) / 256) * 5.6, ax0[1] + 0.12 + rng.random() * 0.3, 0]))

        self.an("Histogram, her yoğunluk değerinin kaç kez geçtiğini sayar.",
                ([FadeIn(g), FadeIn(eks)], 1.0))
        self.an("8 bitlik gri görüntüde 256 olası değer, yani 256 kutu vardır.",
                ([FadeIn(VGroup(*kareler))], 0.6),
                ([LaggedStart(*[k.animate.move_to(t) for k, t in zip(kareler, hedef)], lag_ratio=0.04)], 2.0))
        self.an("Histogram değerlerin dağılımını verir, piksellerin yerini vermez.",
                ([FadeOut(VGroup(*kareler)), *[GrowFromEdge(b, DOWN) for b in bars]], 1.0),
                ([FadeIn(f1)], 0.8))

        # ---------------- Ekran 2: K10a ----------------
        kd = kod(K10A).scale_to_fit_width(6.3).move_to(SOL)
        ad, _ = kos(K10A)
        cdf = ad["cdf"]
        h2 = histogram(img, gen=5.4, yuk=1.6)
        h2.shift(np.array([3.45, 1.0, 0]) - h2[1].get_center())
        x0 = 3.45 - 2.7
        taban = -0.85
        cdf_ax = VGroup(
            Line([x0, taban, 0], [x0 + 5.4, taban, 0], color=CIZGI, stroke_width=2),
            Text("0", font=MONO, font_size=16, color=DIM).move_to([x0, taban - 0.22, 0]),
            Text("255", font=MONO, font_size=16, color=DIM).move_to([x0 + 5.4, taban - 0.22, 0]))
        pts = [[x0 + 5.4 * i / 255, taban + 1.45 * cdf[i] / cdf[-1], 0] for i in range(256)]
        egri = VMobject(color=MOR, stroke_width=4).set_points_as_corners(pts)
        e_h = formul(r"h(k)", boy=32, renk=MOR).move_to([x0 + 0.45, 2.4, 0])
        e_H = formul(r"H(k)", boy=32, renk=MOR).move_to([x0 + 0.5, 0.3, 0])
        f2 = formul(r"H(k)=\sum_{i=0}^{k} h(i)", boy=44).move_to([2.3, -1.95, 0])
        _, metin_a = kos(K10A)
        c2 = cikti(metin_a, baslik="çıktı").move_to([5.55, -1.95, 0])
        v = satir_vurgu(kd, 3, 9)

        self.an("cv2.calcHist beş parametre alır: görüntü, kanal, maske, kutu, aralık.",
                ([FadeOut(g), FadeOut(h), FadeOut(f1), FadeIn(kd), FadeIn(h2)], 1.0),
                ([Create(v)], 0.6))
        self.an("Aralık [0, 256] yazılır: 256 dahil değildir.",
                ([Transform(v, satir_vurgu(kd, 8))], 0.6))
        self.an("Kümülatif histogram, k'ye kadar olan bütün sayıları toplar.",
                ([Transform(v, satir_vurgu(kd, 10)), FadeIn(cdf_ax), FadeIn(e_h), FadeIn(e_H)], 0.8),
                ([Create(egri, run_time=1.6), FadeIn(f2)], 1.6))
        self.an("Son değeri toplam piksel sayısıdır: 512 x 512 = 262.144.",
                ([Transform(v, satir_vurgu(kd, 11)), FadeIn(c2)], 0.8))
        self.an("Histogram eşitleme bu kümülatif toplamı dönüşüm olarak kullanır.")

        # ---------------- Ekran 3: 8 tonlu elle eşitleme ----------------
        hv = [8, 16, 12, 10, 6, 6, 4, 2]
        Hv = list(np.cumsum(hv))
        ham = [7 * x / 64 for x in Hv]
        sv = [yuvarla(x) for x in ham]
        cx, W = 0.9, 0.78
        ys = [1.35, 0.57, -0.21, -0.99]
        satirlar = [
            PikselIzgara(np.array([hv]), hucre=W, ton=False, boy=22, renk=MOR),
            PikselIzgara(np.array([[int(x) for x in Hv]]), hucre=W, ton=False, boy=22, renk=TURUNCU),
            PikselIzgara(np.array([ham]), hucre=W, ton=False, boy=20, bicim="%.2f", renk=SARI),
            PikselIzgara(np.array([sv]), hucre=W, ton=False, boy=22, renk=YESIL),
        ]
        for s_, y_ in zip(satirlar, ys):
            s_.move_to([cx, y_, 0])
        etk = [
            formul(r"h(k)", boy=32, renk=MOR),
            formul(r"H(k)", boy=32, renk=TURUNCU),
            formul(r"\frac{7\,H(k)}{64}", boy=30, renk=SARI),
            formul(r"s_k", boy=32, renk=YESIL),
        ]
        for e_, s_ in zip(etk, satirlar):
            e_.next_to(s_, LEFT, buff=0.22)
        baslik_k = VGroup(*[yazi(str(k), 22, DIM).move_to([cx + (k - 3.5) * W, 2.1, 0]) for k in range(8)])
        k_et = formul(r"k", boy=32, renk=DIM).next_to(baslik_k, LEFT, buff=0.5).align_to(etk[0], RIGHT)
        cerceve = VGroup(*[m for s_ in satirlar for m in s_.hucre[0]])

        # k = 2 sütunu için elle hesap
        t1 = formul("8", "+", "16", "+", "12", "=", "36", boy=46).move_to([cx, -1.95, 0])
        t1[6].set_color(TURUNCU)
        t2 = formul(r"7\times", "36", r"\div 64", "=", sayi(yarim(ham[2]), 2), boy=46).move_to([cx, -1.95, 0])
        t2[4].set_color(SARI)
        t3 = formul(r"\mathrm{round}(", sayi(yarim(ham[2]), 2), ")", "=", str(sv[2]), boy=46).move_to([cx, -1.95, 0])
        t3[4].set_color(YESIL)
        f3 = formul(r"s_k=(L-1)\sum_{i=0}^{k}\frac{h(i)}{MN}", boy=44).move_to([-1.2, -1.95, 0])
        f3c = formul(r"s=(L-1)\int_0^r p_r(w)\,dw", boy=30, renk=DIM).move_to([4.6, -1.8, 0])
        f3t = yazi("sürekli biçim", 16, DIM).next_to(f3c, DOWN, buff=0.1)

        def satir_sayilari(s_, atla=None):
            return [FadeIn(s_.sayi[0][j]) for j in range(8) if j != atla]

        eski2 = [kd, v, h2, cdf_ax, egri, e_h, e_H, f2, c2]
        self.an("Elle bir örnek yapalım: 64 piksellik, 8 tonlu bir görüntü.",
                ([*[FadeOut(m) for m in eski2], FadeIn(cerceve), *[FadeIn(e_) for e_ in etk],
                  FadeIn(baslik_k), FadeIn(k_et)], 1.0))
        self.an("İlk satır her tonun piksel sayısıdır.",
                ([LaggedStart(*satir_sayilari(satirlar[0]), lag_ratio=0.1)], 1.0))
        self.an("İkinci satır kümülatif toplamdır: 8, 24, 36 diye birikir.",
                ([FadeIn(t1[1]), FadeIn(t1[3]), FadeIn(t1[5]),
                  TransformFromCopy(satirlar[0].sayi[0][0], t1[0]),
                  TransformFromCopy(satirlar[0].sayi[0][1], t1[2]),
                  TransformFromCopy(satirlar[0].sayi[0][2], t1[4])], 1.0),
                ([FadeIn(t1[6]), *satir_sayilari(satirlar[1], 2)], 0.8),
                ([TransformFromCopy(t1[6], satirlar[1].sayi[0][2])], 0.8))
        self.an("Üçüncü satırda toplam 64'e bölünür ve L eksi 1, yani 7 ile çarpılır.",
                ([FadeOut(t1), FadeIn(t2[0]), FadeIn(t2[2]),
                  TransformFromCopy(satirlar[1].sayi[0][2], t2[1])], 1.0),
                ([FadeIn(t2[3]), FadeIn(t2[4]), *satir_sayilari(satirlar[2], 2)], 0.8),
                ([TransformFromCopy(t2[4], satirlar[2].sayi[0][2])], 0.8))
        kt = kutu(satirlar[3].hucre[0][2], renk=YESIL, pay=0.04)
        self.an("Son satırda en yakın tam sayıya yuvarlarız: yeni ton budur.",
                ([FadeOut(t2), FadeIn(t3[0]), FadeIn(t3[2]),
                  TransformFromCopy(satirlar[2].sayi[0][2], t3[1])], 1.0),
                ([FadeIn(t3[3]), FadeIn(t3[4]), *satir_sayilari(satirlar[3], 2)], 0.8),
                ([TransformFromCopy(t3[4], satirlar[3].sayi[0][2]), Create(kt)], 0.8),
                ([FadeOut(t3), FadeIn(f3), FadeIn(f3c), FadeIn(f3t)], 0.8), ek=1.5)

        # önce / sonra çubuk grafikleri
        BIR, BAZ, TOP = 0.7, -1.4, 3.4
        birim = TOP / 16

        def cubuk_x(cx_, k):
            return cx_ - 2.45 + BIR * k

        def eksen(cx_, ad_, harf):
            ex = Line([cx_ - 2.85, BAZ, 0], [cx_ + 2.85, BAZ, 0], color=CIZGI, stroke_width=2)
            ti = VGroup(*[Text(str(k), font=MONO, font_size=20, color=DIM).move_to([cubuk_x(cx_, k), BAZ - 0.25, 0])
                          for k in range(8)])
            bs = yazi(ad_, 24, INK, True).move_to([cx_, 2.45, 0])
            hr = formul(harf, boy=30, renk=DIM).move_to([cx_ + 3.0, BAZ - 0.25, 0])
            return VGroup(ex, ti, bs, hr)

        LX, RX = -3.4, 3.4
        e_sol, e_sag = eksen(LX, "önce", "k"), eksen(RX, "sonra", "s")
        sol_cub = []
        for k in range(8):
            r = Rectangle(width=0.55, height=hv[k] * birim, stroke_width=0, fill_color=MOR, fill_opacity=0.95)
            r.move_to([cubuk_x(LX, k), BAZ + hv[k] * birim / 2, 0])
            sol_cub.append(r)
        kopya = []
        for k in range(8):
            r = sol_cub[k].copy().move_to([cubuk_x(RX, k), BAZ + hv[k] * birim / 2, 0])
            kopya.append(r)
        yigin, hareket = {}, []
        for k in range(8):
            s_ = sv[k]
            alt = yigin.get(s_, 0)
            hareket.append(kopya[k].animate.move_to([cubuk_x(RX, s_), BAZ + (alt + hv[k] / 2) * birim, 0])
                           .set_color(YESIL))
            yigin[s_] = alt + hv[k]

        eski3 = [cerceve, *satirlar, *etk, baslik_k, k_et, kt, f3, f3c, f3t]
        # satır nesnelerinin sayıları da ayrı ayrı sahnede
        eski3 += [m for s_ in satirlar for m in s_.sayi[0]]
        self.an("Sık tonlar birbirinden uzaklaşır; histogram aralığa yayılır.",
                ([*[FadeOut(m) for m in eski3], FadeIn(e_sol), *[FadeIn(r) for r in sol_cub]], 1.0),
                ([FadeIn(e_sag), *[FadeIn(r) for r in kopya]], 0.6),
                ([LaggedStart(*hareket, lag_ratio=0.12)], 1.8))

        # ---------------- Ekran 4: K10b ----------------
        kb = kod(K10B).scale_to_fit_width(6.3).move_to(SOL)
        ab, metin_b = kos(K10B)
        im1, im2 = ab["img"], ab["equalized"]
        gA = goruntu(im1, yuk=2.8).move_to([1.8, 1.05, 0])
        gB = goruntu(im2, yuk=2.8).move_to([5.1, 1.05, 0])
        tA = yazi("img", 20, DIM).move_to([1.8, 2.65, 0])
        tB = yazi("equalized", 20, DIM).move_to([5.1, 2.65, 0])
        hA = histogram(im1, gen=3.0, yuk=1.1, kutu_sayisi=32)
        hA.shift(np.array([1.8, -1.7, 0]) - hA[1].get_center())
        hB = histogram(im2, gen=3.0, yuk=1.1, kutu_sayisi=32, renk=YESIL)
        hB.shift(np.array([5.1, -1.7, 0]) - hB[1].get_center())
        cb = cikti(metin_b).next_to(kb, DOWN, buff=0.4, aligned_edge=LEFT)
        etk4 = yazi("dağılım tam düz olmaz", 18, TURUNCU).move_to([5.1, -2.3, 0])
        vb = satir_vurgu(kb, 1, 2)
        eski_s = [e_sol, e_sag, *sol_cub, *kopya]
        self.an("OpenCV'de bu işin tamamı tek fonksiyon: cv2.equalizeHist.",
                ([*[FadeOut(m) for m in eski_s], FadeIn(kb), FadeIn(gA), FadeIn(tA), FadeIn(hA), Create(vb)], 1.0),
                ([Transform(vb, satir_vurgu(kb, 3)), FadeIn(gB), FadeIn(tB), FadeIn(hB)], 1.0))
        self.an("70-159 aralığı 0-255'e açılır.",
                ([Transform(vb, satir_vurgu(kb, 4, 5)), FadeIn(cb)], 0.8))
        self.an("Sonuç histogramı tam düz olmaz; değerler ayrıktır.",
                ([FadeIn(etk4)], 0.6))
        self.an("Eşitleme gürültüyü de belirginleştirebilir.")

        # ---------------- Ekran 5: K10c ----------------
        kc = kod(K10C).scale_to_fit_width(6.3).move_to(SOL)
        ac, _ = kos(K10C, img=im1)
        gC = goruntu(im1, yuk=3.8).move_to([3.45, 0.15, 0])
        gR = goruntu(ac["result"], yuk=3.8).move_to([3.45, 0.15, 0])
        gw5 = gC[0].width
        izg = VGroup()
        for i in range(1, 8):
            d = -gw5 / 2 + gw5 * i / 8
            izg.add(Line([3.45 + d, 0.15 - gw5 / 2, 0], [3.45 + d, 0.15 + gw5 / 2, 0], color=SARI, stroke_width=1.5))
            izg.add(Line([3.45 - gw5 / 2, 0.15 + d, 0], [3.45 + gw5 / 2, 0.15 + d, 0], color=SARI, stroke_width=1.5))
        t_img = yazi("img", 20, DIM).move_to([3.45, 2.3, 0])
        t_res = yazi("result", 20, DIM).move_to([3.45, 2.3, 0])
        a1 = yazi("clipLimit: kontrast sınırı", 20, SARI)
        a2 = yazi("tileGridSize: karo ızgarası", 20, SARI)
        VGroup(a1, a2).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        vc = satir_vurgu(kc, 0, 3)
        eski4 = [kb, vb, gA, gB, tA, tB, hA, hB, cb, etk4]
        kc_alt = kc.get_bottom()[1]
        VGroup(a1, a2).move_to([SOL[0], kc_alt - 0.65, 0])
        self.an("CLAHE görüntüyü karolara böler ve her karoyu ayrı eşitler.",
                ([*[FadeOut(m) for m in eski4], FadeIn(kc), FadeIn(gC), FadeIn(t_img)], 1.0),
                ([Create(vc), LaggedStart(*[FadeIn(l) for l in izg], lag_ratio=0.05)], 1.4))
        self.an("clipLimit kontrast artışını sınırlar; tileGridSize karo sayısını seçer.",
                ([Transform(vc, satir_vurgu(kc, 1)), FadeIn(a1)], 0.7),
                ([Transform(vc, satir_vurgu(kc, 2)), FadeIn(a2)], 0.7),
                ([Transform(vc, satir_vurgu(kc, 4)), FadeOut(izg), FadeOut(gC), FadeOut(t_img),
                  FadeIn(gR), FadeIn(t_res)], 1.0))
        self.an("clipLimit yükselirse yerel kontrast da gürültü de artar.",
                ([Transform(vc, satir_vurgu(kc, 1))], 0.6))

        # ---------------- Ekran 6: global ve yerel ----------------
        sayfa = cv2.imread(os.path.join(VERI, "sayfa.png"), cv2.IMREAD_GRAYSCALE)
        glob = cv2.equalizeHist(sayfa)
        yerel = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(sayfa)
        xs = [-4.3, 0.0, 4.3]
        gs = [goruntu(m, yuk=2.07).move_to([x, 1.3, 0]) for m, x in zip([sayfa, glob, yerel], xs)]
        ts = [yazi(s_, 20, c, True).move_to([x, 2.62, 0]) for s_, x, c in
              zip(["özgün", "cv2.equalizeHist", "CLAHE"], xs, [DIM, INK, INK])]
        for gg in gs:
            gg.set_width(4.15) if gg.width > 4.15 else None
        tablo = [
            ("işleme alanı", "tüm görüntü", "yerel bölgeler"),
            ("aydınlatma değişimi", "sınırlı", "daha iyi uyum"),
            ("parametre", "yok", "clipLimit, tileGridSize"),
        ]
        satir_t = []
        for i, (a_, b_, c_) in enumerate(tablo):
            y_ = -0.75 - 0.7 * i
            ya = yazi(a_, 24, DIM).move_to([xs[0], y_, 0])
            yb = yazi(b_, 24, INK).move_to([xs[1], y_, 0])
            yc = yazi(c_, 24, YESIL).move_to([xs[2], y_, 0])
            satir_t.append(VGroup(ya, yb, yc))
        cizgi = VGroup(*[Line([-6.4, -0.4 - 0.7 * i, 0], [6.4, -0.4 - 0.7 * i, 0], color=CIZGI, stroke_width=1)
                         for i in range(3)])
        eski5 = [kc, vc, gR, t_res, a1, a2]
        self.an("Aydınlatma bölgeden bölgeye değişiyorsa CLAHE daha uygundur.",
                ([*[FadeOut(m) for m in eski5], *[FadeIn(m) for m in gs], *[FadeIn(m) for m in ts],
                  FadeIn(cizgi)], 1.2))
        self.an("Global eşitleme bütün görüntüye tek kural uygular.",
                ([FadeIn(satir_t[0], shift=UP * 0.1)], 0.6),
                ([FadeIn(satir_t[1], shift=UP * 0.1)], 0.6))
        self.an("Her iki durumda orijinal korunur, sonuç amaca göre değerlendirilir.",
                ([FadeIn(satir_t[2], shift=UP * 0.1)], 0.6))

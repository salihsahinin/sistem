from stil import *

K04 = '''
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
print(img.min(), img.max())
'''

SATIRLAR = [
    ("JPEG", "çoğunlukla kayıplı", "fotoğraf"),
    ("PNG", "kayıpsız, alfa kanalı", "grafik, ekran görüntüsü, metin"),
    ("TIFF", "seçenekli, metadata", "tıbbi ve bilimsel"),
    ("BMP", "sıkıştırmasız ya da az", "basit yapı"),
]


def oku(ad, gri=False):
    return cv2.imread(os.path.join(VERI, ad), cv2.IMREAD_GRAYSCALE if gri else cv2.IMREAD_COLOR)


class Bolum4(Bolum):
    NO = 4
    BASLIK = "Dosya formatları ve temel özellikler"
    HAFTA = "hafta 2"

    def ve(self, metin, sure, *anim, min_bekle=2.0):
        """Cümleyi verir, animasyonu oynatır, kalan okuma süresini bekler."""
        self.anlat(metin, bekle=0)
        self.play(*anim, run_time=sure)
        kalan = max(min_bekle, len(metin) / 17.0) - sure
        if kalan > 0:
            self.wait(kalan)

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

    # ---------- ekran 1: tablo ----------
    def ekran1(self):
        xs = [-6.4, -4.6, 0.6]
        ys = [2.05, 1.1, 0.15, -0.8, -1.75]
        bas = ["format", "sıkıştırma (compression)", "tipik kullanım"]
        ust = VGroup(*[yazi(t, 30, DIM, True).move_to([x, ys[0], 0], aligned_edge=LEFT) for t, x in zip(bas, xs)])
        cizgi = Line([-6.5, 1.58, 0], [6.5, 1.58, 0], color=CIZGI, stroke_width=2)
        satirlar = []
        for r, y in zip(SATIRLAR, ys[1:]):
            g = VGroup(
                yazi(r[0], 30, SARI, True).move_to([xs[0], y, 0], aligned_edge=LEFT),
                yazi(r[1], 30, INK).move_to([xs[1], y, 0], aligned_edge=LEFT),
                yazi(r[2], 30, INK).move_to([xs[2], y, 0], aligned_edge=LEFT),
            )
            satirlar.append(g)
        self.ve("Dosya formatı sıkıştırmayı, bit derinliğini ve şeffaflığı belirler.", 0.8,
                FadeIn(ust), Create(cizgi))
        self.anlat("JPEG çoğunlukla kayıplıdır; PNG kayıpsızdır ve alfa kanalı taşıyabilir.", bekle=0)
        self.play(FadeIn(satirlar[0], shift=RIGHT * 0.2), run_time=0.8)
        self.wait(1.0)
        self.play(FadeIn(satirlar[1], shift=RIGHT * 0.2), run_time=0.8)
        self.wait(1.8)
        self.anlat("TIFF bilimsel işlerde sık görülür; BMP basit ve çoğunlukla sıkıştırmasızdır.", bekle=0)
        self.play(FadeIn(satirlar[2], shift=RIGHT * 0.2), run_time=0.8)
        self.wait(1.0)
        self.play(FadeIn(satirlar[3], shift=RIGHT * 0.2), run_time=0.8)
        self.wait(2.0)

    # ---------- ekran 2: kayıplı ile kayıpsız ----------
    def ekran2(self):
        img = oku("goruntu.jpg")
        parca = np.ascontiguousarray(img[70:166, 175:271])
        kopya = []
        for q in (30, 5):
            _, b = cv2.imencode(".jpg", parca, [cv2.IMWRITE_JPEG_QUALITY, q])
            kopya.append(cv2.imdecode(b, cv2.IMREAD_COLOR))
        diziler = [parca, kopya[0], kopya[1]]
        fark = [float(np.abs(parca.astype(np.int16) - d.astype(np.int16)).mean()) for d in diziler]
        xs = [-4.3, 0.0, 4.3]
        yc = 0.55
        gor = [goruntu(d, yuk=3.8).move_to([x, yc, 0]) for d, x in zip(diziler, xs)]
        ad = ["PNG (kayıpsız, lossless)", "JPEG kalite 30 (kayıplı, lossy)", "JPEG kalite 5"]
        et = []
        for i in range(3):
            a = yazi(ad[i], 20, INK, True).next_to(gor[i], DOWN, buff=0.16)
            b = yazi("ortalama fark: " + sayi_d(fark[i], 1), 22, YESIL if i == 0 else TURUNCU).next_to(a, DOWN, buff=0.1)
            et.append(VGroup(a, b))
        self.ve("Kayıpsızda açılan pikseller aynen geri gelir.", 0.9, FadeIn(gor[0]), FadeIn(et[0][0]))
        self.ve("Kayıplıda değerler değişir; sıkıştırma arttıkça bloklaşma görünür.", 1.2,
                FadeIn(gor[1], shift=LEFT * 0.2), FadeIn(gor[2], shift=LEFT * 0.2),
                FadeIn(et[1][0]), FadeIn(et[2][0]))
        # kalite 5 bloklaşma oku
        bl = yazi("bloklaşma", 22, KIRMIZI, True)
        bl.move_to(gor[2].get_center() + np.array([0.0, 1.55, 0]))
        okk = Arrow(bl.get_bottom(), gor[2].get_center() + np.array([-0.55, 0.45, 0]),
                    buff=0.08, color=KIRMIZI, stroke_width=6, max_tip_length_to_length_ratio=0.25)
        self.play(FadeIn(bl), Create(okk), run_time=0.8)
        self.wait(0.4)
        self.ve("Aradaki fark sayıyla ölçülür: PNG'de sıfır, kalite düştükçe büyür.", 0.9,
                FadeIn(et[0][1]), FadeIn(et[1][1]), FadeIn(et[2][1]), min_bekle=2.5)

    # ---------- ekran 3: kontrast ----------
    def ekran3(self):
        k = kod(K04).scale_to_fit_width(6.3)
        ad, metin = kos(K04)
        c = cikti(metin)
        mn, mx = int(ad["img"].min()), int(ad["img"].max())
        f1 = formul(r"C=I_{max}-I_{min}", boy=40)
        f2 = formul("C=%d-%d=%d" % (mx, mn, mx - mn), boy=40)
        f2.set_color_by_tex(str(mx - mn), TURUNCU)
        kt = yazi("kontrast (contrast)", 20, DIM)
        sol = VGroup(k, c, kt, f1, f2).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        sol.move_to(SOL + LEFT * 0.0)
        sol.set_y(0.15)
        sol.align_to([-6.5, 0, 0], LEFT)
        g = goruntu(ad["img"], yuk=2.9)
        h = histogram(ad["img"], gen=5.2, yuk=1.6)
        g.move_to([3.45, 1.25, 0])
        h.move_to([3.45, 0, 0])
        h.shift(np.array([0, -2.15 - h.get_bottom()[1] + 0.3, 0]))
        self.anlat("Kontrastın basit ölçüsü en büyük eksi en küçük değerdir.", bekle=0)
        self.play(FadeIn(k), FadeIn(kt), FadeIn(f1), run_time=0.9)
        self.wait(1.2)
        v = satir_vurgu(k, 3)
        self.ve("Bu görüntüde değerler 70 ile 159 arasında; kontrast 89.", 0.9,
                Create(v), FadeIn(c), FadeIn(g), FadeIn(h), min_bekle=2.5)
        self.play(FadeIn(f2), run_time=0.8)
        self.wait(1.5)

    # ---------- ekran 4: histogram okuma ----------
    def ekran4(self):
        kam = oku("kamera.png", gri=True)
        koyu = (kam * 0.4).astype(np.uint8)
        parlak = 255 - ((255 - kam) * 0.4).astype(np.uint8)
        dk = oku("dusuk_kontrast.png", gri=True)
        diziler = [koyu, parlak, dk]
        xs = [-4.3, 0.0, 4.3]
        et = ["sola yığılma: koyu", "sağa yığılma: parlak", "dar dağılım: düşük kontrast"]
        f = formul(r"h(k)=n_k", boy=40).move_to([0, 2.55, 0])
        gor, hs, ets = [], [], []
        for d, x, t in zip(diziler, xs, et):
            g = goruntu(d, yuk=2.6).move_to([x, 0.85, 0])
            hh = histogram(d, gen=3.8, yuk=1.3)
            hh.shift(np.array([x - hh.get_center()[0], -2.15 - hh[0].get_bottom()[1], 0]))
            e = yazi(t, 20, INK).move_to([x, -0.68, 0])
            gor.append(g)
            hs.append(hh)
            ets.append(e)
        self.ve("Histogram h(k), değeri k olan piksel sayısıdır.", 0.8, FadeIn(f), FadeIn(gor[0]), FadeIn(hs[0]))
        self.ve("Sola yığılma koyu, sağa yığılma parlak görüntüye işaret eder.", 1.0,
                FadeIn(ets[0]), FadeIn(gor[1]), FadeIn(hs[1]), FadeIn(ets[1]))
        self.ve("Dar dağılım düşük kontrast demektir.", 0.9, FadeIn(gor[2]), FadeIn(hs[2]), FadeIn(ets[2]))
        self.ve("Histogram piksellerin nerede olduğunu göstermez; yalnız dağılımı gösterir.", 0.5,
                Indicate(f, color=TURUNCU), min_bekle=2.5)

    # ---------- ekran 5: gürültü ----------
    def ekran5(self):
        a = oku("gauss_gurultu.png")
        b = oku("gurultulu.png")
        ga = goruntu(a, yuk=3.8).move_to([-3.5, 0.7, 0])
        gb = goruntu(b, yuk=3.8).move_to([3.5, 0.7, 0])
        ea = yazi("Gaussian", 22, INK, True).next_to(ga, DOWN, buff=0.15)
        eb = yazi("tuz-biber (salt-and-pepper)", 22, INK, True).next_to(gb, DOWN, buff=0.15)
        kay = yazi("kaynak: sensör, düşük ışık, iletim, sıkıştırma", 22, DIM)
        kay.move_to([0, -2.3, 0])
        self.ve("Gürültü istenmeyen değişimdir: Gaussian ve tuz-biber en bilinenleridir.", 1.0,
                FadeIn(ga), FadeIn(gb), FadeIn(ea), FadeIn(eb), min_bekle=2.5)
        self.play(FadeIn(kay), run_time=0.8)
        self.wait(0.8)

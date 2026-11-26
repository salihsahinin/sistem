"""Bölüm 13: Filtreleme ve konvolüsyon (hafta 5-6). Hedef 115 sn."""
from stil import *

KA = '''
img = cv2.imread("goruntu.jpg")
blurred = cv2.blur(img, (5, 5))
'''
KB = '''
img = cv2.imread("goruntu.jpg")
gaussian = cv2.GaussianBlur(
    img,
    (5, 5),
    sigmaX=1.2
)
'''
KC = '''
img = cv2.imread("gurultulu.png")
blurred = cv2.blur(img, (5, 5))
median = cv2.medianBlur(img, 5)
'''
KD = '''
img = cv2.imread("goruntu.jpg")
bilateral = cv2.bilateralFilter(
    img,
    d=9,
    sigmaColor=75,
    sigmaSpace=75
)
'''
KE = '''
img = cv2.imread("goruntu.jpg")
kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
], dtype=np.float32)
sharp = cv2.filter2D(img, -1, kernel)
'''
KF = '''
img = cv2.imread("goruntu.jpg")
blur = cv2.GaussianBlur(img, (0, 0),
                        sigmaX=2.0)
sharp = cv2.addWeighted(
    img, 1.5,
    blur, -0.5,
    0
)
'''


def sar(m):
    """Uzun cümleyi en yakın boşlukta iki satıra böler (sözcük değişmez)."""
    if "\n" in m or len(m) <= 62:
        return m
    mid = len(m) // 2
    sol = m.rfind(" ", 0, mid + 1)
    sag = m.find(" ", mid)
    i = sol if (sag < 0 or (sol >= 0 and mid - sol <= sag - mid)) else sag
    return m[:i] + "\n" + m[i + 1:]


class Bolum13(Bolum):
    NO = 13
    BASLIK = "Filtreleme ve konvolüsyon"
    HAFTA = "hafta 5-6"

    # ---- süre yardımcıları: cümle ekranda en az okuma süresi kadar kalır, animasyon bu süreye gömülür
    def zt(self, metin, hiz=20.0):
        return (self.renderer.time, max(1.8, len(metin) / hiz))

    def kodp(self, metin, **kw):
        k = kod(metin, **kw).scale_to_fit_width(6.3)
        if k.height < 1.7:
            k.background.stretch_to_fit_height(1.7)
        return k

    def bi(self, t):
        kalan = t[1] - (self.renderer.time - t[0])
        if kalan > 0.02:
            self.wait(kalan)

    def kirp(self, a, y0=60, y1=160, x0=160, x1=260):
        return a[y0:y1, x0:x1]

    def govde(self):
        self.ekran1()
        self.ekran2()
        self.ekran3()
        self.ekran4()
        self.ekran5()

    # ------------------------------------------------------------------ 13.1
    def ekran1(self):
        kam = cv2.imread(os.path.join(VERI, "kamera.png"), cv2.IMREAD_GRAYSCALE)
        p = kam[130:135, 260:265]
        cikis = cv2.blur(p, (3, 3))[1:4, 1:4]

        iz = PikselIzgara(p, hucre=0.8, boy=22).move_to([-4.2, 0.7, 0])
        cer_in = SurroundingRectangle(iz, color=MAVI, buff=0.08, stroke_width=3)
        e_in = yazi("girdi", 20, MAVI).next_to(iz, DOWN, buff=0.16)
        cek = PikselIzgara(np.ones((3, 3)) / 9, hucre=0.8, boy=20, ton=False, bicim="%.2f", renk=SARI)
        cek.move_to([0.0, 0.7, 0])
        cer_k = SurroundingRectangle(cek, color=SARI, buff=0.08, stroke_width=3)
        e_k = yazi("çekirdek (kernel)", 20, SARI).next_to(cek, UP, buff=0.16)
        cik = PikselIzgara(cikis, hucre=0.8, boy=22).move_to([4.6, 0.7, 0])
        bos = VGroup(*[Square(side_length=0.8, stroke_color=CIZGI, stroke_width=1.5).move_to(cik.hucre[i][j])
                       for i in range(3) for j in range(3)])
        cer_c = SurroundingRectangle(bos, color=YESIL, buff=0.08, stroke_width=3)
        e_c = yazi("çıktı", 20, YESIL).next_to(bos, UP, buff=0.16)

        # cümle 1: komşuluk
        self.anlat(sar("Filtreleme: bir pikselin yeni değeri, kendisi ve komşularından hesaplanır."), bekle=0)
        t = self.zt("Filtreleme: bir pikselin yeni değeri, kendisi ve komşularından hesaplanır.")
        self.play(LaggedStart(*[FadeIn(m) for m in iz], lag_ratio=0.01), FadeIn(cer_in), FadeIn(e_in), run_time=1.2)
        mer = iz.hucre[2][2]
        kom = iz.pencere(1, 1, 3, 3, TURUNCU)
        self.play(Create(kom), run_time=0.8)
        self.bi(t)
        self.play(FadeOut(kom), run_time=0.4)

        # cümle 2: çekirdek
        self.anlat(sar("Bunu yapan küçük ağırlık matrisine çekirdek (kernel) denir."), bekle=0)
        t = self.zt("Bunu yapan küçük ağırlık matrisine çekirdek (kernel) denir.")
        self.play(FadeIn(cek), FadeIn(cer_k), FadeIn(e_k), run_time=1.0)
        self.bi(t)

        # cümle 3: ağırlıklar 1/9
        f19 = formul(r"K=\frac{1}{9}", boy=34, renk=SARI).move_to([2.3, 0.7, 0])
        self.anlat(sar("Ortalama çekirdeğinde dokuz ağırlığın hepsi 1/9'dur."), bekle=0)
        t = self.zt("Ortalama çekirdeğinde dokuz ağırlığın hepsi 1/9'dur.")
        self.play(Write(f19), run_time=0.9)
        self.bi(t)

        # cümle 4: pencere + ana formül
        pen = iz.pencere(0, 0)
        ana = formul(r"I'(x,y)", "=", r"\sum_i\sum_j", "K(i,j)", "I(x-i,y-j)", boy=44)
        ana[0].set_color(YESIL)
        ana[3].set_color(SARI)
        ana[4].set_color(MAVI)
        ana.move_to([0, -2.0, 0])
        self.anlat(sar("Sarı pencere görüntünün üstüne oturur; altındaki dokuz sayı ağırlıkla çarpılıp toplanır."), bekle=0)
        t = self.zt("Sarı pencere görüntünün üstüne oturur; altındaki dokuz sayı ağırlıkla çarpılıp toplanır.")
        self.play(FadeOut(f19), FadeIn(bos), FadeIn(cer_c), FadeIn(e_c), Create(pen), run_time=1.0)
        self.play(Write(ana), run_time=1.4)
        self.bi(t)

        # cümle 5: elle hesap
        sayilar = [int(p[i][j]) for i in range(3) for j in range(3)]
        toplam = sum(sayilar)
        ort = toplam / 9
        parcalar = [r"\frac{1}{9}", "("]
        for n, s in enumerate(sayilar):
            if n:
                parcalar.append("+")
            parcalar.append(str(s))
        parcalar.append(")")
        M = formul(*parcalar, boy=34)
        M[0].set_color(SARI)
        idx = [2 + 2 * n for n in range(9)]
        for k in idx:
            M[k].set_color(MAVI)
        if M.width > 12.2:
            M.scale_to_fit_width(12.2)
        M.move_to([0, -2.0, 0])
        L2 = formul("=", r"\frac{%d}{9}" % toplam, "=", sayi(ort, 1), boy=34)
        L2[3].set_color(YESIL)
        L2.move_to([0, -2.0, 0])
        self.anlat(sar("Bu pencerede toplam 1441, ortalama 160,1; çıktıya 160 yazılır."), bekle=0)
        t = self.zt("Bu pencerede toplam 1441, ortalama 160,1; çıktıya 160 yazılır.")
        self.play(FadeOut(ana), run_time=0.5)
        self.play(FadeIn(M[0]), FadeIn(M[1]), FadeIn(M[-1]),
                  *[FadeIn(M[k]) for k in range(3, 18, 2)],
                  *[TransformFromCopy(iz.sayi[n // 3][n % 3], M[idx[n]]) for n in range(9)], run_time=1.5)
        self.wait(0.6)
        self.play(ReplacementTransform(M, L2), run_time=1.0)
        self.play(TransformFromCopy(L2[3], cik.sayi[0][0]), FadeIn(cik.hucre[0][0]), run_time=0.9)
        yes = SurroundingRectangle(cik.hucre[0][0], color=YESIL, buff=0, stroke_width=4)
        self.play(Create(yes), run_time=0.5)
        self.bi(t)

        # cümle 6: pencere kayar
        self.anlat(sar("Pencere bir piksel kayar ve aynı hesap her konumda tekrarlanır."), bekle=0)
        t = self.zt("Pencere bir piksel kayar ve aynı hesap her konumda tekrarlanır.")
        self.play(FadeOut(L2), run_time=0.5)
        for r in range(3):
            for c in range(3):
                if r == 0 and c == 0:
                    continue
                self.play(pen.animate.move_to(iz.pencere(r, c).get_center()),
                          FadeIn(cik.hucre[r][c]), FadeIn(cik.sayi[r][c]), run_time=0.3)
        self.bi(t)

        # cümle 7: korelasyon
        n1 = yazi("OpenCV: korelasyon (correlation)", 24, INK).move_to([0, -1.85, 0])
        n2 = yazi("simetrik K: konvolüsyonla aynı sonuç", 24, TURUNCU).next_to(n1, DOWN, buff=0.15)
        self.anlat(sar("OpenCV aslında korelasyon hesaplar; simetrik çekirdekte konvolüsyonla aynı sonucu verir."), bekle=0)
        t = self.zt("OpenCV aslında korelasyon hesaplar; simetrik çekirdekte konvolüsyonla aynı sonucu verir.")
        self.play(FadeIn(n1), run_time=0.8)
        self.play(FadeIn(n2), run_time=0.8)
        self.bi(t)
        self.temizle()

    # ------------------------------------------------------------------ 13.2
    def ekran2(self):
        # K13a: ortalama
        k = self.kodp(KA).move_to(SOL)
        ad, _ = kos(KA)
        g1 = goruntu(self.kirp(ad["img"]), yuk=3.0)
        g2 = goruntu(self.kirp(ad["blurred"]), yuk=3.0)
        gg = Group(g1, g2).arrange(RIGHT, buff=0.25).move_to(SAG + [0.05, 0.2, 0])
        gg.scale_to_fit_width(6.4) if gg.width > 6.4 else None
        gg.move_to(SAG)
        e1 = etiket(g1, "img (kırpım)")
        e2 = etiket(g2, "blurred")
        self.anlat(sar("cv2.blur ortalama filtresidir; (5, 5) çekirdeğin genişliği ve yüksekliğidir."), bekle=0)
        t = self.zt("cv2.blur ortalama filtresidir; (5, 5) çekirdeğin genişliği ve yüksekliğidir.")
        self.play(FadeIn(k), run_time=0.8)
        v = satir_vurgu(k, 0)
        self.play(Create(v), FadeIn(g1), FadeIn(e1), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 1)), FadeIn(g2, shift=RIGHT * 0.2), FadeIn(e2), run_time=0.8)
        self.bi(t)
        self.temizle()

        # çekirdek büyüdükçe: parametre şeridi
        ham = cv2.imread(os.path.join(VERI, "goruntu.jpg"))
        sirali = [(self.kirp(ham), "img"),
                  (self.kirp(cv2.blur(ham, (5, 5))), "(5, 5)"),
                  (self.kirp(cv2.blur(ham, (15, 15))), "(15, 15)")]
        gs = Group(*[goruntu(a, yuk=3.8) for a, _ in sirali]).arrange(RIGHT, buff=0.3).move_to(ORTA + UP * 0.1)
        es = [etiket(gs[i], sirali[i][1], renk=SARI if i else MAVI) for i in range(3)]
        self.anlat(sar("Çekirdek büyüdükçe yumuşatma artar, küçük ayrıntılar kaybolur."), bekle=0)
        t = self.zt("Çekirdek büyüdükçe yumuşatma artar, küçük ayrıntılar kaybolur.")
        self.play(FadeIn(gs[0]), FadeIn(es[0]), run_time=0.7)
        self.play(FadeIn(gs[1]), FadeIn(es[1]), run_time=0.7)
        self.play(FadeIn(gs[2]), FadeIn(es[2]), run_time=0.7)
        self.bi(t)
        self.temizle()

        # K13b: Gaussian
        kb = self.kodp(KB).move_to(SOL + UP * 0.9)
        gk = cv2.getGaussianKernel(5, 1.2)
        k2 = np.outer(gk, gk)
        gi = PikselIzgara(k2, hucre=0.7, boy=20, ton=False, bicim="%.2f", renk=SARI)
        gi.move_to(SAG + [0, 0.8, 0])
        # merkez büyük: hücre zeminini ağırlıkla boya
        for i in range(5):
            for j in range(5):
                gi.hucre[i][j].set_fill(SARI, opacity=float(0.08 + 0.8 * k2[i, j] / k2.max()))
        fg = formul(r"G(x,y)", "=", r"\frac{1}{2\pi\sigma^2}", r"e^{-\frac{x^2+y^2}{2\sigma^2}}", boy=34)
        fg.next_to(gi, DOWN, buff=0.3).set_x(SAG[0])
        self.anlat(sar("Gaussian filtre merkeze büyük, uzağa küçük ağırlık verir."), bekle=0)
        t = self.zt("Gaussian filtre merkeze büyük, uzağa küçük ağırlık verir.")
        self.play(FadeIn(kb), FadeIn(gi), run_time=0.9)
        self.play(Write(fg), run_time=1.2)
        self.bi(t)
        sv = satir_vurgu(kb, 4)
        self.anlat(sar("sigmaX yatay standart sapmadır; büyüdükçe çan genişler."), bekle=0)
        t = self.zt("sigmaX yatay standart sapmadır; büyüdükçe çan genişler.")
        self.play(Create(sv), fg[3].animate.set_color(SARI), run_time=0.8)
        self.bi(t)
        sn = sinav_notu("çekirdek boyutu pozitif tek sayı: (5, 5)").move_to([0, -2.15, 0])
        self.anlat(sar("Gaussian çoğu kenar algılama yönteminden önce gürültüyü azaltmak için kullanılır."), bekle=0)
        t = self.zt("Gaussian çoğu kenar algılama yönteminden önce gürültüyü azaltmak için kullanılır.")
        self.play(FadeIn(sn), run_time=0.8)
        self.bi(t)
        self.wait(1.2)
        self.temizle()

    # ------------------------------------------------------------------ 13.3
    def ekran3(self):
        gur = cv2.imread(os.path.join(VERI, "gurultulu.png"), cv2.IMREAD_GRAYSCALE)
        p = gur[68:71, 197:200]
        v = [int(x) for x in p.ravel()]
        rank = np.argsort(np.argsort(v, kind="stable"), kind="stable")
        medyan = int(np.sort(v)[4])
        ort = sum(v) / 9

        nb = PikselIzgara(p, hucre=0.8, boy=24).move_to([-5.1, 1.1, 0])
        cer = SurroundingRectangle(nb, color=MAVI, buff=0.08, stroke_width=3)
        e_nb = yazi("komşuluk", 20, MAVI).next_to(nb, DOWN, buff=0.16)
        row = PikselIzgara(np.array(v).reshape(1, 9), hucre=0.85, boy=24).move_to([2.3, 1.1, 0])
        cg = [VGroup(row.hucre[0][k], row.sayi[0][k]) for k in range(9)]
        pos = [row.hucre[0][k].get_center().copy() for k in range(9)]
        yon = Arrow(cer.get_right(), [row.get_left()[0] - 0.12, 1.1, 0], buff=0.1, color=CIZGI, stroke_width=3)

        self.anlat(sar("Median filtre komşuları sıralar ve ortadaki değeri seçer."), bekle=0)
        t = self.zt("Median filtre komşuları sıralar ve ortadaki değeri seçer.")
        self.play(FadeIn(nb), FadeIn(cer), FadeIn(e_nb), run_time=0.8)
        self.play(FadeIn(yon),
                  *[FadeIn(row.hucre[0][k]) for k in range(9)],
                  *[TransformFromCopy(nb.sayi[k // 3][k % 3], row.sayi[0][k]) for k in range(9)], run_time=1.2)
        self.play(*[cg[k].animate.move_to(pos[int(rank[k])]) for k in range(9)], run_time=1.6)
        self.bi(t)

        k255 = int(np.argmax(v))
        fr_tuz = SurroundingRectangle(cg[k255], color=KIRMIZI, buff=0, stroke_width=4)
        kmed = int(np.where(rank == 4)[0][0])
        fr_med = SurroundingRectangle(row.hucre[0][kmed], color=YESIL, buff=0, stroke_width=4)
        e_med = yazi("ortadaki (5.)", 20, YESIL).next_to(row.hucre[0][kmed], DOWN, buff=0.2)
        e_tuz = yazi("tuz", 20, KIRMIZI).next_to(cg[k255], DOWN, buff=0.2)
        fm = formul(r"\text{medyan}", "=", str(medyan), boy=52)
        fm[2].set_color(YESIL)
        fm.move_to([0, -0.65, 0])
        self.anlat(sar("Ortada 255 olan tuz pikseli sıralamada sona gider; medyan 79 olur."), bekle=0)
        t = self.zt("Ortada 255 olan tuz pikseli sıralamada sona gider; medyan 79 olur.")
        self.play(Create(fr_tuz), FadeIn(e_tuz), run_time=0.8)
        self.play(Create(fr_med), FadeIn(e_med), FadeIn(fm), run_time=1.2)
        self.bi(t)

        fo = formul(r"\text{ortalama}", "=", r"\frac{%d}{9}" % sum(v), "=", sayi(ort, 1), boy=44, renk=KIRMIZI)
        fo.move_to([0, -1.8, 0])
        self.anlat(sar("Ortalama ise 255'ten etkilenir ve 109,8'e çıkar."), bekle=0)
        t = self.zt("Ortalama ise 255'ten etkilenir ve 109,8'e çıkar.")
        self.play(FadeIn(fo), run_time=1.3)
        self.bi(t)

        self.anlat(sar("Bu yüzden tuz-biber gürültüsünde median, ortalamadan iyi çalışır."), bekle=0)
        t = self.zt("Bu yüzden tuz-biber gürültüsünde median, ortalamadan iyi çalışır.")
        self.play(Indicate(fm[2], color=YESIL), Indicate(fo[4], color=KIRMIZI), run_time=1.2)
        self.bi(t)
        self.temizle()

        # K13c
        kc = self.kodp(KC).move_to(SOL)
        ad, _ = kos(KC)
        g1 = goruntu(self.kirp(ad["blurred"], 60, 160, 180, 280), yuk=3.0)
        g2 = goruntu(self.kirp(ad["median"], 60, 160, 180, 280), yuk=3.0)
        gg = Group(g1, g2).arrange(RIGHT, buff=0.25).move_to(SAG)
        e1, e2 = etiket(g1, "blurred (kırpım)"), etiket(g2, "median")
        self.anlat(sar("cv2.medianBlur'da çekirdek boyutu tek ve 1'den büyük olmalıdır."), bekle=0)
        t = self.zt("cv2.medianBlur'da çekirdek boyutu tek ve 1'den büyük olmalıdır.")
        self.play(FadeIn(kc), run_time=0.7)
        sv = satir_vurgu(kc, 2)
        self.play(Create(sv), FadeIn(g1), FadeIn(e1), FadeIn(g2), FadeIn(e2), run_time=1.0)
        self.bi(t)
        self.temizle()

        # K13d
        kd = self.kodp(KD).move_to(SOL)
        ad, _ = kos(KD)
        g1 = goruntu(self.kirp(ad["img"]), yuk=3.0)
        g2 = goruntu(self.kirp(ad["bilateral"]), yuk=3.0)
        gg = Group(g1, g2).arrange(RIGHT, buff=0.25).move_to(SAG)
        e1, e2 = etiket(g1, "img (kırpım)"), etiket(g2, "bilateral")
        self.anlat(sar("Bilateral filtre hem uzaklığa hem de yoğunluk benzerliğine bakar."), bekle=0)
        t = self.zt("Bilateral filtre hem uzaklığa hem de yoğunluk benzerliğine bakar.")
        self.play(FadeIn(kd), run_time=0.7)
        self.play(FadeIn(g1), FadeIn(e1), FadeIn(g2), FadeIn(e2), run_time=1.0)
        self.bi(t)
        self.anlat(sar("d komşuluk çapı, sigmaColor yoğunluk farkı, sigmaSpace uzaklık duyarlılığıdır."), bekle=0)
        t = self.zt("d komşuluk çapı, sigmaColor yoğunluk farkı, sigmaSpace uzaklık duyarlılığıdır.")
        s1 = satir_vurgu(kd, 3)
        self.play(Create(s1), run_time=0.5)
        self.wait(0.7)
        self.play(Transform(s1, satir_vurgu(kd, 4)), run_time=0.5)
        self.wait(0.7)
        self.play(Transform(s1, satir_vurgu(kd, 5)), run_time=0.5)
        self.bi(t)
        self.anlat(sar("Düz bölgeleri yumuşatır, kenarları korumaya çalışır; ama daha yavaştır."), bekle=0)
        t = self.zt("Düz bölgeleri yumuşatır, kenarları korumaya çalışır; ama daha yavaştır.")
        self.play(FadeOut(s1), run_time=0.4)
        self.bi(t)
        self.temizle()

    # ------------------------------------------------------------------ 13.4
    def ekran4(self):
        satirlar = [("ortalama", "komşuluk ortalaması", "basit yumuşatma"),
                    ("Gaussian", "ağırlıklı ortalama", "rastgele gürültü"),
                    ("median", "komşuluk medyanı", "tuz-biber gürültüsü"),
                    ("bilateral", "uzaklık ve yoğunluk ağırlığı", "kenar koruyarak yumuşatma")]
        xs = [-6.3, -3.5, 1.7]
        bas = VGroup(*[yazi(s, 24, DIM, True).move_to([x, 1.85, 0], aligned_edge=LEFT)
                       for s, x in zip(("filtre", "mekanizma", "güçlü olduğu yer"), xs)])
        cizgi = Line([-6.4, 1.4, 0], [6.4, 1.4, 0], color=CIZGI, stroke_width=2)
        self.play(FadeIn(bas), Create(cizgi), run_time=0.8)
        self.anlat(sar("Filtre seçimi gürültünün türüne ve korunacak ayrıntıya bağlıdır."), bekle=0)
        t = self.zt("Filtre seçimi gürültünün türüne ve korunacak ayrıntıya bağlıdır.")
        for n, s in enumerate(satirlar):
            y = 0.8 - 0.85 * n
            r = VGroup(yazi(s[0], 28, SARI, True).move_to([xs[0], y, 0], aligned_edge=LEFT),
                       yazi(s[1], 26, INK).move_to([xs[1], y, 0], aligned_edge=LEFT),
                       yazi(s[2], 26, YESIL).move_to([xs[2], y, 0], aligned_edge=LEFT))
            self.play(FadeIn(r, shift=UP * 0.15), run_time=0.7)
            self.wait(0.5)
        self.bi(t)
        self.wait(1.0)
        self.temizle()

    # ------------------------------------------------------------------ 13.5
    def ekran5(self):
        ker = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
        ki = PikselIzgara(ker, hucre=1.1, boy=30, ton=False, renk=SARI).move_to(ORTA + UP * 0.3)
        ci = SurroundingRectangle(ki, color=SARI, buff=0.1, stroke_width=3)
        ek = yazi("keskinleştirme çekirdeği", 22, SARI).next_to(ki, DOWN, buff=0.25)
        self.anlat(sar("Keskinleştirme ters işi yapar: komşular arasındaki farkı büyütür."), bekle=0)
        t = self.zt("Keskinleştirme ters işi yapar: komşular arasındaki farkı büyütür.")
        self.play(FadeIn(ki), FadeIn(ci), FadeIn(ek), run_time=1.0)
        self.bi(t)
        self.anlat(sar("Bu çekirdek merkezi 5 ile çarpar, dört komşuyu çıkarır."), bekle=0)
        t = self.zt("Bu çekirdek merkezi 5 ile çarpar, dört komşuyu çıkarır.")
        mer = SurroundingRectangle(ki.hucre[1][1], color=TURUNCU, buff=0, stroke_width=4)
        kom = VGroup(*[SurroundingRectangle(ki.hucre[a][b], color=KIRMIZI, buff=0, stroke_width=4)
                       for a, b in ((0, 1), (1, 0), (1, 2), (2, 1))])
        self.play(Create(mer), run_time=0.8)
        self.play(Create(kom), run_time=0.8)
        self.bi(t)
        self.temizle()

        # K13e
        ke = self.kodp(KE).move_to(SOL)
        ad, _ = kos(KE)
        g1 = goruntu(self.kirp(ad["img"]), yuk=3.0)
        g2 = goruntu(self.kirp(ad["sharp"]), yuk=3.0)
        gg = Group(g1, g2).arrange(RIGHT, buff=0.25).move_to(SAG)
        e1, e2 = etiket(g1, "img (kırpım)"), etiket(g2, "sharp")
        self.anlat(sar("cv2.filter2D'deki -1, çıktının girdiyle aynı derinlikte olacağını söyler."), bekle=0)
        t = self.zt("cv2.filter2D'deki -1, çıktının girdiyle aynı derinlikte olacağını söyler.")
        self.play(FadeIn(ke), FadeIn(g1), FadeIn(e1), run_time=0.9)
        sv = satir_vurgu(ke, 6)
        self.play(Create(sv), FadeIn(g2), FadeIn(e2), run_time=0.9)
        self.bi(t)
        self.temizle()

        # unsharp
        f1 = formul(r"I_{blur}", "=", r"G_\sigma * I", boy=42)
        f2 = formul("D", "=", r"I - I_{blur}", boy=42)
        f3 = formul(r"I_{sharp}", "=", r"I + \alpha D", boy=34)
        fs = VGroup(f1, f2, f3).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(SOL + [0, 0.9, 0])
        fs.set_x(SOL[0])
        kf = self.kodp(KF).move_to(SAG + UP * 1.0)
        bag = formul("I+0{,}5(I-I_{blur})", "=", "1{,}5", r"\,I", "-0{,}5", r"\,I_{blur}", boy=42)
        bag[2].set_color(SARI)
        bag[4].set_color(SARI)
        bag.move_to([0, -1.15, 0])
        self.anlat(sar("Unsharp masking önce bulanık kopyayı çıkarır, kalan ayrıntıyı geri ekler."), bekle=0)
        t = self.zt("Unsharp masking önce bulanık kopyayı çıkarır, kalan ayrıntıyı geri ekler.")
        self.play(Write(f1), run_time=0.9)
        self.play(Write(f2), run_time=0.9)
        self.play(Write(f3), run_time=0.9)
        self.bi(t)
        self.anlat(sar("Formül açılınca 1,5 ile -0,5 katsayıları çıkar; alfa 0,5'tir."), bekle=0)
        t = self.zt("Formül açılınca 1,5 ile -0,5 katsayıları çıkar; alfa 0,5'tir.")
        self.play(FadeIn(kf), run_time=0.8)
        self.play(Write(bag), Create(satir_vurgu(kf, 4, 5)), run_time=1.4)
        self.bi(t)
        sn = sinav_notu("addWeighted(img, 1.5, blur, -0.5, 0) ise alfa = 0,5").move_to([0, -2.1, 0])
        self.anlat(sar("Keskinleştirme yeni ayrıntı üretmez; gürültüyü de büyütür."), bekle=0)
        t = self.zt("Keskinleştirme yeni ayrıntı üretmez; gürültüyü de büyütür.")
        self.play(FadeIn(sn), run_time=0.8)
        self.bi(t)
        self.wait(2.0)

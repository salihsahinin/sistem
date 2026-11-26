"""Bölüm 19: Shi-Tomasi ve köşe karşılaştırması (senaryo-B.md, Bölüm 19)."""
from stil import *

K19A = '''
goruntu = cv2.imread("goruntu.jpg")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
koseler = cv2.goodFeaturesToTrack(
    gri,
    maxCorners=100,
    qualityLevel=0.01,
    minDistance=10)
print(koseler.shape)
'''

K19B = '''
# girdi: gri, koseler (K19a sonucu)
sonuc = cv2.cvtColor(gri,
                     cv2.COLOR_GRAY2BGR)
if koseler is not None:
    for nokta in koseler:
        x, y = nokta.ravel()
        cv2.circle(sonuc, (int(x), int(y)),
                   4, (0, 0, 255), -1)
'''


def ozdegerler():
    """Bölüm 18'in 9x9 görüntüsü, Sobel ksize=3, 3x3 pencereler: (ad, λ1, λ2)."""
    I = np.zeros((9, 9), np.float32)
    I[4:, 4:] = 1
    Ix = cv2.Sobel(I, cv2.CV_32F, 1, 0, ksize=3)
    Iy = cv2.Sobel(I, cv2.CV_32F, 0, 1, ksize=3)
    sonuc = []
    for ad, r, c in (("düz", 0, 0), ("kenar", 6, 3), ("köşe", 3, 3)):
        x = Ix[r:r + 3, c:c + 3].astype(np.float64)
        y = Iy[r:r + 3, c:c + 3].astype(np.float64)
        M = np.array([[(x * x).sum(), (x * y).sum()], [(x * y).sum(), (y * y).sum()]])
        ev = np.linalg.eigvalsh(M)
        sonuc.append((ad, ev[0], ev[1]))
    return sonuc


def tam(v):
    return "%d" % (round(v) + 0)


class Bolum19(Bolum):
    NO = 19
    BASLIK = "Shi-Tomasi ve karşılaştırma"
    HAFTA = "hafta 7"

    def govde(self):
        # ---------- 19.1 küçük özdeğer ----------
        f = formul(r"R_{ST}", "=", r"\min(\lambda_1, \lambda_2)", boy=60).move_to([0, 2.2, 0])
        f[2].set_color(TURUNCU)
        sut_x = [-4.2, 0.0, 4.2]
        sat_y = [1.05, 0.0, -1.05, -2.1]
        bas = VGroup(yazi("pencere", 30, DIM, kalin=True).move_to([sut_x[0], sat_y[0], 0]),
                     yazi("λ1, λ2", 30, DIM, kalin=True).move_to([sut_x[1], sat_y[0], 0]),
                     yazi("min", 30, DIM, kalin=True).move_to([sut_x[2], sat_y[0], 0]))
        cizgi = Line([-6.0, 0.55, 0], [6.0, 0.55, 0], color=CIZGI, stroke_width=2)
        renkler = {"düz": DIM, "kenar": SARI, "köşe": TURUNCU}
        satirlar = []
        for n, (ad, l1, l2) in enumerate(ozdegerler()):
            y = sat_y[n + 1]
            satirlar.append(VGroup(
                yazi(ad, 34, renkler[ad], kalin=True).move_to([sut_x[0], y, 0]),
                yazi("%s, %s" % (tam(l1), tam(l2)), 34, INK, font=MONO).move_to([sut_x[1], y, 0]),
                yazi(tam(min(l1, l2)), 36, INK, font=MONO, kalin=True).move_to([sut_x[2], y, 0])))
        satirlar[2][2].set_color(YESIL)

        self.anlat("Shi-Tomasi iki özdeğerden küçüğüne bakar.", bekle=0)
        self.play(FadeIn(f, shift=DOWN * 0.2), run_time=1.0)
        self.play(FadeIn(bas), Create(cizgi), run_time=0.7)
        self.wait(0.6)
        self.anlat("Küçük özdeğer bile büyükse nokta iki yönde de ayırt edicidir.", bekle=0)
        self.play(FadeIn(satirlar[0], shift=RIGHT * 0.2), run_time=0.7)
        self.wait(1.0)
        self.play(FadeIn(satirlar[1], shift=RIGHT * 0.2), run_time=0.7)
        self.wait(1.0)
        self.anlat("Kenarda küçük özdeğer sıfırdır; köşede 36.", bekle=0)
        self.play(Indicate(satirlar[1][2], color=SARI), run_time=0.8)
        self.play(FadeIn(satirlar[2], shift=RIGHT * 0.2), run_time=0.7)
        self.play(Create(kutu(satirlar[2][2], renk=YESIL, pay=0.14)), run_time=0.6)
        self.wait(1.0)
        self.temizle()

        # ---------- 19.2 goodFeaturesToTrack ----------
        ad, metin = kos(K19A)
        ad_b, _ = kos(K19B, gri=ad["gri"], koseler=ad["koseler"])
        ka = kod(K19A, boy=20).scale_to_fit_width(6.3).move_to([-3.4, 0.55, 0])
        c = cikti(metin).next_to(ka, DOWN, buff=0.35, aligned_edge=LEFT)
        g_gri = goruntu(ad["gri"], yuk=4.4).move_to([3.5, 0.2, 0])
        e_gri = etiket(g_gri, "gri (girdi)", renk=MAVI)

        self.play(FadeIn(ka), FadeIn(g_gri), FadeIn(e_gri), run_time=0.6)
        self.anlat("cv2.goodFeaturesToTrack Shi-Tomasi köşelerini seçer.", bekle=0)
        v = satir_vurgu(ka, 3)
        self.play(Create(v), run_time=0.5)
        self.wait(1.4)
        self.anlat("maxCorners en fazla köşe sayısıdır; 100 yazınca 100 bulunacağı garanti değil.",
                   bekle=0)
        self.play(Transform(v, satir_vurgu(ka, 5)), run_time=0.6)
        self.wait(3.4)
        self.anlat("qualityLevel en iyi köşeye göre göreli eşiktir; 0,01 yüzde 1 demek.", bekle=0)
        self.play(Transform(v, satir_vurgu(ka, 6)), run_time=0.6)
        self.wait(3.0)
        self.anlat("minDistance iki köşe arasındaki en küçük piksel uzaklığıdır.", bekle=0)
        self.play(Transform(v, satir_vurgu(ka, 7)), run_time=0.6)
        self.wait(1.2)
        self.play(Transform(v, satir_vurgu(ka, 8)), FadeIn(c, shift=UP * 0.1), run_time=0.6)
        self.wait(1.0)
        self.anlat("useHarrisDetector=True verilirse aynı fonksiyon Harris kullanır.", bekle=0)
        self.play(Transform(v, satir_vurgu(ka, 3)), run_time=0.6)
        self.wait(2.6)

        kb = kod(K19B, boy=20).scale_to_fit_width(6.3).move_to([-3.4, 0.15, 0])
        g_son = goruntu(ad_b["sonuc"], yuk=4.4).move_to(g_gri)
        e_son = etiket(g_son, "sonuc", renk=YESIL)
        self.anlat("Her nokta ravel ile x, y'ye açılır ve daire olarak çizilir.", bekle=0)
        self.play(FadeOut(VGroup(ka, c, v)), run_time=0.5)
        self.play(FadeIn(kb), run_time=0.6)
        vb = satir_vurgu(kb, 5)
        self.play(Create(vb), run_time=0.5)
        self.play(Transform(vb, satir_vurgu(kb, 6, 7)), FadeOut(g_gri), FadeOut(e_gri),
                  FadeIn(g_son), FadeIn(e_son), run_time=0.9)
        self.wait(1.2)
        self.temizle()

        # parametre şeridi: aynı K19a, maxCorners = 10, 50, 100
        serit = Group()
        for i, m in enumerate((10, 100, 1000)):
            a_m, _ = kos(K19A.replace("maxCorners=100", "maxCorners=%d" % m))
            b_m, _ = kos(K19B, gri=a_m["gri"], koseler=a_m["koseler"])
            g = goruntu(b_m["sonuc"], yuk=3.6).move_to([(i - 1) * 4.3, 0.3, 0])
            p = yazi("maxCorners=%d" % m, 22, SARI, font=MONO).next_to(g, DOWN, buff=0.14)
            s = yazi("len(koseler) = %d" % len(a_m["koseler"]), 20, YESIL, font=MONO).next_to(
                p, DOWN, buff=0.1)
            serit.add(Group(g, p, s))
        not_ = sinav_notu("maxCorners en fazla sayıdır, garanti değil").move_to([0, 2.5, 0])
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in serit], lag_ratio=0.35),
                  run_time=1.4)
        self.play(FadeIn(not_), run_time=0.6)
        self.wait(3.2)
        self.temizle()

        # ---------- 19.3 karşılaştırma tablosu ----------
        tx = [-5.3, -0.95, 4.2]
        ty = [1.95, 0.75, -0.45, -1.65]
        tb = VGroup(yazi("ölçüt", 32, DIM, kalin=True).move_to([tx[0], ty[0], 0]),
                    yazi("Harris", 32, TURUNCU, kalin=True).move_to([tx[1], ty[0], 0]),
                    yazi("Shi-Tomasi", 32, YESIL, kalin=True).move_to([tx[2], ty[0], 0]))
        tc = Line([-6.4, 1.4, 0], [6.4, 1.4, 0], color=CIZGI, stroke_width=2)
        veri = [("yanıt", "det − k·iz²", "min(λ1, λ2)"),
                ("kullanım", "yanıt haritasını incelemek", "güçlü köşe seçip izlemek"),
                ("ortak zayıflık", "gürültü, ölçek", "gürültü, ölçek")]
        ts = []
        for n, (a, b, c_) in enumerate(veri):
            y = ty[n + 1]
            ts.append(VGroup(yazi(a, 30, INK, kalin=True).move_to([tx[0], y, 0]),
                             yazi(b, 30, INK).move_to([tx[1], y, 0]),
                             yazi(c_, 30, INK).move_to([tx[2], y, 0])))
        zayif = VGroup(ts[2][1], ts[2][2])

        self.anlat("Harris yanıt haritası verir; Shi-Tomasi doğrudan en güçlü noktaları seçer.",
                   bekle=0)
        self.play(FadeIn(tb), Create(tc), run_time=0.7)
        self.play(FadeIn(ts[0], shift=RIGHT * 0.2), run_time=0.6)
        self.play(FadeIn(ts[1], shift=RIGHT * 0.2), run_time=0.6)
        self.wait(2.3)
        self.anlat("İkisinde de adaylar bir eşikle seçilir.")
        self.anlat("İkisi de gürültüden ve ölçek değişiminden etkilenir.", bekle=0)
        self.play(FadeIn(ts[2], shift=RIGHT * 0.2), run_time=0.6)
        self.play(zayif.animate.set_color(KIRMIZI), run_time=0.6)
        self.wait(1.8)
        self.anlat("Köşe noktaları eşleştirme, takip ve kamera kalibrasyonunda kullanılır.")

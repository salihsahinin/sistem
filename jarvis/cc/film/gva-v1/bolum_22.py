from stil import *

KOD_K22A = '''
from skimage.feature import (
    graycomatrix, local_binary_pattern)
g = cv2.imread("goruntu.jpg", 0)
t, b = cv2.threshold(g, 127, 255, 0)
c, h = cv2.findContours(b, 0, 2)
gx = cv2.Sobel(g, cv2.CV_32F, 1, 0)
e = cv2.Canny(g, 80, 160)
R = cv2.cornerHarris(np.float32(g), 2, 3,
                     0.04)
k = cv2.goodFeaturesToTrack(g, 100,
                            0.01, 10)
glcm = graycomatrix(g, [1], [0, np.pi / 2],
                    levels=256)
lbp = local_binary_pattern(g, 8, 1)
print(t, b.shape, len(c), gx.dtype,
      np.unique(e), R.dtype, k.shape,
      glcm.shape, lbp.shape)
'''

KOLON_X = [-6.4, -2.3, 1.8]   # sütunların sol kenarları
KOLON_G = [3.8, 3.9, 4.5]       # sütun genişlikleri
SATIR_H = 1.0


def hucre_yaz(s, j, mono, renk, kalin=False):
    if mono:
        t = Text(s, font=MONO, font_size=26, color=renk)
    else:
        t = yazi(s, 26, renk, kalin)
    if t.width > KOLON_G[j]:
        t.scale_to_fit_width(KOLON_G[j])
    return t


def tablo(basliklar, satirlar, ust=2.4):
    """Satırlar: (fonksiyon, ne döner, örnek). Dönen: (başlık satırı, [satır grupları], çizgi grubu)."""
    sat = []
    renkler = [SARI, INK, YESIL]
    monolar = [True, False, True]
    h = VGroup()
    for j, b in enumerate(basliklar):
        t = hucre_yaz(b, j, False, DIM, True)
        t.move_to([KOLON_X[j] + t.width / 2, ust, 0])
        h.add(t)
    for i, s in enumerate(satirlar):
        g = VGroup()
        y = ust - (i + 1) * SATIR_H
        for j, v in enumerate(s):
            t = hucre_yaz(v, j, monolar[j], renkler[j])
            t.move_to([KOLON_X[j] + t.width / 2, y, 0])
            g.add(t)
        sat.append(g)
    cizgi = VGroup()
    for i in range(len(satirlar) + 1):
        y = ust - (i + 0.5) * SATIR_H
        cizgi.add(Line([-6.4, y, 0], [6.4, y, 0], color=CIZGI, stroke_width=1.5))
    return h, sat, cizgi


class Bolum22(Bolum):
    NO = 22
    BASLIK = "Uygulamalar ve sınav özeti"
    HAFTA = "hafta 7"

    def govde(self):
        # ---------- 22.1: birleşik vektör ----------
        adlar = ["gri\ngörüntü", "köşe\nsayısı", "GLCM:\nkontrast,\nhomojenlik", "LBP\nhistogramı", "sınıf-\nlandırıcı"]
        renk = [MAVI, SARI, SARI, SARI, YESIL]
        kutular = VGroup()
        for a, r in zip(adlar, renk):
            t = yazi(a, 22, INK)
            kt = RoundedRectangle(width=2.3, height=1.9, corner_radius=0.1, color=r, stroke_width=3)
            kt.set_fill(PANEL, opacity=1)
            t.move_to(kt)
            kutular.add(VGroup(kt, t))
        kutular.arrange(RIGHT, buff=0.28)
        kutular.scale_to_fit_width(12.6).move_to([0, 1.3, 0])
        oklar = VGroup(*[Arrow(kutular[i].get_right(), kutular[i + 1].get_left(), buff=0.03, color=CIZGI,
                               stroke_width=3, max_tip_length_to_length_ratio=0.6)
                         for i in range(4)])
        vek = formul(r"x=[\text{corners},\ \text{contrast},\ \text{homogeneity},\ \dots]", boy=44)
        vek.scale_to_fit_width(min(vek.width, 12.4)).move_to([0, -0.7, 0])
        e1 = yazi("köşe sayısı: yüzler", 28, KIRMIZI).move_to([-3.3, -1.95, 0])
        e2 = yazi("homojenlik: 0-1", 28, KIRMIZI).move_to([3.5, -1.95, 0])

        self.anlat("Köşe, GLCM ve LBP öznitelikleri tek bir vektörde birleştirilebilir.", bekle=0)
        self.play(LaggedStart(*[FadeIn(k, shift=RIGHT * 0.2) for k in kutular], lag_ratio=0.25), run_time=1.6)
        self.play(FadeIn(oklar), run_time=0.6)
        self.play(FadeIn(vek), run_time=0.8)
        self.wait(0.5)
        self.anlat("Ama aralıkları farklıdır: köşe sayısı yüzlerce, homojenlik 0 ile 1 arası.", bekle=0)
        self.play(FadeIn(e1), FadeIn(e2), run_time=0.8)
        self.wait(2.0)
        self.temizle()

        z = formul(r"z=\frac{x-\mu}{\sigma}", boy=84).move_to([0, 1.2, 0])
        z.set_color_by_tex(r"\mu", SARI)
        z.set_color_by_tex(r"\sigma", SARI)
        nt = sinav_notu("μ ve σ yalnız eğitim verisinden: yoksa veri sızıntısı", boy=28)
        nt.scale_to_fit_width(min(nt.width, 12.4)).move_to([0, -0.7, 0])
        nt2 = yazi("aydınlatma sabit değilse model ışığı öğrenir", 30, KIRMIZI).move_to([0, -1.8, 0])
        self.anlat("Standartlaştırma her özniteliği z = (x - μ) / σ ile aynı ölçeğe getirir.", bekle=0)
        self.play(FadeIn(z), run_time=0.8)
        self.wait(1.4)
        self.anlat("μ ve σ yalnız eğitim verisinden öğrenilir; test verisi kullanılırsa sızıntı olur.", bekle=0)
        self.play(FadeIn(nt), run_time=0.8)
        self.wait(3.2)
        self.anlat("Aydınlatma kontrol edilmezse model kusuru değil ışığı öğrenir.", bekle=0)
        self.play(FadeIn(nt2), run_time=0.8)
        self.wait(1.4)
        self.temizle()

        # ---------- 22.2: iki tablo (K22a ekrana gelmez, yalnız sayıları üretir) ----------
        ad, _ = kos(KOD_K22A)
        t_, b_, c_, gx, e_ = ad["t"], ad["b"], ad["c"], ad["gx"], ad["e"]
        R, k_, glcm, lbp = ad["R"], ad["k"], ad["glcm"], ad["lbp"]
        sh = lambda a: "(" + ", ".join(str(n) for n in a.shape) + ")"
        u = ", ".join(str(int(n)) for n in np.unique(e_))
        bas = ["fonksiyon", "ne döner", "örnek"]
        h1, s1, l1 = tablo(bas, [
            ("cv2.threshold", "(eşik, görüntü)", "t=%s  b.shape=%s" % (("%g" % t_), sh(b_))),
            ("cv2.findContours", "(konturlar, hiyerarşi)", "len(c)=%d" % len(c_)),
            ("cv2.Sobel", "float türev dizisi", "gx.dtype=%s" % gx.dtype),
            ("cv2.Canny", "0/255 kenar haritası", "np.unique(e)=[%s]" % u),
        ])
        h2, s2, l2 = tablo(bas, [
            ("cv2.cornerHarris", "R haritası, float32", "R.dtype=%s" % R.dtype),
            ("cv2.goodFeaturesToTrack", "(N, 1, 2) dizisi ya da None", "k.shape=%s" % sh(k_)),
            ("graycomatrix", "4 boyutlu dizi", "glcm.shape=%s" % sh(glcm)),
            ("local_binary_pattern", "kod görüntüsü", "lbp.shape=%s" % sh(lbp)),
        ])
        self.anlat("Sınavda en çok sorulan şey: fonksiyon ne alır, ne döner.", bekle=0)
        self.play(FadeIn(h1), FadeIn(l1), run_time=0.8)
        self.wait(0.8)
        self.anlat("threshold ve findContours ikişer değer döner.", bekle=0)
        for i in (0, 1):
            self.play(FadeIn(s1[i], shift=RIGHT * 0.2), run_time=0.7)
        self.wait(1.2)
        self.anlat("Sobel float, Canny yalnız 0 ve 255 içeren görüntü döner.", bekle=0)
        for i in (2, 3):
            self.play(FadeIn(s1[i], shift=RIGHT * 0.2), run_time=0.7)
        self.wait(1.4)
        self.temizle()

        self.anlat("cornerHarris float32 R haritası, goodFeaturesToTrack nokta dizisi döner.", bekle=0)
        self.play(FadeIn(h2), FadeIn(l2), run_time=0.7)
        for i in (0, 1):
            self.play(FadeIn(s2[i], shift=RIGHT * 0.2), run_time=0.7)
        self.wait(1.2)
        self.anlat("graycomatrix dört boyutludur: seviye, seviye, uzaklık, açı.", bekle=0)
        for i in (2, 3):
            self.play(FadeIn(s2[i], shift=RIGHT * 0.2), run_time=0.7)
        self.play(Indicate(s2[2][2], color=TURUNCU), run_time=0.9)
        self.wait(1.2)
        self.anlat("İyi analiz algoritmayı koşmak değil, parametreyi gerekçelendirmektir.")

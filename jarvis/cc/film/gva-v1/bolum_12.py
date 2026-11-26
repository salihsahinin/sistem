"""Bölüm 12: Renkli görüntü ve HSV segmentasyonu (hedef 60 sn)."""
import colorsys

from stil import *

K1 = '''
import cv2
img = cv2.imread("sekiller.png")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
r, g, b = cv2.split(rgb)
'''

K2 = '''
import cv2
img = cv2.imread("sekiller.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
print(hsv[110, 320])
'''

K3A = '''
import cv2
import numpy as np
img = cv2.imread("sekiller.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower_red_1 = np.array([0, 100, 80])
upper_red_1 = np.array([10, 255, 255])
lower_red_2 = np.array([170, 100, 80])
upper_red_2 = np.array([179, 255, 255])
'''

K3B = '''
mask1 = cv2.inRange(hsv, lower_red_1,
                    upper_red_1)
mask2 = cv2.inRange(hsv, lower_red_2,
                    upper_red_2)
mask = cv2.bitwise_or(mask1, mask2)
result = cv2.bitwise_and(img, img,
                         mask=mask)
'''

SW = 6.0  # H şeridi genişliği


def serit(gen=SW, yuk=0.9):
    g = VGroup()
    for h in range(180):
        c = "#%02x%02x%02x" % tuple(int(round(255 * t)) for t in colorsys.hsv_to_rgb(h / 180, 1, 1))
        g.add(Rectangle(width=gen / 180, height=yuk, stroke_width=0, fill_color=c, fill_opacity=1)
              .move_to([-gen / 2 + (h + 0.5) * gen / 180, 0, 0]))
    return g


def xh(h, cx, gen=SW):
    return cx - gen / 2 + (h + 0.5) * gen / 180


def halka(g, px, py, w=480, h=360, r=0.3):
    m = g[0]
    x = m.get_center()[0] - m.width / 2 + px / w * m.width
    y = m.get_center()[1] + m.height / 2 - py / h * m.height
    return Circle(radius=r, color=TURUNCU, stroke_width=4).move_to([x, y, 0])


class Bolum12(Bolum):
    NO = 12
    BASLIK = "Renkli görüntü ve HSV segmentasyonu"
    HAFTA = "hafta 5-6"

    def govde(self):
        CX = 3.45
        # ---------- ekran 1: kanallara ayırma ----------
        ad1, _ = kos(K1)
        k1 = kod(K1).scale_to_fit_width(6.3).move_to([-3.3, 0.15, 0])
        img = goruntu(ad1["img"], yuk=3.4).move_to([3.4, 0.15, 0])
        self.anlat("Renkli görüntü her piksel için üç kanal tutar.", bekle=0)
        v = satir_vurgu(k1, 1)
        self.play(FadeIn(k1), run_time=0.8)
        self.play(Create(v), FadeIn(img), run_time=0.8)
        self.wait(1.8)
        self.anlat("cv2.split görüntüyü üç ayrı kanala böler.", bekle=0)
        self.play(Transform(v, satir_vurgu(k1, 3)), run_time=0.6)
        self.wait(1.6)
        kan = [ad1["r"], ad1["g"], ad1["b"]]
        renk = [KIRMIZI, YESIL, MAVI]
        ad_ = ["r", "g", "b"]
        gs = Group(*[goruntu(a, yuk=2.7) for a in kan]).arrange(RIGHT, buff=0.35).move_to([0, -0.65, 0])
        for g, c in zip(gs, renk):
            g[1].set_stroke(c, 4)
        halkalar = [halka(g, 320, 110) for g in gs]
        etk = [yazi("%s kanalı: daire %d %s" % (n, int(a[110, 320]), "parlak" if a[110, 320] > 128 else "koyu"),
                    20, c).next_to(g, DOWN, buff=0.15)
               for n, a, c, g in zip(ad_, kan, renk, gs)]
        self.play(FadeOut(v), FadeOut(img), k1.animate.move_to([0, 1.8, 0]),
                  *[FadeIn(g) for g in gs], run_time=1.2)
        self.anlat("Kırmızı daire R kanalında parlak, B kanalında koyudur.", bekle=0)
        self.play(*[Create(h) for h in halkalar], *[FadeIn(e) for e in etk], run_time=0.8)
        self.wait(2.0)
        self.anlat("Ama tek kanal rengi kesin söylemez; ışık da etkiler.", bekle=3.0)

        # ---------- ekran 2: BGR -> HSV ----------
        ad2, metin2 = kos(K2)
        h_deger = int(ad2["hsv"][110, 320][0])
        k2 = kod(K2).scale_to_fit_width(6.3).move_to([-3.3, 0.55, 0])
        c2 = cikti(metin2, boy=24).next_to(k2, DOWN, buff=0.5, aligned_edge=LEFT)
        sr = serit().move_to([CX, 0.7, 0])
        hk = [0, 30, 60, 90, 120, 150, 179]
        t1 = VGroup(*[Text(str(h), font=MONO, font_size=18, color=DIM).move_to([xh(h, CX), -0.02, 0]) for h in hk])
        t2 = VGroup(*[Text("%d°" % (h * 2 if h < 179 else 358), font=MONO, font_size=18, color=INK)
                      .move_to([xh(h, CX), -0.4, 0]) for h in hk])
        t2[-1].become(Text("358°", font=MONO, font_size=18, color=INK).move_to([xh(179, CX) - 0.08, -0.4, 0]))
        t1[-1].shift(LEFT * 0.08)
        cap = yazi("üst: OpenCV H · alt: derece", 20, DIM).move_to([CX, -0.82, 0])
        ek = VGroup(sr, t1, t2, cap)
        self.anlat("HSV ton, doygunluk ve değeri ayırır; renk seçmek kolaylaşır.", bekle=0)
        self.play(FadeOut(Group(k1, *gs, *halkalar, *etk)), FadeIn(k2), FadeIn(ek), run_time=1.0)
        self.wait(2.0)
        self.anlat("Dönüşüm cvtColor ile yapılır: COLOR_BGR2HSV.", bekle=0)
        v2 = satir_vurgu(k2, 2)
        self.play(Create(v2), run_time=0.6)
        self.wait(2.0)
        self.anlat("OpenCV'de H 0-179 arasıdır: derecenin yarısı.", bekle=0)
        self.play(Transform(v2, satir_vurgu(k2, 3)), FadeIn(c2), run_time=1.0)
        ma = Arrow([xh(h_deger, CX), 2.0, 0], [xh(h_deger, CX), 1.25, 0], buff=0, color=TURUNCU, stroke_width=5)
        ml = yazi("H = %d" % h_deger, 22, TURUNCU, True).next_to(ma, UP, buff=0.08).shift(RIGHT * 0.3)
        self.play(FadeIn(ma), FadeIn(ml), run_time=0.7)
        self.wait(2.0)
        self.anlat("S ve V ise 0-255 arasındadır.", bekle=0)
        sn = sinav_notu("OpenCV'de H 0-179; S ve V 0-255")
        sn.scale_to_fit_width(6.0).move_to([CX, -1.75, 0])
        self.play(FadeIn(sn), run_time=0.6)
        self.wait(4.5)

        # ---------- ekran 3: inRange ----------
        ad3, _ = kos(K3A)
        hsv = ad3["hsv"]
        k3a = kod(K3A).scale_to_fit_width(6.3).move_to([-3.3, 0.15, 0])
        sr3 = serit(yuk=0.9).move_to([CX, 1.4, 0])
        kutular = VGroup(
            Rectangle(width=xh(10, CX) - xh(0, CX) + SW / 180, height=1.1, color=SARI, stroke_width=4)
            .move_to([(xh(10, CX) + xh(0, CX)) / 2, 1.4, 0]),
            Rectangle(width=xh(179, CX) - xh(170, CX) + SW / 180, height=1.1, color=SARI, stroke_width=4)
            .move_to([(xh(179, CX) + xh(170, CX)) / 2, 1.4, 0]))
        l1 = Text("0-10", font=MONO, font_size=18, color=SARI).move_to([xh(0, CX) + 0.3, 0.65, 0])
        l2 = Text("170-179", font=MONO, font_size=18, color=SARI).move_to([xh(179, CX) - 0.4, 0.65, 0])
        self.anlat("inRange alt ve üst sınır arasındaki pikselleri beyaz yapar.", bekle=0)
        self.play(FadeOut(Group(k2, c2, v2, ek, ma, ml, sn)), FadeIn(k3a), FadeIn(sr3), run_time=1.0)
        self.wait(3.0)
        self.anlat("Kırmızı H şeridinin iki ucundadır; bu yüzden iki aralık gerekir.", bekle=0)
        self.play(Create(kutular), FadeIn(l1), FadeIn(l2), run_time=0.9)
        self.wait(3.0)

        # elle hesap: kırmızı piksel
        pk = hsv[110, 320]
        py_ = hsv[265, 350]

        def satir(ad, lo, v, hi, ok_):
            f = formul(r"%s:\ %d\le " % (ad, lo), "%d" % v, r"\le %d\quad" % hi,
                       r"\checkmark" if ok_ else r"\times", boy=36)
            f[1].set_color(MAVI)
            f[3].set_color(YESIL if ok_ else KIRMIZI)
            return f
        kr = VGroup(satir("H", 0, pk[0], 10, 0 <= pk[0] <= 10), satir("S", 100, pk[1], 255, True),
                    satir("V", 80, pk[2], 255, True)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        m_k = int(cv2.inRange(hsv, np.array([0, 100, 80]), np.array([10, 255, 255]))[110, 320])
        rk = formul(r"\rightarrow\ %d" % m_k, boy=46, renk=TURUNCU)
        kr_g = VGroup(kr, rk).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([CX, -0.95, 0])
        sy = VGroup(satir("H", 0, py_[0], 10, False), satir("H", 170, py_[0], 179, False)).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT)
        m_s = int(cv2.bitwise_or(cv2.inRange(hsv, np.array([0, 100, 80]), np.array([10, 255, 255])),
                                 cv2.inRange(hsv, np.array([170, 100, 80]), np.array([179, 255, 255])))[265, 350])
        rs = formul(r"\rightarrow\ %d" % m_s, boy=46, renk=TURUNCU)
        sy_g = VGroup(sy, rs).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([CX, -0.95, 0])
        self.anlat("Kırmızı piksel üç koşulu da sağlar; maskede 255 olur.", bekle=0)
        self.play(*[FadeIn(r_, shift=RIGHT * 0.2) for r_ in kr], run_time=1.0)
        self.play(Write(rk), run_time=0.6)
        self.wait(1.7)
        self.anlat("Sarı pikselin tonu aralık dışındadır; maskede 0 kalır.", bekle=0)
        self.play(FadeOut(kr_g), FadeIn(sy_g), run_time=0.8)
        self.wait(2.6)

        # sonuç görüntüleri
        ad4, _ = kos(K3B, **{n: ad3[n] for n in ["img", "hsv", "lower_red_1", "upper_red_1", "lower_red_2", "upper_red_2"]})
        k3b = kod(K3B).scale_to_fit_width(6.3).move_to([0, 1.55, 0])
        ims = Group(*[goruntu(ad4[n], yuk=2.25) for n in ["mask1", "mask2", "mask", "result"]]).arrange(
            RIGHT, buff=0.2).move_to([0, -0.85, 0])
        ets = [etiket(g, n, boy=20) for g, n in zip(ims, ["mask1", "mask2", "mask", "result"])]
        self.anlat("İki maske bitwise_or ile birleşir; bitwise_and nesneyi keser.", bekle=0)
        self.play(FadeOut(Group(k3a, sr3, kutular, l1, l2, sy_g)), run_time=0.6)
        self.play(FadeIn(k3b), run_time=0.6)
        vv = satir_vurgu(k3b, 0, 1)
        self.play(Create(vv), FadeIn(ims[0]), FadeIn(ets[0]), run_time=0.6)
        self.play(Transform(vv, satir_vurgu(k3b, 2, 3)), FadeIn(ims[1]), FadeIn(ets[1]), run_time=0.6)
        self.play(Transform(vv, satir_vurgu(k3b, 4)), FadeIn(ims[2]), FadeIn(ets[2]), run_time=0.6)
        self.play(Transform(vv, satir_vurgu(k3b, 5, 6)), FadeIn(ims[3]), FadeIn(ets[3]), run_time=0.6)
        self.wait(1.5)
        self.anlat("Eşikler evrensel değildir; kamera ve ışığa göre ayarlanır.", bekle=4.0)

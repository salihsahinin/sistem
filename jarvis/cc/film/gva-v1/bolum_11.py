"""Bölüm 11: Görüntü aritmetiği ve maske (hafta 5-6)."""
from stil import *

KA = '''
import cv2
import numpy as np
a = np.array([[200]], dtype=np.uint8)
b = np.array([[100]], dtype=np.uint8)
print("NumPy:", a + b)
print("OpenCV:", cv2.add(a, b))
'''

KB = '''
import cv2
a = cv2.imread("goruntu.jpg")
b = cv2.imread("tugla.png")
result = cv2.add(a, b)
blend = cv2.addWeighted(
    a, 0.7,
    b, 0.3,
    0
)
'''

KC = '''
import cv2
a = cv2.imread("gri.png",
               cv2.IMREAD_GRAYSCALE)
b = cv2.imread("gurultulu.png",
               cv2.IMREAD_GRAYSCALE)
difference = cv2.absdiff(a, b)
'''

KD = '''
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg")
h, w = img.shape[:2]
mask = np.zeros((h, w), dtype=np.uint8)
center = (w // 2, h // 2)
radius = min(h, w) // 4
cv2.circle(mask, center, radius, 255,
           thickness=-1)
result = cv2.bitwise_and(img, img,
                         mask=mask)
'''


def panel(metin, y=0.15, ust=4.9):
    k = kod(metin).scale_to_fit_width(6.3)
    if k.height > ust:
        k.scale_to_fit_height(ust)
    return k.move_to([SOL[0], y, 0])


def kose(g, metin):
    """Görüntünün sol alt köşesine, içeriye kısa etiket."""
    t = yazi(metin, 18, INK, True)
    z = SurroundingRectangle(t, color=BG, buff=0.07, stroke_width=0, fill_color=BG, fill_opacity=0.85)
    v = VGroup(z, t)
    v.move_to(g.get_corner(DL) + np.array([v.width / 2 + 0.06, v.height / 2 + 0.06, 0]))
    return v


def sayi_cizgisi(x0, x1, y, ad, renk):
    c = Line([x0, y, 0], [x1, y, 0], color=CIZGI, stroke_width=4)
    t0 = Text("0", font=MONO, font_size=24, color=DIM).next_to(c.get_start(), DOWN, buff=0.15)
    t1 = Text("255", font=MONO, font_size=24, color=DIM).next_to(c.get_end(), DOWN, buff=0.15)
    et = yazi(ad, 24, renk, True).next_to(c, DOWN, buff=0.75, aligned_edge=LEFT)
    return VGroup(c, t0, t1, et)


class Bolum11(Bolum):
    NO = 11
    BASLIK = "Görüntü aritmetiği ve maske"
    HAFTA = "hafta 5-6"

    def gec(self, eski, *yeni, sure=0.8):
        self.play(*[FadeOut(m) for m in eski], *[FadeIn(m) for m in yeni], run_time=sure)

    def govde(self):
        self.ekran1()
        self.ekran2()
        self.ekran3()
        self.ekran4()
        self.ekran5()
        self.ekran6()

    # ---------- ekran 1: tanım ----------
    def ekran1(self):
        a = cv2.imread(os.path.join(VERI, "kamera.png"), cv2.IMREAD_GRAYSCALE)[300:303, 300:303].astype(int)
        b = np.full((3, 3), 100)
        c = a + b
        hc = 0.9
        ga = PikselIzgara(a, hucre=hc, boy=24)
        gb = PikselIzgara(b, hucre=hc, boy=24)
        gc = PikselIzgara(c, hucre=hc, boy=24)
        for g in (ga, gb, gc):
            g.set_stroke(CIZGI)
        art = formul("+", boy=60)
        esit = formul("=", boy=60)
        satir = Group(ga, art, gb, esit, gc).arrange(RIGHT, buff=0.55).move_to([0, 1.15, 0])
        ea = etiket(ga, "A", boy=26, renk=MAVI)
        eb = etiket(gb, "B", boy=26, renk=MAVI)
        ec = etiket(gc, "C", boy=26, renk=YESIL)
        f = formul(r"C(x,y)=A(x,y)+B(x,y)", boy=52).move_to([0, -1.5, 0])
        uyari = yazi("boyut ve kanal aynı olmalı", 24, SARI, True).move_to([0, -2.0, 0])
        # sonuç hücreleri başta gizli
        gizli = [(gc.hucre[i][j], gc.sayi[i][j]) for i in range(3) for j in range(3)]
        for h_, s_ in gizli:
            h_.set_opacity(0)
            s_.set_opacity(0)
        cerc = [h_.copy() for h_, _ in gizli]
        self.anlat("Görüntüler dizi olduğu için toplanır, çıkarılır ve çarpılır.", bekle=0)
        self.play(FadeIn(ga), FadeIn(art), FadeIn(gb), FadeIn(esit), FadeIn(gc), FadeIn(ea), FadeIn(eb), FadeIn(ec),
                  run_time=1.0)
        # boş C ızgarası çerçevesi
        iskelet = VGroup(*[Square(side_length=hc, stroke_color=CIZGI, stroke_width=1.5).move_to(h_.get_center())
                           for h_, _ in gizli])
        self.add(iskelet)
        self.wait(1.6)
        self.anlat("İşlem aynı konumdaki pikseller arasında yapılır.", bekle=0)
        ra = SurroundingRectangle(ga.hucre[0][0], color=SARI, buff=0, stroke_width=5)
        rb = SurroundingRectangle(gb.hucre[0][0], color=SARI, buff=0, stroke_width=5)
        rc = SurroundingRectangle(iskelet[0], color=SARI, buff=0, stroke_width=5)
        self.play(Create(ra), Create(rb), Create(rc), run_time=0.5)
        for n, (h_, s_) in enumerate(gizli):
            i, j = divmod(n, 3)
            anim = []
            if n > 0:
                anim += [ra.animate.move_to(ga.hucre[i][j]), rb.animate.move_to(gb.hucre[i][j]),
                         rc.animate.move_to(iskelet[n])]
            tasan = c[i, j] > 255
            h_.set_fill(KIRMIZI if tasan else h_.get_fill_color(), opacity=1 if True else 0)
            h_.set_stroke(KIRMIZI if tasan else CIZGI, opacity=1)
            s_.set_opacity(1)
            s_.set_color(BG if tasan else s_.get_color())
            self.play(*anim, FadeIn(h_), FadeIn(s_), run_time=0.45 if n else 0.5)
        self.wait(0.8)
        self.anlat("İki görüntünün boyutu ve kanal sayısı aynı olmalıdır.", bekle=0)
        self.play(FadeOut(ra), FadeOut(rb), FadeOut(rc), Write(f), run_time=1.0)
        self.play(FadeIn(uyari), run_time=0.6)
        self.wait(1.6)
        self.eski1 = [ga, art, gb, esit, gc, iskelet, ea, eb, ec, f, uyari]

    # ---------- ekran 2: taşma ve doyma ----------
    def ekran2(self):
        k = panel(KA, y=0.9, ust=3.0)
        ad, metin = kos(KA)
        n = int((ad["a"] + ad["b"])[0, 0])
        o = int(cv2.add(ad["a"], ad["b"])[0, 0])
        c = cikti(metin, baslik="çıktı").next_to(k, DOWN, buff=0.55)
        c.align_to(k, LEFT)
        x0, x1 = 0.55, 6.35
        r1 = sayi_cizgisi(x0, x1, 1.5, "NumPy: a + b", KIRMIZI)
        r2 = sayi_cizgisi(x0, x1, -0.5, "OpenCV: cv2.add(a, b)", YESIL)

        def px(v):
            return x0 + v / 255 * (x1 - x0)
        d1 = Dot([px(200), 1.5, 0], radius=0.14, color=SARI)
        d2 = Dot([px(200), -0.5, 0], radius=0.14, color=SARI)
        e200 = yazi("200", 20, SARI).next_to(d1, UP, buff=0.12)
        e200b = yazi("200", 20, SARI).next_to(d2, UP, buff=0.12)
        duvar = Line([px(255), -0.05, 0], [px(255), -0.95, 0], color=YESIL, stroke_width=8)
        self.anlat("Şimdi sınavın klasik sorusu: 200 artı 100.", bekle=0)
        self.gec(self.eski1, k, c, r1, r2, d1, d2, e200, e200b, duvar, sure=1.0)
        self.wait(1.2)
        v = satir_vurgu(k, 4)
        self.anlat("NumPy'de uint8 taşar: 300 eksi 256, sonuç 44.", bekle=0)
        self.play(Create(v), run_time=0.5)
        self.play(d1.animate.move_to([px(255), 1.5, 0]), FadeOut(e200), run_time=0.9)
        yay = CurvedArrow([px(255), 1.5 + 0.12, 0], [px(0) + 0.12, 1.5 + 0.12, 0], color=KIRMIZI,
                          angle=TAU / 6)
        yay.set_stroke(width=4)
        self.play(Create(yay), run_time=0.8)
        self.play(d1.animate.move_to([px(0), 1.5, 0]), run_time=0.4)
        self.play(d1.animate.move_to([px(n), 1.5, 0]), run_time=0.8)
        s1 = yazi(str(n), 34, KIRMIZI, True).move_to([5.9, 1.5 - 0.75, 0])
        self.play(FadeIn(s1), run_time=0.5)
        self.wait(1.3)
        v2 = satir_vurgu(k, 5)
        self.anlat("cv2.add ise doyurur: 255'i geçen değer 255'te kalır.", bekle=0)
        self.play(Transform(v, v2), run_time=0.5)
        self.play(d2.animate.move_to([px(255) - 0.14, -0.5, 0]), FadeOut(e200b), run_time=0.9)
        s2 = yazi(str(o), 34, YESIL, True).move_to([5.9, -0.5 - 0.75, 0])
        self.play(FadeIn(s2), run_time=0.5)
        self.wait(1.3)
        self.anlat("Veri tipi, sonucun kendisi kadar önemlidir.", bekle=0)
        nt = sinav_notu("a + b taşar (44), cv2.add doyurur (255)")
        nt.scale_to_fit_width(6.2).move_to([3.45, -2.05, 0])
        self.play(FadeIn(nt), run_time=0.6)
        self.wait(3.2)
        self.eski2 = [k, c, v, r1, r2, d1, d2, duvar, yay, s1, s2, nt]

    # ---------- ekran 3: toplama ve ağırlıklı toplama ----------
    def ekran3(self):
        k = panel(KB)
        ad, _ = kos(KB)
        hh = 2.2
        pos = {"a": [1.95, 1.5, 0], "b": [5.0, 1.5, 0], "result": [1.95, -1.1, 0], "blend": [5.0, -1.1, 0]}
        gor = {}
        et = {}
        for ka in ("a", "b", "result", "blend"):
            gor[ka] = goruntu(ad[ka], yuk=hh).move_to(pos[ka])
            et[ka] = etiket(gor[ka], ka, boy=20, renk=DIM, pay=0.08)
        self.anlat("cv2.add iki görüntüyü piksel piksel toplar.", bekle=0)
        self.gec(self.eski2, k, gor["a"], gor["b"], et["a"], et["b"], sure=1.0)
        v = satir_vurgu(k, 3)
        self.play(Create(v), FadeIn(gor["result"]), FadeIn(et["result"]), run_time=0.8)
        self.wait(1.6)
        self.anlat("addWeighted ağırlıklı toplar: burada yüzde 70 ve yüzde 30.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 4, 8)), FadeIn(gor["blend"]), FadeIn(et["blend"]), run_time=0.9)
        self.wait(2.2)
        f = formul(r"C=\alpha A+\beta B+\gamma", boy=52).move_to(SOL + UP * 0.9)
        p1 = formul(r"\alpha=" + sayi(0.7, 1), boy=40, renk=SARI)
        p2 = formul(r"\beta=" + sayi(0.3, 1), boy=40, renk=SARI)
        p3 = formul(r"\gamma=0", boy=40, renk=SARI)
        pr = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.6).move_to(SOL + DOWN * 0.7)
        self.anlat("Son parametre γ, sabit parlaklık katkısıdır.", bekle=0)
        self.play(FadeOut(k), FadeOut(v), FadeIn(f), FadeIn(pr), run_time=1.0)
        self.play(Indicate(p3, color=TURUNCU, scale_factor=1.25), run_time=1.0)
        self.wait(1.6)
        self.eski3 = [f, pr] + [gor[x] for x in gor] + [et[x] for x in et]

    # ---------- ekran 4: mutlak fark ----------
    def ekran4(self):
        k = panel(KC)
        ad, _ = kos(KC)
        ga = goruntu(ad["a"], yuk=2.2).move_to([2.0, 1.5, 0])
        gb = goruntu(ad["b"], yuk=2.2).move_to([4.9, 1.5, 0])
        gd = goruntu(ad["difference"], yuk=2.6).move_to([3.45, -1.0, 0])
        la, lb, ld = kose(ga, "a"), kose(gb, "b"), kose(gd, "difference")
        self.anlat("absdiff iki görüntünün mutlak farkını verir.", bekle=0)
        self.gec(self.eski3, k, ga, gb, la, lb, sure=1.0)
        v = satir_vurgu(k, 5)
        self.wait(0.6)
        self.play(Create(v), FadeIn(gd), FadeIn(ld), run_time=0.9)
        self.wait(1.8)
        f = formul(r"D=|A-B|", boy=60).move_to(SOL + UP * 0.15)
        self.anlat("Fark görüntüsünde yalnız değişen pikseller parlar.", bekle=0)
        self.play(FadeOut(k), FadeOut(v), FadeIn(f), run_time=1.0)
        self.wait(2.4)
        self.eski4 = [f, ga, gb, gd, la, lb, ld]

    # ---------- ekran 5: bit düzeyinde işlemler ----------
    def ekran5(self):
        yy, xx = np.mgrid[0:64, 0:64]
        m1 = (((xx - 26) ** 2 + (yy - 32) ** 2) <= 20 ** 2).astype(np.uint8) * 255
        m2 = np.zeros((64, 64), np.uint8)
        m2[14:50, 28:60] = 255
        isl = [("cv2.bitwise_and", cv2.bitwise_and(m1, m2), True),
               ("cv2.bitwise_or", cv2.bitwise_or(m1, m2), True),
               ("cv2.bitwise_xor", cv2.bitwise_xor(m1, m2), True),
               ("cv2.bitwise_not", cv2.bitwise_not(m1), False)]
        ys = [1.65, 0.5, -0.65, -1.8]
        satirlar = []
        for (ad_, sonuc, iki), y in zip(isl, ys):
            t = Text(ad_, font=MONO, font_size=30, color=SARI).move_to([-3.6, y, 0])
            g1 = goruntu(m1, yuk=0.95).move_to([-0.4, y, 0])
            g2 = goruntu(m2, yuk=0.95).move_to([0.8, y, 0]) if iki else None
            ar = formul(r"\to", boy=40).move_to([1.9, y, 0])
            gr = goruntu(sonuc, yuk=0.95).move_to([3.1, y, 0])
            t.align_to([-6.3, 0, 0], LEFT)
            parcalar = [t, g1, ar, gr] + ([g2] if iki else [])
            satirlar.append(parcalar)
        # içerik yatayda ortalansın
        tum = Group(*[m for s in satirlar for m in s])
        kay = -tum.get_center()[0]
        for s in satirlar:
            for m in s:
                m.shift(RIGHT * kay)
        self.anlat("Bit düzeyinde işlemler and, or, xor ve not'tur.", bekle=0)
        self.play(*[FadeOut(m) for m in self.eski4], *[FadeIn(m) for m in satirlar[0]], run_time=0.9)
        self.wait(0.5)
        for s in satirlar[1:]:
            self.play(*[FadeIn(m) for m in s], run_time=0.8)
            self.wait(0.5)
        self.wait(0.8)
        f = formul(r"R(x,y)=\begin{cases} I(x,y) & M(x,y)\neq 0\\ 0 & M(x,y)=0\end{cases}",
                   boy=50).move_to([0, 0.6, 0])
        bz = Square(0.5, color=CIZGI, fill_color=WHITE, fill_opacity=1)
        sy = Square(0.5, color=CIZGI, fill_color=BLACK, fill_opacity=1)
        lz = yazi("beyaz: pikseli seç", 24, INK).next_to(bz, RIGHT, buff=0.2)
        ls = yazi("siyah: dışarıda bırak", 24, INK).next_to(sy, RIGHT, buff=0.2)
        b1 = VGroup(bz, lz)
        b2 = VGroup(sy, ls)
        lej = VGroup(b1, b2).arrange(RIGHT, buff=0.9).move_to([0, -1.7, 0])
        self.anlat("Maske, hangi piksellerin işleme gireceğini söyler.", bekle=0)
        self.play(*[FadeOut(m) for s in satirlar for m in s], FadeIn(f), run_time=1.0)
        self.wait(2.0)
        self.anlat("Beyaz maske pikseli seçer; siyah dışarıda bırakır.", bekle=0)
        self.play(FadeIn(lej), run_time=0.8)
        self.wait(2.4)
        self.eski5 = [f, lej]

    # ---------- ekran 6: dairesel maske ----------
    def ekran6(self):
        k = panel(KD)
        ad, _ = kos(KD)
        img, mask, res = ad["img"], ad["mask"], ad["result"]
        h, w = img.shape[:2]
        BIG = [3.45, 0.15, 0.0]
        gi = goruntu(img, yuk=4.4).move_to(BIG)
        self.anlat("cv2.circle thickness=-1 ile içi dolu bir daire çizer.", bekle=0)
        self.gec(self.eski5, k, gi, sure=1.0)
        v = satir_vurgu(k, 2)
        self.play(Create(v), run_time=0.5)
        self.wait(0.6)
        # maske: önce siyah, sonra daire büyür
        ALT = [3.45, -0.9, 0.0]
        kara = goruntu(np.zeros((h, w), np.uint8), yuk=3.0).move_to(ALT)
        ti = [2.0, 1.8, 0.0]
        self.play(Transform(v, satir_vurgu(k, 4)), gi.animate.scale(1.8 / 4.4).move_to(ti), run_time=0.8)
        self.play(FadeIn(kara), run_time=0.5)
        self.play(Transform(v, satir_vurgu(k, 7, 8)), run_time=0.5)
        rad = 3.0 * (min(h, w) // 4) / h
        daire = Circle(radius=rad, color=WHITE, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(ALT)
        self.play(GrowFromCenter(daire), run_time=1.4)
        self.wait(0.6)
        # sonuç
        gm = goruntu(mask, yuk=3.0).move_to(ALT)
        self.add(gm)
        self.remove(kara, daire)
        gr = goruntu(res, yuk=3.0).move_to([3.45, -0.9, 0])
        self.anlat("bitwise_and ile mask=mask yalnız dairenin içini korur.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 9, 10)), gm.animate.scale(1.8 / 3.0).move_to([4.9, 1.8, 0]),
                  run_time=0.8)
        self.play(FadeIn(gr), run_time=0.5)
        li, lm, lr = kose(gi, "img"), kose(gm, "mask"), kose(gr, "result")
        self.play(FadeIn(li), FadeIn(lm), FadeIn(lr), run_time=0.6)
        self.wait(2.2)
        self.anlat("Maske nesne bulmaz; yalnız seçim yapar.")
        self.wait(1.5)

from stil import *

K_A = '''
import numpy as np
gri = np.zeros((4, 5), dtype=np.uint8)
print(gri)
print("Boyut:", gri.shape)
print("Veri tipi:", gri.dtype)
'''

K_B = '''
import numpy as np
goruntu = np.zeros((5, 5), dtype=np.uint8)
goruntu[2, 3] = 200
print("Piksel değeri:", goruntu[2, 3])
'''

K_C = '''
import cv2
goruntu = cv2.imread("ornek.jpg")
print("Dizi boyutu:", goruntu.shape)
print("Yükseklik:", goruntu.shape[0])
print("Genişlik:", goruntu.shape[1])
print("Kanal sayısı:", goruntu.shape[2])
'''

K_D = '''
import cv2
bgr = cv2.imread("ornek.jpg")
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
print(bgr[100, 100], rgb[100, 100])
'''

K_E = '''
import cv2
gri = cv2.imread(
    "ornek.jpg",
    cv2.IMREAD_GRAYSCALE
)
renkli = cv2.imread("ornek.jpg")
gri2 = cv2.cvtColor(renkli,
                    cv2.COLOR_BGR2GRAY)
print(gri.shape, gri2.shape)
'''

K_F = '''
import cv2
gri = cv2.imread("ornek.jpg",
                 cv2.IMREAD_GRAYSCALE)
basarili = cv2.imwrite("ornek_gri.png", gri)
print("Kaydetme başarılı mı?", basarili)
'''

K_G = '''
import numpy as np
orijinal = np.zeros((4, 4), dtype=np.uint8)
referans = orijinal
kopya = orijinal.copy()
referans[0, 0] = 255
print("Orijinal:", orijinal[0, 0])
print("Kopya:", kopya[0, 0])
'''

TEMPO = 0.93


class Bolum5(Bolum):
    NO = 5
    BASLIK = "Python'da görüntü bir NumPy dizisidir"
    HAFTA = "hafta 3-4"

    # ---------- yardımcılar ----------
    def ve(self, metin, sure, *anim, min_bekle=1.8):
        """Cümleyi verir, animasyonu oynatır, kalan okuma süresini bekler."""
        self.anlat(metin, bekle=0)
        if anim:
            self.play(*anim, run_time=sure)
        else:
            sure = 0
        kalan = max(min_bekle, len(metin.replace("\n", " ")) / 17.0 * TEMPO) - sure
        if kalan > 0:
            self.wait(kalan)

    def kod_cikti(self, metin, **girdi):
        ad, out = kos(metin, **girdi)
        k = kod(metin, boy=24)
        if k.width > 6.3:
            k.scale_to_fit_width(6.3)
        c = cikti(out, boy=32)
        if c.width > 6.3:
            c.scale_to_fit_width(6.3)
        g = VGroup(k, c).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(SOL)
        return ad, out, k, c, g

    def vur(self, k, v, a, b=None):
        yeni = satir_vurgu(k, a, b)
        if v is None:
            return yeni, Create(yeni)
        return v, Transform(v, yeni)

    def ac(self, c, a, b):
        return [FadeIn(m) for m in c[1][a:b]]

    def govde(self):
        self.ekran1()
        self.temizle(sure=0.4)
        self.ekran2()
        self.temizle(sure=0.4)
        self.ekran3()
        self.temizle(sure=0.4)
        self.ekran4()
        self.temizle(sure=0.4)
        self.ekran5()
        self.temizle(sure=0.4)
        self.ekran6()
        self.temizle(sure=0.4)
        self.ekran7()
        self.temizle(sure=0.4)
        self.ekran8()

    # ---------- ekran 1: kurulum ----------
    def ekran1(self):
        c = cikti("python -m pip install\nopencv-python numpy matplotlib", boy=34, baslik="terminal")
        c.scale_to_fit_width(11.6).move_to(ORTA)
        self.anlat("Kurulum tek satırdır: opencv-python, numpy ve matplotlib paketleri.", bekle=0)
        self.play(FadeIn(c[0]), FadeIn(c[2]), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(m) for m in c[1]], lag_ratio=0.5), run_time=1.2)
        self.wait(1.6)

    # ---------- ekran 2: np.zeros ----------
    def ekran2(self):
        ad, out, k, c, g = self.kod_cikti(K_A)
        iz = PikselIzgara(ad["gri"], hucre=0.9, boy=24).move_to(SAG + DOWN * 0.1)
        e = etiket(iz, "gri: 4 satır, 5 sütun")
        self.ve("OpenCV'de bir görüntü NumPy dizisidir.", 0.8, FadeIn(k), FadeIn(c[0]), FadeIn(c[2]))
        v, a = self.vur(k, None, 0, 1)
        self.anlat("np.zeros 4 satır, 5 sütunluk siyah bir görüntü üretir.", bekle=0)
        self.play(a, run_time=0.6)
        v, a = self.vur(k, v, 2)
        self.play(a, *self.ac(c, 0, 4), FadeIn(iz), FadeIn(e), run_time=1.0)
        self.wait(1.8)
        v, a = self.vur(k, v, 3, 4)
        self.ve("shape boyutu, dtype veri tipini verir: uint8, yani 0-255.", 0.8, a, *self.ac(c, 4, 6))
        self.wait(0.8)

    # ---------- ekran 3: piksel okuma ve yazma ----------
    def ekran3(self):
        ad, out, k, c, g = self.kod_cikti(K_B)
        iz = PikselIzgara(np.zeros((5, 5)), hucre=0.8, boy=24).move_to([4.0, -0.4, 0])
        sat = VGroup(*[Text(str(i), font=MONO, font_size=22, color=DIM).move_to(
            iz.hucre[i][0].get_center() + LEFT * 0.7) for i in range(5)])
        sut = VGroup(*[Text(str(j), font=MONO, font_size=22, color=DIM).move_to(
            iz.hucre[0][j].get_center() + UP * 0.7) for j in range(5)])
        self.ve("Bir pikseli köşeli parantezle okur ve yazarız.", 0.8,
                FadeIn(k), FadeIn(c[0]), FadeIn(c[2]), FadeIn(iz), FadeIn(sat), FadeIn(sut))
        v, a = self.vur(k, None, 2)
        ok_s = Arrow(sat[2].get_left() + LEFT * 0.45, sat[2].get_left() + LEFT * 0.08, buff=0, color=SARI,
                     stroke_width=5, max_tip_length_to_length_ratio=0.5)
        et_s = yazi("satır 2", 22, SARI, True).next_to(ok_s, LEFT, buff=0.1)
        ok_c = Arrow(sut[3].get_top() + UP * 0.45, sut[3].get_top() + UP * 0.08, buff=0, color=SARI,
                     stroke_width=5, max_tip_length_to_length_ratio=0.5)
        et_c = yazi("sütun 3", 22, SARI, True).next_to(ok_c, UP, buff=0.08)
        self.anlat("goruntu[2, 3]: ilk indeks satır, ikinci indeks sütun.", bekle=0)
        self.play(a, FadeIn(ok_s), FadeIn(et_s), FadeIn(ok_c), FadeIn(et_c), run_time=1.0)
        self.wait(2.0)
        p = iz.pencere(2, 3, 1, 1)
        self.ve("İndeksler sıfırdan başlar; bu, üçüncü satır ve dördüncü sütundur.", 0.8, Create(p))
        self.wait(0.6)
        yeni = Text("200", font=MONO, font_size=22, color="#101418").move_to(iz.sayi[2][3])
        g200 = 200 / 255
        v, a = self.vur(k, v, 3)
        self.anlat("Atanan 200 değeri ızgarada açık bir kare olarak görünür.", bekle=0)
        self.play(iz.hucre[2][3].animate.set_fill(rgb_to_color([g200] * 3), opacity=1),
                  Transform(iz.sayi[2][3], yeni), a, *self.ac(c, 0, 1), run_time=1.0)
        self.wait(1.8)

    # ---------- ekran 4: imread ve shape ----------
    def ekran4(self):
        ad, out, k, c, g = self.kod_cikti(K_C)
        im = goruntu(ad["goruntu"], yuk=3.2).move_to([4.0, 0.55, 0])
        sol_k = im.get_left() + LEFT * 0.3
        ver = DoubleArrow(im.get_corner(UL) + LEFT * 0.3, im.get_corner(DL) + LEFT * 0.3, buff=0, color=SARI,
                          stroke_width=4, tip_length=0.2)
        et_y = yazi("yükseklik shape[0]", 22, SARI, True).rotate(PI / 2).next_to(ver, LEFT, buff=0.12)
        yat = DoubleArrow(im.get_corner(DL) + DOWN * 0.3, im.get_corner(DR) + DOWN * 0.3, buff=0, color=SARI,
                          stroke_width=4, tip_length=0.2)
        et_g = yazi("genişlik shape[1]", 22, SARI, True).next_to(yat, DOWN, buff=0.1)
        self.ve("Dosyadan okumak için cv2.imread kullanılır.", 0.8, FadeIn(k), FadeIn(c[0]), FadeIn(c[2]))
        v, a = self.vur(k, None, 1)
        self.anlat("Renkli görüntünün shape'i üç sayıdır: yükseklik, genişlik, kanal.", bekle=0)
        self.play(a, FadeIn(im), run_time=0.8)
        v, a = self.vur(k, v, 2, 5)
        self.play(a, *self.ac(c, 0, 4), run_time=1.0)
        self.wait(2.0)
        v, a = self.vur(k, v, 3, 4)
        self.anlat("Dikkat: shape önce yüksekliği verir, sonra genişliği.", bekle=0)
        self.play(a, FadeIn(ver), FadeIn(et_y), FadeIn(yat), FadeIn(et_g), run_time=1.0)
        self.wait(1.8)
        v, a = self.vur(k, v, 1)
        yan = yazi("yanlış yol: None", 24, KIRMIZI, True).move_to([4.0, 2.55, 0])
        self.ve("Dosya yolu yanlışsa imread hata vermez, None döner.", 0.8, a, FadeIn(yan))
        self.wait(1.0)

    # ---------- ekran 5: BGR-RGB ----------
    def ekran5(self):
        ad, out, k, c, g = self.kod_cikti(K_D)
        b, r = ad["bgr"], ad["rgb"]
        i1 = goruntu(b, yuk=2.5, bgr=False)
        i2 = goruntu(r, yuk=2.5, bgr=False)
        i1[1].set_color(KIRMIZI).set_stroke(width=4)
        i2[1].set_color(YESIL).set_stroke(width=4)
        i1.move_to([1.75, 1.35, 0])
        i2.move_to([5.15, 1.35, 0])
        e1 = yazi("BGR dizisi RGB gibi", 20, KIRMIZI).next_to(i1, DOWN, buff=0.12)
        e2 = yazi("cvtColor sonrası", 20, YESIL).next_to(i2, DOWN, buff=0.12)
        pb, pr = b[100, 100], r[100, 100]
        renkler = {0: MAVI, 1: YESIL, 2: KIRMIZI}
        xs = [2.6, 3.55, 4.5]

        def sira(v, yy, sirasi):
            return VGroup(*[Text(str(int(v[j])), font=MONO, font_size=28, color=renkler[sirasi[j]]).move_to(
                [xs[j], yy, 0]) for j in range(3)])
        t1 = sira(pb, -0.7, [0, 1, 2])
        t2 = sira(pr, -1.65, [2, 1, 0])
        l1 = yazi("bgr[100, 100]", 18, DIM).move_to([1.05, -0.7, 0])
        l2 = yazi("rgb[100, 100]", 18, DIM).move_to([1.05, -1.65, 0])
        oklar = VGroup(
            Arrow(t1[0].get_bottom() + DOWN * 0.04, t2[2].get_top() + UP * 0.04, buff=0, color=TURUNCU,
                  stroke_width=3, max_tip_length_to_length_ratio=0.3),
            Arrow(t1[2].get_bottom() + DOWN * 0.04, t2[0].get_top() + UP * 0.04, buff=0, color=TURUNCU,
                  stroke_width=3, max_tip_length_to_length_ratio=0.3),
        )
        sn = sinav_notu("OpenCV BGR okur, Matplotlib RGB bekler")
        sn.scale_to_fit_width(8.4).move_to([0, -2.22, 0])
        self.ve("Şimdi en sık yapılan hata: renk sırası.", 0.8, FadeIn(k), FadeIn(c[0]), FadeIn(c[2]))
        v, a = self.vur(k, None, 1)
        self.ve("OpenCV renkli görüntüyü BGR sırasıyla okur.", 0.8, a, FadeIn(i1), FadeIn(e1))
        v, a = self.vur(k, v, 1)
        self.ve("Matplotlib ise RGB bekler; dönüştürmeden gösterirsen renkler karışır.", 0.8,
                a, FadeIn(i2), FadeIn(e2))
        v, a = self.vur(k, v, 3)
        self.anlat("Aynı pikselin iki üçlüsüne bak: ilk ve son sayı yer değiştirmiş.", bekle=0)
        self.play(a, *self.ac(c, 0, 1), FadeIn(t1), FadeIn(l1), run_time=0.8)
        self.play(FadeIn(t2), FadeIn(l2), FadeIn(oklar), run_time=1.0)
        self.wait(1.8)
        v, a = self.vur(k, v, 2)
        self.anlat("Çözüm tek satır: cv2.cvtColor ile COLOR_BGR2RGB.", bekle=0)
        self.play(a, FadeIn(sn), run_time=0.8)
        self.wait(3.2)

    # ---------- ekran 6: gri okuma ----------
    def ekran6(self):
        ad, out, k, c, g = self.kod_cikti(K_E)
        im = goruntu(ad["gri"], yuk=3.9).move_to([4.0, 0.2, 0])
        e = etiket(im, "gri görüntü: iki boyutlu dizi")
        self.ve("Gri okumak için imread'e IMREAD_GRAYSCALE verilir.", 0.8,
                FadeIn(k), FadeIn(c[0]), FadeIn(c[2]))
        v, a = self.vur(k, None, 1, 4)
        self.play(a, FadeIn(im), FadeIn(e), run_time=0.8)
        self.wait(1.4)
        v, a = self.vur(k, v, 5, 7)
        self.ve("Ya da renkli okuyup COLOR_BGR2GRAY ile dönüştürürsün.", 0.8, a)
        self.wait(0.6)
        v, a = self.vur(k, v, 8)
        self.ve("Gri görüntünün shape'i iki sayıdır; kanal boyutu yoktur.", 0.8, a, *self.ac(c, 0, 1))
        self.wait(1.2)

    # ---------- ekran 7: imwrite ----------
    def ekran7(self):
        ad, out, k, c, g = self.kod_cikti(K_F)
        im = goruntu(ad["gri"], yuk=3.4).move_to([1.9, 0.3, 0])
        dosya_t = Text("ornek_gri.png", font=MONO, font_size=22, color=INK)
        dosya_t.scale_to_fit_width(2.0)
        dosya = VGroup(RoundedRectangle(width=2.35, height=1.0, corner_radius=0.1, color=YESIL, stroke_width=3,
                                        fill_color=PANEL, fill_opacity=1), dosya_t)
        dosya_t.move_to(dosya[0])
        dosya.move_to([5.3, 0.3, 0])
        yol = Arrow(im.get_right() + RIGHT * 0.1, dosya.get_left() + LEFT * 0.1, buff=0, color=YESIL,
                    stroke_width=4, max_tip_length_to_length_ratio=0.3)
        self.ve("cv2.imwrite görüntüyü kaydeder ve başarıyı True ile bildirir.", 0.8,
                FadeIn(k), FadeIn(c[0]), FadeIn(c[2]), FadeIn(im))
        v, a = self.vur(k, None, 3)
        self.play(a, GrowArrow(yol), FadeIn(dosya), run_time=1.0)
        v, a = self.vur(k, v, 4)
        self.play(a, *self.ac(c, 0, 1), run_time=0.8)
        self.wait(1.5)

    # ---------- ekran 8: kopya ----------
    def ekran8(self):
        ad, out, k, c, g = self.kod_cikti(K_G)
        g.shift(UP * 0.3)
        a_iz = PikselIzgara(np.zeros((4, 4)), hucre=0.52, boy=16).move_to([4.3, 1.4, 0])
        b_iz = PikselIzgara(np.zeros((4, 4)), hucre=0.52, boy=16).move_to([4.3, -1.2, 0])

        def ad_yaz(s, y):
            return Text(s, font=MONO, font_size=26, color=INK).move_to([1.2, y, 0])
        n1, n2, n3 = ad_yaz("orijinal", 1.9), ad_yaz("referans", 0.9), ad_yaz("kopya", -1.2)
        o1 = Arrow(n1.get_right() + RIGHT * 0.1, a_iz.get_left() + LEFT * 0.1, buff=0, color=SARI, stroke_width=4,
                   max_tip_length_to_length_ratio=0.2)
        o2 = Arrow(n2.get_right() + RIGHT * 0.1, a_iz.get_left() + LEFT * 0.1, buff=0, color=SARI, stroke_width=4,
                   max_tip_length_to_length_ratio=0.2)
        o3 = Arrow(n3.get_right() + RIGHT * 0.1, b_iz.get_left() + LEFT * 0.1, buff=0, color=SARI, stroke_width=4,
                   max_tip_length_to_length_ratio=0.2)
        sn = sinav_notu("img[y, x]: önce satır, sonra sütun")
        sn.scale_to_fit_width(6.2).move_to([-3.2, -2.33, 0])
        self.ve("Eşittir işareti kopya üretmez; iki ad aynı diziyi gösterir.", 0.8,
                FadeIn(k), FadeIn(c[0]), FadeIn(c[2]), FadeIn(a_iz), FadeIn(n1), FadeIn(n2), FadeIn(o1), FadeIn(o2),
                min_bekle=1.0)
        v, a = self.vur(k, None, 2, 3)
        self.play(a, run_time=0.6)
        self.wait(1.8)
        v, a = self.vur(k, v, 3)
        self.anlat("Bağımsız kopya için copy() kullanılır; orijinal korunur.", bekle=0)
        self.play(a, FadeIn(b_iz), FadeIn(n3), FadeIn(o3), run_time=1.0)
        v, a = self.vur(k, v, 4)
        yeni = Text("255", font=MONO, font_size=16, color="#101418").move_to(a_iz.sayi[0][0])
        self.play(a, a_iz.hucre[0][0].animate.set_fill(WHITE, opacity=1), Transform(a_iz.sayi[0][0], yeni),
                  run_time=1.0)
        v, a = self.vur(k, v, 5, 6)
        self.play(a, *self.ac(c, 0, 2), run_time=0.8)
        self.wait(1.8)
        self.play(FadeIn(sn), run_time=0.6)
        self.wait(3.2)

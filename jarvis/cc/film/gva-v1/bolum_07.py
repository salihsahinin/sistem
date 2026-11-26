"""Bölüm 07: Ölçekleme ve interpolasyon (hafta 3-4, hedef 75 sn)."""
from stil import *

KA = '''
import cv2
goruntu = cv2.imread("ornek.jpg")
buyutulmus = cv2.resize(
    goruntu,
    None,
    fx=1.5,
    fy=1.5,
    interpolation=cv2.INTER_CUBIC
)
print("Özgün:", goruntu.shape)
print("Yeni:", buyutulmus.shape)
'''

KB = '''
import cv2
import numpy as np
a = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]], np.uint8)
b = cv2.resize(a, (8, 8),
    interpolation=cv2.INTER_LINEAR)
print(b[1, 3])
'''

KC = '''
import cv2
goruntu = cv2.imread("ornek.jpg")
parca = goruntu[90:154, 180:244]
yakin = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_NEAREST)
cift = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_LINEAR)
kubik = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_CUBIC)
'''

KD = '''
import cv2
goruntu = cv2.imread("tugla.png")
yakin = cv2.resize(goruntu, (64, 64),
    interpolation=cv2.INTER_NEAREST)
kucuk = cv2.resize(
    goruntu,
    (64, 64),
    interpolation=cv2.INTER_AREA
)
'''


def iki(ust, alt, renk=INK, boy=21):
    return VGroup(yazi(ust, boy, renk), yazi(alt, boy, renk)).arrange(DOWN, buff=0.08)


class Bolum7(Bolum):
    NO = 7
    BASLIK = "Ölçekleme ve interpolasyon"
    HAFTA = "hafta 3-4"

    def cum(self, metin, adimlar=(), ek=0.0):
        """Cümleyi verir; adımlar [(animasyon listesi, run_time)] sırayla oynar; kalan okuma süresi beklenir."""
        gerek = max(1.8, len(metin.replace("\n", " ")) / 17.0)
        self.anlat(metin, bekle=0)
        toplam = 0.0
        for an, rt in adimlar:
            self.play(*an, run_time=rt)
            toplam += rt
        self.wait(max(0.05, gerek - toplam) + ek)

    def govde(self):
        img = cv2.imread(os.path.join(VERI, "goruntu.jpg"))

        # ---------- Ekran 1: formül ----------
        f = formul("x'=", "s_x", "x,\\quad y'=", "s_y", "y", boy=58).move_to([0, 2.0, 0])
        f[1].set_color(SARI)
        f[3].set_color(SARI)
        k = 4.8 / 512
        g1 = goruntu(cv2.resize(img, None, fx=0.6, fy=0.6), yuk=512 * 0.6 * k).move_to([-3.0, 0.0, 0])
        g2 = goruntu(cv2.resize(img, None, fx=1.0, fy=0.5), yuk=512 * 0.5 * k).move_to([2.6, 0.0, 0])
        l1 = iki("sx = sy = 0,6", "oran korunur", YESIL, 22).next_to(g1, DOWN, buff=0.18)
        l2 = iki("sx = 1, sy = 0,5", "biçim bozulur", KIRMIZI, 22).next_to(g2, DOWN, buff=0.18)
        self.cum("Ölçekleme koordinatları bir katsayıyla çarpar: sx yatay, sy dikey.",
                 [([Write(f)], 1.2)])
        self.cum("sx ile sy eşitse en-boy oranı korunur; değilse biçim bozulur.",
                 [([FadeIn(g1), FadeIn(l1)], 1.0), ([FadeIn(g2), FadeIn(l2)], 1.0)])
        self.temizle(sure=0.5)

        # ---------- Ekran 2: kod ve çıktı (K07a) ----------
        kk = kod(KA).scale_to_fit_width(6.3).move_to(SOL)
        ad, metin = kos(KA)
        o = ad["goruntu"]
        y = ad["buyutulmus"]
        h0 = goruntu(o, yuk=2.3).move_to([1.53, 0.9, 0])
        h1 = goruntu(y, yuk=3.45).move_to([4.7, 0.9, 0])
        ct = cikti(metin, 22).move_to([3.4, -1.85, 0])
        v = satir_vurgu(kk, 5, 6)
        self.cum("cv2.resize ile fx ve fy katsayı olarak verilir.",
                 [([FadeIn(kk)], 0.8), ([Create(v)], 0.6), ([FadeIn(h0)], 0.8)])
        self.cum("Özgün 512 piksel, 1,5 katla 768 piksel olur.",
                 [([Transform(v, satir_vurgu(kk, 9, 10))], 0.7),
                  ([FadeIn(h1, shift=RIGHT * 0.3), FadeIn(ct)], 1.0)])
        self.temizle(sure=0.5)

        # ---------- Ekran 3: bilineer (K07b), tepe ----------
        kb = kod(KB).scale_to_fit_width(6.3).move_to(SOL)
        adb, mb = kos(KB)
        a = adb["a"]
        b = adb["b"]
        deger = int(b[1, 3])
        src = PikselIzgara(a, hucre=0.8, boy=24).move_to(SAG)
        vb = satir_vurgu(kb, 7, 8)
        self.cum("Büyütünce yeni piksellerin değeri nereden gelir?",
                 [([FadeIn(kb), FadeIn(src)], 0.9), ([Create(vb)], 0.6)])
        self.temizle(src, sure=0.5)

        tgt = PikselIzgara(b, hucre=0.58, boy=17).move_to([3.3, 0.3, 0])
        etk = yazi("kaynak 4x4", 20, DIM).move_to([-5.2, -1.15, 0])
        fx_, fy_ = (3 + 0.5) / 2 - 0.5, (1 + 0.5) / 2 - 0.5
        wx, wy = fx_ - 1, fy_ - 0
        g_gen = formul(r"x=\frac{x'+0{,}5}{s}-0{,}5", boy=34).move_to([-1.5, 0.15, 0])
        g_x = formul(r"x=\frac{3+0{,}5}{2}-0{,}5=" + sayi(fx_), boy=32).move_to([-1.5, -0.85, 0])
        g_y = formul(r"y=\frac{1+0{,}5}{2}-0{,}5=" + sayi(fy_), boy=32).move_to([-1.5, -1.8, 0])
        self.anlat("Ters eşleme hedef pikseli kaynakta iki hücre arasına düşürür.", bekle=0)
        self.play(src.animate.scale(0.58 / 0.8).move_to([-5.2, 0.3, 0]), FadeIn(tgt), FadeIn(etk), run_time=1.2)
        c = lambda i, j: src.hucre[i][j].get_center()
        nokta = c(0, 1) + wx * (c(0, 2) - c(0, 1)) + wy * (c(1, 1) - c(0, 1))
        dot = Dot(nokta, radius=0.09, color=TURUNCU)
        tf = tgt.pencere(1, 3, 1, 1)
        ok1 = Arrow(tgt.hucre[1][3].get_left(), nokta, buff=0.06, color=TURUNCU, stroke_width=3,
                    max_tip_length_to_length_ratio=0.06)
        self.play(Create(tf), run_time=0.5)
        self.play(GrowArrow(ok1), FadeIn(dot), FadeIn(g_gen), run_time=1.0)
        self.play(FadeIn(g_x), FadeIn(g_y), run_time=0.8)
        self.wait(0.9)

        # bilineer: dört komşu, formül
        fr = src.pencere(0, 1, 2, 2)
        toplam = VGroup(src, dot, fr)
        s_f = formul(r"I(x,y)=\sum_{i=0}^{1}\sum_{j=0}^{1} w_{ij}\, I(x_i,y_j)", boy=40)
        s_f.scale_to_fit_width(8.0).move_to([2.2, 1.8, 0])
        self.anlat("Bilineer interpolasyon en yakın dört pikselin ağırlıklı ortalamasıdır.", bekle=0)
        self.play(FadeOut(tgt), FadeOut(tf), FadeOut(ok1), FadeOut(g_gen), FadeOut(g_x), FadeOut(g_y),
                  FadeOut(etk), FadeIn(fr), run_time=0.8)
        self.play(toplam.animate.scale(1.5).move_to([-4.3, 0.15, 0]), FadeIn(s_f), run_time=1.4)
        self.wait(1.6)

        # ağırlıklar
        w = [(1 - wx) * (1 - wy), wx * (1 - wy), (1 - wx) * wy, wx * wy]
        hedef_h = [(0, 1), (0, 2), (1, 1), (1, 2)]
        cizgiler = VGroup(*[
            Line(dot.get_center(), src.hucre[i][j].get_center(), color=TURUNCU,
                 stroke_width=2 + 14 * wi) for (i, j), wi in zip(hedef_h, w)])
        w_f = formul(r"w_{ij}=" + r";\ ".join(sayi(wi) for wi in w), boy=40).move_to([2.25, 0.4, 0])
        self.anlat("Ağırlık uzaklıkla belirlenir: yakın komşu daha çok katkı verir.", bekle=0)
        self.play(Create(cizgiler), run_time=1.2)
        self.play(FadeIn(w_f), run_time=0.8)
        self.wait(1.6)

        # elle hesap
        a_ = a.astype(float)
        u = a_[0, 1] + wx * (a_[0, 2] - a_[0, 1])
        al = a_[1, 1] + wx * (a_[1, 2] - a_[1, 1])
        s = u + wy * (al - u)
        r1 = formul(sayi(a_[0, 1], 0), "+", sayi(wx), r"\cdot", "(", sayi(a_[0, 2], 0), "-", sayi(a_[0, 1], 0),
                    ")", "=", sayi(u, 1), boy=42).move_to([2.4, 1.9, 0])
        r2 = formul(sayi(a_[1, 1], 0), "+", sayi(wx), r"\cdot", "(", sayi(a_[1, 2], 0), "-", sayi(a_[1, 1], 0),
                    ")", "=", sayi(al, 1), boy=42).move_to([2.4, 0.8, 0])
        r3 = formul(sayi(u, 1), "+", sayi(wy), r"\cdot", "(", sayi(al, 1), "-", sayi(u, 1),
                    ")", "=", sayi(s, 1), boy=42).move_to([2.4, -0.35, 0])
        for r in (r1, r2, r3):
            r[0].set_color(MAVI)
            r[5].set_color(MAVI)
            r[7].set_color(MAVI)
            r[2].set_color(SARI)
            r[10].set_color(TURUNCU)
        self.anlat("Önce yatayda iki ara değer, sonra dikeyde tek sonuç hesaplanır.", bekle=0)
        self.play(FadeOut(s_f), FadeOut(w_f), FadeOut(cizgiler), run_time=0.6)
        self.play(TransformFromCopy(src.sayi[0][1], r1[0]), TransformFromCopy(src.sayi[0][2], r1[5]),
                  TransformFromCopy(src.sayi[0][1], r1[7]), run_time=0.8)
        self.play(*[FadeIn(r1[n]) for n in (1, 2, 3, 4, 6, 8, 9, 10)], run_time=0.5)
        self.play(TransformFromCopy(src.sayi[1][1], r2[0]), TransformFromCopy(src.sayi[1][2], r2[5]),
                  TransformFromCopy(src.sayi[1][1], r2[7]), run_time=0.8)
        self.play(*[FadeIn(r2[n]) for n in (1, 2, 3, 4, 6, 8, 9, 10)], run_time=0.5)
        self.wait(0.3)
        k1, k2 = kutu(r1[10], TURUNCU, 0.1), kutu(r2[10], TURUNCU, 0.1)
        self.anlat("20 ile 30 arası 22,5; 60 ile 70 arası 62,5 olur.", bekle=0)
        self.play(Create(k1), Create(k2), run_time=0.8)
        self.wait(1.6)

        ct2 = cikti(mb, 26, baslik="print(b[1, 3])").move_to([1.0, -1.8, 0])
        not_ = yazi("OpenCV tam sayı tutar", 22, TURUNCU).next_to(ct2, RIGHT, buff=0.5)
        self.anlat("Bu ikisinin arası 32,5; OpenCV tam sayı tutar ve 32 yazar.", bekle=0)
        self.play(TransformFromCopy(r1[10], r3[0]), TransformFromCopy(r2[10], r3[5]),
                  TransformFromCopy(r1[10], r3[7]), run_time=0.8)
        self.play(*[FadeIn(r3[n]) for n in (1, 2, 3, 4, 6, 8, 9, 10)], run_time=0.5)
        kz = kutu(r3[10], YESIL, 0.12)
        self.play(Create(kz), FadeIn(ct2), FadeIn(not_), run_time=0.9)
        self.wait(1.0)
        self.temizle(sure=0.6)

        # ---------- Ekran 4: parametre şeridi (K07c) ----------
        kc = kod(KC).scale_to_fit_width(6.3).move_to(SOL)
        adc, _ = kos(KC)
        im = [adc["yakin"], adc["cift"], adc["kubik"]]
        kucuk = [goruntu(m, yuk=2.0).move_to([1.2 + 2.15 * n, 0.4, 0]) for n, m in enumerate(im)]
        vc = satir_vurgu(kc, 3, 4)
        self.cum("En yakın komşu tek pikseli kopyalar: hızlı ama basamaklı.",
                 [([FadeIn(kc)], 0.8), ([Create(vc)], 0.5), ([FadeIn(kucuk[0])], 0.8)])
        self.anlat("Bilineer yumuşaktır; bikübik 4 x 4 komşu ile daha keskindir.", bekle=0)
        self.play(Transform(vc, satir_vurgu(kc, 5, 8)), FadeIn(kucuk[1]), run_time=0.8)
        self.play(Transform(vc, satir_vurgu(kc, 7, 8)), FadeIn(kucuk[2]), run_time=0.8)
        etk3 = [iki("en yakın komşu:", "basamaklı", INK, 22), iki("bilineer:", "4 komşu", INK, 22),
                iki("bikübik:", "4x4 komşu", INK, 22)]
        yer = [-3.7, 0.0, 3.7]
        buyuk_anim = []
        for n in range(3):
            buyuk_anim.append(kucuk[n].animate.scale(3.3 / 2.0).move_to([yer[n], 0.5, 0]))
            etk3[n].move_to([yer[n], -1.95, 0])
        self.play(FadeOut(kc), FadeOut(vc), *buyuk_anim, *[FadeIn(e) for e in etk3], run_time=1.3)
        self.wait(0.6)
        self.anlat("Bikübik gerçekte olmayan ayrıntıyı geri getirmez.")
        self.temizle(sure=0.5)

        # ---------- Ekran 5: küçültme (K07d) ----------
        kd = kod(KD).scale_to_fit_width(6.3).move_to(SOL)
        add, _ = kos(KD)
        gy = goruntu(add["yakin"], yuk=2.95).move_to([1.95, 0.75, 0])
        gk = goruntu(add["kucuk"], yuk=2.95).move_to([5.0, 0.75, 0])
        ey = iki("tek piksel seçer:", "desen bozulur", KIRMIZI, 20).next_to(gy, DOWN, buff=0.2)
        ek_ = iki("alanın ortalaması:", "düzgün", YESIL, 20).next_to(gk, DOWN, buff=0.2)
        vd = satir_vurgu(kd, 4, 8)
        self.cum("Küçültürken INTER_AREA bir alanın ortalamasını alır.",
                 [([FadeIn(kd)], 0.8), ([Create(vd)], 0.5), ([FadeIn(gk), FadeIn(ek_)], 0.9)])
        self.anlat("En yakın komşu küçültmede ince deseni bozar.", bekle=0)
        self.play(Transform(vd, satir_vurgu(kd, 2, 3)), FadeIn(gy), FadeIn(ey), run_time=0.9)
        self.wait(0.7)
        self.anlat("Hedef boyut (genişlik, yükseklik) sırasıyla verilir.", bekle=0)
        self.play(Transform(vd, satir_vurgu(kd, 3, 3)), run_time=0.6)
        self.wait(1.3)
        self.temizle(sure=0.5)

        n1 = sinav_notu("cv2.resize boyutu (genişlik, yükseklik) ister;\nshape (h, w) döner", 32)
        n2 = sinav_notu("etiket görüntüsünde INTER_NEAREST:\nara değer üretmez", 32)
        for n in (n1, n2):
            if n.width > 12.2:
                n.scale_to_fit_width(12.2)
        n1.move_to([0, 1.1, 0])
        n2.move_to([0, -0.9, 0])
        self.play(FadeIn(n1, shift=UP * 0.2), run_time=0.7)
        self.wait(2.4)
        self.anlat("Etiket görüntülerinde en yakın komşu kullanılır; ara değer üretmez.", bekle=0)
        self.play(FadeIn(n2, shift=UP * 0.2), run_time=0.7)
        self.wait(4.6)

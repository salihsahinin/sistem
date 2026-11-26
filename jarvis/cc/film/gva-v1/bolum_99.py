"""Deneme sahnesi: stil.py araçlarının hepsini bir kez kullanır. Filme girmez; işçiler için çalışan örnektir."""
from stil import *

KOD = '''
import cv2
img = cv2.imread("gri.png", cv2.IMREAD_GRAYSCALE)
print(img.shape, img.dtype)
blur = cv2.GaussianBlur(img, (15, 15), 0)
cv2.imshow("blur", blur)
'''


class Bolum99(Bolum):
    NO = 99
    BASLIK = "Deneme: kod, çıktı ve piksel ızgarası"
    HAFTA = "deneme"

    def govde(self):
        # 1) kod solda, gerçek çıktı sağda
        k = kod(KOD).scale_to_fit_width(6.3).move_to(SOL + UP * 0.9)
        ad, metin = kos(KOD)                      # ekrandaki kod gerçekten koştu
        c = cikti(metin).next_to(k, DOWN, buff=0.35, aligned_edge=LEFT)
        g1 = goruntu(ad["img"], yuk=2.9).move_to(SAG + LEFT * 1.6)
        g2 = goruntu(ad["blur"], yuk=2.9).move_to(SAG + RIGHT * 1.6)
        e1, e2 = etiket(g1, "img"), etiket(g2, "blur")
        self.anlat("Solda kod durur; sağda o kodun gerçek çıktısı.", bekle=0)
        self.play(FadeIn(k), run_time=0.8)
        self.wait(1.2)
        v = satir_vurgu(k, 2)
        self.play(Create(v), FadeIn(c), run_time=0.8)
        self.anlat("Vurgulu satır koşunca ekrana boyut ve veri tipi yazılır.")
        self.play(Transform(v, satir_vurgu(k, 3)), FadeIn(g1), FadeIn(e1), run_time=0.8)
        self.play(FadeIn(g2, shift=RIGHT * 0.3), FadeIn(e2), run_time=0.8)
        self.anlat("Bulanıklaştırma satırı soldaki görüntüyü sağdakine çevirir.")
        self.temizle()

        # 2) piksel ızgarası + kayan pencere + formül
        a = ornek("camera")[100:105, 200:206]
        iz = PikselIzgara(a, hucre=0.78, boy=22).move_to(SOL)
        cek = PikselIzgara(np.ones((3, 3)) / 9, hucre=0.78, ton=False, bicim="%.2f", renk=SARI)
        cek.move_to(SAG + UP * 1.0)
        p = iz.pencere(0, 0)
        ort = a[0:3, 0:3].mean()
        f = formul(r"\frac{1}{9}\sum", "=", sayi(ort, 1), boy=44).next_to(cek, DOWN, buff=0.55)
        f[2].set_color(YESIL)
        self.anlat("Izgarada her hücre bir pikseldir: zemin tonu ve içindeki sayı aynı değerdir.", bekle=0)
        self.play(LaggedStart(*[FadeIn(m) for m in iz], lag_ratio=0.01), run_time=1.2)
        self.wait(2.0)
        self.play(FadeIn(cek), Create(p), run_time=0.8)
        self.anlat("Sarı pencere çekirdektir; altındaki dokuz sayının ortalaması yeni piksel olur.", bekle=0)
        self.play(Write(f), run_time=1.0)
        self.play(p.animate.move_to(iz.pencere(1, 2)), run_time=1.0)
        self.wait(1.5)
        self.temizle()

        # 3) histogram + sınav notu + türetme
        h = histogram(ornek("camera")).move_to(SOL + DOWN * 0.6)
        n = sinav_notu("np toplaması taşar, cv2.add doyurur").move_to(SOL + UP * 2.2)
        t = Turetme(formul(r"g(x,y)=\alpha f(x,y)+\beta"), formul(r"250+10=260 \to 4\ (\mathrm{uint8})"))
        t.move_to(SAG)
        self.anlat("Histogram, sınav notu ve türetme bloğu aynı dili kullanır.", bekle=0)
        self.play(FadeIn(h), FadeIn(n), FadeIn(t), run_time=1.0)
        self.wait(2.5)

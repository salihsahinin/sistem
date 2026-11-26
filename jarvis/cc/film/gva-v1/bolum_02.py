from stil import *


def desen():
    y, x = np.mgrid[0:512, 0:512]
    return np.clip(128 + 127 * np.sin(0.9 * (x + 0.6 * y)), 0, 255).astype(np.uint8)


class Bolum2(Bolum):
    NO = 2
    BASLIK = "Çözünürlük, en-boy oranı, aliasing"
    HAFTA = "hafta 2"

    def govde(self):
        img = cv2.imread(os.path.join(VERI, "kamera.png"), cv2.IMREAD_GRAYSCALE)
        img = cv2.resize(img, (512, 512), interpolation=cv2.INTER_AREA)

        # Ekran 1: örnekleme şeridi (üç kopya aynı anda)
        n1 = ("%d" % (1280 * 720))[:3] + "{.}" + ("%d" % (1280 * 720))[3:]
        f1 = formul(r"N_{pixel}=W \times H", "=", r"1280 \times 720", "=", n1, boy=40)
        f1[4].set_color(TURUNCU)
        f1.move_to([0, 2.4, 0])
        gs = [goruntu(cv2.resize(img, (n, n), interpolation=cv2.INTER_AREA), yuk=3.8) for n in (512, 64, 16)]
        grup = Group(*gs).arrange(RIGHT, buff=0.45).move_to([0, 0.0, 0])
        ets = [etiket(g, t, boy=22, renk=MAVI) for g, t in zip(gs, ("512 x 512", "64 x 64", "16 x 16"))]
        self.anlat("Çözünürlük, genişlik çarpı yükseklik kadar örnek demektir.", bekle=0)
        self.play(FadeIn(f1), run_time=1.0)
        self.wait(1.6)
        self.anlat("Aynı görüntü 512, 64 ve 16 piksele indikçe ayrıntı kaybolur.", bekle=0)
        self.play(*[FadeIn(g) for g in gs], *[FadeIn(e) for e in ets], run_time=1.0)
        self.wait(2.2)
        self.temizle(sure=0.4)

        # Ekran 2: nicemleme şeridi
        b = ((img // 64) * 85).astype(np.uint8)
        ga, gb = goruntu(img, yuk=4.0), goruntu(b, yuk=4.0)
        Group(ga, gb).arrange(RIGHT, buff=1.0).move_to([0, 0.35, 0])
        ea = etiket(ga, "256 ton (8 bit)", boy=22, renk=MAVI)
        eb = etiket(gb, "4 ton (2 bit)", boy=22, renk=MAVI)
        self.anlat("Ton sayısı azalınca da bantlaşma (banding) başlar.", bekle=0)
        self.play(FadeIn(ga), FadeIn(ea), FadeIn(gb), FadeIn(eb), run_time=0.8)
        hedef = gb[0].get_top() + DOWN * 0.5 + LEFT * 0.6
        ok_ = Arrow(hedef + UP * 0.9 + RIGHT * 1.2, hedef, buff=0.05, color=MOR, stroke_width=6)
        et = yazi("bantlaşma", 22, MOR).next_to(ok_.get_start(), RIGHT, buff=0.1)
        self.play(GrowArrow(ok_), FadeIn(et), run_time=0.8)
        self.wait(1.4)
        self.temizle(sure=0.4)

        # Ekran 3: çözünürlük kalite değildir
        bul = cv2.GaussianBlur(img, (41, 41), 0)
        g3a, g3b = goruntu(img, yuk=4.0), goruntu(bul, yuk=4.0)
        Group(g3a, g3b).arrange(RIGHT, buff=1.0).move_to([0, 0.45, 0])
        e3a = etiket(g3a, "512 x 512", boy=22, renk=MAVI)
        e3b = etiket(g3b, "512 x 512", boy=22, renk=MAVI)
        k3 = yazi("aynı piksel, az ayrıntı", 22, KIRMIZI).next_to(e3b, DOWN, buff=0.08)
        f3 = formul(r"\frac{W}{H}=\frac{1920}{1080}=\frac{16}{9}", boy=60).move_to(ORTA)
        self.anlat("Ama yüksek çözünürlük otomatik olarak yüksek kalite değildir.", bekle=0)
        self.play(FadeIn(g3a), FadeIn(e3a), run_time=0.8)
        self.wait(1.2)
        self.anlat("Bulanık bir görüntü de 512 x 512 olabilir; piksel aynı, ayrıntı az.", bekle=0)
        self.play(FadeIn(g3b), FadeIn(e3b), FadeIn(k3), run_time=0.8)
        self.wait(1.8)
        self.anlat("Kaliteyi optik, odak, gürültü, sıkıştırma ve bit derinliği de belirler.")
        self.temizle(sure=0.4)
        self.anlat("En-boy oranı W bölü H'dir; 1920 x 1080 için 16:9.", bekle=0)
        self.play(Write(f3), run_time=1.4)
        self.wait(1.0)
        self.temizle(sure=0.4)

        # Ekran 4: aliasing
        d = desen()
        d360 = cv2.resize(d, (360, 360), interpolation=cv2.INTER_AREA)
        k = cv2.resize(d, (64, 64), interpolation=cv2.INTER_NEAREST)
        gd, gk = goruntu(d360, yuk=4.0), goruntu(k, yuk=4.0)
        Group(gd, gk).arrange(RIGHT, buff=1.4).move_to([0, 0.35, 0])
        ed = etiket(gd, "512 x 512", boy=22, renk=MAVI)
        ek = etiket(gk, "64 x 64, INTER_NEAREST", boy=22, renk=KIRMIZI)
        ya = Arrow(gd.get_right(), gk.get_left(), buff=0.12, color=SARI, stroke_width=4)
        sx = gd[0].width
        noktalar = VGroup(*[
            Dot(gd[0].get_corner(UL) + RIGHT * (i + 0.5) * sx / 8 + DOWN * (j + 0.5) * sx / 8,
                radius=0.04, color=SARI)
            for i in range(8) for j in range(8)])
        f4 = formul(r"f_s \ge 2 f_{max}", boy=60).move_to([0, 0.6, 0])
        n4 = yazi("Nyquist–Shannon", 28, TURUNCU, kalin=True).next_to(f4, DOWN, buff=0.5)
        self.anlat("Yetersiz örnekleme, ince desenleri yanlış desenlere çevirir: aliasing.", bekle=0)
        self.play(FadeIn(gd), FadeIn(ed), run_time=0.8)
        self.play(FadeIn(noktalar, lag_ratio=0.02), run_time=1.0)
        self.play(GrowArrow(ya), FadeIn(gk, shift=RIGHT * 0.3), FadeIn(ek), run_time=1.0)
        self.wait(0.6)
        self.anlat("Belirtileri basamaklı kenarlar ve moiré desenleridir.")
        self.temizle(sure=0.4)
        self.anlat("Örnekleme frekansı en yüksek frekansın en az iki katı olmalıdır.", bekle=0)
        self.play(Write(f4), FadeIn(n4), run_time=1.2)
        self.wait(2.0)

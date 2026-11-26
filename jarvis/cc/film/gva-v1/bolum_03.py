from stil import *

K03 = '''
import cv2
goruntu = cv2.imread("ornek.jpg")
print("Veri tipi:", goruntu.dtype)
print("Dizi boyutu:", goruntu.shape)
print("Bellek (bayt):", goruntu.nbytes)
print("Bellek (MiB):",
      goruntu.nbytes / (1024 ** 2))
'''


def binlik(n):
    return f"{n:,}".replace(",", r"\,")


class Bolum3(Bolum):
    NO = 3
    BASLIK = "Renk: gri, RGB, HSV, kanal, bellek"
    HAFTA = "hafta 2"

    def govde(self):
        self.ekran1()
        self.temizle()
        self.ekran2()
        self.temizle()
        self.ekran3()
        self.temizle()
        self.ekran4()
        self.ekran5()

    # ---------- ekran 1: kanal ayrışımı ----------
    def ekran1(self):
        renkli = cv2.imread(os.path.join(VERI, "goruntu.jpg"))
        gri = cv2.cvtColor(renkli, cv2.COLOR_BGR2GRAY)
        yk = 3.9
        merkez = ORTA + DOWN * 0.2
        g_gri = goruntu(gri, yuk=yk).move_to(merkez)
        g_ren = goruntu(renkli, yuk=yk).move_to(merkez)
        e_gri = etiket(g_gri, "gri: tek kanal")
        e_ren = etiket(g_ren, "renkli: üç kanal")

        self.anlat("Gri görüntü tek kanaldır: her pikselde tek parlaklık değeri.", bekle=0)
        self.play(FadeIn(g_gri), FadeIn(e_gri), run_time=0.8)
        self.wait(1.2)

        self.anlat("Renkli görüntüde her piksel üç sayı taşır: kırmızı, yeşil, mavi.", bekle=0)
        self.play(FadeOut(g_gri), FadeOut(e_gri), FadeIn(g_ren), FadeIn(e_ren), run_time=1.0)
        f1 = formul(r"I(x,y)=[R,G,B]", boy=40).move_to([-3.4, 2.3, 0])
        self.play(FadeIn(f1), run_time=0.8)
        self.wait(0.6)

        n = 256 ** 3
        f2 = formul(r"256^3=" + binlik(n), boy=40).move_to([3.4, 2.3, 0])
        f2[0].set_color(TURUNCU)
        self.anlat("Her kanal 0-255 arasındadır; toplam 16,7 milyon renk yapar.", bekle=0)
        self.play(Write(f2), run_time=1.2)
        self.play(Create(kutu(f2, TURUNCU, 0.12)), run_time=0.6)
        self.wait(1.0)

        self.anlat("Üç kanal ayrılınca her biri kendi başına gri bir görüntüdür.", bekle=0)
        yk2 = 2.9
        y0 = -0.1
        yeni_orj = goruntu(renkli, yuk=yk2).move_to([-4.95, y0, 0])
        self.play(Transform(g_ren, yeni_orj), FadeOut(e_ren), run_time=1.0)
        e_o = yazi("renkli", 20, DIM).next_to(yeni_orj, DOWN, buff=0.16)
        self.play(FadeIn(e_o), run_time=0.4)
        renkler = [KIRMIZI, YESIL, MAVI]
        adlar = ["R kanalı", "G kanalı", "B kanalı"]
        idx = [2, 1, 0]   # OpenCV sırası BGR
        xs = [-1.65, 1.65, 4.95]
        kopyalar, kanallar, etik = [], [], []
        for r, a, i, x in zip(renkler, adlar, idx, xs):
            k = goruntu(renkli, yuk=yk2).move_to([-4.95, y0, 0])
            kopyalar.append(k)
            c = goruntu(renkli[:, :, i], yuk=yk2).move_to([x, y0, 0])
            c[1].set_color(r).set_stroke(width=5)
            kanallar.append(c)
            etik.append(yazi(a, 20, r).next_to(c, DOWN, buff=0.16))
        self.add(*kopyalar)
        self.play(*[ReplacementTransform(k, c) for k, c in zip(kopyalar, kanallar)], run_time=1.6)
        self.play(*[FadeIn(e) for e in etik], run_time=0.6)
        self.wait(1.0)

    # ---------- ekran 2: RGB küpü ----------
    def ekran2(self):
        self.anlat("RGB bir küp gibi düşünülür: köşelerde siyah, beyaz ve ana renkler.", bekle=0)
        s = 3.3
        d = np.array([1.7, 1.2, 0.0])
        o = np.array([-2.6, -1.95, 0.0])

        def nokta(r, g, b):
            return o + np.array([r * s, g * s, 0.0]) + b * d

        kose = {}
        for r in (0, 1):
            for g in (0, 1):
                for b in (0, 1):
                    kose[(r, g, b)] = nokta(r, g, b)
        kenar = VGroup()
        for a in kose:
            for b in kose:
                if sum(abs(np.array(a) - np.array(b))) == 1 and a < b:
                    arka = a[2] == 1 and b[2] == 1
                    kenar.add(DashedLine(kose[a], kose[b], color=CIZGI, stroke_width=2.5) if False
                              else Line(kose[a], kose[b], color=CIZGI if not arka else "#4A5663", stroke_width=2.5))
        self.play(Create(kenar), run_time=1.4)

        def renk(k):
            return rgb_to_color([float(v) for v in k])

        daireler = VGroup(*[Dot(p, radius=0.13, color=renk(k)) for k, p in kose.items()])
        daireler.set_stroke(color=INK, width=1.5)
        self.play(LaggedStart(*[FadeIn(dd, scale=0.5) for dd in daireler], lag_ratio=0.12), run_time=1.4)

        etk = [
            ((0, 0, 0), "(0, 0, 0) siyah", LEFT),
            ((1, 1, 1), "(255, 255, 255) beyaz", RIGHT),
            ((1, 0, 0), "(255, 0, 0) kırmızı", DOWN),
            ((0, 1, 0), "(0, 255, 0) yeşil", LEFT),
            ((0, 0, 1), "(0, 0, 255) mavi", DOWN),
        ]
        renkler = {(0, 0, 0): INK, (1, 1, 1): INK, (1, 0, 0): KIRMIZI, (0, 1, 0): YESIL, (0, 0, 1): MAVI}
        yaz = VGroup()
        for k, t, yon in etk:
            y = yazi(t, 20, renkler[k]).next_to(kose[k], yon, buff=0.22)
            yaz.add(y)
        self.play(LaggedStart(*[FadeIn(y) for y in yaz], lag_ratio=0.3), run_time=1.6)
        # eksen okları
        self.wait(1.2)
        # küp sağa kaysın, sol tarafa not
        self.anlat("RGB'de renk ile parlaklık ayrışmaz; bu, renk analizini zorlaştırır.", bekle=0)
        not1 = yazi("renk ve parlaklık iç içe", 22, KIRMIZI, kalin=True).move_to([4.2, 0.15, 0.0])
        self.play(FadeIn(not1, shift=LEFT * 0.2), run_time=0.8)
        self.wait(1.3)

    # ---------- ekran 3: HSV ----------
    def ekran3(self):
        self.anlat("HSV rengi üç sezgisel parçaya ayırır: ton, doygunluk, değer.", bekle=0)
        R = 1.8
        cx = np.array([-4.0, 0.7, 0.0])
        N = 600
        yy, xx = np.mgrid[0:N, 0:N]
        dx, dy = (xx - N / 2 + 0.5) / (N / 2), -(yy - N / 2 + 0.5) / (N / 2)
        rr = np.hypot(dx, dy)
        aci = (np.degrees(np.arctan2(dy, dx)) % 360) / 2
        hsv = np.stack([aci, np.full_like(aci, 255), np.full_like(aci, 255)], -1).astype(np.uint8)
        bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        bgr[(rr > 1.0) | (rr < 0.5)] = (24, 20, 16)
        halka = goruntu(bgr, yuk=2 * R, cerceve=False).move_to(cx)
        e_h = yazi("ton (hue)", 22, INK, kalin=True).next_to(halka, DOWN, buff=0.22)

        yuk, gen = 3.4, 1.0
        sat = np.zeros((256, 20, 3), np.uint8)
        val = np.zeros((256, 20, 3), np.uint8)
        for r in range(256):
            v = 255 - r
            sat[r, :] = cv2.cvtColor(np.uint8([[[15, v, 255]]]), cv2.COLOR_HSV2BGR)[0, 0]
            val[r, :] = cv2.cvtColor(np.uint8([[[15, 255, v]]]), cv2.COLOR_HSV2BGR)[0, 0]
        g_s = goruntu(sat, yuk=yuk).move_to([-0.4, 0.7, 0])
        g_v = goruntu(val, yuk=yuk).move_to([3.5, 0.7, 0])
        g_s[0].stretch_to_fit_width(gen)
        g_s[1].stretch_to_fit_width(gen)
        g_v[0].stretch_to_fit_width(gen)
        g_v[1].stretch_to_fit_width(gen)
        g_s.move_to([-0.4, 0.7, 0])
        g_v.move_to([3.5, 0.7, 0])
        e_s = yazi("doygunluk (saturation)", 22, INK, kalin=True).next_to(g_s, DOWN, buff=0.22)
        e_v = yazi("değer (value)", 22, INK, kalin=True).next_to(g_v, DOWN, buff=0.22)

        self.play(FadeIn(halka), FadeIn(e_h), run_time=1.0)
        self.play(FadeIn(g_s), FadeIn(e_s), FadeIn(g_v), FadeIn(e_v), run_time=1.0)
        f = formul(r"H \in [0^\circ, 360^\circ)", boy=36).move_to([-3.4, -1.9, 0])
        f.set_color(MOR)
        # sol alta formül, çemberle çakışmasın
        e_h.shift(UP * 0.0)
        f.next_to(e_h, DOWN, buff=0.18)
        self.play(Write(f), run_time=1.0)
        self.wait(0.7)

        # ton: 1 ve 359 derece komşu
        self.anlat("Ton rengin türüdür ve dairesel bir açıdır: 1° ile 359° komşudur.", bekle=0)
        p1 = cx + (R - 0.45) * np.array([math.cos(math.radians(1)), math.sin(math.radians(1)), 0])
        p2 = cx + (R - 0.45) * np.array([math.cos(math.radians(359)), math.sin(math.radians(359)), 0])
        d1 = Dot(p1, radius=0.11, color=INK).set_stroke(BG, 2)
        d2 = Dot(p2, radius=0.11, color=INK).set_stroke(BG, 2)
        l1 = yazi("1°", 22, TURUNCU, kalin=True).move_to(cx + np.array([R + 0.55, 0.38, 0]))
        l2 = yazi("359°", 22, TURUNCU, kalin=True).move_to(cx + np.array([R + 0.6, -0.38, 0]))
        c1 = Line(p1, l1.get_left() + LEFT * 0.04, color=TURUNCU, stroke_width=2)
        c2 = Line(p2, l2.get_left() + LEFT * 0.04, color=TURUNCU, stroke_width=2)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.6)
        self.play(Create(c1), Create(c2), FadeIn(l1), FadeIn(l2), run_time=0.8)
        self.wait(1.4)

        # doygunluk
        self.anlat("Doygunluk canlılıktır; çok düşükse ton anlamsızlaşır.", bekle=0)
        alt = Rectangle(width=gen + 0.3, height=0.9, stroke_color=SARI, stroke_width=3)
        alt.move_to(g_s[0].get_bottom() + UP * 0.45 + 0 * RIGHT)
        self.play(Create(alt), run_time=0.8)
        nt = yazi("gri", 22, SARI, kalin=True).next_to(alt, RIGHT, buff=0.15)
        nt.shift(LEFT * 0.0)
        self.play(FadeIn(nt), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(alt), FadeOut(nt), run_time=0.5)

        # değer
        self.anlat("Değer parlaklık göstergesidir; ışıktan tam bağımsız değildir.", bekle=0)
        ust = Rectangle(width=gen + 0.3, height=0.9, stroke_color=SARI, stroke_width=3)
        ust.move_to(g_v[0].get_top() + DOWN * 0.45)
        nv = yazi("parlak", 22, SARI, kalin=True).next_to(ust, RIGHT, buff=0.15)
        self.play(Create(ust), FadeIn(nv), run_time=0.8)
        self.wait(1.2)

    # ---------- ekran 4: tensör ve bellek ----------
    def ekran4(self):
        self.anlat("Bir görüntü H x W x C boyutlu bir tensördür.", bekle=0)
        f = formul(r"H \times W \times C", boy=56).move_to([0, 2.1, 0])
        self.play(Write(f), run_time=1.0)
        a1 = yazi("RGB: 1920 x 1080 x 3", 30, INK).move_to([-3.3, 0.95, 0])
        a2 = yazi("gri: 1920 x 1080 (2B dizi)", 30, INK).move_to([3.3, 0.95, 0])
        a1.set_color(MAVI)
        a2.set_color(DIM)
        self.play(FadeIn(a1, shift=UP * 0.15), run_time=0.7)
        self.play(FadeIn(a2, shift=UP * 0.15), run_time=0.7)
        self.wait(1.0)

        n = 1920 * 1080 * 3
        mib = n / 1024 ** 2
        self.anlat("8 bitlik RGB görüntünün belleği W çarpı H çarpı 3 bayttır.", bekle=0)
        h1 = formul(r"1920 \times 1080 \times 3 = " + binlik(n) + r" \ \text{bayt}", boy=46)
        h1.move_to([0, -0.25, 0])
        self.play(Write(h1), run_time=1.4)
        self.wait(1.0)
        self.anlat("1920 x 1080 x 3, 6.220.800 bayt eder: yaklaşık 5,93 MiB.", bekle=0)
        h2 = formul(binlik(n) + r" / 1024^2 \approx " + sayi(mib, 2) + r" \ \text{MiB}", boy=46)
        h2.move_to([0, -1.45, 0])
        self.play(Write(h2), run_time=1.4)
        self.play(Create(kutu(h2, TURUNCU, 0.2)), run_time=0.7)
        self.wait(1.3)

    # ---------- ekran 5: kod ve çıktı ----------
    def ekran5(self):
        ad, metin = kos(K03)
        n = ad["goruntu"].nbytes
        k = kod(K03).scale_to_fit_width(6.3).move_to(SOL + UP * 0.2)
        c = cikti(metin, boy=26).scale_to_fit_width(6.0).move_to(SAG + UP * 0.8 + LEFT * 0.0)
        satirlar = c[1]
        zemin = c[0]
        baslik = c[2]
        satirlar_ek = list(satirlar)
        self.anlat("Kodda bu sayıyı nbytes verir; 512 x 512 görüntü 786.432 bayttır.", bekle=0)
        tut = set(self.sabit.get_family()) | set(self._alt.get_family())
        git = [m for m in self.mobjects if m not in tut and not (set(m.get_family()) & tut)]
        self.play(*[FadeOut(m) for m in git], FadeIn(k), FadeIn(zemin), FadeIn(baslik), run_time=0.9)
        for s in satirlar_ek:
            s.set_opacity(0)
        self.add(*satirlar_ek)
        self.wait(0.6)
        v = satir_vurgu(k, 2)
        self.play(Create(v), run_time=0.5)
        self.play(satirlar_ek[0].animate.set_opacity(1), run_time=0.4)
        self.play(Transform(v, satir_vurgu(k, 3)), run_time=0.5)
        self.play(satirlar_ek[1].animate.set_opacity(1), run_time=0.4)
        self.play(Transform(v, satir_vurgu(k, 4)), run_time=0.5)
        self.play(satirlar_ek[2].animate.set_opacity(1), run_time=0.4)
        self.wait(0.6)
        self.play(Transform(v, satir_vurgu(k, 5, 6)), run_time=0.5)
        self.play(satirlar_ek[3].animate.set_opacity(1), run_time=0.4)
        self.wait(0.6)
        h = formul(r"512 \times 512 \times 3 = " + str(512 * 512 * 3), boy=36)
        h.set_color(TURUNCU)
        h.next_to(zemin, DOWN, buff=0.5)
        self.play(FadeIn(h, shift=UP * 0.15), run_time=0.8)
        self.wait(1.6)

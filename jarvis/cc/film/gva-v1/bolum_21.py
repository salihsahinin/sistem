from stil import *

K21A = '''
from skimage.feature import (
    local_binary_pattern)
gri = cv2.imread("tugla.png",
                 cv2.IMREAD_GRAYSCALE)
P = 8
R = 1
lbp = local_binary_pattern(
    gri,
    P=P,
    R=R,
    method="uniform"
)
'''

K21B = '''
# girdi: lbp (K21a sonucu)
hist, sinirlar = np.histogram(
    lbp.ravel(),
    bins=256,
    range=(0, 256),
    density=True
)
print("Öznitelik sayısı:", len(hist))
print("Dolu kutu:", (hist > 0).sum())
'''

M = np.array([[6, 5, 2], [7, 6, 1], [9, 8, 7]])
# p = 0 sağ komşu, saat yönünün tersine: sağ, sağ üst, üst, sol üst, sol, sol alt, alt, sağ alt
SIRA = [(1, 2), (0, 2), (0, 1), (0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]


def kod_sigdir(k, gen=6.1, yuk=5.0):
    k.scale_to_fit_width(gen)
    if k.height > yuk:
        k.scale_to_fit_height(yuk)
    return k


class Bolum21(Bolum):
    NO = 21
    BASLIK = "Yerel ikili örüntü: LBP"
    HAFTA = "hafta 7"

    def govde(self):
        self.ekran1()
        self.ekran2()
        self.ekran3()
        self.ekran4()

    # ---------- 21.1 3x3 komşulukta LBP kodu ----------
    def ekran1(self):
        h = 1.4
        gc = int(M[1, 1])
        komsu = [int(M[i, j]) for i, j in SIRA]
        bitler = [1 if g >= gc else 0 for g in komsu]
        kod_degeri = int(sum(b * 2 ** p for p, b in enumerate(bitler)))

        iz = PikselIzgara(M, hucre=h, boy=40, ton=False, renk=MAVI).move_to([-4.3, 0.25, 0])
        merkez = iz.pencere(1, 1, 1, 1, TURUNCU)
        bg = PikselIzgara(np.zeros((3, 3)), hucre=h, ton=False)
        kareler = VGroup(*[k for r in bg.hucre for k in r]).move_to([4.3, 0.25, 0])
        bit_kare = [[kareler[i * 3 + j] for j in range(3)] for i in range(3)]
        gc_et = formul(r"g_c", boy=36, renk=TURUNCU).move_to(bit_kare[1][1])
        e1 = etiket(iz, "girdi komşuluğu", boy=22)
        e2 = etiket(kareler, "bitler", boy=22)

        self.anlat("LBP (local binary pattern), her komşuyu merkez pikselle karşılaştırır.", bekle=0)
        self.play(FadeIn(iz), FadeIn(kareler), FadeIn(e1), FadeIn(e2), run_time=0.8)
        self.play(Create(merkez), FadeIn(gc_et), run_time=0.6)

        cerceve = None
        kar = None
        self.bit_m = []
        for p, ((i, j), g, b) in enumerate(zip(SIRA, komsu, bitler)):
            if p == 3:
                self.anlat("Komşu merkezden büyük ya da eşitse 1, küçükse 0 yazılır.", bekle=0)
            renk_b = YESIL if b else DIM
            yeni_kar = formul(str(g), r"\ge", str(gc), r"\Rightarrow", str(b), boy=52)
            yeni_kar[4].set_color(renk_b)
            yeni_kar[0].set_color(SARI)
            yeni_kar.move_to([0, 0.25, 0])
            yeni_cer = iz.pencere(i, j, 1, 1, SARI)
            anim = [iz.hucre[i][j].animate.set_fill(SARI, opacity=0.35)]
            if p > 0:
                pi, pj = SIRA[p - 1]
                anim.append(iz.hucre[pi][pj].animate.set_fill(PANEL, opacity=1))
            if cerceve is None:
                anim += [Create(yeni_cer), FadeIn(yeni_kar)]
                cerceve, kar = yeni_cer, yeni_kar
            else:
                anim += [Transform(cerceve, yeni_cer), Transform(kar, yeni_kar)]
            self.play(*anim, run_time=0.6)
            bt = Text(str(b), font=MONO, font_size=44, color=renk_b).move_to(bit_kare[i][j])
            ag = formul(r"2^{%d}" % p, boy=26, renk=SARI)
            ag.move_to(bit_kare[i][j].get_corner(DR) + np.array([-0.27, 0.22, 0]))
            bt.shift(UL * 0.08)
            self.play(TransformFromCopy(kar[4], bt), FadeIn(ag), run_time=0.6)
            self.bit_m.append(VGroup(bt, ag))
        self.play(FadeOut(cerceve), FadeOut(kar),
                  iz.hucre[SIRA[-1][0]][SIRA[-1][1]].animate.set_fill(PANEL, opacity=1), run_time=0.6)

        # iki örnek karşılaştırmayı yeniden göster
        self.anlat("Merkez 6: sağdaki 1 küçük, 0; sol üstteki 6 eşit, 1.", bekle=0)
        r1 = iz.pencere(1, 2, 1, 1, KIRMIZI)
        r1b = SurroundingRectangle(bit_kare[1][2], color=KIRMIZI, buff=0, stroke_width=4)
        self.play(Create(r1), Create(r1b), run_time=0.6)
        self.wait(1.2)
        r2 = iz.pencere(0, 0, 1, 1, YESIL)
        r2b = SurroundingRectangle(bit_kare[0][0], color=YESIL, buff=0, stroke_width=4)
        self.play(Create(r2), Create(r2b), run_time=0.6)
        self.wait(1.4)
        self.temizle()

        # türetme
        acilim = "+".join(r"%d\cdot %d" % (b, 2 ** p) for p, b in enumerate(bitler))
        t = Turetme(
            formul(r"s(g_p - g_c) = 1 \text{ if } g_p \ge g_c,\ 0 \text{ else}", boy=40),
            formul(r"\text{LBP}_{P,R} = \sum_{p=0}^{P-1} s(g_p - g_c)\, 2^p", boy=40),
            formul(r"=" + acilim, boy=40),
            formul(r"=", r"%d" % kod_degeri, boy=48),
        )
        t.satir[3][1].set_color(YESIL)
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        if t.height > 4.4:
            t.scale_to_fit_height(4.4)
        t.move_to([0, 0.6, 0])
        self.anlat("Sekiz bit, 2'nin kuvvetleriyle tartılıp toplanır.", bekle=0)
        self.play(FadeIn(t.cubuk), FadeIn(t.etiket), run_time=0.6)
        self.play(Write(t.satir[0]), run_time=1.0)
        self.play(Write(t.satir[1]), run_time=1.0)
        self.wait(0.6)
        self.anlat("Bu komşulukta kod 8 + 16 + 32 + 64 + 128 = 248.", bekle=0)
        self.play(Write(t.satir[2]), run_time=1.2)
        self.play(Write(t.satir[3]), run_time=0.8)
        sk = kutu(t.satir[3], renk=YESIL)
        self.play(Create(sk), run_time=0.6)
        self.wait(1.0)
        self.anlat("P = 8 olunca kod 0 ile 255 arasında bir tamsayıdır.")
        n = sinav_notu("başlangıç komşusu ve yön tanıma bağlı: soruda verileni kullan")
        if n.width > 12.4:
            n.scale_to_fit_width(12.4)
        n.move_to([0, -2.12, 0])
        self.anlat("Sınavda başlangıç komşusu ve dönüş yönü verilir; ona uyun.", bekle=0)
        self.play(FadeIn(n), run_time=0.6)
        self.wait(3.4)
        self.temizle()

    # ---------- 21.2 P ve R ----------
    def ekran2(self):
        c = np.array([0, 0.15, 0])
        r1, r2 = 1.1, 2.2
        d1 = Circle(radius=r1, color=CIZGI, stroke_width=2).move_to(c)
        d2 = Circle(radius=r2, color=CIZGI, stroke_width=2).move_to(c)
        gc = Dot(c, radius=0.11, color=TURUNCU)
        n1 = [Dot(c + r1 * np.array([np.cos(2 * np.pi * k / 8), np.sin(2 * np.pi * k / 8), 0]),
                  radius=0.09, color=SARI) for k in range(8)]
        n2 = [Dot(c + r2 * np.array([np.cos(2 * np.pi * k / 16), np.sin(2 * np.pi * k / 16), 0]),
                  radius=0.09, color=MAVI) for k in range(16)]
        rl1 = DashedLine(c, c + RIGHT * r1, color=SARI, stroke_width=2)
        rl2 = DashedLine(c, c + LEFT * r2, color=MAVI, stroke_width=2)
        et1 = formul(r"P = 8,\ R = 1", boy=40, renk=SARI).move_to([-4.6, 1.2, 0])
        et2 = formul(r"P = 16,\ R = 2", boy=40, renk=MAVI).move_to([4.6, 1.2, 0])
        a1 = yazi("komşu sayısı P", 24, DIM).next_to(et1, DOWN, buff=0.3)
        a2 = yazi("merkeze uzaklık R", 24, DIM).next_to(et2, DOWN, buff=0.3)
        self.anlat("P komşu sayısı, R komşuların merkeze uzaklığıdır.", bekle=0)
        self.play(FadeIn(gc), Create(d1), Create(rl1), FadeIn(et1), FadeIn(a1), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in n1], lag_ratio=0.25), run_time=1.4)
        self.play(Create(d2), Create(rl2), FadeIn(et2), FadeIn(a2), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in n2], lag_ratio=0.2), run_time=1.6)
        self.anlat("P = 8, R = 1 yaygın başlangıçtır; P artınca histogram da büyür.", bekle=0)
        h1 = formul(r"2^8 = 256", boy=40, renk=SARI).next_to(a1, DOWN, buff=0.45)
        h2 = formul(r"2^{16} = 65536", boy=40, renk=MAVI).next_to(a2, DOWN, buff=0.45)
        self.play(FadeIn(h1), FadeIn(h2), run_time=0.8)
        self.wait(2.8)
        self.temizle()

    # ---------- 21.3 kod satır satır ----------
    def ekran3(self):
        ad, _ = kos(K21A)
        gri, lbp = ad["gri"], ad["lbp"]
        k = kod_sigdir(kod(K21A, boy=20)).move_to(SOL)
        g1 = goruntu(gri, yuk=2.95).move_to([1.9, 0.35, 0])
        g2 = goruntu(lbp, yuk=2.95).move_to([5.0, 0.35, 0])
        e1 = etiket(g1, "gri (tuğla)", boy=22, renk=MAVI)
        e2 = etiket(g2, "lbp (kod görüntüsü)", boy=22, renk=YESIL)

        self.anlat("local_binary_pattern her piksele bir LBP kodu yazar.", bekle=0)
        self.play(FadeIn(k), run_time=0.8)
        v = satir_vurgu(k, 0, 1)
        self.play(Create(v), run_time=0.6)
        self.play(Transform(v, satir_vurgu(k, 2, 3)), FadeIn(g1), FadeIn(e1), run_time=0.8)
        self.wait(0.6)
        self.play(Transform(v, satir_vurgu(k, 4, 5)), run_time=0.6)
        self.anlat("method='uniform', az bit geçişi olan örüntüleri ayrı tutar.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 10)), run_time=0.6)
        self.wait(2.6)
        self.anlat("Sonuç bir kod görüntüsüdür; doku desenini taşır.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 6, 11)), run_time=0.6)
        self.play(TransformFromCopy(g1, g2), FadeIn(e2), run_time=1.2)
        self.wait(1.4)
        self.temizle()

        ad2, metin = kos(K21B, lbp=lbp)
        hist = ad2["hist"]
        k2 = kod_sigdir(kod(K21B, boy=20), yuk=4.6).move_to(SOL)
        c = cikti(metin, boy=22).move_to([3.45, 2.05, 0])
        dolu = np.flatnonzero(hist > 0)
        hm = float(hist[dolu].max())
        cub = VGroup()
        taban = Line([1.0, -1.0, 0], [5.9, -1.0, 0], color=CIZGI, stroke_width=2)
        bw = 4.9 / len(dolu)
        for n, idx in enumerate(dolu):
            x = 1.0 + (n + 0.5) * bw
            r = Rectangle(width=bw * 0.72, height=max(2.0 * hist[idx] / hm, 0.03), stroke_width=0,
                          fill_color=MOR, fill_opacity=0.9).move_to([x, -1.0, 0], aligned_edge=DOWN)
            t = Text(str(int(idx)), font=MONO, font_size=18, color=DIM).next_to([x, -1.0, 0], DOWN, buff=0.1)
            cub.add(VGroup(r, t))
        hb = yazi("dolu kutular (kod 0..%d)" % int(dolu.max()), 20, MOR).next_to(taban, DOWN, buff=0.45)
        hgrup = VGroup(taban, cub, hb)

        self.anlat("Doku tanımlayıcısı bu kodların histogramıdır.", bekle=0)
        self.play(FadeIn(k2), run_time=0.8)
        v = satir_vurgu(k2, 1, 6)
        self.play(Create(v), run_time=0.6)
        self.wait(1.0)
        self.anlat("lbp.ravel diziyi düzleştirir; bins=256, range=(0, 256) kutuları kurar.", bekle=0)
        self.play(Transform(v, satir_vurgu(k2, 2, 4)), run_time=0.6)
        self.wait(3.2)
        self.anlat("density=True histogramı olasılık yoğunluğu olarak normalize eder.", bekle=0)
        self.play(Transform(v, satir_vurgu(k2, 5)), run_time=0.6)
        self.wait(3.0)
        self.anlat("Uniform yöntemde kod sayısı az olduğundan kutuların çoğu boş kalır.", bekle=0)
        self.play(Transform(v, satir_vurgu(k2, 7, 8)), FadeIn(c), run_time=0.8)
        self.play(FadeIn(taban), LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in cub], lag_ratio=0.15),
                  FadeIn(hb), run_time=1.4)
        self.wait(1.8)
        n = sinav_notu("uniform için 256 kutu ideal değil", boy=22)
        if n.width > 6.0:
            n.scale_to_fit_width(6.0)
        n.move_to([3.45, -2.15, 0])
        self.anlat("Kutu sayısı P ve method ile uyumlu seçilmelidir.", bekle=0)
        self.play(FadeIn(n), run_time=0.6)
        self.wait(3.2)
        self.temizle()

    # ---------- 21.4 GLCM ile LBP ----------
    def ekran4(self):
        satirlar = [("GLCM", "gri seviye çiftlerini sayar"), ("LBP", "yerel örüntüyü bit olarak kodlar")]
        bas = VGroup(yazi("yöntem", 30, DIM, True), yazi("ne yapar", 30, DIM, True))
        hucreler = [VGroup(yazi(a, 42, TURUNCU, True), yazi(b, 42, INK)) for a, b in satirlar]
        x0, x1 = -4.7, -2.4
        ys = [1.95, 0.5, -1.2]
        for g, y in zip([bas] + hucreler, ys):
            g[0].move_to([x0, y, 0])
            g[1].move_to([x1, y, 0], aligned_edge=LEFT)
        cizgi = Line([-6.2, 1.3, 0], [6.2, 1.3, 0], color=CIZGI, stroke_width=2)
        ara = Line([-6.2, -0.35, 0], [6.2, -0.35, 0], color=CIZGI, stroke_width=1)
        self.anlat("GLCM çift sayar, LBP yerel örüntüyü kodlar.", bekle=0)
        self.play(FadeIn(bas), Create(cizgi), run_time=0.6)
        self.play(FadeIn(hucreler[0], shift=RIGHT * 0.2), run_time=0.8)
        self.play(Create(ara), FadeIn(hucreler[1], shift=RIGHT * 0.2), run_time=0.8)
        self.wait(0.8)
        self.anlat("İkisi de doku özniteliğidir ve birlikte kullanılabilir.", bekle=0)
        b = kutu(VGroup(*hucreler), renk=TURUNCU, pay=0.3)
        self.play(Create(b), run_time=0.8)
        self.wait(2.6)

from stil import *

K17A = '''
for ad in ["tugla.png", "cim.png"]:
    gri = cv2.imread(ad,
                     cv2.IMREAD_GRAYSCALE)
    x = [gri.mean(), gri.std()]
    print(ad, np.round(x, 1))
'''

GIRDI = np.array([[100, 120, 110], [90, 130, 140], [100, 110, 90]])


def okuma(metin):
    return max(1.8, len(metin.replace("\n", " ")) / 19.0)


class Bolum17(Bolum):
    NO = 17
    BASLIK = "Öznitelik çıkarımı"
    HAFTA = "hafta 7"

    def cumle(self, metin, *adimlar, son=0.3):
        """Cümleyi verir; adımları (animasyon listesi, run_time) cümle okunurken oynatır."""
        t = okuma(metin)
        self.anlat(metin, bekle=0)
        harcanan = 0.0
        for anim, rt in adimlar:
            self.play(*anim, run_time=rt)
            harcanan += rt
        self.wait(max(son, t - harcanan))

    def govde(self):
        tugla = cv2.imread(os.path.join(VERI, "tugla.png"), cv2.IMREAD_GRAYSCALE)
        cim = cv2.imread(os.path.join(VERI, "cim.png"), cv2.IMREAD_GRAYSCALE)

        # ---------- 17.1 görüntüden vektöre ----------
        g = goruntu(tugla, yuk=3.0)
        k1m = VGroup(yazi("öznitelik çıkarımı", 22, SARI, kalin=True),
                     yazi("(feature extraction)", 18, DIM)).arrange(DOWN, buff=0.12)
        k1 = VGroup(RoundedRectangle(width=2.75, height=1.7, corner_radius=0.12, color=SARI,
                                     stroke_width=2.5), k1m)
        vek = formul(r"x = [\mu,\ \sigma]", boy=44, renk=YESIL)
        vek_e = VGroup(yazi("öznitelik vektörü", 18, DIM), yazi("(feature vector)", 16, DIM)).arrange(
            DOWN, buff=0.08)
        k2m = VGroup(yazi("sınıflandırma", 22, TURUNCU, kalin=True),
                     yazi("sağlam / kusurlu", 18, INK)).arrange(DOWN, buff=0.14)
        k2 = VGroup(RoundedRectangle(width=2.5, height=1.7, corner_radius=0.12, color=TURUNCU,
                                     stroke_width=2.5), k2m)
        akis = Group(g, k1, vek, k2).arrange(RIGHT, buff=1.05)
        sigdir(akis, gen=12.8, yuk=3.4)
        vek_e.next_to(vek, DOWN, buff=0.3)
        o1, o2, o3 = ok(g, k1), ok(k1, vek), ok(vek, k2)
        ge = etiket(g, "tugla.png", boy=18)

        m1 = "Öznitelik çıkarımı (feature extraction), görüntüyü anlamlı sayılarla temsil etmektir."
        self.cumle(m1, ([FadeIn(g), FadeIn(ge)], 0.7), ([GrowArrow(o1), FadeIn(k1)], 0.8),
                   ([GrowArrow(o2), FadeIn(vek, shift=RIGHT * 0.2), FadeIn(vek_e)], 0.9))
        m2 = "Bu sayılar bir vektörde toplanır; sınıflandırıcı kararı bu vektörden verir."
        self.cumle(m2, ([Indicate(vek, color=YESIL, scale_factor=1.12)], 0.8),
                   ([GrowArrow(o3), FadeIn(k2)], 0.8))
        m3 = "Öznitelik çıkarmak doğru sınıflandırmayı tek başına garanti etmez."
        soru = yazi("garanti değil", 20, KIRMIZI, kalin=True).next_to(k2, DOWN, buff=0.3)
        self.cumle(m3, ([o3.animate.set_color(KIRMIZI), FadeIn(soru)], 0.7), son=0.6)
        self.temizle()

        # ---------- 17.2 ortalama ve standart sapma (elle hesap) ----------
        iz = PikselIzgara(GIRDI, hucre=1.15, boy=28).move_to([-4.3, 0.15, 0])
        ize = etiket(iz, "girdi, N = 9", boy=20)
        N = GIRDI.size
        top = int(GIRDI.sum())
        mu = GIRDI.mean()
        kare = float(((GIRDI - mu) ** 2).sum())
        sg = GIRDI.std()
        fm = formul(r"\mu = \frac{1}{N}\sum I_i", r"= \frac{%d}{%d}" % (top, N),
                    r"= %s" % sayi(mu, 0), boy=44)
        fs = formul(r"\sigma = \sqrt{\frac{1}{N}\sum (I_i - \mu)^2}",
                    r"= \sqrt{\frac{%s}{%d}}" % (sayi(kare, 0), N), r"\approx %s" % sayi(sg, 2), boy=44)
        for f in (fm, fs):
            if f.width > 7.6:
                f.scale_to_fit_width(7.6)
        fm.move_to([2.55, 1.35, 0])
        fs.move_to([2.55, -1.15, 0])
        fm.align_to(fs, LEFT)
        em = yazi("ortalama (mean)", 18, DIM).next_to(fm, UP, buff=0.22, aligned_edge=LEFT)
        es = yazi("standart sapma (standard deviation)", 18, DIM).next_to(fs, UP, buff=0.22, aligned_edge=LEFT)
        hepsi = [iz.sayi[i][j] for i in range(3) for j in range(3)]

        m4 = "Ortalama μ genel parlaklığı, standart sapma σ yayılımı ölçer."
        self.cumle(m4, ([FadeIn(iz), FadeIn(ize)], 0.8),
                   ([FadeIn(fm[0]), FadeIn(em), FadeIn(fs[0]), FadeIn(es)], 1.0), son=0.4)
        m5 = "Bu dokuz pikselde μ = 110, σ yaklaşık 16,3."
        self.cumle(m5, ([TransformFromCopy(VGroup(*hepsi), fm[1])], 0.9),
                   ([FadeIn(fm[2])], 0.5),
                   ([TransformFromCopy(VGroup(*hepsi), fs[1])], 0.9),
                   ([FadeIn(fs[2])], 0.5), son=0.2)
        fm[2].set_color(YESIL)
        fs[2].set_color(YESIL)
        self.play(Create(kutu(fm[2], YESIL)), Create(kutu(fs[2], YESIL)),
                  fm[2].animate.set_color(YESIL), fs[2].animate.set_color(YESIL), run_time=0.7)
        self.wait(0.6)
        self.temizle()

        # ---------- 17.3 iki doku, iki vektör (kod + çıktı) ----------
        ad_, metin = kos(K17A)
        satirlar = metin.split("\n")
        kd = kod(K17A).scale_to_fit_width(6.3)
        kd.move_to([-3.35, 1.2, 0])
        ck = cikti(metin)
        ck.next_to(kd, DOWN, buff=0.45, aligned_edge=LEFT)
        gt = goruntu(tugla, yuk=3.0).move_to([1.75, 0.95, 0])
        gc = goruntu(cim, yuk=3.0).move_to([4.95, 0.95, 0])
        vt = Text(satirlar[0].split(" ", 1)[1], font=MONO, font_size=22, color=YESIL).next_to(gt, DOWN, buff=0.2)
        vc = Text(satirlar[1].split(" ", 1)[1], font=MONO, font_size=22, color=YESIL).next_to(gc, DOWN, buff=0.2)
        et = yazi("tugla.png", 16, DIM).next_to(gt, UP, buff=0.1)
        ec = yazi("cim.png", 16, DIM).next_to(gc, UP, buff=0.1)
        sn = sinav_notu("ortalama ve σ şekli ya da konumu anlatmaz")
        if sn.width > 6.3:
            sn.scale_to_fit_width(6.3)
        sn.move_to([3.35, -1.85, 0])

        self.play(FadeIn(kd), run_time=0.7)
        v = satir_vurgu(kd, 1, 2)
        m6 = "Her görüntü artık iki sayıyla temsil edilir."
        self.cumle(m6, ([Create(v), FadeIn(gt), FadeIn(et)], 0.8),
                   ([Transform(v, satir_vurgu(kd, 3, 4)), FadeIn(vt), FadeIn(ck[0]), FadeIn(ck[2]),
                     FadeIn(ck[1][0])], 0.8),
                   ([Transform(v, satir_vurgu(kd, 1, 2)), FadeIn(gc), FadeIn(ec)], 0.7),
                   ([Transform(v, satir_vurgu(kd, 3, 4)), FadeIn(vc), FadeIn(ck[1][1])], 0.7), son=0.5)
        m7 = "Ama bu iki sayı köşelerin yerini ya da doku yönünü söylemez."
        self.cumle(m7, ([FadeOut(v), FadeIn(sn, shift=UP * 0.15)], 0.7), son=0.6)
        self.wait(0.5)
        self.temizle()

        # ---------- 17.4 yerel ve küresel ----------
        gl = goruntu(tugla, yuk=3.3).move_to([-3.3, 0.6, 0])
        gy = goruntu(tugla, yuk=3.3).move_to([3.3, 0.6, 0])
        cer = SurroundingRectangle(gl, color=TURUNCU, buff=0.08, stroke_width=4)
        el = yazi("küresel (global)", 20, TURUNCU).next_to(gl, DOWN, buff=0.18)
        ey = yazi("yerel (local)", 20, SARI).next_to(gy, DOWN, buff=0.18)
        s = 0.55
        yerler = [(-1.05, 0.95), (0.6, 1.0), (-0.75, -0.9), (0.95, -0.55), (-0.2, 0.15)]
        pen = VGroup(*[Square(side_length=s, color=SARI, stroke_width=3.5).move_to(gy.get_center() + [x, y, 0])
                       for x, y in yerler])
        ort = Rectangle(width=gy.width / 2, height=gy.height, stroke_width=0, fill_color=BG,
                        fill_opacity=0.88).move_to(gy.get_center() + RIGHT * gy.width / 4)
        sag_pen = [pen[i] for i, (x, _) in enumerate(yerler) if x > 0]
        sol_pen = [pen[i] for i, (x, _) in enumerate(yerler) if x <= 0]
        adlar = ["yoğunluk", "geometrik", "kenar", "köşe", "doku", "yerel tanımlayıcı (local descriptor)"]
        tur = VGroup(*[yazi(a, 20, INK) for a in adlar]).arrange(RIGHT, buff=0.42)
        if tur.width > 12.8:
            tur.scale_to_fit_width(12.8)
        tur.move_to([0, -2.15, 0])

        m8 = "Küresel öznitelik bütün görüntüyü özetler; ortalama yoğunluk gibi."
        self.cumle(m8, ([FadeIn(gl), FadeIn(gy)], 0.7), ([Create(cer), FadeIn(el)], 0.8))
        m9 = "Yerel öznitelik küçük bir bölgeyi anlatır; köşe noktaları ve LBP gibi."
        self.cumle(m9, ([LaggedStart(*[Create(p) for p in pen], lag_ratio=0.25), FadeIn(ey)], 1.2))
        m10 = "Yerel öznitelikler nesnenin bir kısmı görünse bile işe yarar."
        self.cumle(m10, ([FadeIn(ort), *[p.animate.set_stroke(opacity=0.15) for p in sag_pen]], 0.8),
                   ([Indicate(VGroup(*sol_pen), color=SARI, scale_factor=1.15)], 0.8))
        m11 = "Öznitelik türleri: yoğunluk, geometri, kenar, köşe, doku ve yerel tanımlayıcılar."
        self.cumle(m11, ([FadeOut(ort), *[p.animate.set_stroke(opacity=1) for p in sag_pen]], 0.6),
                   ([LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in tur], lag_ratio=0.3)], 1.6))
        m12 = "Çok öznitelik her zaman daha iyi değildir; yanlış seçilen öznitelik ayırt etmez."
        self.cumle(m12, ([Indicate(tur, color=KIRMIZI, scale_factor=1.05)], 1.0), son=0.8)

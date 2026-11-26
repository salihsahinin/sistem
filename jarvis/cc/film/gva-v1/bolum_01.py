from stil import *


class Bolum1(Bolum):
    NO = 1
    BASLIK = "Görüntü bir sayı tablosudur"
    HAFTA = "hafta 2"

    def an(self, metin, *anims, sure=1.0):
        """Cümleyi verir; animasyonu cümle ekrandayken oynatır; kalan okuma süresini bekler."""
        bekle = max(1.8, len(metin.replace("\n", " ")) / 17.0)
        self.anlat(metin, bekle=0)
        eski = getattr(self, "_eski", None)
        if eski:
            anims = tuple(anims) + (FadeOut(Group(*eski)),)
            self._eski = None
        if anims:
            self.play(*anims, run_time=sure)
        self.wait(max(0.0, bekle - (sure if anims else 0.0)))

    def gecis(self):
        tut = set(self.sabit.get_family())
        if self._alt is not None:
            tut |= set(self._alt.get_family())
        self._eski = [m for m in self.mobjects if m not in tut and not (set(m.get_family()) & tut)]

    def govde(self):
        self.ekran1()
        self.gecis()
        self.ekran2()
        self.gecis()
        self.ekran3()
        self.gecis()
        self.ekran4()

    # ------------------------------------------------------------------
    def ekran1(self):
        img = cv2.imread(os.path.join(VERI, "kamera.png"), cv2.IMREAD_GRAYSCALE)
        H, W = img.shape
        g = goruntu(img, yuk=4.6).move_to(ORTA)
        m0 = g[0]
        cx = m0.get_center()[0] + ((257.0 - W / 2.0) / W) * m0.width
        cy = m0.get_center()[1] - ((123.5 + 0.0 - H / 2.0) / H) * m0.height
        kare = Square(side_length=0.2, color=SARI, stroke_width=4).move_to([cx, cy, 0])
        grup = Group(g, kare)

        blok = img[120:128, 250:258]
        iz = PikselIzgara(blok, hucre=0.6, boy=18).move_to(SAG)
        self.an("Bir fotoğrafa yeterince yaklaşırsan küçük karelerden oluştuğunu görürsün.",
                FadeIn(g), sure=1.0)
        self.play(Create(kare), run_time=0.6)
        self.play(grup.animate.scale(3.4 / 4.6).move_to(SOL + UP * 1.0), run_time=1.2)

        # yakınlaşma çizgileri: işaretli bölgeden ızgaraya
        c1 = Line(kare.get_corner(UR), iz.get_corner(UL), color=SARI, stroke_width=2, stroke_opacity=0.7)
        c2 = Line(kare.get_corner(DR), iz.get_corner(DL), color=SARI, stroke_width=2, stroke_opacity=0.7)
        cerceve = SurroundingRectangle(iz, color=SARI, buff=0, stroke_width=3)
        self.anlat("Her kare bir pikseldir (picture element): adreslenebilen en küçük örnek.", bekle=0)
        self.play(Create(c1), Create(c2), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(h) for r in iz.hucre for h in r], lag_ratio=0.01),
                  LaggedStart(*[FadeIn(t) for r in iz.sayi for t in r], lag_ratio=0.01),
                  Create(cerceve), run_time=1.4)
        self.wait(0.8)

        p = iz.pencere(0, 0, 1, 1, SARI)
        v = int(blok[0, 0])
        self.an("Gri görüntüde her pikselin tek bir sayısı vardır.", Create(p), sure=0.8)
        self.play(Indicate(iz.sayi[0][0], color=SARI, scale_factor=1.5), run_time=1.0)

        e1 = formul(r"I(r,c)", boy=34, renk=SARI)
        e2 = formul(r"I[m,n]", boy=34)
        e3 = formul(r"I(120,250)=%d" % v, boy=32)
        e3[0][-len(str(v)):].set_color(YESIL)
        yaz = VGroup(e1, e3, e2).arrange(DOWN, buff=0.12).move_to([-3.45, -1.6, 0])
        yaz.shift(LEFT * 0.0)
        # görüntü üstte kalsın: yaz alanı görüntünün altında
        self.an("Konum satır ve sütunla yazılır: I(120, 250), 120. satır, 250. sütun.",
                FadeIn(e1, shift=UP * 0.1), FadeIn(e3, shift=UP * 0.1), FadeIn(e2, shift=UP * 0.1), sure=1.0)

    # ------------------------------------------------------------------
    def ekran2(self):
        f = formul(r"f(x,y)", boy=88, renk=MAVI).move_to(SOL + UP * 0.6)
        fe = yazi("sürekli (continuous)", 30, MAVI).next_to(f, DOWN, buff=0.4)
        i = formul(r"I[m,n]", boy=88, renk=YESIL).move_to(SAG + UP * 0.6)
        ie = yazi("ayrık (discrete)", 30, YESIL).next_to(i, DOWN, buff=0.4)
        a = Arrow(f.get_right() + RIGHT * 0.3, i.get_left() + LEFT * 0.3, color=CIZGI, stroke_width=5, buff=0.1)
        self.an("Gerçek dünyadaki görüntü süreklidir; f(x, y) ile gösterilir.",
                FadeIn(f, shift=UP * 0.2), FadeIn(fe), sure=1.0)
        self.an("Dijital görüntü ayrıktır; I[m, n] bir matristir.",
                GrowArrow(a), FadeIn(i, shift=UP * 0.2), FadeIn(ie), sure=1.2)
        self.an("Süreklinden ayrığa iki adımda geçilir.")

    # ------------------------------------------------------------------
    def ekran3(self):
        fn = lambda x: 0.5 + 0.35 * np.sin(1.3 * x) + 0.1 * np.sin(3.1 * x)
        ax = Axes(x_range=[0, 10], y_range=[0, 1], x_length=11.4, y_length=4.1,
                  tips=False, axis_config={"color": CIZGI, "stroke_width": 2, "include_ticks": False})
        ax.move_to([0, 0.15, 0])
        egri = ax.plot(fn, x_range=[0, 10], color=INK, stroke_width=4)
        xs = (np.arange(12) + 0.5) * 10 / 12
        cizgi = VGroup(*[Line(ax.c2p(x, 1.0), ax.c2p(x, 0), color=DIM, stroke_width=2) for x in xs])
        nok = VGroup(*[Dot(ax.c2p(x, fn(x)), radius=0.09, color=MAVI) for x in xs])
        et1 = yazi("örnekleme (sampling)", 24, MAVI, True).move_to([-3.2, 2.55, 0])
        et2 = yazi("nicemleme (quantization)", 24, MOR, True).move_to([3.2, 2.55, 0])

        self.an("Örnekleme konumu ayrıklaştırır: eğriden eşit aralıkla nokta alınır.",
                FadeIn(ax), Create(egri), sure=1.4)
        self.play(FadeIn(et1), LaggedStart(*[Create(c) for c in cizgi], lag_ratio=0.12), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(n, scale=1.8) for n in nok], lag_ratio=0.1), run_time=1.2)

        sev = [(k + 0.5) / 8 for k in range(8)]
        lv = VGroup(*[Line(ax.c2p(0, s), ax.c2p(10, s), color=MOR, stroke_width=2, stroke_opacity=0.85) for s in sev])
        qf = lambda y: min(sev, key=lambda s: abs(s - y))
        hedef = [qf(fn(x)) for x in xs]
        hata = [abs(fn(x) - h) for x, h in zip(xs, hedef)]
        j = int(np.argmax(hata))
        eski = Dot(ax.c2p(xs[j], fn(xs[j])), radius=0.09, color=MAVI, fill_opacity=0.0, stroke_width=2)
        self.an("Nicemleme değeri ayrıklaştırır: her nokta en yakın seviyeye yuvarlanır.",
                FadeIn(et2), LaggedStart(*[Create(l) for l in lv], lag_ratio=0.1), sure=1.2)
        self.add(eski)
        self.play(*[n.animate.move_to(ax.c2p(x, h)) for n, x, h in zip(nok, xs, hedef)], run_time=1.6)

        kir = Line(ax.c2p(xs[j], fn(xs[j])), ax.c2p(xs[j], hedef[j]), color=KIRMIZI, stroke_width=6)
        fe = formul(r"e(x,y)=f(x,y)-Q(f(x,y))", boy=34, renk=KIRMIZI).move_to([0, -2.15, 0])
        self.an("Aradaki fark nicemleme hatasıdır: e = f eksi Q(f).",
                Create(kir), FadeIn(fe, shift=UP * 0.1), sure=1.0)
        self.play(Indicate(kir, color=KIRMIZI, scale_factor=1.3), run_time=0.9)
        self.an("Örnekleme uzaysal ayrıntıyı, nicemleme ton ayrıntısını belirler.",
                Indicate(et1, color=MAVI), Indicate(et2, color=MOR), sure=1.0)

    # ------------------------------------------------------------------
    def ekran4(self):
        fl = formul(r"L=2^b", boy=56, renk=TURUNCU).move_to([-3.4, 2.2, 0])
        satirlar = VGroup()
        for b in (1, 8, 12, 16):
            n = "{:,}".format(2 ** b).replace(",", "{.}")
            satirlar.add(formul(r"b=%d \;\to\; %s" % (b, n), boy=38))
        satirlar.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([-3.4, -0.35, 0])
        self.an("Seviye sayısını bit derinliği belirler: L eşittir 2 üzeri b.", FadeIn(fl, shift=UP * 0.1), sure=0.9)
        self.anlat("8 bit 256 seviye verir; değerler 0 ile 255 arasındadır.", bekle=0)
        for s in satirlar:
            self.play(FadeIn(s, shift=RIGHT * 0.2), run_time=0.6)
        self.play(Indicate(satirlar[1], color=TURUNCU, scale_factor=1.15), run_time=0.9)

        kareler, etk = Group(), Group()
        for d, ad in ((0, "siyah"), (128, "orta gri"), (255, "beyaz")):
            k = Square(side_length=1.25, color=CIZGI, stroke_width=2)
            k.set_fill(rgb_to_color([d / 255.0] * 3), opacity=1)
            kareler.add(k)
        kareler.arrange(RIGHT, buff=0.4).move_to([3.7, 1.55, 0])
        for k, ad, d in zip(kareler, ("siyah", "orta gri", "beyaz"), (0, 128, 255)):
            etk.add(Group(yazi(ad, 20, DIM).next_to(k, DOWN, buff=0.12),
                          Text(str(d), font=MONO, font_size=20, color=INK).next_to(k, DOWN, buff=0.5)))
        gk = Square(side_length=0.7, color=CIZGI, stroke_width=2).set_fill(rgb_to_color([128 / 255.0] * 3), 1)
        rk = Square(side_length=0.7, color=CIZGI, stroke_width=2).set_fill(
            rgb_to_color([128 / 255.0, 65 / 255.0, 210 / 255.0]), 1)
        gf = formul(r"I(x,y)=128", boy=30)
        rf = formul(r"I(x,y)=[128,65,210]", boy=30)
        satir1 = Group(gk, gf).arrange(RIGHT, buff=0.35)
        satir2 = Group(rk, rf).arrange(RIGHT, buff=0.35)
        alt = Group(satir1, satir2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.7, -1.4, 0])
        self.an("0 siyah, 128 orta gri, 255 beyazdır; renkli pikselde üç sayı vardır.",
                FadeIn(kareler), FadeIn(etk), sure=1.0)
        self.play(FadeIn(satir1), run_time=0.7)
        self.play(FadeIn(satir2), run_time=0.7)
        self.an("Daha fazla bit tek başına daha iyi görüntü garantisi değildir.")

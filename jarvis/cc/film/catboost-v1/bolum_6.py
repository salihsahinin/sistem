from stil import *

YAS_ESIK = 40
SK_ESIK = 0.5


def dugum(metin, renk, boy=17):
    t = yazi(metin, boy, INK)
    kutu = RoundedRectangle(corner_radius=0.1, width=t.width + 0.35, height=0.55,
                            stroke_color=renk, stroke_width=2.5, fill_color=PANEL, fill_opacity=1)
    t.move_to(kutu)
    return VGroup(kutu, t)


def yaprak(renk=DIM):
    return Square(0.45, stroke_color=renk, stroke_width=2.5, fill_color=PANEL, fill_opacity=1)


def kenar(a, b, etiket, boy=14):
    cizgi = Line(a.get_bottom(), b.get_top(), color=DIM, stroke_width=2)
    e = yazi(etiket, boy, DIM)
    orta = cizgi.get_center()
    yon = -0.32 if etiket == "hayır" else 0.32
    e.move_to(orta + np.array([yon, 0.05, 0]))
    return VGroup(cizgi, e)


def agac(sorular, renkler, merkez=ORIGIN, dx=2.6):
    """Derinlik 2 ağaç. sorular = [kök, sol, sağ]; sol = hayır (0), sağ = evet (1). Yaprak sırası 00 01 10 11."""
    y0, y1, y2 = 1.2, -0.1, -1.4
    kok = dugum(sorular[0], renkler[0]).move_to(merkez + np.array([0, y0, 0]))
    sol = dugum(sorular[1], renkler[1]).move_to(merkez + np.array([-dx, y1, 0]))
    sag = dugum(sorular[2], renkler[2]).move_to(merkez + np.array([dx, y1, 0]))
    yap = []
    for i in range(4):
        x = (-1.5 + i) * dx * 0.62 * 1.0 + (0 if True else 0)
        x = [-dx - 0.8, -dx + 0.8, dx - 0.8, dx + 0.8][i]
        yap.append(yaprak().move_to(merkez + np.array([x, y2, 0])))
    k = VGroup(
        kenar(kok, sol, "hayır"), kenar(kok, sag, "evet"),
        kenar(sol, yap[0], "hayır"), kenar(sol, yap[1], "evet"),
        kenar(sag, yap[2], "hayır"), kenar(sag, yap[3], "evet"),
    )
    return VGroup(k, kok, sol, sag, *yap), yap


class Bolum6(Bolum):
    NO = 6
    BASLIK = "Simetrik ağaçlar ve özet"

    def govde(self):
        S = [r for r in sirali_hedef_istatistigi()]
        # ---- 1. sıradan ağaç ----
        a = self.altyazi("Sıradan karar ağacında her düğüm kendi sorusunu sorar.")
        t1, _ = agac(["yaş < 40 mı?", "şehir kodu < 0.5 mi?", "yaş < 55 mi?"],
                     [CYAN, AMBER, GREEN], ORIGIN + np.array([0, 0.3, 0]), dx=2.9)
        self.play(FadeIn(t1), run_time=1.0)
        self.wait(2.0)
        a = self.altyazi("Burada üç düğümün üç farklı sorusu var.", eski=a)
        self.wait(2.2)

        # ---- 2. simetrik ağaç ----
        self.play(FadeOut(t1), run_time=0.5)
        a = self.altyazi("CatBoost simetrik ağaç kurar.", eski=a)
        tan = VGroup(
            yazi("simetrik ağaç (oblivious tree):", 20, CYAN, True),
            yazi("aynı derinlikteki bütün düğümler aynı soruyu sorar", 19, INK),
        ).arrange(DOWN, buff=0.15).move_to([0, 2.45, 0])
        t2, yap2 = agac(["yaş < 40 mı?", "şehir kodu < 0.5 mi?", "şehir kodu < 0.5 mi?"],
                        [CYAN, AMBER, AMBER], ORIGIN + np.array([0, 0.3, 0]), dx=2.2)
        self.play(FadeIn(tan), FadeIn(t2), run_time=1.0)
        self.wait(2.0)
        a = self.altyazi("Seviye 1 hep yaşa, seviye 2 hep şehir koduna bakar.", eski=a)
        self.wait(2.2)
        a = self.altyazi("Şehir kodu, sıralı hedef istatistiğidir (bölüm 4).", eski=a)
        self.wait(2.2)

        # ---- 3. yaprak numarası ----
        self.play(FadeOut(tan), run_time=0.4)
        a = self.altyazi("Cevaplar ikili sayı olur; bu sayı yaprak numarasıdır.", eski=a)
        self.play(t2.animate.scale(0.8).move_to([-3.6, 0.5, 0]), run_time=0.9)
        # yaprak numaraları (ağaç ölçeklendikten sonra yaprak konumları değişti)
        nolar = VGroup()
        for i, y in enumerate(yap2):
            n = yazi("%d" % i, 15, INK).next_to(y, DOWN, buff=0.1)
            nolar.add(n)
        self.play(FadeIn(nolar), run_time=0.5)
        ust = yazi("yaprak no = cevap bitleri (evet 1, hayır 0)", 17, DIM).move_to([2.7, 2.6, 0])
        self.play(FadeIn(ust), run_time=0.4)
        self.wait(1.8)

        satirlar = [0, 2, 4]
        renk = [CYAN, AMBER, GREEN]
        sonuc = VGroup()
        sirasi = []
        for j, ri in enumerate(satirlar):
            r = VERI[ri]
            sk = S[ri]
            b1 = 1 if r["yas"] < YAS_ESIK else 0
            b2 = 1 if sk < SK_ESIK else 0
            no = b1 * 2 + b2
            sirasi.append(no)
            yaz = ("yaş %d: %s (%d)" % (r["yas"], "evet" if b1 else "hayır", b1),
                   "şehir kodu %.2f: %s (%d)" % (sk, "evet" if b2 else "hayır", b2),
                   "bitler %d%d, yaprak %d" % (b1, b2, no))
            blok = VGroup(*[yazi(s, 16, INK) for s in yaz]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            baslik = yazi("satır %d" % (ri + 1), 17, renk[j], True)
            g = VGroup(baslik, blok).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            sonuc.add(g)
        sonuc.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.0, 0.1, 0])
        for j, g in enumerate(sonuc):
            hedef = yap2[sirasi[j]]
            self.play(FadeIn(g), hedef.animate.set_stroke(renk[j], 4), run_time=0.8)
            self.wait(1.6)
        a = self.altyazi("Derinlik d ise 2^d yaprak var; d = 2 için %d yaprak." % (2 ** 2), eski=a)
        self.wait(2.2)

        # ---- 4. yarar ----
        self.play(FadeOut(VGroup(t2, nolar, ust, sonuc)), run_time=0.6)
        a = self.altyazi("Yararı: tahmin hızlıdır.", eski=a)
        kutular = VGroup()
        for s, r in [("d karşılaştırma", CYAN), ("d bit = bir sayı", AMBER), ("tabloda yaprak değeri", GREEN)]:
            kutular.add(dugum(s, r, 19))
        kutular.arrange(RIGHT, buff=0.9).move_to([0, 0.9, 0])
        oklar = VGroup(*[Arrow(kutular[i].get_right(), kutular[i + 1].get_left(), buff=0.1, color=DIM,
                               stroke_width=3, max_tip_length_to_length_ratio=0.3) for i in range(2)])
        self.play(FadeIn(kutular, lag_ratio=0.3), run_time=1.2)
        self.play(FadeIn(oklar), run_time=0.5)
        self.wait(2.0)
        a = self.altyazi("Tahmin birkaç karşılaştırma ve bir tablo bakışıdır.", eski=a)
        self.wait(2.0)
        d = yazi("Yapı basit olduğu için ağaç ezberlemez: aşırı öğrenmeye karşı dengelidir.", 18, INK).move_to([0, -1.0, 0])
        self.play(FadeIn(d), run_time=0.5)
        self.wait(2.8)

        # ---- 5. özet ----
        self.play(FadeOut(VGroup(kutular, oklar, d)), run_time=0.6)
        a = self.altyazi("Üç fikir ve gradient boosting bir araya gelir.", eski=a)
        sat = [
            ("sıralı hedef istatistiği", "kategoriyi sızıntısız sayıya çevirir", CYAN),
            ("sıralı boosting", "artığı sızıntısız hesaplar", AMBER),
            ("simetrik ağaç", "hızlı ve dengeli", GREEN),
        ]
        g = VGroup()
        for ad, ac, r in sat:
            g.add(VGroup(yazi(ad, 21, r, True), yazi(ac, 19, INK)).arrange(RIGHT, buff=0.35))
        g.add(VGroup(yazi("sonuç:", 21, RED, True),
                     yazi("gradient boosting + bu üç fikir = CatBoost", 21, INK, True)).arrange(RIGHT, buff=0.35))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, 0.2, 0])
        for x in g:
            self.play(FadeIn(x), run_time=0.6)
            self.wait(1.4)
        self.wait(1.5)

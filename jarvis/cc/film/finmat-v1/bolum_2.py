from stil import *

# Girdi
S0 = A0 = 100
SU = 120
SD = 104

AX = 2.0          # sayı ekseninin x konumu
Y_ALT, Y_UST = -2.1, 1.6


def ey(v):
    """Fiyat v için eksendeki y konumu (100 altta, 125 üstte)."""
    return Y_ALT + (v - 100) * (Y_UST - Y_ALT) / 25.0


def hesap(a, b, c, renk=YESIL):
    """`a - b = +c` biçiminde tek satır; sonuç parçası renkli."""
    m = formul("%d" % a, "-", "%d" % b, "=", "+%d" % c, boy=38)
    m[4].set_color(renk)
    return m


class Bolum2(Bolum):
    NO = 2
    BASLIK = "Tek adımlı binom modeli"
    HAFTA = "hafta 1"

    def oku(self, metin, *anims, sure=1.0):
        """Cümle ekrandayken animasyon oynatır, kalan süreyi okumaya ayırır."""
        self.anlat(metin, bekle=0)
        toplam = max(2.4, len(metin.replace("\n", " ")) / 15.0)
        gecen = 0.0
        if anims:
            self.play(*anims, run_time=sure)
            gecen = sure
        if toplam > gecen:
            self.wait(toplam - gecen)

    def govde(self):
        # ---- 1. ağaç ----
        a = Agac([[S0], [SU, SD]], birlesen=True, dx=3.0, dy=1.9, boy=42, renk=MAVI)
        a.move_to([-3.9, 0.6, 0])
        etu = a.dal_etiket(0, 0, "u", "p", boy=30)
        etd = a.dal_etiket(0, 0, "d", "1-p", boy=30)
        su = formul("S^u", boy=36, renk=YESIL).next_to(a.dugum[1][0], RIGHT, buff=0.3)
        sd = formul("S^d", boy=36, renk=KIRMIZI).next_to(a.dugum[1][1], RIGHT, buff=0.3)
        self.anlat("En basit modelle başlayalım: tek adım, bugün ve yarın.", bekle=0)
        self.play(FadeIn(a.duzey(0)), run_time=0.8)
        self.wait(1.8)
        self.anlat("Hisse bugün 100 dolar. Yarın ya 120 olur ya 104.", bekle=0)
        self.play(Create(a.dal[(0, 0, "u")]), Create(a.dal[(0, 0, "d")]),
                  FadeIn(a.dugum[1][0]), FadeIn(a.dugum[1][1]), run_time=1.2)
        self.wait(1.5)
        self.anlat("Yukarı fiyata S üst u, aşağı fiyata S üst d diyoruz;\nolasılıklar p ve 1-p.", bekle=0)
        self.play(FadeIn(etu), FadeIn(etd), FadeIn(su), FadeIn(sd), run_time=0.8)
        self.wait(2.6)

        # ---- 2. tahvil oku ----
        tah = formul(r"100", r"\to", r"A(1)", boy=40, renk=SARI)
        tah.move_to([-3.9, -1.6, 0])
        self.anlat("Tahvil ise tek yoldan gider.", bekle=0)
        self.play(FadeIn(tah, shift=RIGHT * 0.3), run_time=1.2)
        self.wait(0.8)
        self.anlat("A(0) bugünkü fiyatı, A(1) yarınki fiyatı; ikisi de bellidir.", bekle=2.8)

        # ---- 3. önerme + eksen ----
        onerme = formul(r"S(0)", r"=", r"A(0)", r"\;\Rightarrow\;", r"S^d", r"<", r"A(1)", r"<", r"S^u", boy=42)
        onerme[0].set_color(MAVI)
        onerme[2].set_color(SARI)
        onerme[4].set_color(KIRMIZI)
        onerme[6].set_color(SARI)
        onerme[8].set_color(YESIL)
        if onerme.width > 7.2:
            onerme.scale_to_fit_width(7.2)
        onerme.move_to([2.9, 2.25, 0])

        eksen = Line([AX, Y_ALT, 0], [AX, Y_UST, 0], color=CIZGI, stroke_width=3)
        band = Rectangle(width=0.7, height=ey(SU) - ey(SD), stroke_width=0,
                         fill_color=SARI, fill_opacity=0.18).move_to([AX, (ey(SU) + ey(SD)) / 2, 0])
        cd = Line([AX - 0.18, ey(SD), 0], [AX + 0.18, ey(SD), 0], color=KIRMIZI, stroke_width=4)
        cu = Line([AX - 0.18, ey(SU), 0], [AX + 0.18, ey(SU), 0], color=YESIL, stroke_width=4)
        ld = formul(r"S^d", r"=104", boy=30)
        ld[0].set_color(KIRMIZI)
        ld.next_to(cd, LEFT, buff=0.2)
        lu = formul(r"S^u", r"=120", boy=30)
        lu[0].set_color(YESIL)
        lu.next_to(cu, LEFT, buff=0.2)
        alt_t = formul("100", boy=30, renk=DIM).next_to([AX, Y_ALT, 0], LEFT, buff=0.2)
        ust_t = formul("125", boy=30, renk=DIM).next_to([AX, Y_UST, 0], LEFT, buff=0.2)
        self.anlat("Soru: A(1) herhangi bir sayı olabilir mi?", bekle=0)
        self.play(FadeIn(onerme, shift=DOWN * 0.2), run_time=1.0)
        self.wait(1.0)
        self.anlat("Hayır. Bugünkü fiyatlar eşitse,\nA(1) iki hisse fiyatının arasında olmalı.", bekle=0)
        self.play(Create(eksen), FadeIn(alt_t), FadeIn(ust_t), run_time=0.9)
        self.wait(1.7)
        self.anlat("Yani 104 ile 120 arasında.", bekle=0)
        self.play(FadeIn(band), Create(cd), Create(cu), FadeIn(ld), FadeIn(lu), run_time=1.2)
        self.wait(1.2)

        # ---- 4. A(1) = 103 ----
        nokta = Dot([AX, ey(110), 0], color=SARI, radius=0.1)
        et = formul(r"A(1)", boy=30, renk=SARI).next_to(nokta, RIGHT, buff=0.2)
        g = VGroup(nokta, et)
        h1 = hesap(SU, 103, SU - 103)
        h2 = hesap(SD, 103, SD - 103)
        hs = VGroup(h1, h2).arrange(DOWN, buff=0.35).move_to([5.0, 0.5, 0])
        self.anlat("Neden? Aksini deneyelim: A(1) = 103 olsun.", bekle=0)
        self.play(FadeIn(g), run_time=0.6)
        self.play(g.animate.shift(DOWN * (ey(110) - ey(103))), run_time=1.2)
        self.wait(0.5)
        self.anlat("Bankadan 100 dolar borç al, hisseyi al. Cebinden para çıkmadı.", bekle=2.8)
        self.anlat("Yarın borcun 103. Hisse 120 olursa 17 dolar kalır.", bekle=0)
        self.play(FadeIn(h1, shift=LEFT * 0.2), run_time=0.8)
        self.wait(2.0)

        # ---- 5. arbitraj ----
        arb = yazi("arbitraj", 28, KIRMIZI, True).move_to([5.0, -0.7, 0])
        self.anlat("Hisse düşse bile 104 eder; borcu öder, 1 dolar kalır.", bekle=0)
        self.play(FadeIn(h2, shift=LEFT * 0.2), run_time=0.8)
        self.wait(1.8)
        self.anlat("Sermaye sıfır, zarar imkânsız, kâr kesin: bu arbitrajdır.", bekle=0)
        self.play(Indicate(h1, color=YESIL), Indicate(h2, color=YESIL), FadeIn(arb), run_time=1.5)
        self.wait(1.4)

        # ---- 6. A(1) = 125 ----
        h3 = hesap(125, SU, 125 - SU)
        h4 = hesap(125, SD, 125 - SD)
        hs2 = VGroup(h3, h4).arrange(DOWN, buff=0.35).move_to([5.0, 0.5, 0])
        h3.move_to(h1.get_center())
        h4.move_to(h2.get_center())
        self.anlat("Tersini deneyelim: A(1) = 125 olsun.", bekle=0)
        self.play(g.animate.shift(UP * (ey(125) - ey(103))), run_time=1.4)
        self.wait(0.4)
        self.anlat("Bu kez hisseyi açığa sat, 100 doları tahvile yatır.", bekle=2.7)
        self.anlat("Yarın elinde 125 var; hisseyi en kötü 120'ye geri alırsın.", bekle=0)
        self.play(ReplacementTransform(h1, h3), ReplacementTransform(h2, h4), run_time=1.2)
        self.wait(1.6)
        self.anlat("Yine kesin kâr: 5 ya da 21 dolar.", bekle=2.0)

        # ---- 7. sonuç ----
        self.anlat("İki durumda da bedava para var; piyasa buna izin vermez.", bekle=0)
        self.play(FadeOut(h3), FadeOut(h4), FadeOut(arb),
                  g.animate.shift(DOWN * (ey(125) - ey(110))), run_time=1.4)
        self.wait(1.0)
        self.anlat("Sonuç: arbitraj yoksa risksiz getiri,\naşağı ile yukarının arasındadır.", bekle=0)
        k = kutu(onerme, TURUNCU)
        self.play(Create(k), run_time=1.0)
        self.wait(4.0)

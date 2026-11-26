from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

from stil import *

# ---------- girdi ve hesap (tüm ekran sayıları buradan) ----------
A0, A1, A2 = 100, 110, 121
S = {"w1": (100, 120, 130), "w2": (100, 120, 90), "w3": (100, 80, 82), "w4": (100, 80, 70)}
R = Fraction(A1, A0) - 1                          # 1/10
K1 = Fraction(A1, A0)                             # 11/10
P = Fraction(A1 - 80, 120 - 80)                   # kök: 3/4
Q = Fraction(int(120 * K1) - 90, 130 - 90)        # 120 düğümü: 21/20
SS = Fraction(int(80 * K1) - 70, 82 - 70)         # 80 düğümü: 3/2
SENARYO_P = [P * Q, P * (1 - Q), (1 - P) * SS, (1 - P) * (1 - SS)]


def ond(fr, basamak=2):
    """Yarım yukarı yuvarlama (ties away from zero), virgüllü LaTeX metni."""
    d = Decimal(fr.numerator) / Decimal(fr.denominator)
    d = d.quantize(Decimal(1).scaleb(-basamak), rounding=ROUND_HALF_UP)
    return str(d).replace(".", "{,}")


def tam(fr):
    """Tam değer, sondaki sıfırlar atılmış (0,75; 1,05; -0,5)."""
    d = Decimal(fr.numerator) / Decimal(fr.denominator)
    s = format(d.normalize(), "f")
    return s.replace(".", "{,}")


class Bolum14(Bolum):
    NO = 14
    BASLIK = "Çıkmış soru 2: arbitraj avı"
    HAFTA = "çıkmış soru"

    # --- yardımcılar: anlatım süresi ile animasyon süresini dengeler ---
    def sahne(self, metin, sure):
        """Satırı verir (bekle=0); satır ekranda `sure` saniye kalır (animasyonlar bu süreye sayılır)."""
        self.anlat(metin, bekle=0)
        self._t = 0.34
        self._tot = sure

    def pl(self, *a, **k):
        self.play(*a, **k)
        self._t += k.get("run_time", 1.0)

    def bit(self, ekstra=0.0):
        s = max(0.0, self._tot - self._t) + ekstra
        if s > 0.01:
            self.wait(s)

    PX = 3.55  # sağ panel orta x (0.6 ile 6.5 arası)

    def yer(self, m, y, x=None):
        """Sağ panelde satırı yerleştirir; panele sığmazsa küçültür."""
        if m.width > 5.9:
            m.scale_to_fit_width(5.9)
        m.move_to([self.PX if x is None else x, y, 0])
        return m

    def dal_et(self, a, n, i, yon, tex, renk=MOR):
        """Dal olasılık etiketi: dalın normali yönünde, çizgiye binmeden (boy 30)."""
        c = a.dal[(n, i, yon)]
        d = c.get_end() - c.get_start()
        nr = np.array([-d[1], d[0], 0.0])
        nr = nr / np.linalg.norm(nr)
        if yon == "d":
            nr = -nr
        m = MathTex(tex, font_size=30, color=renk)
        m.move_to(c.get_center() + nr * (0.42 if n == 0 else 0.4))
        return m

    def govde(self):
        # ---------- 1 ----------
        self.sahne("İkinci soru, yine 2021 vizesinden.", 2.0)
        a = Agac([[100], [120, 80], [130, 90, 82, 70]], birlesen=False, dx=2.3, dy=1.25, boy=38, renk=MAVI)
        a.shift(RIGHT * (-6.4 - a.get_left()[0]))
        a.shift(UP * (0.3 - a.get_center()[1]))
        self.sol = a
        omega = VGroup()
        for i in range(4):
            w = formul(r"\omega_%d" % (i + 1), boy=32, renk=INK).next_to(a.dugum[2][i], RIGHT, buff=0.3)
            omega.add(w)
        Af = formul(r"A:\;", r"100", r"\to", r"110", r"\to", r"121", boy=40)
        Af[0].set_color(SARI), Af[1].set_color(SARI), Af[3].set_color(SARI), Af[5].set_color(SARI)
        self.yer(Af, 2.3)
        self.pl(FadeIn(a.duzey(0)), run_time=0.8)
        self.bit()
        self.sahne("Tahvil 100, 110, 121. Hisse dört senaryodan birini izliyor.", 3.0)
        self.pl(FadeIn(Af, shift=LEFT * 0.2), run_time=0.8)
        self.bit()
        self.sahne("Bu ağaç birleşmiyor: her düğümün kendi iki dalı var.", 3.4)
        self.pl(FadeIn(a.duzey(1)), run_time=0.8)
        self.pl(FadeIn(a.duzey(2)), run_time=0.8)
        self.pl(LaggedStart(*[FadeIn(w) for w in omega], lag_ratio=0.15), run_time=0.8)
        self.bit()

        # ---------- 2 ----------
        la = self.yer(yazi("a) risk-nötr olasılıklar (risk-neutral)", 30, MOR), 1.2)
        lb = self.yer(yazi("b) arbitraj var mı? (arbitrage)", 30, TURUNCU), 0.2)
        self.sahne("a şıkkı: her senaryonun risk-nötr olasılığını bul.", 2.8)
        self.pl(FadeIn(la, shift=UP * 0.15), run_time=0.6)
        self.bit()
        self.sahne("b şıkkı: bu piyasada arbitraj var mı?", 2.6)
        self.pl(FadeIn(lb, shift=UP * 0.15), run_time=0.6)
        self.bit()

        # ---------- 3 ----------
        rf = formul(r"r", "=", r"\dfrac{110}{100}", "-1", "=", r"0{,}1", boy=38)
        rf[0].set_color(SARI), rf[5].set_color(SARI)
        self.yer(rf, 1.45)
        kural = formul(r"E_*(\text{next})", "=", r"S", r"\cdot", r"1{,}1", boy=38)
        kural[0].set_color(MOR), kural[2].set_color(MAVI), kural[4].set_color(SARI)
        self.yer(kural, 0.65)
        self.sahne("Önce faiz: tahvil her adımda 1,1 ile çarpılıyor, r = 0,1.", 3.6)
        self.pl(FadeOut(la), FadeOut(lb), run_time=0.6)
        self.pl(TransformFromCopy(Af[1], rf[2]), FadeIn(rf[0]), FadeIn(rf[1]), FadeIn(rf[3]), run_time=1.0)
        self.pl(FadeIn(rf[4]), FadeIn(rf[5]), run_time=0.6)
        self.bit()
        self.sahne("Kural: her düğümde beklenen fiyat, fiyat çarpı 1,1 olmalı.", 2.8)
        self.pl(FadeIn(kural, shift=UP * 0.15), run_time=0.8)
        self.bit()

        # ---------- 4 ----------
        e1 = formul(r"120", r"\,p", r"+", r"80", r"\,(1-p)", r"=", r"110", boy=38)
        e1[0].set_color(MAVI), e1[3].set_color(MAVI), e1[1].set_color(MOR), e1[4].set_color(MOR)
        e1b = formul(r"\Rightarrow", r"p_*", r"=", ond(P), boy=42)
        e1b[1].set_color(MOR), e1b[3].set_color(MOR)
        self.yer(e1, -0.25)
        self.yer(e1b, -1.2)
        g1 = VGroup(e1, e1b)
        grup = VGroup(a.dugum[0][0], a.dugum[1][0], a.dugum[1][1], a.dal[(0, 0, "u")], a.dal[(0, 0, "d")])
        self.sahne("Kökten başla: 120p + 80(1-p) = 110.", 3.0)
        self.pl(Indicate(grup, color=TURUNCU, scale_factor=1.1), run_time=1.0)
        self.pl(TransformFromCopy(a.dugum[1][0], e1[0]), TransformFromCopy(a.dugum[1][1], e1[3]),
                FadeIn(e1[1]), FadeIn(e1[2]), FadeIn(e1[4]), FadeIn(e1[5]), FadeIn(e1[6]), run_time=1.2)
        self.bit()
        self.sahne("Buradan p = 0,75. Sıfır ile bir arasında; sorun yok.", 3.0)
        self.pl(FadeIn(e1b, shift=RIGHT * 0.2), run_time=0.8)
        kb = kutu(VGroup(e1b[1], e1b[2], e1b[3]))
        et_u = self.dal_et(a, 0, 0, "u", tam(P))
        et_d = self.dal_et(a, 0, 0, "d", tam(1 - P))
        self.pl(Create(kb), TransformFromCopy(e1b[3], et_u), FadeIn(et_d), run_time=0.8)
        self.bit()

        # ---------- 5 ----------
        e2b = formul(r"\Rightarrow", r"q_*", r"=", tam(Q), boy=42)
        e2b[1].set_color(MOR), e2b[2].set_color(KIRMIZI), e2b[3].set_color(KIRMIZI)
        e2a = formul(r"130", r"\,q", r"+", r"90", r"\,(1-q)", r"=", r"120 \cdot 1{,}1", boy=38)
        e2c = formul(r"=", r"132", boy=38)
        e2a[0].set_color(MAVI), e2a[3].set_color(MAVI), e2a[1].set_color(MOR), e2a[4].set_color(MOR)
        self.yer(e2a, -0.15)
        self.yer(e2c, -0.9)
        self.yer(e2b, -1.8)
        g2 = VGroup(e2a, e2c, e2b)
        grup = VGroup(a.dugum[1][0], a.dugum[2][0], a.dugum[2][1], a.dal[(1, 0, "u")], a.dal[(1, 0, "d")])
        self.sahne("120 düğümü: beklenen fiyat 120 çarpı 1,1 = 132 olmalı.", 3.4)
        self.pl(FadeOut(g1), FadeOut(kb), run_time=0.6)
        self.pl(Indicate(grup, color=TURUNCU, scale_factor=1.1), run_time=1.0)
        self.pl(TransformFromCopy(a.dugum[2][0], e2a[0]), TransformFromCopy(a.dugum[2][1], e2a[3]),
                FadeIn(e2a[1]), FadeIn(e2a[2]), FadeIn(e2a[4]), FadeIn(e2a[5]), FadeIn(e2a[6]), FadeIn(e2c), run_time=1.2)
        self.bit()
        self.sahne("130q + 90(1-q) = 132. Çöz: q = 1,05.", 2.6)
        self.pl(FadeIn(e2b, shift=RIGHT * 0.2), run_time=0.8)
        self.bit()
        self.sahne("Olasılık 1'den büyük olamaz. Bir şeyler ters.", 3.0)
        kb2 = kutu(VGroup(e2b[1], e2b[2], e2b[3]), renk=KIRMIZI)
        et_q = self.dal_et(a, 1, 0, "u", tam(Q), renk=KIRMIZI)
        self.pl(Create(kb2), TransformFromCopy(e2b[3], et_q), run_time=0.8)
        self.pl(Indicate(VGroup(e2b[2], e2b[3], et_q), color=KIRMIZI, scale_factor=1.2), run_time=0.8)
        self.bit()

        # ---------- 6 ----------
        e3a = formul(r"82", r"\,s", r"+", r"70", r"\,(1-s)", r"=", r"80 \cdot 1{,}1", boy=38)
        e3c = formul(r"=", r"88", boy=38)
        e3a[0].set_color(MAVI), e3a[3].set_color(MAVI), e3a[1].set_color(MOR), e3a[4].set_color(MOR)
        e3b = formul(r"\Rightarrow", r"s_*", r"=", tam(SS), boy=42)
        e3b[1].set_color(MOR), e3b[2].set_color(KIRMIZI), e3b[3].set_color(KIRMIZI)
        self.yer(e3a, -0.15)
        self.yer(e3c, -0.9)
        self.yer(e3b, -1.8)
        g3 = VGroup(e3a, e3c, e3b)
        grup = VGroup(a.dugum[1][1], a.dugum[2][2], a.dugum[2][3], a.dal[(1, 1, "u")], a.dal[(1, 1, "d")])
        self.sahne("80 düğümü: beklenen fiyat 88 olmalı.", 3.2)
        self.pl(FadeOut(g2), FadeOut(kb2), run_time=0.6)
        self.pl(Indicate(grup, color=TURUNCU, scale_factor=1.1), run_time=1.0)
        self.pl(TransformFromCopy(a.dugum[2][2], e3a[0]), TransformFromCopy(a.dugum[2][3], e3a[3]),
                FadeIn(e3a[1]), FadeIn(e3a[2]), FadeIn(e3a[4]), FadeIn(e3a[5]), FadeIn(e3a[6]), FadeIn(e3c), run_time=1.2)
        self.bit()
        self.sahne("82s + 70(1-s) = 88. Çöz: s = 1,5. Daha da kötü.", 3.0)
        self.pl(FadeIn(e3b, shift=RIGHT * 0.2), run_time=0.8)
        kb3 = kutu(VGroup(e3b[1], e3b[2], e3b[3]), renk=KIRMIZI)
        et_s = self.dal_et(a, 1, 1, "u", tam(SS), renk=KIRMIZI)
        self.pl(Create(kb3), TransformFromCopy(e3b[3], et_s), run_time=0.8)
        self.bit()

        # ---------- 7 ----------
        self.sahne("Senaryo olasılığı, yol üstündeki dalların çarpımıdır.", 3.0)
        et_q2 = self.dal_et(a, 1, 0, "d", "(" + tam(1 - Q) + ")", renk=KIRMIZI)
        et_s2 = self.dal_et(a, 1, 1, "d", "(" + tam(1 - SS) + ")", renk=KIRMIZI)
        self.pl(FadeOut(g3), FadeOut(kb3), FadeOut(rf), FadeOut(kural), FadeOut(Af), run_time=0.6)
        self.pl(FadeIn(et_q2), FadeIn(et_s2), run_time=0.7)
        self.bit()
        self.sahne("Dördünden ikisi negatif çıkıyor.", 2.4)
        ornek = [(tam(P), tam(Q), P * Q), (tam(P), "(" + tam(1 - Q) + ")", P * (1 - Q)),
                 (tam(1 - P), tam(SS), (1 - P) * SS), (tam(1 - P), "(" + tam(1 - SS) + ")", (1 - P) * (1 - SS))]
        urun = VGroup()
        for i, (x, y, v) in enumerate(ornek):
            neg = v < 0
            m = formul(x, r"\cdot", y, "=", ond(v), boy=36)
            m[0].set_color(MOR)
            fy = [Q, 1 - Q, SS, 1 - SS][i]
            m[2].set_color(KIRMIZI if (fy < 0 or fy > 1) else MOR)
            if neg:
                m[4].set_color(KIRMIZI)
            m.next_to(omega[i], RIGHT, buff=0.3)
            urun.add(m)
        sol_x = max(w.get_right()[0] for w in omega) + 0.3
        for m in urun:
            m.shift(RIGHT * (sol_x - m.get_left()[0]))
        yok = VGroup(yazi("risk-nötr", 32, KIRMIZI, True), yazi("olasılık yok", 32, KIRMIZI, True)).arrange(DOWN, buff=0.14)
        yok.move_to([5.15, 0.1, 0])
        self.pl(LaggedStart(*[FadeIn(m, shift=LEFT * 0.15) for m in urun], lag_ratio=0.25), run_time=1.4)
        self.bit()
        self.sahne("Cevap a: geçerli bir risk-nötr olasılık yoktur.", 2.6)
        self.pl(FadeIn(yok, shift=UP * 0.15), Create(kutu(yok, renk=KIRMIZI, pay=0.2)), run_time=0.8)
        self.kyok = kutu(yok, renk=KIRMIZI, pay=0.2)
        self.bit()

        # ---------- 8 ----------
        self.sahne("Sebebi ağaçta görünüyor: 120'den sonra hisse 130 ya da 90.", 3.2)
        tum_kutular = [m for m in self.mobjects if isinstance(m, SurroundingRectangle)]
        self.pl(*[FadeOut(m) for m in tum_kutular], FadeOut(yok), FadeOut(urun),
                FadeOut(et_q2), FadeOut(et_s2), run_time=0.6)
        ox = 1.3

        def hy(v):
            return (v - 110) * 0.075

        eks = Line([ox, hy(84), 0], [ox, hy(134), 0], color=CIZGI, stroke_width=3)
        t130 = Line([ox - 0.12, hy(130), 0], [ox + 0.12, hy(130), 0], color=MAVI, stroke_width=4)
        t90 = Line([ox - 0.12, hy(90), 0], [ox + 0.12, hy(90), 0], color=MAVI, stroke_width=4)
        t132 = Line([ox - 0.12, hy(132), 0], [ox + 0.12, hy(132), 0], color=SARI, stroke_width=4)
        l130 = formul("130", boy=34, renk=MAVI).next_to(t130, LEFT, buff=0.15)
        l90 = formul("90", boy=34, renk=MAVI).next_to(t90, LEFT, buff=0.15)
        l132 = formul("132", boy=34, renk=SARI).next_to(t132, RIGHT, buff=0.15)
        mini = VGroup(eks, t130, t90, t132, l130, l90, l132)
        self.pl(Create(eks), run_time=0.6)
        self.pl(FadeIn(t130), FadeIn(l130), FadeIn(t90), FadeIn(l90), run_time=0.6)
        self.bit()
        self.sahne("İkisi de 132'nin altında.\nHisse en iyi durumda bile bankaya yeniliyor.", 3.6)
        self.pl(FadeIn(t132), FadeIn(l132), run_time=0.7)
        self.pl(Indicate(l132, color=SARI), run_time=0.8)
        self.bit()
        self.sahne("Bölüm 2'deki koşul bozuldu: A(1), iki fiyatın arasında değil.", 3.2)
        kosul = formul(r"S^d", "<", r"A(1)", "<", r"S^u", boy=40)
        kosul[0].set_color(KIRMIZI), kosul[2].set_color(SARI), kosul[4].set_color(YESIL)
        kosul.scale_to_fit_width(4.1).move_to([4.45, 0.3, 0])
        cizik = Line(kosul.get_left() + LEFT * 0.1 + DOWN * 0.1, kosul.get_right() + RIGHT * 0.1 + UP * 0.1,
                     color=KIRMIZI, stroke_width=5)
        self.pl(FadeIn(kosul, shift=LEFT * 0.2), run_time=0.8)
        self.pl(Create(cizik), run_time=0.6)
        self.bit()

        # ---------- 9 ----------
        b1 = formul(r"120 \cdot 1{,}1 - 130", "=", r"+2", boy=42)
        b2 = formul(r"120 \cdot 1{,}1 - 90", "=", r"+42", boy=42)
        b1[2].set_color(YESIL), b2[2].set_color(YESIL)
        bg = VGroup(b1, b2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([3.55, 0.8, 0])
        bkutu = kutu(bg)
        etik = yazi("arbitraj var (arbitrage)", 32, TURUNCU, True).next_to(bkutu, UP, buff=0.2)
        n1 = formul(r"88 - 82 = +6", r",\;", r"88 - 70 = +18", boy=34, renk=YESIL)
        nb = yazi("80 düğümünde", 26, DIM)
        nn = VGroup(nb, n1).arrange(DOWN, buff=0.12).move_to([3.55, -1.4, 0])
        self.sahne("Cevap b: arbitraj var.", 2.0)
        self.pl(FadeOut(mini), FadeOut(kosul), FadeOut(cizik), run_time=0.7)
        self.bit()
        self.sahne("1 anında hisseyi 120'ye açığa sat, parayı tahvile yatır: 132 olur.", 3.6)
        self.pl(FadeIn(b1, shift=UP * 0.15), run_time=0.8)
        self.bit()
        self.sahne("Hisseyi en kötü 130'a geri alırsın; en az 2 dolar kalır.", 3.6)
        self.pl(FadeIn(b2, shift=UP * 0.15), run_time=0.8)
        self.pl(Create(bkutu), FadeIn(etik), run_time=0.8)
        self.pl(FadeIn(nn, shift=UP * 0.15), run_time=0.8)
        self.bit()

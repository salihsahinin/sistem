from yardim import *


def yuruyus(N, tohum):
    """t = 0..1 aralığında N adımlı ölçekli rastgele yürüyüş: her adım +-1/kök(N)."""
    rng = np.random.default_rng(tohum)
    adim = rng.choice([-1.0, 1.0], size=N) / np.sqrt(N)
    return np.concatenate([[0.0], np.cumsum(adim)])


def grafik(deger, sol, alt_y, gen=5.2, yuk=1.25, renk=MAVI, kalin=2.5, nokta=False):
    """Yolu (sol, alt_y) merkezli yatay eksene çizer; VGroup(eksenler, yol, noktalar) döner."""
    n = len(deger) - 1
    olcek = yuk / max(1e-9, float(np.max(np.abs(deger))))
    pts = [[sol + gen * i / n, alt_y + deger[i] * olcek, 0] for i in range(n + 1)]
    yol = VMobject(color=renk, stroke_width=kalin)
    yol.set_points_as_corners(pts)
    ex = Line([sol, alt_y, 0], [sol + gen + 0.2, alt_y, 0], color=CIZGI, stroke_width=2)
    ey = Line([sol, alt_y - yuk - 0.1, 0], [sol, alt_y + yuk + 0.1, 0], color=CIZGI, stroke_width=2)
    g = VGroup(ex, ey, yol)
    if nokta:
        g.add(VGroup(*[Dot(q, radius=0.05, color=renk) for q in pts]))
    return g


class Bolum4(Soru):
    NO = 4
    BASLIK = "Wiener ve rastgele yürüyüş: benzerlik, fark · vize 2021, soru 2b"
    HAFTA = "hafta 4-5"

    def govde(self):
        # ---------- soru kartı ----------
        s1 = yazi("Wiener süreci (Brown hareketi) ile rastgele yürüyüş arasında", 28)
        s2 = yazi("iki benzerlik yazınız.", 32, TURUNCU, True)
        s3 = yazi("Bu yıl gelebilecek hali: iki fark yazınız.", 26, MOR)
        kart = VGroup(s1, s2, s3).arrange(DOWN, buff=0.45).move_to([0, 0.4, 0])
        self.adim(VGroup(s1, s2), "Soru 4: 2021 vizesi, soru 2b. Wiener süreci ile rastgele yürüyüşün iki benzerliği.")
        self.adim(s3, "Sınıfın tahmini: bu yıl farklar sorulabilir. İkisini de hazırlayalım.")
        self.sil(kart)

        # ---------- tanımlar + iki grafik ----------
        ga = grafik(yuruyus(16, 7), -6.3, 0.95, nokta=True)
        gb = grafik(yuruyus(3000, 11), 0.9, 0.95, renk=TURUNCU, kalin=1.6)
        ta = yazi("rastgele yürüyüş (N = 16 adım)", 22, MAVI).next_to(ga, UP, buff=0.1)
        tb = yazi("Wiener süreci (limit)", 22, TURUNCU).next_to(gb, UP, buff=0.1)
        fa = formul(r"w_N(t) = \dfrac{x(1) + x(2) + \cdots + x(Nt)}{\sqrt{N}}, \qquad x(i) = \pm 1", boy=32, renk=MAVI)
        fb = formul(r"W(t) = \lim_{N \to \infty} w_N(t)", boy=34, renk=TURUNCU)
        fa.move_to([-3.4, -1.35, 0])
        sigdir(fa, 6.3)
        fb.move_to([3.6, -1.35, 0])
        fa_n = yazi("her adımda yazı tura: yarı yarıya +1 ya da −1", 20, DIM).next_to(fa, DOWN, buff=0.2)
        self.adim(VGroup(ga, ta), "Önce tanımlar. Rastgele yürüyüş: 1 birim zamanı N eşit parçaya böl.",
                  "Her adımda yazı tura at: yazı gelirse 1/√N yukarı, tura gelirse 1/√N aşağı.", sure=1.6)
        self.adim(VGroup(fa, fa_n), "Formülle: t anına kadar N·t adım atılır. Yürüyüş, bu ±1'lerin toplamı bölü √N.")
        self.adim(VGroup(gb, tb), "N'yi büyüt: adımlar küçülür ve sıklaşır. Yol pürüzlü bir eğriye yaklaşır.", sure=1.6)
        self.adim(fb, "Wiener süreci tam bu limittir: N sonsuza giderken yürüyüşün vardığı süreç.",
                  "Brown hareketi (Brownian motion) aynı şeyin öbür adıdır.")
        self.temizle()

        # ---------- tablo yardımcıları ----------
        KX = [-6.35, -3.75, 1.55]
        KG = [2.4, 5.0, 4.9]

        def satir(y, etiket, sol_m, sag_m, renk=INK):
            e = yazi(etiket, 23, renk, True)
            hucre = [e, sol_m, sag_m]
            for m, x, g in zip(hucre, KX, KG):
                sigdir(m, g)
                m.move_to([x, y, 0], aligned_edge=LEFT)
            return VGroup(*hucre)

        def bas(y):
            return VGroup(yazi("rastgele yürüyüş", 23, MAVI, True).move_to([KX[1], y, 0], aligned_edge=LEFT),
                          yazi("Wiener süreci", 23, TURUNCU, True).move_to([KX[2], y, 0], aligned_edge=LEFT),
                          Line([-6.4, y - 0.3, 0], [6.5, y - 0.3, 0], color=CIZGI, stroke_width=1.5))

        # ---------- benzerlikler ----------
        t0 = yazi("Benzerlikler (sınavda ikisi yeter)", 27, YESIL, True).move_to([-6.35, 2.65, 0], aligned_edge=LEFT)
        hb = bas(2.0)
        z1 = satir(1.25, "1 · başlangıç", formul(r"w_N(0) = 0", boy=34), formul(r"W(0) = 0", boy=34))
        z2 = satir(0.4, "2 · ortalama", formul(r"E\big(w_N(t)\big) = 0", boy=34), formul(r"E\big(W(t)\big) = 0", boy=34))
        z3 = satir(-0.45, "3 · varyans", formul(r"\mathrm{Var}\big(w_N(t)\big) = t", boy=34),
                   formul(r"\mathrm{Var}\big(W(t)\big) = t", boy=34))
        z4 = satir(-1.3, "4 · artışlar", yazi("bağımsız", 24), yazi("bağımsız", 24))
        ne = formul(r"E(x(i)) = \tfrac12(+1) + \tfrac12(-1) = 0 \qquad\quad \mathrm{Var}\big(w_N(t)\big) = Nt \cdot \tfrac{1}{N} = t",
                    boy=30, renk=MOR)
        sigdir(ne, 12.4)
        ne.move_to([0, -2.15, 0])
        self.adim(VGroup(t0, hb), "Benzerlikler. Dört tane sayacağız; sınavda ikisi yeter.")
        self.adim(z1, "Bir: ikisi de sıfırdan başlar.")
        self.adim(z2, "İki: ortalamaları her t için sıfırdır.",
                  "Çünkü her adım yarı yarıya artı ya da eksi; adımın ortalaması sıfır, toplamın da.")
        self.adim(z3, "Üç: varyansları t'dir. Zaman ilerledikçe belirsizlik aynı hızla büyür.",
                  "Çünkü bir adımın varyansı 1/N; t anına kadar N·t bağımsız adım var. Çarp: t.")
        self.adim(ne, "İki satırlık gerekçe ekranda: ortalama için sol, varyans için sağ.")
        self.adim(z4, "Dört: artışlar bağımsızdır. Ayrı zaman aralıklarındaki değişimler birbirini etkilemez.",
                  "2021'de tam puan alan cevap yalnız ikisini yazmıştı: ortalama 0, varyans t.")
        self.temizle()

        # ---------- farklar ----------
        u0 = yazi("Farklar", 27, KIRMIZI, True).move_to([-6.35, 2.65, 0], aligned_edge=LEFT)
        hf = bas(2.0)
        v1 = satir(1.25, "1 · zaman", yazi("kesikli: yalnız t = n/N anları", 22), yazi("sürekli: her t ≥ 0", 22))
        v2 = satir(0.4, "2 · dağılım", yazi("binom: sonlu sayıda değer", 22),
                   VGroup(yazi("tam normal:", 22), formul(r"W(t) \sim N(0,\,t)", boy=32)).arrange(RIGHT, buff=0.2))
        v3 = satir(-0.45, "3 · yol", VGroup(yazi("sabit boyda sıçrar:", 22), formul(r"\pm 1/\sqrt{N}", boy=30)
                                           ).arrange(RIGHT, buff=0.2),
                   yazi("sürekli; hiçbir yerde türevi yok", 22))
        v4 = satir(-1.3, "4 · ilişki", yazi("yaklaşım (sonlu N)", 22), yazi("limit (N sonsuza)", 22))
        self.adim(VGroup(u0, hf), "Şimdi farklar.")
        self.adim(v1, "Bir: zaman. Yürüyüş yalnız adım anlarında tanımlıdır; Wiener süreci her an tanımlıdır.",
                  "Kısaca: biri kesikli zamanlı, öbürü sürekli zamanlı.")
        self.adim(v2, "İki: dağılım. Yürüyüşün t anındaki değeri sonlu sayıda sayıdan biridir; binom dağılır.",
                  "W(t) ise tam normal dağılır: ortalama 0, varyans t.",
                  "Köprü merkezi limit teoremidir: N büyüdükçe binom normale yaklaşır.")
        self.adim(v3, "Üç: yol. Yürüyüş sabit boyda adımlarla sıçrar.",
                  "Wiener yolu süreklidir, kopmaz; ama her noktada kırıktır, türevi yoktur.")
        self.adim(v4, "Dört: Wiener süreci yürüyüşün limitidir. Yürüyüş, Wiener'in sonlu adımlı yaklaşımıdır.")
        self.anlat("Fark sorulursa en güvenli ikili: kesikli-sürekli zaman ve binom-normal dağılım.")
        self.temizle()

        # ---------- sınav kartı ----------
        k0 = yazi("Sınav öncesi tek ekran", 28, TURUNCU, True)
        k1 = yf("ağaç fiyatı:", r"S(n) = S(0)\,(1+u)^{i}\,(1+d)^{n-i}", boy=34, yboy=23, yrenk=DIM)
        k2 = yf("olasılık:", r"P(i\ \text{yukar\i}) = \binom{n}{i}\,p^{i}\,(1-p)^{n-i}", boy=34, yboy=23, yrenk=DIM)
        k3 = yf("risk-nötr:", r"p_* = \dfrac{r-d}{u-d}, \qquad E_*\big(S(n+1) \mid S(n)\big) = S(n)(1+r)", boy=34,
                yboy=23, yrenk=DIM)
        k4 = yf("arbitraj yok:", r"d < r < u \iff 0 < p_* < 1", boy=34, yboy=23, yrenk=DIM)
        k5 = yf("Wiener:", r"W(0) = 0,\quad E(W(t)) = 0,\quad \mathrm{Var}(W(t)) = t,\quad W(t) \sim N(0,t)", boy=34,
                yboy=23, yrenk=DIM)
        sutun(k0, k1, k2, k3, k4, k5, sol=-6.2, ust=2.7, aralik=0.46, gen=12.4, yuk=5.0)
        self.adim(k0, "Son olarak dört sorunun formülleri tek ekranda.")
        self.adim(k1, "Ağaç: fiyatı yukarı adım sayısı belirler.")
        self.adim(k2, "Olasılık: binom. Yol sayısı çarpı tek yolun olasılığı.")
        self.adim(k3, "Yıldız görürsen p yıldız kullan. Kısa yol: şimdiki fiyat çarpı (1 + r).")
        self.adim(k4, "Arbitraj yok demek d < r < u demek; o da p yıldız 0 ile 1 arasında demek.")
        self.adim(k5, "Wiener: sıfırdan başlar, ortalama 0, varyans t, normal dağılır, artışlar bağımsız.")
        self.anlat("Başarılar.", bekle=2.0)

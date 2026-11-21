from stil import *


class Bolum4(Bolum):
    NO = 4
    BASLIK = "Sıralı hedef istatistiği"

    def al(self, metin, eski=None, bekle=2.0):
        ay = self.altyazi(metin, eski=eski)
        assert ay.width <= 12.6, "altyazi tasiyor: %s (%.2f)" % (metin, ay.width)
        self.wait(bekle)
        return ay

    def govde(self):
        p = onsel()
        a = 1.0
        kodlar = sirali_hedef_istatistigi(a)

        # ---- tablo (sol) ----
        gen = 1.2
        satirlar = [[str(i + 1), r["sehir"], str(r["aldi"])] for i, r in enumerate(VERI)]
        tab = tablo(["sıra", "şehir", "aldı"], satirlar, boy=18, hucre_gen=gen, hucre_yuk=0.4)
        kod_x = tab[0][0].get_center()[0] + 3 * gen
        kod_bas = yazi("kod", 18, CYAN, True).move_to([kod_x, tab[0][0].get_center()[1], 0])
        tum = VGroup(tab, kod_bas)
        tum.move_to([-4.2, 0.9, 0])
        # move_to ile kod_bas tab ile birlikte kaydı; kod hücre konumları buradan alınır
        kod_xx = kod_bas.get_center()[0]

        def kod_hucre(i):
            y = tab[i + 1][0].get_center()[1]
            return yazi("%.2f" % kodlar[i], 18, GREEN, True).move_to([kod_xx, y, 0])

        self.play(FadeIn(tab), FadeIn(kod_bas), run_time=0.8)
        ay = self.al("Permütasyon: satırların rastgele bir dizilişi. Tablo bu sırada.")

        # ---- kural ----
        ay = self.al("Kural: i. satırın kodu yalnız önceki satırlardan hesaplanır.", ay)
        ay = self.al("Satırın kendi hedefi (aldı) kodda kullanılmaz.", ay)

        # ---- formül ve tanımlar (sağ) ----
        f = formul(r"\text{kod}=\frac{S+a\cdot p}{n+a}", 36).move_to([2.4, 2.45, 0])
        self.play(FadeIn(f), run_time=0.6)
        ay = self.al("Önceki aynı şehirli satırlara bakan bir ortalama.", ay, 1.8)

        tanimlar = [
            "S: önceki aynı şehirli satırların aldı toplamı",
            "n: önceki aynı şehirli satır sayısı",
            "p: önsel = hedefin genel ortalaması = %.2f" % p,
            "a: önselin ağırlığı = %d" % int(a),
        ]
        tg = VGroup(*[yazi(t, 16, DIM) for t in tanimlar]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if tg.width > 7.0:
            tg.scale(7.0 / tg.width)
        tg.move_to([2.4, 1.0, 0])
        tg.align_to([-1.2, 0, 0], LEFT)
        for t in tg:
            self.play(FadeIn(t, shift=RIGHT * 0.15), run_time=0.5)
            self.wait(0.7)
        ay = self.al("Önsel p, önceki satır azken kodu genel ortalamaya yakın tutar.", ay)

        etiket = yazi("bu satır için yerine koyma:", 16, DIM).move_to([2.4, -0.05, 0])
        etiket.align_to([-1.2, 0, 0], LEFT)
        self.play(FadeIn(etiket), run_time=0.4)

        # ---- ilk 6 satır ----
        onceki_sub = None
        for i in range(6):
            r = VERI[i]
            ayni = [j for j in range(i) if VERI[j]["sehir"] == r["sehir"]]
            S = sum(VERI[j]["aldi"] for j in ayni)
            n = len(ayni)
            deger = (S + a * p) / (n + a)
            assert abs(deger - kodlar[i]) < 1e-9

            cur = SurroundingRectangle(tab[i + 1], color=AMBER, buff=0.06, stroke_width=2.5)
            oncekiler = [SurroundingRectangle(tab[j + 1], color=GREEN, buff=0.06, stroke_width=2.5) for j in ayni]
            if n == 0:
                metin = "Satır %d · %s · önceki aynı şehirli satır yok: kod = p" % (i + 1, r["sehir"])
            else:
                metin = "Satır %d · %s · önceki satır: %d · aldı toplamı: %d" % (i + 1, r["sehir"], n, S)
            ay_yeni = self.altyazi(metin, eski=ay)
            assert ay_yeni.width <= 12.6, metin
            ay = ay_yeni
            self.play(Create(cur), *[Create(o) for o in oncekiler], run_time=0.5)

            sub = formul(r"\frac{%d+%d\cdot %.2f}{%d+%d}=%.2f" % (S, int(a), p, n, int(a), deger), 36)
            sub.move_to([2.4, -1.2, 0])
            if onceki_sub is None:
                self.play(FadeIn(sub), run_time=0.6)
            else:
                self.play(FadeOut(onceki_sub), FadeIn(sub), run_time=0.6)
            onceki_sub = sub
            self.play(FadeIn(kod_hucre(i)), run_time=0.5)
            self.wait(1.4)
            self.play(FadeOut(cur), *[FadeOut(o) for o in oncekiler], run_time=0.3)

        # ---- kalan 2 satır ----
        ay = self.al("Kalan iki satır aynı kuralla dolar.", ay, 0.3)
        self.play(FadeIn(kod_hucre(6)), FadeIn(kod_hucre(7)), run_time=0.8)
        self.wait(1.4)

        # ---- kapanış ----
        ay = self.al("Hiçbir satır kendi hedefini görmedi: sızıntı yok.", ay, 2.4)
        ay = self.al("CatBoost bunu birkaç farklı permütasyonla tekrarlar.", ay, 2.4)
        ay = self.al("Böylece ilk satırların gürültülü kodu dengelenir.", ay, 2.4)

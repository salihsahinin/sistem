from stil import *


def tr(x):
    """Sayıyı iki ondalıkla, Türkçe virgülle yazar."""
    return ("%.2f" % x).replace(".", ",")


class Bolum5(Bolum):
    NO = 5
    BASLIK = "Sıralı boosting"

    def govde(self):
        harcama = [r["harcama"] for r in VERI]
        n = len(harcama)

        # ---------- ekran 1: artık ve tahmin kayması ----------
        alt = self.altyazi("Boosting her adımda artığı hesaplar: artık = gerçek - tahmin.")
        f = formul(r"r_i = y_i - m_i", 44).move_to([0, 1.7, 0])
        l1 = yazi("r_i: i. satırın artığı", 18, DIM)
        l2 = yazi("y_i: gerçek harcama", 18, DIM)
        l3 = yazi("m_i: modelin i. satır için tahmini", 18, DIM)
        lg = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 0.5, 0])
        self.play(FadeIn(f), FadeIn(lg), run_time=0.8)
        self.wait(2.4)
        alt = self.altyazi("Klasik boosting'de model, bu satırın hedefini eğitimde zaten görmüştür.", eski=alt)
        self.wait(2.6)
        t1 = yazi("Tahmin kayması (prediction shift):", 22, AMBER, True)
        t2 = yazi("artık, modelin eğitimde gördüğü satırda hesaplanınca yanlı çıkar.", 18, INK)
        tk = VGroup(t1, t2).arrange(DOWN, buff=0.15).move_to([0, -1.5, 0])
        self.play(FadeIn(tk), run_time=0.6)
        self.wait(3.0)
        alt = self.altyazi("Aynı sızıntı, kodlamadaki gibi, boosting adımında da vardır.", eski=alt)
        self.wait(2.4)
        self.play(FadeOut(f), FadeOut(lg), FadeOut(tk), run_time=0.5)

        # ---------- ekran 2: sıralı artık, kayan pencere ----------
        alt = self.altyazi("Ordered boosting: i. satırın artığı, yalnız ilk i-1 satırla eğitilmiş modelden.", eski=alt, boy=19)
        g, bosluk = 0.7, 0.15
        adim = g + bosluk
        x0 = -(n - 1) * adim / 2
        ys = 1.3
        kutular = VGroup()
        for i in range(n):
            k = Square(side_length=g, stroke_color=DIM, stroke_width=2, fill_color=SLAB, fill_opacity=0.15)
            k.move_to([x0 + i * adim, ys, 0])
            num = yazi(str(i + 1), 22, INK, True).move_to(k.get_center())
            kutular.add(VGroup(k, num))
        sira = yazi("8 satır, permütasyon sırasıyla (kutu numarası = sıra)", 16, DIM).move_to([0, ys + 0.85, 0])
        self.play(FadeIn(kutular), FadeIn(sira), run_time=0.8)
        self.wait(1.6)

        def pencere(k, onceki=None):
            """k. satır için pencere: 1..k-1 yeşil (modelin gördüğü), k amber, sonrası soluk."""
            anims = []
            for i in range(n):
                kare = kutular[i][0]
                if i < k - 1:
                    anims.append(kare.animate.set_fill(GREEN, 0.55).set_stroke(GREEN))
                elif i == k - 1:
                    anims.append(kare.animate.set_fill(AMBER, 0.6).set_stroke(AMBER))
                else:
                    anims.append(kare.animate.set_fill(SLAB, 0.15).set_stroke(DIM))
            br = Brace(VGroup(*[kutular[i] for i in range(k - 1)]), DOWN, buff=0.12, color=GREEN)
            etk_g = yazi("modelin gördüğü (ilk %d satır)" % (k - 1), 16, GREEN).next_to(br, DOWN, buff=0.1)
            etk_a = yazi("artığı hesaplanan (satır %d)" % k, 16, AMBER).next_to(kutular[k - 1], UP, buff=0.15)
            yeni = VGroup(br, etk_g, etk_a)
            if onceki is None:
                self.play(*anims, FadeIn(yeni), run_time=0.8)
            else:
                self.play(*anims, FadeOut(onceki), FadeIn(yeni), run_time=0.8)
            return yeni

        sira_grup = sira
        # sira satırı etiketle çakışmasın: etiketler kutuların üstüne biner, o yüzden sıra satırını yukarı al
        self.play(sira_grup.animate.move_to([0, ys + 1.35, 0]), run_time=0.4)
        yeni = pencere(5)
        self.wait(2.2)
        alt = self.altyazi("Satır 5: model yalnız satır 1-4'ü görmüştür; satır 5'in hedefini görmemiştir.", eski=alt, boy=19)
        self.wait(2.4)
        yeni = pencere(6, yeni)
        self.wait(1.4)
        alt = self.altyazi("Pencere kayar: satır 6 için model satır 1-5'i görür.", eski=alt)
        self.wait(1.2)
        yeni = pencere(7, yeni)
        self.wait(1.8)
        alt = self.altyazi("Satır 7 için model satır 1-6'yı görür. Her satırın kendi modeli vardır.", eski=alt)
        self.wait(2.2)
        self.play(FadeOut(kutular), FadeOut(sira_grup), FadeOut(yeni), run_time=0.5)

        # ---------- ekran 3: sayısal örnek ----------
        alt = self.altyazi("Sayısal örnek: hedef harcama; en basit model = önceki satırların ortalaması.", eski=alt, boy=19)
        a1 = yazi("sıralı artık = harcama_i - ortalama(ilk i-1 satır)   [satır i görülmedi]", 17, GREEN)
        a2 = yazi("klasik artık = harcama_i - ortalama(ilk i satır)   [satır i görüldü]", 17, RED)
        ac = VGroup(a1, a2).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([0, 2.0, 0])
        self.play(FadeIn(ac), run_time=0.6)
        self.wait(2.8)

        satirlar = []
        sirali_ark = {}
        klasik_ark = {}
        for k in (5, 6, 7):
            m = sum(harcama[:k - 1]) / (k - 1)
            m_gor = sum(harcama[:k]) / k
            sirali = harcama[k - 1] - m
            klasik = harcama[k - 1] - m_gor
            sirali_ark[k] = sirali
            klasik_ark[k] = klasik
            satirlar.append([str(k), tr(sirali), tr(klasik)])
        tb = tablo(["satır", "satırı görmeyen model", "satırı gören model"], satirlar, boy=18, hucre_gen=3.6, hucre_yuk=0.5)
        tb.move_to([0, -0.2, 0])
        self.play(FadeIn(tb[0]), run_time=0.5)
        for i in range(3):
            self.play(FadeIn(tb[i + 1]), run_time=0.5)
            self.wait(0.6)
        self.wait(1.0)
        alt = self.altyazi("Sağ sütun, soldaki sıralı artığın (i-1)/i katıdır; mutlak değeri daha küçüktür.", eski=alt, boy=19)
        self.wait(2.6)
        h = SurroundingRectangle(tb[3], color=AMBER, buff=0.08)
        self.play(Create(h), run_time=0.5)
        alt = self.altyazi("Model satırı gördüyse artık küçülür: tahmin kayması.", eski=alt, boy=20)
        self.wait(3.0)
        self.play(FadeOut(ac), FadeOut(tb), FadeOut(h), run_time=0.5)

        # ---------- ekran 4: kapanış ----------
        alt = self.altyazi("Ordered boosting'in bedeli daha fazla hesaptır.", eski=alt)
        c1 = yazi("Bedel: her satırın tahmini ayrı bir modelden gelir.", 20, AMBER)
        self.play(FadeIn(c1.move_to([0, 1.0, 0])), run_time=0.6)
        self.wait(2.8)
        alt = self.altyazi("CatBoost aynı permütasyonları ve ağaç yapısını paylaşarak bunu ucuzlatır.", eski=alt, boy=19)
        c2 = yazi("Çözüm: paylaşılan permütasyonlar + paylaşılan ağaç yapısı.", 20, GREEN)
        self.play(FadeIn(c2.move_to([0, 0.0, 0])), run_time=0.6)
        self.wait(3.2)

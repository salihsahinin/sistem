from stil import *


def bol(esik):
    """yas < esik sorusuna göre VERI'yi ikiye ayırır; (evet_satir_idx, hayir_satir_idx, evet_ort, hayir_ort)."""
    ev = [i for i, r in enumerate(VERI) if r["yas"] < esik]
    ha = [i for i, r in enumerate(VERI) if r["yas"] >= esik]
    ort = lambda idx: sum(VERI[i]["aldi"] for i in idx) / len(idx)
    return ev, ha, ort(ev), ort(ha)


class Bolum1(Bolum):
    NO = 1
    BASLIK = "Tablo verisi ve karar ağacı"

    def govde(self):
        # ---- Ekran 1: problem ve tablo ----
        t = tablo(
            ["sehir", "yas", "aldi"],
            [[r["sehir"], r["yas"], r["aldi"]] for r in VERI],
            boy=20, hucre_gen=1.8, hucre_yuk=0.4,
        )
        t.move_to([0, 0.1, 0])
        a = self.altyazi("Elimizde 8 müşterilik bir tablo var.")
        self.play(FadeIn(t), run_time=1.0)
        self.wait(2.0)
        a = self.altyazi("Soru: yeni bir müşteri ürünü alır mı? Tabloya bakarak tahmin edeceğiz.", eski=a, boy=18)
        self.wait(3.0)

        # özellik ve hedef etiketleri
        ozellik_kutu = SurroundingRectangle(VGroup(t[0][0], t[0][1]), color=CYAN, buff=0.12)
        hedef_kutu = SurroundingRectangle(t[0][2], color=AMBER, buff=0.12)
        a = self.altyazi("Özellik: müşteriyi tarif eden sütunlar (sehir, yas).", eski=a)
        e1 = yazi("özellik", 20, CYAN, True).next_to(ozellik_kutu, UP, buff=0.12)
        self.play(Create(ozellik_kutu), FadeIn(e1), run_time=0.8)
        self.wait(2.5)
        a = self.altyazi("Hedef: tahmin etmek istediğimiz sütun (aldi: 1 aldı, 0 almadı).", eski=a, boy=18)
        e2 = yazi("hedef", 20, AMBER, True).next_to(hedef_kutu, UP, buff=0.12)
        self.play(Create(hedef_kutu), FadeIn(e2), run_time=0.8)
        self.wait(3.0)

        # ---- Ekran 2: tek soru, iki grup ----
        a = self.altyazi("Karar ağacı: tabloyu sorularla gruplara böler.", eski=a)
        self.play(FadeOut(ozellik_kutu, hedef_kutu, e1, e2), run_time=0.4)
        self.play(t.animate.scale(0.7).move_to([-4.3, -0.1, 0]), run_time=1.0)
        self.wait(1.5)

        def agac(esik, ust_nokta):
            ev, ha, oe, oh = bol(esik)
            soru = yazi("yas < %d mı?" % esik, 22, INK, True)
            kutu = SurroundingRectangle(soru, color=INK, buff=0.18)
            sk = VGroup(kutu, soru).move_to(ust_nokta)
            yprk_e = VGroup(
                yazi("evet: %d satır" % len(ev), 18, CYAN),
                yazi("yaprak = %.2f" % oe, 20, CYAN, True),
            ).arrange(DOWN, buff=0.12).move_to([ust_nokta[0] - 1.9, -0.9, 0])
            yprk_h = VGroup(
                yazi("hayır: %d satır" % len(ha), 18, AMBER),
                yazi("yaprak = %.2f" % oh, 20, AMBER, True),
            ).arrange(DOWN, buff=0.12).move_to([ust_nokta[0] + 1.9, -0.9, 0])
            ok_e = Arrow(sk.get_bottom(), yprk_e.get_top(), buff=0.12, color=CYAN, stroke_width=3)
            ok_h = Arrow(sk.get_bottom(), yprk_h.get_top(), buff=0.12, color=AMBER, stroke_width=3)
            return ev, ha, sk, yprk_e, yprk_h, ok_e, ok_h

        ev, ha, sk, ye, yh, oke, okh = agac(40, [1.9, 1.7, 0])
        a = self.altyazi("Tek bir soru: yas < 40 mı? Evet ve hayır diye iki gruba ayrılır.", eski=a, boy=18)
        self.play(FadeIn(sk), run_time=0.6)
        self.play(*[t[i + 1].animate.set_color(CYAN) for i in ev],
                  *[t[i + 1].animate.set_color(AMBER) for i in ha], run_time=0.8)
        self.play(GrowArrow(oke), GrowArrow(okh), run_time=0.6)
        self.wait(1.5)
        a = self.altyazi("Bölme: bir soruyla satırları iki gruba ayırmak.", eski=a)
        self.wait(2.2)
        a = self.altyazi("Yaprak: ağacın ucu; o gruptaki aldi ortalaması tahmin olur.", eski=a, boy=18)
        self.play(FadeIn(ye), FadeIn(yh), run_time=0.8)
        self.wait(3.0)
        a = self.altyazi("Bu soruda iki yaprak da aynı: iki grup birbirinden ayrışmadı.", eski=a, boy=18)
        self.wait(3.0)

        # ---- Ekran 3: daha iyi eşik ----
        a = self.altyazi("Başka soru deneyelim: yas < 45 mı?", eski=a)
        self.play(FadeOut(sk, ye, yh, oke, okh), run_time=0.5)
        ev, ha, sk, ye, yh, oke, okh = agac(45, [1.9, 1.7, 0])
        self.play(FadeIn(sk),
                  *[t[i + 1].animate.set_color(CYAN) for i in ev],
                  *[t[i + 1].animate.set_color(AMBER) for i in ha], run_time=0.8)
        self.play(GrowArrow(oke), GrowArrow(okh), FadeIn(ye), FadeIn(yh), run_time=0.8)
        self.wait(2.0)
        a = self.altyazi("Şimdi yapraklar farklı: ağaç yaşa göre ayrım yapabiliyor.", eski=a, boy=18)
        self.wait(3.0)

        # ---- Ekran 4: tek ağaç kaba ----
        a = self.altyazi("Tek ağaç kabadır: iki sayıdan başka bir şey söylemez.", eski=a, boy=18)
        self.wait(3.0)
        a = self.altyazi("CatBoost çok sayıda küçük ağacı arka arkaya ekler.", eski=a)
        self.wait(2.5)
        a = self.altyazi("Sonraki bölüm bunu anlatır.", eski=a)
        self.wait(2.0)

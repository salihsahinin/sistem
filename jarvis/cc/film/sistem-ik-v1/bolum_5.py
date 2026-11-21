from stil import *


class Bolum5(Bolum):
    NO = 5
    BASLIK = "İş nasıl bölünür"

    def govde(self):
        o = olgular()
        katman = o["model_katmanlari"]
        butce = o["isci_cagri_butcesi"]
        ust_sinir = int(butce.split("-")[1])

        # 1. Büyük kutu küçük kutulara ayrılır
        buyuk = kutu("Büyük iş", 4.2, 2.2, AMBER, 26).move_to([0, 0.3, 0])
        a = self.altyazi("Büyük iş tek kişiye verilmez.")
        self.play(FadeIn(buyuk), run_time=0.8)
        self.wait(2.0)

        parcalar = VGroup()
        for i in range(6):
            k = kutu("parça %d" % (i + 1), 2.3, 0.9, GREEN, 18)
            k.move_to([-2.9 + (i % 3) * 2.9, 1.1 - (i // 3) * 1.2, 0])
            parcalar.add(k)
        a = self.altyazi("Küçük, sınırı belli parçalara bölünür.", eski=a)
        self.play(ReplacementTransform(buyuk, parcalar), run_time=1.4)
        self.wait(1.9)

        not1 = yazi("Her parçanın sahibi ve çalışma alanı ayrı: kimse başkasının işine karışmaz.", 17, DIM).move_to([0, -1.9, 0])
        a = self.altyazi("Her parça tek işçiye gider; işçi yalnız kendi alanında çalışır.", eski=a)
        self.play(FadeIn(not1), run_time=0.5)
        self.wait(2.3)
        self.play(FadeOut(parcalar), FadeOut(not1), run_time=0.5)

        # 2. Üç katman
        roller = ["planlayan", "lider", "işçi"]
        renkler = [AMBER, CYAN, GREEN]
        maliyet = ["en pahalı", "orta", "en ucuz"]
        gorev = ["işi böler", "parçaları dağıtır, denetler", "parçayı yapar"]
        kutular = VGroup()
        for i in range(3):
            xs = -4.6 + i * 4.6
            k = RoundedRectangle(width=4.0, height=2.3, corner_radius=0.12, color=renkler[i], stroke_width=2.5, fill_color=PANEL, fill_opacity=1).move_to([xs, 0.5, 0])
            t1 = yazi(roller[i], 24, renkler[i], True).move_to([xs, 1.2, 0])
            t2 = yazi(katman[i].split(" (")[0], 20, INK).move_to([xs, 0.6, 0])
            t3 = yazi(gorev[i], 14, DIM).move_to([xs, 0.05, 0])
            t4 = yazi(maliyet[i], 16, renkler[i]).move_to([xs, -0.45, 0])
            kutular.add(VGroup(k, t1, t2, t3, t4))
        oklar = VGroup(
            Arrow([-2.55, 0.5, 0], [-2.05, 0.5, 0], buff=0, color=DIM, stroke_width=3),
            Arrow([2.05, 0.5, 0], [2.55, 0.5, 0], buff=0, color=DIM, stroke_width=3),
        )
        # oklar kutular arasında kalmalı: kutu kenarları -2.6/-2.0 ve 2.0/2.6
        a = self.altyazi("Üç katman var: planlayan, lider, işçi.", eski=a)
        self.play(LaggedStart(*[FadeIn(k) for k in kutular], lag_ratio=0.4), FadeIn(oklar), run_time=1.6)
        self.wait(2.1)

        tanim = yazi("ana-sıra: planı yapan ilk ajan. ajan: işi yapan yapay zekâ programı.", 15, DIM).move_to([0, -1.2, 0])
        a = self.altyazi("Pahalı model plan yapar, ucuz model uygular.", eski=a)
        self.play(FadeIn(tanim), run_time=0.5)
        self.wait(2.0)
        kural = yazi("Kural: işçi liderden pahalı olamaz.", 22, AMBER, True).move_to([0, -2.1, 0])
        a = self.altyazi("Maliyet yukarıdan aşağıya düşer; tersi yasak.", eski=a)
        self.play(FadeIn(kural), run_time=0.5)
        self.wait(2.1)
        self.play(FadeOut(kutular), FadeOut(oklar), FadeOut(tanim), FadeOut(kural), run_time=0.5)

        # 3. Görev emri kartı
        satirlar = [
            ("kimlik", "işçinin adı ve rolü"),
            ("yazabileceği dosyalar", "yetki sınırı: yalnız bu liste"),
            ("adımlar", "sırayla yapılacak işler"),
            ("doğrulama komutu", "sonucu kontrol eden komut"),
            ("çıktı biçimi", "raporun şablonu"),
            ("\"bitti\" cümlesi", "tek cümlelik tamamlanma koşulu"),
        ]
        panel = RoundedRectangle(width=11.4, height=4.2, corner_radius=0.15, color=CYAN, stroke_width=2.5, fill_color=PANEL, fill_opacity=1).move_to([0, 0.15, 0])
        baslik = yazi("Görev emri: işçiye verilen yazılı iş tarifi", 20, CYAN, True).move_to([0, 1.85, 0])
        kart = VGroup(panel, baslik)
        satir_gruplari = []
        for i, (e, d) in enumerate(satirlar):
            y = 1.15 - i * 0.55
            t1 = yazi(e, 18, AMBER, True).move_to([-5.3, y, 0], aligned_edge=LEFT)
            t2 = yazi(d, 18, INK).move_to([-1.9, y, 0], aligned_edge=LEFT)
            satir_gruplari.append(VGroup(t1, t2))
        a = self.altyazi("İşçi işi sözlü değil, yazılı emirle alır.", eski=a)
        self.play(FadeIn(kart), run_time=0.8)
        self.wait(1.8)
        a = self.altyazi("Emir kartında altı satır var; her satır bir soruyu kapatır.", eski=a)
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.2) for g in satir_gruplari], lag_ratio=0.5), run_time=3.0)
        self.wait(1.8)
        a = self.altyazi("\"Bitti\" cümlesi işin ne zaman bittiğini tek cümleyle söyler.", eski=a)
        self.play(Indicate(satir_gruplari[5], color=GREEN), run_time=1.2)
        self.wait(1.9)
        self.play(FadeOut(kart), *[FadeOut(g) for g in satir_gruplari], run_time=0.5)

        # 4. Bütçe
        kutucuklar = VGroup(*[
            Square(0.5, color=DIM, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to([-4.2 + i * 0.6, 0.7, 0])
            for i in range(ust_sinir)
        ])
        et = yazi("İşçinin bütçesi: %s araç çağrısı" % butce, 22, INK, True).move_to([0, 1.8, 0])
        a = self.altyazi("Her işçinin işlem hakkı sınırlıdır: %s araç çağrısı." % butce, eski=a)
        self.play(FadeIn(et), FadeIn(kutucuklar), run_time=0.8)
        self.wait(1.6)
        tan = yazi("araç çağrısı: işçinin yaptığı her işlem adımı (bir dosyayı açmak gibi).", 15, DIM).move_to([0, -0.2, 0])
        self.play(FadeIn(tan), run_time=0.4)
        self.play(LaggedStart(*[k.animate.set_fill(GREEN, 0.9).set_stroke(GREEN) for k in kutucuklar], lag_ratio=0.15), run_time=2.2)
        durdur = yazi("Aşarsa iş durur.", 24, RED, True).move_to([0, -1.1, 0])
        a = self.altyazi("Hak dolarsa iş durur; sonsuz döngü ve kontrolsüz harcama olmaz.", eski=a)
        self.play(*[k.animate.set_fill(RED, 0.9).set_stroke(RED) for k in kutucuklar], FadeIn(durdur), run_time=0.8)
        self.wait(2.1)
        self.play(FadeOut(VGroup(kutucuklar, et, tan, durdur)), run_time=0.5)

        # 5. Tahmin yazmaz, açık soru bırakır
        rapor = RoundedRectangle(width=9.0, height=3.0, corner_radius=0.12, color=CYAN, stroke_width=2.5, fill_color=PANEL, fill_opacity=1).move_to([0, 0.6, 0])
        r_baslik = yazi("İşçi raporu", 20, CYAN, True).move_to([0, 1.65, 0])
        r1 = yazi("Yapılanlar: parça tamamlandı, kontrol geçti.", 18, INK).move_to([-4.2, 0.95, 0], aligned_edge=LEFT)
        r2 = yazi("Kanıt: doğrulama komutunun çıktısı.", 18, INK).move_to([-4.2, 0.45, 0], aligned_edge=LEFT)
        r3 = yazi("açık soru: hangi kaynak esas alınsın?", 18, AMBER, True).move_to([-4.2, -0.35, 0], aligned_edge=LEFT)
        a = self.altyazi("İşçi tahmin yazmaz.", eski=a)
        self.play(FadeIn(rapor), FadeIn(r_baslik), FadeIn(r1), FadeIn(r2), run_time=0.9)
        self.wait(1.8)
        a = self.altyazi("Emin değilse raporun sonuna \"açık soru\" bırakır.", eski=a)
        self.play(FadeIn(r3), run_time=0.6)
        self.play(Indicate(r3, color=AMBER), run_time=1.0)
        self.wait(1.9)
        self.play(FadeOut(rapor), FadeOut(r_baslik), FadeOut(r1), FadeOut(r2), FadeOut(r3), run_time=0.5)

        # 6. İK karşılığı
        sol = ["emir kartı", "\"bitti\" cümlesi", "yazabileceği dosyalar"]
        sag = ["iş tanımı", "teslim ölçütü", "kaynak sınırı"]
        gr = VGroup()
        for i in range(3):
            y = 1.2 - i * 1.1
            kl = kutu(sol[i], 4.4, 0.8, CYAN, 20).move_to([-3.4, y, 0])
            kr = kutu(sag[i], 4.4, 0.8, GREEN, 20).move_to([3.4, y, 0])
            ok = Arrow([-1.15, y, 0], [1.15, y, 0], buff=0, color=DIM, stroke_width=3)
            gr.add(VGroup(kl, ok, kr))
        ik = yazi("İK karşılığı", 22, AMBER, True).move_to([0, 2.15, 0])
        a = self.altyazi("İK dilinde: emir kartı bir iş tanımıdır.", eski=a)
        self.play(FadeIn(ik), FadeIn(gr[0]), run_time=0.8)
        self.wait(1.9)
        a = self.altyazi("\"Bitti\" cümlesi teslim ölçütü; dosya listesi kaynak sınırıdır.", eski=a)
        self.play(FadeIn(gr[1]), FadeIn(gr[2]), run_time=0.8)
        self.wait(2.3)
        self.play(FadeOut(gr), FadeOut(ik), run_time=0.5)

        # Kapanış: amaç kazanır
        k1 = kutu("emrin amacı", 3.6, 0.9, GREEN, 20).move_to([-3.2, 0.8, 0])
        k2 = kutu("\"bitti\" koşulu", 3.6, 0.9, RED, 20).move_to([3.2, 0.8, 0])
        celiski = yazi("çelişirse", 18, DIM).move_to([0, 0.8, 0])
        kaz = yazi("Amaç kazanır. Fark raporun başına yazılır.", 22, AMBER, True).move_to([0, -0.5, 0])
        a = self.altyazi("Amaç ile bitti koşulu çelişirse amaç kazanır.", eski=a)
        self.play(FadeIn(k1), FadeIn(k2), FadeIn(celiski), run_time=0.8)
        self.wait(1.2)
        self.play(FadeIn(kaz), run_time=0.5)
        self.wait(2.5)

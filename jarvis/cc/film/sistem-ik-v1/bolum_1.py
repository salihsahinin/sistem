from stil import *


class Bolum1(Bolum):
    NO = 1
    BASLIK = "Sistem nedir"

    def govde(self):
        o = olgular()

        # (1) Açılış sorusu
        soru = yazi("Bir kişi, bir ekibin işini", 34, INK, True).move_to([0, 1.0, 0])
        soru2 = yazi("tek başına yürütebilir mi?", 34, AMBER, True).move_to([0, 0.3, 0])
        self.play(FadeIn(soru), FadeIn(soru2), run_time=0.8)
        alt = self.altyazi("Bu filmin konusu, bu sorunun bir cevabı: sistem.")
        self.wait(6.0)
        self.play(FadeOut(soru), FadeOut(soru2), run_time=0.5)

        # (2) Tanım: sistem = insan + ajanlar + kurallar
        k1 = kutu("1 insan", 3.2, 1.0, CYAN, 22)
        k2 = kutu("yapay zekâ ekibi", 3.2, 1.0, GREEN, 22)
        k3 = kutu("yazılı kurallar", 3.2, 1.0, AMBER, 22)
        k1.move_to([-4.0, 1.4, 0])
        k2.move_to([0.0, 1.4, 0])
        k3.move_to([4.0, 1.4, 0])
        art1 = yazi("+", 36, DIM, True).move_to([-2.0, 1.4, 0])
        art2 = yazi("+", 36, DIM, True).move_to([2.0, 1.4, 0])
        e1 = yazi("Salih, tek karar verici", 15, DIM).move_to([-4.0, 0.6, 0])
        e2 = yazi("ajanlardan oluşan ekip", 15, DIM).move_to([0.0, 0.6, 0])
        e3 = yazi("hepsinin uyduğu kurallar", 15, DIM).move_to([4.0, 0.6, 0])
        alt = self.altyazi("Sistem, üç parçanın birleşimidir.", eski=alt)
        self.play(FadeIn(k1), FadeIn(e1), run_time=0.6)
        self.wait(1.2)
        self.play(FadeIn(art1), FadeIn(k2), FadeIn(e2), run_time=0.6)
        self.wait(1.2)
        self.play(FadeIn(art2), FadeIn(k3), FadeIn(e3), run_time=0.6)
        self.wait(2.0)

        # Ajan tanımı
        tanim = VGroup(
            yazi("Ajan", 24, GREEN, True),
            yazi("verilen görevi kendi başına", 20, INK),
            yazi("adım adım yürüten yapay zekâ çalışanı", 20, INK),
        ).arrange(DOWN, buff=0.2).move_to([0, -1.1, 0])
        cerceve = SurroundingRectangle(tanim, color=GREEN, buff=0.25, corner_radius=0.12)
        alt = self.altyazi("Ajan, rol tanımı verilmiş bir çalışan gibidir.", eski=alt)
        self.play(FadeIn(tanim), Create(cerceve), run_time=0.8)
        self.wait(6.0)
        self.play(*[FadeOut(m) for m in [k1, k2, k3, art1, art2, e1, e2, e3, tanim, cerceve]], run_time=0.5)

        # (3) Depo
        klasor = kutu("depo: tüm dosyaların durduğu ortak klasör", 8.6, 0.9, CYAN, 20).move_to([0, 1.9, 0])
        ogeler = VGroup(
            kutu("kurallar", 2.4, 0.8, AMBER, 20),
            kutu("kararlar", 2.4, 0.8, GREEN, 20),
            kutu("işler", 2.4, 0.8, CYAN, 20),
            kutu("kayıtlar", 2.4, 0.8, RED, 20),
        ).arrange(RIGHT, buff=0.3).move_to([0, 0.3, 0])
        gizli = yazi("Hepsi düz dosyadır. Gizli bilgi yoktur.", 22, INK).move_to([0, -1.2, 0])
        alt = self.altyazi("Her şey tek ortak klasörde durur ve herkes okuyabilir.", eski=alt)
        self.play(FadeIn(klasor), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(g) for g in ogeler], lag_ratio=0.3), run_time=1.2)
        self.wait(1.5)
        self.play(FadeIn(gizli), run_time=0.5)
        self.wait(5.0)
        self.play(FadeOut(klasor), FadeOut(ogeler), FadeOut(gizli), run_time=0.5)

        # (4) Üç sayı
        def sayi_blogu(deger, etiket, renk, x):
            s = yazi(str(deger), 64, renk, True).move_to([x, 0.6, 0])
            a = yazi(etiket, 16, INK).move_to([x, -0.5, 0])
            return VGroup(s, a)

        b1 = sayi_blogu(o["ajan_sayisi"], "ajan:" + chr(10) + "kendi dizini olan çalışan", GREEN, -4.2)
        b2 = sayi_blogu(o["commit_sayisi"], "kayıtlı değişiklik:" + chr(10) + "her biri tarihli bir kayıt", CYAN, 0.0)
        b3 = sayi_blogu(o["skill_sayisi"], "hazır iş tarifi:" + chr(10) + "adım adım yönerge", AMBER, 4.2)
        # ikinci satır açıklamaları taşmasın diye kısa tutuldu
        alt = self.altyazi("Sistemin bugünkü boyutu, depo sayımından okundu.", eski=alt)
        for b in (b1, b2, b3):
            self.play(FadeIn(b), run_time=0.6)
            self.wait(2.8)
        kaynak = yazi("kaynak: depo sayımı, %s" % o["as_of"], 14, DIM).move_to([0, -1.6, 0])
        self.play(FadeIn(kaynak), run_time=0.4)
        self.wait(3.5)
        self.play(FadeOut(b1), FadeOut(b2), FadeOut(b3), FadeOut(kaynak), run_time=0.5)

        # (5) Yol haritası
        basliklar = ["Sistem nedir", "Roller", "Kural kitabı", "Karar", "İş bölme",
                     "İş takibi", "Kalite kontrol", "Hafıza", "Günlük ritim", "Örnek vaka"]
        sol = VGroup()
        sag = VGroup()
        for i, b in enumerate(basliklar):
            t = yazi("%d  %s" % (i + 1, b), 22, CYAN if i == 0 else INK, i == 0)
            (sol if i < 5 else sag).add(t)
        for g in (sol, sag):
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        sol.move_to([-2.6, 0.5, 0])
        sag.move_to([2.6, 0.5, 0])
        alt = self.altyazi("Film 10 bölümden oluşur. Şu an birinci bölümdeyiz.", eski=alt)
        self.play(LaggedStart(*[FadeIn(t) for t in list(sol) + list(sag)], lag_ratio=0.25), run_time=2.5)
        self.wait(8.0)

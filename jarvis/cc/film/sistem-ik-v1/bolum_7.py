from stil import *


class Bolum7(Bolum):
    NO = 7
    BASLIK = "Kalite kontrol"

    def temizle(self, *ogeler):
        self.play(FadeOut(Group(*ogeler)), run_time=0.5)

    def govde(self):
        o = olgular()

        # Ekran 1: yapan ölçmez
        bas = yazi("Kural: yapan ölçmez", 28, AMBER, True).move_to([0, 2.5, 0])
        a = kutu("Yapan ajan", 3.0, 0.9, CYAN).move_to([-4, 0.6, 0])
        h = kutu("Hakem ajan", 3.0, 0.9, GREEN).move_to([4, 0.6, 0])
        self.play(FadeIn(bas), FadeIn(a), FadeIn(h), run_time=0.8)
        s = self.altyazi("Ajan: bir işi yapan yapay zeka çalışanı. İşi yapan ajan işini ölçmez.")
        self.wait(2.8)
        perde = Rectangle(width=0.25, height=2.6, fill_color=SLAB, fill_opacity=1,
                          stroke_color=DIM, stroke_width=2).move_to([0, 0.6, 0])
        perde_et = yazi("perde", 16, DIM).move_to([0, -1.0, 0])
        ok = Arrow([-2.4, 0.6, 0], [2.4, 0.6, 0], buff=0, color=INK, stroke_width=3)
        ok_et = yazi("iddia + kanıt", 16, INK).move_to([0, 1.2, 0])
        self.play(FadeIn(perde), FadeIn(perde_et), run_time=0.6)
        self.play(GrowArrow(ok), FadeIn(ok_et), run_time=0.6)
        s = self.altyazi("Hakem ajan: işi yapandan ayrı, bağımsız denetçi.", eski=s)
        self.wait(2.6)
        n1 = yazi("bilmez: işi kimin yaptığını", 17, RED).move_to([4, -0.6, 0])
        n2 = yazi("bilmez: ne beklendiğini", 17, RED).move_to([4, -1.1, 0])
        self.play(FadeIn(n1), FadeIn(n2), run_time=0.6)
        s = self.altyazi("Hakem yalnız iddiaya ve kanıta bakar; gerisini görmez.", eski=s)
        self.wait(2.8)
        self.temizle(bas, a, h, perde, perde_et, ok, ok_et, n1, n2, s)

        # Ekran 2: her rakam kaynaklı
        bas = yazi("Kural: her rakam kaynaklıdır", 28, AMBER, True).move_to([0, 2.5, 0])
        sayi = yazi(str(o["commit_sayisi"]), 60, AMBER, True).move_to([0, 1.2, 0])
        etiket = yazi("kayıtlı değişiklik sayısı (bu filmdeki bir rakam)", 18, INK).move_to([0, 0.4, 0])
        self.play(FadeIn(bas), FadeIn(sayi), FadeIn(etiket), run_time=0.8)
        s = self.altyazi("Bir rakam tek başına durmaz; yanında nereden geldiği yazar.")
        self.wait(2.6)
        kay = yazi("kaynak: " + o["kaynak"], 17, CYAN).move_to([0, -0.4, 0])
        self.play(FadeIn(kay), run_time=0.5)
        s = self.altyazi("Depo: tüm dosyaların durduğu ortak klasör. Sayım oradan alındı.", eski=s)
        self.wait(2.8)
        tar = yazi("geçerli olduğu tarih: " + o["as_of"], 17, CYAN).move_to([0, -0.9, 0])
        self.play(FadeIn(tar), run_time=0.5)
        s = self.altyazi("Rakam zamanla değişir; bu yüzden geçerlilik tarihi de yazılır.", eski=s)
        self.wait(2.6)
        kes = yazi("kestirim ise soru işaretiyle işaretlenir: yaklaşık değer [?]", 17, AMBER).move_to([0, -1.6, 0])
        self.play(FadeIn(kes), run_time=0.5)
        s = self.altyazi("Kestirim: ölçülmemiş tahmin. Tahmin, kesin rakam gibi görünmez.", eski=s)
        self.wait(2.6)
        self.temizle(bas, sayi, etiket, kay, tar, kes, s)

        # Ekran 3: önce yeniden üret, sonra düzelt
        bas = yazi("Kural: önce yeniden üret, sonra düzelt", 28, AMBER, True).move_to([0, 2.5, 0])
        k1 = kutu("Hata bildirimi", 3.4, 0.9, RED, 18).move_to([-4.6, 0.6, 0])
        k2 = kutu("Baştan sona tekrar", 3.4, 0.9, AMBER, 18).move_to([0, 0.6, 0])
        k3 = kutu("Düzeltme", 3.4, 0.9, GREEN, 18).move_to([4.6, 0.6, 0])
        self.play(FadeIn(bas), FadeIn(k1), run_time=0.7)
        s = self.altyazi("Önce hata, kullanıcının yaşadığı gibi görülür.")
        self.wait(2.4)
        o1 = Arrow(k1.get_right(), k2.get_left(), buff=0.1, color=INK)
        self.play(GrowArrow(o1), FadeIn(k2), run_time=0.7)
        s = self.altyazi("Hata, baştan sona aynı adımlarla yeniden üretilir.", eski=s)
        self.wait(2.6)
        o2 = Arrow(k2.get_right(), k3.get_left(), buff=0.1, color=INK)
        self.play(GrowArrow(o2), FadeIn(k3), run_time=0.7)
        s = self.altyazi("Düzeltme ancak ondan sonra yapılır.", eski=s)
        self.wait(2.2)
        yasak = yazi("hatayı görmeden düzeltmek yok", 18, RED).move_to([0, -1.0, 0])
        self.play(FadeIn(yasak), run_time=0.5)
        s = self.altyazi("Tekrar edilemeyen hata, düzeltildi diye kapatılmaz.", eski=s)
        self.wait(2.6)
        self.temizle(bas, k1, k2, k3, o1, o2, yasak, s)

        # Ekran 4: dürüst rapor
        bas = yazi("Kural: dürüst rapor", 28, AMBER, True).move_to([0, 2.5, 0])
        self.play(FadeIn(bas), run_time=0.5)
        satirlar = [
            ("iş başarısız oldu", "rapor: başarısız", RED, 1.3),
            ("bir adım atlandı", "rapor: atlandı", AMBER, 0.2),
            ("plan ya da niyet var", "kanıt sayılmaz", DIM, -0.9),
        ]
        grup = [bas]
        metin = [
            "Başarısız iş, başarısız diye yazılır.",
            "Atlanan adım, atlandı diye yazılır.",
            "Yapılacak diye söz verilen şey, yapılmış sayılmaz.",
        ]
        s = None
        for (sol, sag, renk, y), m in zip(satirlar, metin):
            ks = kutu(sol, 4.2, 0.8, renk, 18).move_to([-3.4, y, 0])
            kr = kutu(sag, 4.2, 0.8, renk, 18).move_to([3.4, y, 0])
            ak = Arrow(ks.get_right(), kr.get_left(), buff=0.1, color=INK)
            self.play(FadeIn(ks), GrowArrow(ak), FadeIn(kr), run_time=0.7)
            s = self.altyazi(m, eski=s)
            self.wait(2.6)
            grup += [ks, kr, ak]
        self.temizle(*grup, s)

        # Ekran 5: İK karşılığı
        bas = yazi("İK karşılığı", 28, AMBER, True).move_to([0, 2.5, 0])
        self.play(FadeIn(bas), run_time=0.5)
        grup = [bas]
        eslesme = [
            ("Yapan ölçmez", "bağımsız denetim", CYAN, 1.0),
            ("kaynak, tekrar, dürüst rapor", "kanıta dayalı performans değerlendirme", GREEN, -0.3),
        ]
        for sol, sag, renk, y in eslesme:
            ks = kutu(sol, 4.8, 0.8, renk, 16).move_to([-3.9, y, 0])
            kr = kutu(sag, 5.6, 0.8, renk, 16).move_to([3.5, y, 0])
            ak = Arrow(ks.get_right(), kr.get_left(), buff=0.1, color=INK)
            self.play(FadeIn(ks), GrowArrow(ak), FadeIn(kr), run_time=0.7)
            self.wait(1.2)
            grup += [ks, kr, ak]
        s = self.altyazi("Sistemdeki kalite kontrol, İK'nın bildiği denetim ve değerlendirmeyle aynı mantık.")
        self.wait(3.0)

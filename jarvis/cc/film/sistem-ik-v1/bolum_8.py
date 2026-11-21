from stil import *


def belge(baslik, renk=CYAN, gen=1.5, yuk=1.9, satir=4):
    """Belge simgesi: dikdörtgen + çizgiler + küçük başlık."""
    d = Rectangle(width=gen, height=yuk, color=renk, stroke_width=2.5, fill_color=PANEL, fill_opacity=1)
    cizgiler = VGroup(*[
        Line([-gen / 2 + 0.2, 0, 0], [gen / 2 - 0.2, 0, 0], color=DIM, stroke_width=2).move_to(
            d.get_center() + UP * (yuk / 2 - 0.55 - i * 0.28))
        for i in range(satir)
    ])
    t = yazi(baslik, 14, renk).next_to(d, UP, buff=0.12)
    return VGroup(d, cizgiler, t)


class Bolum8(Bolum):
    NO = 8
    BASLIK = "Hafıza ve kayıt"

    def govde(self):
        o = olgular()

        # 1. Sorun: boş kafa
        bas = Circle(radius=0.75, color=DIM, stroke_width=3, fill_color=PANEL, fill_opacity=1)
        omuz = Arc(radius=1.3, start_angle=0, angle=PI, color=DIM, stroke_width=3).next_to(bas, DOWN, buff=0.1)
        bos = yazi("boş", 22, AMBER, True).move_to(bas)
        kafa = VGroup(bas, omuz, bos).move_to([-3.2, 0.3, 0])
        etk = yazi("ajan: yapay zekâ çalışanı", 16, DIM).next_to(kafa, DOWN, buff=0.35)
        self.play(FadeIn(kafa), FadeIn(etk), run_time=0.8)
        sor = yazi("Her yeni oturumda hafıza sıfır", 24, AMBER, True).move_to([2.6, 1.0, 0])
        tan = yazi("oturum: ajanın tek bir çalışma süresi", 17, DIM).move_to([2.6, 0.3, 0])
        dun = yazi("Dün ne yaptığını bilmiyor", 20, INK).move_to([2.6, -0.5, 0])
        a = self.altyazi("Ajan her oturuma sıfır hafızayla başlar.")
        self.play(FadeIn(sor), run_time=0.5)
        self.wait(1.5)
        self.play(FadeIn(tan), run_time=0.5)
        self.wait(1.8)
        self.play(FadeIn(dun), run_time=0.5)
        a = self.altyazi("Dün ne yaptığını kendiliğinden hatırlamaz.", eski=a)
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in [kafa, etk, sor, tan, dun]], run_time=0.6)

        # 2. Çözüm: oturumlar arası belge
        o1 = kutu("Oturum 1", 2.4, 0.9, CYAN, 20).move_to([-4.6, 0.2, 0])
        o2 = kutu("Oturum 2", 2.4, 0.9, GREEN, 20).move_to([4.6, 0.2, 0])
        bel = belge("kayıt", AMBER).move_to([0, 0.1, 0])
        yaz = Arrow(o1.get_right(), bel.get_left(), buff=0.15, color=CYAN, stroke_width=3)
        oku = Arrow(bel.get_right(), o2.get_left(), buff=0.15, color=GREEN, stroke_width=3)
        yaz_e = yazi("yazar", 16, CYAN).next_to(yaz, UP, buff=0.1)
        oku_e = yazi("okur", 16, GREEN).next_to(oku, UP, buff=0.1)
        a = self.altyazi("Çözüm: hafıza ajanın içinde değil, dosyalardadır.", eski=a)
        self.play(FadeIn(o1), FadeIn(o2), FadeIn(bel), run_time=0.8)
        self.wait(1.2)
        self.play(GrowArrow(yaz), FadeIn(yaz_e), run_time=0.7)
        a = self.altyazi("Oturum 1 biterken ne olduğunu belgeye yazar.", eski=a)
        self.wait(2.0)
        self.play(GrowArrow(oku), FadeIn(oku_e), run_time=0.7)
        a = self.altyazi("Oturum 2 önce bu belgeyi okuyarak başlar.", eski=a)
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in [o1, o2, bel, yaz, oku, yaz_e, oku_e]], run_time=0.6)

        # 3. Dört kayıt türü
        a = self.altyazi("Dört tür kayıt tutulur.", eski=a)
        veri = [
            ("Seans kaydı", "oturum sonunda ne değişti, sırada ne var", "%d kayıt" % o["seans_kaydi"], CYAN),
            ("Karar defteri", "alınan kararların tarihli listesi", "", GREEN),
            ("İş defteri", "işlerin durumunu tutan kütük", "%d satır" % o["kutuk_satiri"], AMBER),
            ("Değişiklik geçmişi", "yapılan her değişikliğin kaydı", "%d kayıtlı değişiklik" % o["commit_sayisi"], RED),
        ]
        yerler = [[-3.2, 1.5, 0], [3.2, 1.5, 0], [-3.2, -0.5, 0], [3.2, -0.5, 0]]
        kutular = []
        for (b, ac, sayi, renk), yer in zip(veri, yerler):
            r = RoundedRectangle(width=6.0, height=1.6, corner_radius=0.12, color=renk, stroke_width=2.5,
                                 fill_color=PANEL, fill_opacity=1)
            t1 = yazi(b, 20, renk, True)
            t2 = yazi(ac, 15, INK)
            parcalar = [t1, t2]
            if sayi:
                parcalar.append(yazi(sayi, 16, DIM))
            ic = VGroup(*parcalar).arrange(DOWN, buff=0.14).move_to(r)
            g = VGroup(r, ic).move_to(yer)
            kutular.append(g)
        for g in kutular:
            self.play(FadeIn(g), run_time=0.6)
            self.wait(2.2)
        a = self.altyazi("Hepsi düz dosya; herkes açıp okuyabilir.", eski=a)
        self.wait(2.2)
        self.play(*[FadeOut(g) for g in kutular], run_time=0.6)

        # 4. Silme yasağı
        a = self.altyazi("Hiçbir kayıt silinmez.", eski=a)
        kayitlar = VGroup(*[
            kutu("kayıt %d" % (i + 1), 1.7, 0.7, DIM, 16) for i in range(4)
        ]).arrange(RIGHT, buff=0.3).move_to([-1.2, 1.3, 0])
        self.play(FadeIn(kayitlar), run_time=0.7)
        arsiv = kutu("arşiv: eskiyen kayıtların klasörü", 6.0, 0.9, AMBER, 17).move_to([0, -1.4, 0])
        self.play(FadeIn(arsiv), run_time=0.6)
        self.wait(1.4)
        eski_kayit = kayitlar[0]
        yer_tutucu = kutu("adres: arşiv", 1.7, 0.7, AMBER, 14).move_to(eski_kayit)
        tasi = eski_kayit.copy()
        a = self.altyazi("Eskiyen kayıt arşive iner.", eski=a)
        self.play(tasi.animate.scale(0.7).move_to(arsiv.get_center() + UP * 0.0 + LEFT * 0.0), run_time=1.2)
        self.play(FadeOut(tasi), Transform(eski_kayit, yer_tutucu), run_time=0.8)
        a = self.altyazi("Yerinde adresi kalır; kayıt yok olmaz.", eski=a)
        self.wait(2.4)
        self.play(*[FadeOut(m) for m in [kayitlar, arsiv]], run_time=0.6)

        # 5. Adres ilkesi
        a = self.altyazi("Ayrıntı her yerde tekrar yazılmaz.", eski=a)
        ozet = VGroup(
            yazi("Özet", 18, CYAN, True),
            yazi("kısa bir cümle", 16, INK),
            yazi("adres: ayrıntının yeri", 16, AMBER),
        ).arrange(DOWN, buff=0.15)
        ozk = SurroundingRectangle(ozet, color=CYAN, buff=0.25, corner_radius=0.1, stroke_width=2.5)
        ozg = VGroup(ozk, ozet).move_to([-3.4, 0.4, 0])
        ay = belge("ayrıntı (tek yerde)", GREEN, 2.0, 2.2, 5).move_to([3.4, 0.1, 0])
        ok = Arrow(ozg.get_right(), ay.get_left(), buff=0.2, color=AMBER, stroke_width=3)
        self.play(FadeIn(ozg), FadeIn(ay), run_time=0.8)
        self.wait(1.4)
        self.play(GrowArrow(ok), run_time=0.7)
        a = self.altyazi("Kısa özet yazılır; ayrıntı için adres gösterilir.", eski=a)
        self.wait(2.4)
        a = self.altyazi("Okuyan, gerekirse adrese gidip ayrıntıyı açar.", eski=a)
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in [ozg, ay, ok]], run_time=0.6)

        # 6. İK karşılığı
        a = self.altyazi("İK dilinde bu iki şeye karşılık gelir.", eski=a)
        s1 = VGroup(yazi("Seans kaydı", 20, CYAN, True), yazi("devir teslim tutanağı", 18, INK)).arrange(DOWN, buff=0.15)
        s2 = VGroup(yazi("Kayıtların tümü", 20, GREEN, True), yazi("kurumsal hafıza", 18, INK)).arrange(DOWN, buff=0.15)
        k1 = VGroup(RoundedRectangle(width=5.2, height=1.5, corner_radius=0.12, color=CYAN, stroke_width=2.5,
                                     fill_color=PANEL, fill_opacity=1), s1).move_to([-3.2, 0.5, 0])
        s1.move_to(k1[0])
        k2 = VGroup(RoundedRectangle(width=5.2, height=1.5, corner_radius=0.12, color=GREEN, stroke_width=2.5,
                                     fill_color=PANEL, fill_opacity=1), s2).move_to([3.2, 0.5, 0])
        s2.move_to(k2[0])
        self.play(FadeIn(k1), run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(k2), run_time=0.6)
        self.wait(2.0)
        son = yazi("Kişi değişse de bilgi kalır", 24, AMBER, True).move_to([0, -1.5, 0])
        self.play(FadeIn(son), run_time=0.6)
        a = self.altyazi("Çalışan ayrılsa da bilgi kayıtlarda durur.", eski=a)
        self.wait(2.6)

from stil import *


def kt(metin, gen=4.0, yuk=0.6, renk=CYAN, boy=16):
    """Kutu; metin kutuya sığmazsa küçültülür."""
    g = kutu(metin, gen, yuk, renk, boy)
    t = g[1]
    if t.width > gen - 0.3:
        t.scale_to_fit_width(gen - 0.3)
    return g


def ok(a, b, renk=DIM):
    return Arrow(a.get_right(), b.get_left(), buff=0.1, color=renk, stroke_width=3, tip_length=0.2)


def ok_asagi(a, b, renk=DIM):
    return Arrow(a.get_bottom(), b.get_top(), buff=0.05, color=renk, stroke_width=3, tip_length=0.15)


def kucuk(metin, x, y, renk=DIM, boy=14, gen=3.8):
    t = yazi(metin, boy, renk).move_to([x, y, 0])
    if t.width > gen:
        t.scale_to_fit_width(gen)
    return t


class Bolum9(Bolum):
    NO = 9
    BASLIK = "Günlük ritim"

    def temizle(self):
        gidecek = [m for m in self.mobjects if m is not self.ust and m.get_center()[1] > -3.5]
        self.play(*[FadeOut(m) for m in gidecek], run_time=0.8)

    def govde(self):
        F = olgular()
        X = [-4.5, 0.0, 4.5]

        # ---------- 1. Açılış ----------
        h1 = yazi("1 · Açılış", 20, AMBER, True).move_to([X[0], 2.55, 0])
        self.play(FadeIn(h1), run_time=0.4)
        s = self.altyazi('Salih "seans başı" der. Ajan önce durumu okur.')
        a = kt('Salih: "seans başı"', renk=AMBER).move_to([X[0], 1.8, 0])
        b = kt("Ajan önce durumu okur", renk=CYAN).move_to([X[0], 1.0, 0])
        self.play(FadeIn(a), run_time=0.5)
        self.play(FadeIn(b), run_time=0.5)
        okunur = VGroup(
            kucuk("neredeyiz", X[0], 0.45),
            kucuk("sırada ne var", X[0], 0.15),
            kucuk("son oturum ne bıraktı", X[0], -0.15),
        )
        self.play(FadeIn(okunur, lag_ratio=0.4), run_time=1.0)
        self.wait(1.8)
        s = self.altyazi("Sonra üç kontrol kapısından geçer.", eski=s)
        c = kt("Üç kontrol kapısı", renk=GREEN).move_to([X[0], -0.75, 0])
        kapilar = VGroup(
            kucuk("başka oturum açık mı", X[0], -1.3),
            kucuk("dosyalar tutarlı mı", X[0], -1.6),
            kucuk("veri güncel mi", X[0], -1.9),
        )
        self.play(FadeIn(c), run_time=0.5)
        self.play(FadeIn(kapilar, lag_ratio=0.4), run_time=1.2)
        d = kucuk("seans: bir çalışma oturumu · ajan: yapay zekâ asistanı", 0, -2.5, DIM, 15, 12.0)
        self.play(FadeIn(d), run_time=0.4)
        self.wait(2.2)

        # ---------- 2. Çalışma ----------
        h2 = yazi("2 · Çalışma", 20, AMBER, True).move_to([X[1], 2.55, 0])
        self.play(FadeIn(h2), run_time=0.4)
        s = self.altyazi("Salih hedefi söyler. Ajan işi böler ve işçilere dağıtır.", eski=s)
        a2 = kt("Salih hedefi söyler", renk=AMBER).move_to([X[1], 1.8, 0])
        b2 = kt("Ajan işi böler", renk=CYAN).move_to([X[1], 1.0, 0])
        self.play(FadeIn(a2), run_time=0.5)
        self.play(FadeIn(b2), run_time=0.5)
        isci = VGroup(*[kt("işçi %d" % (i + 1), 1.2, 0.5, DIM, 14) for i in range(3)])
        isci.arrange(RIGHT, buff=0.12).move_to([X[1], 0.2, 0])
        oklar = VGroup(*[ok_asagi(b2, m, DIM) for m in isci])
        self.play(FadeIn(isci, lag_ratio=0.3), FadeIn(oklar), run_time=1.0)
        self.wait(1.8)
        s = self.altyazi("Raporları toplar. Her araç kullanımı kayda geçer.", eski=s)
        c2 = kt("Raporları toplar", renk=CYAN).move_to([X[1], -0.6, 0])
        e2 = kt("Her araç kullanımı kayda geçer", renk=GREEN).move_to([X[1], -1.4, 0])
        self.play(FadeIn(c2), run_time=0.5)
        self.play(FadeIn(e2), run_time=0.5)
        self.play(FadeOut(d), run_time=0.2)
        d = kucuk("işçi: tek göreve bakan yardımcı ajan", 0, -2.5, DIM, 15, 12.0)
        self.play(FadeIn(d), run_time=0.4)
        self.wait(2.2)

        # ---------- 3. Kapanış ----------
        h3 = yazi("3 · Kapanış", 20, AMBER, True).move_to([X[2], 2.55, 0])
        self.play(FadeIn(h3), run_time=0.4)
        s = self.altyazi('Salih "seans bitimi" der. Ajan teslim kaydını yazar.', eski=s)
        a3 = kt('Salih: "seans bitimi"', renk=AMBER).move_to([X[2], 1.8, 0])
        b3 = kt("Teslim kaydı yazılır", renk=CYAN).move_to([X[2], 1.0, 0])
        self.play(FadeIn(a3), run_time=0.5)
        self.play(FadeIn(b3), run_time=0.5)
        teslim = VGroup(
            kucuk("ne değişti", X[2], 0.45),
            kucuk("hangi kararlar", X[2], 0.15),
            kucuk("sırada ne var", X[2], -0.15),
        )
        self.play(FadeIn(teslim, lag_ratio=0.4), run_time=1.0)
        self.wait(1.8)
        s = self.altyazi("Testleri koşar, kayıtları toplar.", eski=s)
        c3 = kt("Testler koşar", renk=GREEN).move_to([X[2], -0.75, 0])
        e3 = kt("Kayıtlar toplanır", renk=GREEN).move_to([X[2], -1.55, 0])
        self.play(FadeIn(c3), run_time=0.5)
        self.play(FadeIn(e3), run_time=0.5)
        self.play(FadeOut(d), run_time=0.2)
        d = kucuk("test: işin doğru çalıştığını denetleyen kontrol", 0, -2.5, DIM, 15, 12.0)
        self.play(FadeIn(d), run_time=0.4)
        self.wait(2.2)

        # ---------- 4. Gün ne zaman sayılır ----------
        self.temizle()
        s = self.altyazi("Gün, kayıt ortak depoya gönderilince sayılır.")
        k1 = kt("Günün kaydı", 3.0, 0.8, CYAN, 18).move_to([-4.5, 1.6, 0])
        k2 = kt("Ortak depo", 3.0, 0.8, CYAN, 18).move_to([0, 1.6, 0])
        k3 = kt("Gün sayılır", 3.0, 0.8, GREEN, 18).move_to([4.5, 1.6, 0])
        self.play(FadeIn(k1), run_time=0.5)
        self.play(FadeIn(k2), GrowArrow(ok(k1, k2)), run_time=0.8)
        self.play(FadeIn(k3), GrowArrow(ok(k2, k3, GREEN)), run_time=0.8)
        dep = kucuk("depo: herkesin eriştiği ortak klasör", 0, 0.75, DIM, 15, 8.0)
        self.play(FadeIn(dep), run_time=0.4)
        self.wait(1.6)
        s = self.altyazi("Gönderme yalnız Salih'in açık sözüyle yapılır.", eski=s)
        izin = kt("Salih'in açık sözü", 3.4, 0.7, AMBER, 18).move_to([-2.25, -0.1, 0])
        self.play(FadeIn(izin), run_time=0.5)
        self.wait(1.8)
        s = self.altyazi("Plan ya da niyet gün sayılmaz.", eski=s)
        pl = kt("Plan ya da niyet", 3.4, 0.7, RED, 18).move_to([-2.25, -1.1, 0])
        yok = kt("sayılmaz", 2.2, 0.7, RED, 18).move_to([2.25, -1.1, 0])
        self.play(FadeIn(pl), run_time=0.5)
        self.play(FadeIn(yok), GrowArrow(ok(pl, yok, RED)), run_time=0.8)
        say = kucuk("Depoda şu an %d seans kaydı var (sayım: %s)" % (F["seans_kaydi"], F["as_of"]),
                    0, -1.95, DIM, 15, 12.0)
        self.play(FadeIn(say), run_time=0.4)
        self.wait(2.4)

        # ---------- 5. Paralel oturumlar ----------
        self.temizle()
        s = self.altyazi("Aynı anda birden çok oturum çalışabilir.")
        seritler = VGroup(*[kt("Oturum %s: kendi kopyası" % h, 4.2, 0.7, CYAN, 16) for h in "ABC"])
        seritler.arrange(DOWN, buff=0.35).move_to([-3.6, 0.5, 0])
        self.play(FadeIn(seritler, lag_ratio=0.3), run_time=1.2)
        kop = kucuk("kopya: dosyaların ayrı bir çalışma nüshası", -3.6, -1.35, DIM, 15, 6.4)
        self.play(FadeIn(kop), run_time=0.4)
        self.wait(1.6)
        s = self.altyazi("Birleştirmeyi yalnız ana ajan yapar, Salih onaylarsa.", eski=s)
        birl = kt("Birleştirme: yalnız ana ajan", 4.6, 0.9, GREEN, 18).move_to([3.6, 0.5, 0])
        onay = kt("Salih onaylar", 3.0, 0.6, AMBER, 18).move_to([3.6, 1.7, 0])
        oklar = VGroup(*[Arrow(m.get_right(), birl.get_left(), buff=0.1, color=DIM, stroke_width=3, tip_length=0.18)
                         for m in seritler])
        self.play(FadeIn(birl), *[GrowArrow(o) for o in oklar], run_time=1.0)
        self.play(FadeIn(onay), GrowArrow(ok_asagi(onay, birl, AMBER)), run_time=0.8)
        self.wait(2.6)

        # ---------- 6. İK karşılığı ----------
        self.temizle()
        s = self.altyazi("İK dilinde karşılığı: vardiya devir teslimi ve günlük kapanış raporu.")
        t = tablo(["Sistemde", "İK karşılığı"],
                  [["Seans başı", "vardiya devir teslimi"],
                   ["Teslim kaydı", "günlük kapanış raporu"]],
                  boy=22, hucre_gen=5.2, hucre_yuk=0.9)
        t.move_to([0, 0.6, 0])
        self.play(FadeIn(t[0]), run_time=0.5)
        self.play(FadeIn(t[1]), run_time=0.7)
        self.wait(1.2)
        self.play(FadeIn(t[2]), run_time=0.7)
        self.wait(2.0)
        s = self.altyazi("Her gün aynı ritim: aç, çalış, kapat, kaydı gönder.", eski=s)
        self.wait(2.4)

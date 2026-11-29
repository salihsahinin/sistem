"""Sayfa 3: Markov karar süreci. Klip a: Markov özelliği (hız neden durumda). Klip b: geçiş olasılığı ve beş parça."""
import random

from stil import *

import sim

olcek_kol = 1.25


def kol_ciz(taban, aci, renk, kalinlik=9, opak=1.0):
    def nokta(p):
        return taban + olcek_kol * np.array([p[0], p[1], 0.0])
    dn, un = nokta(sim.dirsek(aci[0])), nokta(sim.uc(*aci))
    g = VGroup(Line(taban, dn, color=renk, stroke_width=kalinlik), Line(dn, un, color=renk, stroke_width=kalinlik),
               Dot(dn, radius=0.08, color=renk), Dot(un, radius=0.09, color=renk))
    g.set_opacity(opak)
    return g


def uc_nokta(taban, aci):
    p = sim.uc(*aci)
    return taban + olcek_kol * np.array([p[0], p[1], 0.0])


class Bolum03(Kisa):
    no = 3
    baslik = "Markov karar süreci"
    parca = "a"

    def govde(self):
        if self.parca == "a":
            self.klip_a()
        else:
            self.klip_b()

    # ---------- klip a: aynı fotoğraf, iki gelecek ----------
    def klip_a(self):
        taban = np.array([-3.4, -1.7, 0.0])
        poz = (math.radians(40), math.radians(50))
        hiz_b = (1.9, -1.3)
        _, _, iz_a = sim.ilerlet(poz, (0.0, 0.0), (0.0, 0.0), 10)
        _, _, iz_b = sim.ilerlet(poz, hiz_b, (0.0, 0.0), 10)
        u = ValueTracker(0)
        zemin = Line(taban + LEFT * 0.5, taban + RIGHT * 0.5, color=cizgi, stroke_width=4).shift(DOWN * 0.13)
        taban_n = Dot(taban, radius=0.12, color=dim)
        foto = kol_ciz(taban, poz, ink)
        self.play(FadeIn(zemin), FadeIn(foto), FadeIn(taban_n), run_time=0.7)
        b1 = yazi("fotoğraf: açı 1 = 40°, açı 2 = 50°", 22, ink).move_to([0.5, 2.1, 0], aligned_edge=LEFT)
        b2 = yazi("eylem: tork yok (0, 0)", 22, yesil).move_to([0.5, 1.55, 0], aligned_edge=LEFT)
        self.play(FadeIn(b1), FadeIn(b2), run_time=0.5)
        self.anlat("Kolun bir anlık fotoğrafı. Motorlara tork verilmiyor.", bekle=3.0)
        soru = yazi("bir sonraki an?", 26, turuncu, True).move_to([0.5, 0.7, 0], aligned_edge=LEFT)
        self.play(FadeIn(soru), run_time=0.4)
        self.anlat("Bir an sonra kol nerede olur? Yalnız bu fotoğraftan söylenemez.", bekle=3.4)

        kol_a = always_redraw(lambda: kol_ciz(taban, sim.iz_aci(iz_a, u.get_value()), mavi, 7))
        kol_b = always_redraw(lambda: kol_ciz(taban, sim.iz_aci(iz_b, u.get_value()), turuncu, 7))
        ea = yazi("duruyorduysa: yerinde kalır", 22, mavi).move_to([0.5, 0.0, 0], aligned_edge=LEFT)
        eb = yazi("hareket hâlindeyse: savrulur", 22, turuncu).move_to([0.5, -0.55, 0], aligned_edge=LEFT)
        self.play(foto.animate.set_opacity(0.25), run_time=0.3)
        self.add(kol_b, kol_a, taban_n)
        self.anlat("Aynı fotoğraf, iki farklı gelecek.", bekle=0)
        self.play(u.animate.set_value(1), FadeIn(ea), FadeIn(eb), run_time=3.0, rate_func=linear)
        self.wait(1.2)
        self.anlat("Durum yalnız açılardan oluşursa gelecek, geçmişe de bağlı kalır.", bekle=3.6)

        self.play(u.animate.set_value(0), run_time=0.8)
        ucn = uc_nokta(taban, poz)
        eps = 1e-3
        ileri = uc_nokta(taban, (poz[0] + hiz_b[0] * eps, poz[1] + hiz_b[1] * eps))
        yon = (ileri - ucn) / eps
        ok_h = Arrow(ucn, ucn + 0.55 * yon, buff=0, color=turuncu, stroke_width=5)
        eh = yazi("durum = açılar + hızlar", 24, ink, True).move_to([0.5, -1.35, 0], aligned_edge=LEFT)
        self.play(GrowArrow(ok_h), FadeIn(eh), FadeOut(soru), run_time=0.7)
        self.anlat("Hızları da duruma ekleyelim. Artık iki fotoğraf farklı iki durumdur.", bekle=3.6)
        self.play(FadeOut(ok_h), run_time=0.2)
        self.play(u.animate.set_value(1), run_time=2.0, rate_func=linear)
        self.anlat("Markov özelliği: gelecek yalnız şimdiki duruma ve eyleme bağlıdır, geçmişe değil.", bekle=4.5,
                   renk=turuncu)

    # ---------- klip b: aynı durum, aynı eylem, farklı sonuç ----------
    def klip_b(self):
        taban = np.array([-3.4, -1.7, 0.0])
        poz = (math.radians(40), math.radians(50))
        tork = (5.0, 2.5)
        r = random.Random(11)
        deneme = 30
        izler = []
        for _ in range(deneme):
            m = (tork[0] + r.gauss(0, 2.2), tork[1] + r.gauss(0, 2.2))
            izler.append(sim.ilerlet(poz, (0.0, 0.0), m, 4)[2])
        v = ValueTracker(0)          # kesirli deneme sayacı
        zemin = Line(taban + LEFT * 0.5, taban + RIGHT * 0.5, color=cizgi, stroke_width=4).shift(DOWN * 0.13)
        taban_n = Dot(taban, radius=0.12, color=dim)
        foto = kol_ciz(taban, poz, ink, opak=0.3)

        def sahne():
            x = v.get_value()
            k = min(int(x), deneme - 1)
            g = VGroup()
            for j in range(min(int(x), deneme)):
                g.add(Dot(uc_nokta(taban, izler[j][-1]), radius=0.055, color=sari))
            if x < deneme:
                g.add(kol_ciz(taban, sim.iz_aci(izler[k], x - k), mavi, 7))
            return g

        def sayac():
            return yazi("deneme %d / %d" % (min(int(v.get_value() + 1e-6), deneme), deneme), 20, dim).move_to(
                [-3.4, 2.3, 0])

        sahne_m, sayac_m = always_redraw(sahne), always_redraw(sayac)
        b1 = yazi("durum: hep aynı (duran kol)", 21, mavi).move_to([0.6, 2.2, 0], aligned_edge=LEFT)
        b2 = yazi("eylem: hep aynı tork (5,0 ve 2,5)", 21, yesil).move_to([0.6, 1.7, 0], aligned_edge=LEFT)
        self.add(zemin, foto, sahne_m, taban_n, sayac_m)
        self.play(FadeIn(b1), FadeIn(b2), run_time=0.5)
        self.anlat("Hep aynı durumdan başlayıp hep aynı torku veriyoruz.", bekle=0)
        self.play(v.animate.set_value(4), run_time=3.2, rate_func=linear)
        self.anlat("Gerçek motor her seferinde biraz farklı iter. Kol her denemede başka bir noktaya varır.",
                   bekle=0)
        self.play(v.animate.set_value(deneme), run_time=6.5, rate_func=linear)
        gecis = MathTex(r"P(s' \mid s, a)", font_size=46, color=sari).move_to([0.6, 0.85, 0], aligned_edge=LEFT)
        ge = yazi("s durumunda a eylemi yapılınca s′ durumuna varma olasılığı", 17, dim).move_to(
            [0.6, 0.3, 0], aligned_edge=LEFT)
        self.play(Write(gecis), FadeIn(ge), run_time=1.0)
        self.anlat("Tek bir sonraki durum yok; sonraki durumların bir olasılık dağılımı var.", bekle=4.0)
        satirlar = VGroup(*[yazi(s, 20, ink) for s in (
            "S: durumlar", "A: eylemler", "P: geçiş olasılıkları", "R: ödül", "γ: iskonto")]).arrange(
            DOWN, buff=0.16, aligned_edge=LEFT).move_to([0.6, -1.25, 0], aligned_edge=LEFT)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.15) for s in satirlar], lag_ratio=0.25), run_time=1.8)
        self.anlat("Markov karar süreci bu beş parçadır: durumlar, eylemler, geçiş, ödül, iskonto.", bekle=4.5,
                   renk=turuncu)


class Bolum03a(Bolum03):
    parca = "a"


class Bolum03b(Bolum03):
    parca = "b"

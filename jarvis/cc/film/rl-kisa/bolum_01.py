"""Sayfa 1: ajan-ortam döngüsü. Kol üzerinde durum, eylem, ödül akışı ve üç ajanın toplam ödülü."""
from stil import *

import sim


class Bolum01(Kisa):
    no = 1
    baslik = "Ajan-ortam döngüsü"
    parca = "a"

    def govde(self):
        n = sim.adim_sayisi
        kosular = {
            "rastgele": sim.kos(sim.rastgele_ajan()),
            "aceleci": sim.kos(sim.oransal_ajan(45, 2)),
            "dengeli": sim.kos(sim.oransal_ajan(14, 7)),
        }
        d = {"k": kosular["rastgele"], "hizli": False, "durum": -1, "eylem": -1, "odul": 0}
        t = ValueTracker(0)      # kesirli adım: kolun konumu
        b = ValueTracker(0)      # gösterilen ödül çubuğu sayısı (kesirli)
        taban = np.array([-4.0, -1.2, 0.0])

        def nokta(p):
            return taban + np.array([p[0], p[1], 0.0])

        def aci():
            return sim.ara_aci(d["k"], t.get_value())

        # ---------- ortam ----------
        ortam_kutu = RoundedRectangle(width=5.2, height=3.85, corner_radius=0.12, color=cizgi,
                                      stroke_width=1.6).move_to([-4.0, -0.525, 0])
        ortam_yazi = yazi("ortam", 22, dim, True).move_to([-6.05, 1.12, 0])
        zemin = Line(taban + LEFT * 0.45, taban + RIGHT * 0.45, color=cizgi, stroke_width=4).shift(DOWN * 0.13)
        hedef_n = nokta(sim.hedef)
        hedef_m = VGroup(Dot(hedef_n, radius=0.08, color=sari),
                         Circle(radius=0.2, color=sari, stroke_width=2.2).move_to(hedef_n))
        hedef_yazi = yazi("hedef", 17, sari).next_to(hedef_m, UP, buff=0.08)

        def kol():
            t1, t2 = aci()
            dn, un = nokta(sim.dirsek(t1)), nokta(sim.uc(t1, t2))
            return VGroup(Line(taban, dn, color=ink, stroke_width=9), Line(dn, un, color=ink, stroke_width=9),
                          Dot(taban, radius=0.11, color=dim), Dot(dn, radius=0.09, color=dim),
                          Dot(un, radius=0.09, color=mavi))

        def mesafe():
            t1, t2 = aci()
            un = nokta(sim.uc(t1, t2))
            if np.linalg.norm(un - hedef_n) < 0.06:
                return VGroup()
            return DashedLine(un, hedef_n, color=kirmizi, stroke_width=2.5, dash_length=0.07)

        kol_m = always_redraw(kol)
        mesafe_m = always_redraw(mesafe)

        # ---------- ajan ----------
        ajan_kutu = RoundedRectangle(width=3.5, height=1.9, corner_radius=0.12, color=turuncu,
                                     stroke_width=2).move_to([4.5, 0.4, 0])
        ajan_yazi = yazi("ajan", 30, turuncu, True).move_to([4.5, 0.72, 0])
        ajan_alt = yazi("karar veren program", 18, dim).move_to([4.5, 0.12, 0])

        # ---------- üç ok ----------
        x0, x1 = -1.4, 2.75
        ok_d = Arrow([x0, 1.0, 0], [x1, 1.0, 0], buff=0, color=mavi, stroke_width=4, max_tip_length_to_length_ratio=0.05)
        ok_e = Arrow([x1, 0.4, 0], [x0, 0.4, 0], buff=0, color=yesil, stroke_width=4, max_tip_length_to_length_ratio=0.05)
        ok_o = Arrow([x0, -0.2, 0], [x1, -0.2, 0], buff=0, color=sari, stroke_width=4, max_tip_length_to_length_ratio=0.05)

        def satir(metin, renk, y):
            m = yazi(metin, 18, renk)
            return m.move_to([x0 + 0.15, y + 0.2, 0], aligned_edge=LEFT)

        def durum_yazi():
            i = min(int(t.get_value()), n) if d["hizli"] else d["durum"]
            if i < 0:
                return satir("durum", mavi, 1.0)
            a = d["k"]["aci"][i]
            return satir("durum:  açı 1 = %d°,  açı 2 = %d°" % (round(math.degrees(a[0])), round(math.degrees(a[1]))),
                         mavi, 1.0)

        def eylem_yazi():
            i = min(int(t.get_value()), n - 1) if d["hizli"] else d["eylem"]
            if i < 0:
                return satir("eylem", yesil, 0.4)
            m = d["k"]["tork"][i]
            return satir("eylem:  tork 1 = %s,  tork 2 = %s" % (virgullu(m[0], 1, True), virgullu(m[1], 1, True)),
                         yesil, 0.4)

        def odul_yazi():
            i = min(int(t.get_value()), n) if d["hizli"] else d["odul"]
            if i < 1:
                return satir("ödül", sari, -0.2)
            return satir("ödül:  %s" % virgullu(d["k"]["odul"][i], 2), sari, -0.2)

        durum_m, eylem_m, odul_m = always_redraw(durum_yazi), always_redraw(eylem_yazi), always_redraw(odul_yazi)

        # ---------- ödül çubukları ----------
        cx0, cy0, aralik, gen, olcek = -0.8, -1.0, 0.24, 0.17, 0.5
        taban_cizgi = Line([-0.95, cy0, 0], [6.4, cy0, 0], color=cizgi, stroke_width=1.6)
        cubuk_yazi = yazi("ödüller: her adım bir çubuk, aşağı uzadıkça kötü", 15, dim).move_to(
            [6.4, cy0 - 1.32, 0], aligned_edge=RIGHT)

        def cubuklar():
            v = b.get_value()
            g = VGroup()
            for k in range(1, n + 1):
                oran = min(1.0, max(0.0, v - (k - 1)))
                if oran <= 0:
                    break
                h = max(0.012, olcek * abs(d["k"]["odul"][k]) * oran)
                r = Rectangle(width=gen, height=h, stroke_width=0, fill_color=sari, fill_opacity=0.9)
                r.move_to([cx0 + (k - 1) * aralik, cy0 - h / 2, 0])
                g.add(r)
            return g

        cubuk_m = always_redraw(cubuklar)

        def adim_yazi():
            return yazi("adım %d / %d" % (min(int(t.get_value() + 1e-6), n), n), 22, dim).move_to([0.7, 1.9, 0])

        def toplam_yazi():
            k = min(int(b.get_value() + 1e-6), n)
            return yazi("toplam ödül: %s" % virgullu(sim.toplam(d["k"], k), 2), 24, sari, True).move_to([4.5, 1.9, 0])

        adim_m, toplam_m = always_redraw(adim_yazi), always_redraw(toplam_yazi)

        def parla(ok, sure=0.9):
            self.play(ShowPassingFlash(ok.copy().set_stroke(width=10, color=WHITE), time_width=0.5), run_time=sure)

        sahne = [ortam_kutu, ortam_yazi, zemin, kol_m, hedef_m, hedef_yazi, mesafe_m, ajan_kutu, ajan_yazi, ajan_alt,
                 ok_d, ok_e, ok_o, durum_m, eylem_m, odul_m, taban_cizgi, cubuk_yazi, cubuk_m, adim_m, toplam_m]
        self._ajan_alt = ajan_alt

        if self.parca == "a":
            # ---------- klip a: döngünün kendisi ----------
            self.play(FadeIn(ortam_kutu), FadeIn(ortam_yazi), FadeIn(zemin), FadeIn(kol_m), FadeIn(hedef_m),
                      FadeIn(hedef_yazi), FadeIn(mesafe_m), run_time=0.7)
            self.anlat("Ortam: iki eklemli kol ve sarı hedef. Kırmızı çizgi: aradaki uzaklık.", bekle=3.2)
            self.play(FadeIn(ajan_kutu), FadeIn(ajan_yazi), FadeIn(ajan_alt), GrowArrow(ok_d), GrowArrow(ok_e),
                      GrowArrow(ok_o), FadeIn(durum_m), FadeIn(eylem_m), FadeIn(odul_m), FadeIn(taban_cizgi),
                      FadeIn(cubuk_yazi), FadeIn(cubuk_m), FadeIn(adim_m), FadeIn(toplam_m), run_time=0.8)
            self.anlat("Ajan: motorlara verilecek torka karar veren program.", bekle=2.4)
            d["durum"] = 0
            self.anlat("1. Ajan durumu görür: açılar, hızlar, hedefin yeri.", bekle=0)
            parla(ok_d, 0.8)
            self.wait(1.7)
            d["eylem"] = 0
            self.anlat("2. Bir eylem seçer: iki motora tork.", bekle=0)
            parla(ok_e, 0.8)
            self.wait(1.3)
            self.anlat("3. Ortam bir adım ilerler: kol hareket eder.", bekle=0)
            self.play(t.animate.set_value(1), run_time=1.5, rate_func=linear)
            self.wait(0.5)
            d["odul"] = 1
            d["durum"] = 1
            self.anlat("4. Ortam bir ödül sayısı gönderir: eksi uzaklık.", bekle=0)
            parla(ok_o, 0.8)
            self.play(b.animate.set_value(1), run_time=0.5)
            self.wait(1.6)
            self.anlat("Sonra aynı döngü: durum, eylem, ödül. Her adımda bir çubuk.", bekle=0)
            for k in (1, 2, 3):
                parla(ok_d, 0.35)
                d["eylem"] = k
                parla(ok_e, 0.35)
                self.play(t.animate.set_value(k + 1), run_time=0.8, rate_func=linear)
                d["odul"] = k + 1
                d["durum"] = k + 1
                parla(ok_o, 0.35)
                self.play(b.animate.set_value(k + 1), run_time=0.3)
            return

        # ---------- klip b: üç ajan, toplam ödül ----------
        d["hizli"] = True
        self.add(*sahne)
        self.wait(0.4)
        skor_x = {"rastgele": -0.1, "aceleci": 2.5, "dengeli": 5.05}

        def skor(ad):
            m = yazi("%s: %s" % (ad, virgullu(sim.toplam(kosular[ad]), 2)), 20, ink).move_to([skor_x[ad], 2.5, 0])
            self.play(FadeIn(m, shift=UP * 0.1), run_time=0.3)
            return m

        def ad_degis(ad):
            yeni = yazi("şimdi: %s ajan" % ad, 18, dim).move_to([4.5, 0.12, 0])
            self.play(FadeOut(self._ajan_alt), run_time=0.12)
            self.play(FadeIn(yeni), run_time=0.2)
            self._ajan_alt = yeni

        def kosu(ad, cumle, sonuc, bekle):
            d["k"] = kosular[ad]
            ad_degis(ad)
            self.anlat(cumle, bekle=0)
            self.play(t.animate.set_value(n), b.animate.set_value(n), run_time=5.5, rate_func=linear)
            self.anlat(sonuc, bekle=bekle)
            m = skor(ad)
            return m

        kosu("rastgele", "Aynı kol, üç ajan. Birincisi torku rastgele seçiyor.",
             "Hedefe gitmedi. Çubuklar hep uzun.", 2.2)
        self.play(t.animate.set_value(0), b.animate.set_value(0), run_time=0.7)
        kosu("aceleci", "İkincisi aceleci: hedefe doğru çok sert itiyor.",
             "Önce hızla yaklaştı, sonra hedefi aştı ve sallandı.", 3.0)
        self.play(t.animate.set_value(0), b.animate.set_value(0), run_time=0.7)
        s3 = kosu("dengeli", "Üçüncüsü hedefe yaklaşırken yavaşlıyor.",
                  "Sallanma yok. Toplam ödül en yüksek.", 2.2)
        self.play(Create(SurroundingRectangle(s3, color=turuncu, buff=0.12, corner_radius=0.08, stroke_width=2.5)),
                  run_time=0.4)
        self.anlat("Ajanın peşinde olduğu şey tek adımın ödülü değil, toplamıdır.", bekle=3.5, renk=turuncu)


class Bolum01a(Bolum01):
    parca = "a"


class Bolum01b(Bolum01):
    parca = "b"

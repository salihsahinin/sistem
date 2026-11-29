"""Sayfa 2: getiri ve iskonto. Klip a: anlık ödül ile getiri farkı. Klip b: gama ile ağırlıklandırma."""
from stil import *

import sim


def cubuk_satiri(oduller, x0, y0, aralik, gen, olcek, renk):
    """Tabandan aşağı sarkan ödül çubukları; VGroup içinde k = 1..N sırasıyla."""
    g = VGroup()
    for k, r in enumerate(oduller):
        h = max(0.012, olcek * abs(r))
        c = Rectangle(width=gen, height=h, stroke_width=0, fill_color=renk, fill_opacity=0.9)
        c.move_to([x0 + k * aralik, y0 - h / 2, 0])
        g.add(c)
    return g


class Bolum02(Kisa):
    no = 2
    baslik = "Getiri ve iskonto"
    parca = "a"

    def govde(self):
        n = sim.adim_sayisi
        ace = sim.kos(sim.oransal_ajan(45, 2))["odul"][1:]
        den = sim.kos(sim.oransal_ajan(14, 7))["odul"][1:]
        if self.parca == "a":
            self.klip_a(n, ace, den)
        else:
            self.klip_b(n, ace)

    # ---------- klip a: anlık ödül yanıltır, getiri yanıltmaz ----------
    def klip_a(self, n, ace, den):
        x0, aralik, gen, olcek = -5.5, 0.38, 0.26, 0.9
        y1, y2, simdi = 1.75, -0.35, 3
        s1 = cubuk_satiri(ace, x0, y1, aralik, gen, olcek, cizgi)
        s2 = cubuk_satiri(den, x0, y2, aralik, gen, olcek, cizgi)
        t1 = Line([x0 - 0.3, y1, 0], [x0 + (n - 1) * aralik + 0.3, y1, 0], color=cizgi, stroke_width=1.5)
        t2 = Line([x0 - 0.3, y2, 0], [x0 + (n - 1) * aralik + 0.3, y2, 0], color=cizgi, stroke_width=1.5)
        a1 = yazi("aceleci ajan", 20, ink, True).move_to([x0 + (n - 1) * aralik + 0.3, y1 + 0.3, 0], aligned_edge=RIGHT)
        a2 = yazi("dengeli ajan", 20, ink, True).move_to([x0 + (n - 1) * aralik + 0.3, y2 + 0.3, 0], aligned_edge=RIGHT)
        self.play(FadeIn(t1), FadeIn(t2), FadeIn(a1), FadeIn(a2), FadeIn(s1), FadeIn(s2), run_time=0.8)
        self.anlat("Her çubuk bir adımın ödülü. Üstte aceleci ajan, altta dengeli ajan.", bekle=3.2)

        xc = x0 + (simdi - 1) * aralik + aralik / 2
        imlec = DashedLine([xc, y1 + 0.55, 0], [xc, y2 - 1.45, 0], color=dim, stroke_width=2, dash_length=0.08)
        imlec_yazi = yazi("şimdi: adım %d" % simdi, 18, dim).move_to([xc, y1 + 0.78, 0])
        self.play(Create(imlec), FadeIn(imlec_yazi), run_time=0.6)
        b1, b2 = s1[simdi - 1], s2[simdi - 1]
        e1 = yazi(virgullu(ace[simdi - 1]), 18, turuncu, True).next_to(b1, DOWN, buff=0.1)
        e2 = yazi(virgullu(den[simdi - 1]), 18, turuncu, True).next_to(b2, DOWN, buff=0.1)
        self.play(b1.animate.set_fill(turuncu), b2.animate.set_fill(turuncu), FadeIn(e1), FadeIn(e2), run_time=0.6)
        self.anlat("Bu adımın ödülü: aceleci %s, dengeli %s. Aceleci önde görünüyor."
                   % (virgullu(ace[simdi - 1]), virgullu(den[simdi - 1])), bekle=4.2)

        formul = MathTex(r"G_t = R_{t+1} + R_{t+2} + R_{t+3} + \cdots", font_size=40, color=ink).move_to([0, -2.0, 0])
        self.play(FadeOut(e1), FadeOut(e2), run_time=0.3)
        self.anlat("Getiri: bu adımdan sonra gelecek bütün ödüllerin toplamı.", bekle=0)
        self.play(LaggedStart(*[s1[k].animate.set_fill(sari) for k in range(simdi, n)], lag_ratio=0.04),
                  LaggedStart(*[s2[k].animate.set_fill(sari) for k in range(simdi, n)], lag_ratio=0.04),
                  Write(formul), run_time=2.2)
        self.wait(1.4)
        g1, g2 = sum(ace[simdi:]), sum(den[simdi:])
        xs = x0 + (n - 1) * aralik + 0.25
        gy1 = yazi("getiri = %s" % virgullu(g1), 22, sari, True).move_to([xs, y1 - 0.75, 0], aligned_edge=RIGHT)
        gy2 = yazi("getiri = %s" % virgullu(g2), 22, sari, True).move_to([xs, y2 - 0.75, 0], aligned_edge=RIGHT)
        self.play(FadeIn(gy1, shift=UP * 0.1), FadeIn(gy2, shift=UP * 0.1), run_time=0.5)
        self.anlat("Aceleci için %s, dengeli için %s. Getiriye bakınca dengeli önde."
                   % (virgullu(g1), virgullu(g2)), bekle=4.2)
        self.play(Create(SurroundingRectangle(gy2, color=turuncu, buff=0.1, corner_radius=0.08, stroke_width=2.5)),
                  run_time=0.4)
        self.anlat("Ajanın büyütmeye çalıştığı sayı anlık ödül değil, getiridir.", bekle=3.5, renk=turuncu)

    # ---------- klip b: iskonto ----------
    def klip_b(self, n, ace):
        x0, aralik, gen, olcek, y0 = -5.5, 0.38, 0.26, 1.25, 1.9
        gama = ValueTracker(1.0)
        taban = Line([x0 - 0.3, y0, 0], [x0 + (n - 1) * aralik + 0.3, y0, 0], color=cizgi, stroke_width=1.5)
        golge = VGroup()
        for k, r in enumerate(ace):
            h = max(0.012, olcek * abs(r))
            golge.add(Rectangle(width=gen, height=h, stroke_width=1.2, stroke_color=cizgi, fill_opacity=0)
                      .move_to([x0 + k * aralik, y0 - h / 2, 0]))

        def dolu():
            g = VGroup()
            v = gama.get_value()
            for k, r in enumerate(ace):
                h = max(0.012, olcek * abs(r) * v ** k)
                g.add(Rectangle(width=gen, height=h, stroke_width=0, fill_color=sari, fill_opacity=0.9)
                      .move_to([x0 + k * aralik, y0 - h / 2, 0]))
            return g

        def agirliklar():
            v = gama.get_value()
            g = VGroup()
            for k in (0, 5, 10, 20):
                g.add(yazi("×%s" % virgullu(v ** k), 16, turuncu).move_to([x0 + k * aralik, y0 + 0.25, 0]))
            return g

        def sayilar():
            v = gama.get_value()
            g = sum(r * v ** k for k, r in enumerate(ace))
            return VGroup(yazi("γ = %s" % virgullu(v), 30, turuncu, True),
                          yazi("getiri = %s" % virgullu(g), 26, sari, True)).arrange(RIGHT, buff=0.8).move_to(
                [0, -0.75, 0])

        dolu_m, agir_m, sayi_m = always_redraw(dolu), always_redraw(agirliklar), always_redraw(sayilar)
        formul = MathTex(r"G_t = R_{t+1} + \gamma\,R_{t+2} + \gamma^{2} R_{t+3} + \gamma^{3} R_{t+4} + \cdots",
                         font_size=40, color=ink).move_to([0, -1.85, 0])
        ad = yazi("aceleci ajanın ödülleri, adım 1'den 30'a", 18, dim).move_to([x0 - 0.3, y0 + 0.7, 0],
                                                                                aligned_edge=LEFT)
        self.add(taban, golge, dolu_m, ad)
        self.wait(0.3)
        self.anlat("Getiride uzaktaki ödül yakındaki kadar sayılmalı mı? Çoğu zaman hayır.", bekle=3.4)
        self.play(Write(formul), run_time=1.6)
        self.add(agir_m, sayi_m)
        self.anlat("İskonto katsayısı gama: bir adım ötedeki ödül gama ile, iki adım ötedeki gama kare ile çarpılır.",
                   bekle=5.0)
        self.anlat("Gama 1 iken hepsi tam sayılır. Şimdi gamayı 0,9 yapalım.", bekle=0)
        self.wait(1.6)
        self.play(gama.animate.set_value(0.9), run_time=2.6)
        self.anlat("On adım sonraki ödül artık 0,35 ağırlıkla sayılıyor. Dolu kısım gölgesinden kısa.", bekle=4.4)
        self.anlat("Gama 0,5: ajan yalnız ilk birkaç adımı görür.", bekle=0)
        self.play(gama.animate.set_value(0.5), run_time=2.6)
        self.wait(2.0)
        self.anlat("Gama 1'e yakınsa ajan uzak görüşlü, 0'a yakınsa kısa görüşlü olur.", bekle=4.0, renk=turuncu)


class Bolum02a(Bolum02):
    parca = "a"


class Bolum02b(Bolum02):
    parca = "b"

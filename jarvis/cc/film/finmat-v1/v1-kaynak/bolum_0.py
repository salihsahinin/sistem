from stil import *


class Bolum0(Scene):
    """Açılış kartı: başlık ve beş haftanın yol haritası."""

    def construct(self):
        self.camera.background_color = BG
        ust = yazi("MAT 471E · Finansal matematik", 30, DIM, True).move_to([0, 2.5, 0])
        baslik = yazi("Belirsiz geleceğe bugün fiyat biçmek", 48, INK, True).move_to([0, 1.3, 0])
        alt = yazi("ilk beş hafta, sıfırdan · sonunda çıkmış sorular", 28, DIM).move_to([0, 0.4, 0])
        self.play(FadeIn(ust, shift=DOWN * 0.2), run_time=0.7)
        self.play(Write(baslik), run_time=1.6)
        self.play(FadeIn(alt, shift=UP * 0.15), run_time=0.7)
        duraklar = [("hafta 1", "piyasa, arbitraj", SARI), ("hafta 2", "forward, opsiyon", MAVI),
                    ("hafta 3", "binom ağacı", YESIL), ("hafta 4", "martingale", MOR),
                    ("hafta 5", "Wiener süreci", TURUNCU)]
        g = VGroup()
        for h, k, renk in duraklar:
            g.add(VGroup(yazi(h, 24, renk, True), yazi(k, 22, INK)).arrange(DOWN, buff=0.14))
        g.arrange(RIGHT, buff=0.75, aligned_edge=UP).move_to([0, -1.5, 0])
        if g.width > 12.4:
            g.scale_to_fit_width(12.4)
        cizgi = Line([g.get_left()[0], -0.75, 0], [g.get_right()[0], -0.75, 0], color=CIZGI, stroke_width=3)
        noktalar = VGroup(*[Dot([d.get_center()[0], -0.75, 0], radius=0.09, color=dk[2]) for d, dk in zip(g, duraklar)])
        self.play(Create(cizgi), run_time=0.9)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(n, scale=0.5), FadeIn(d, shift=UP * 0.15))
                                for n, d in zip(noktalar, g)], lag_ratio=0.3), run_time=2.4)
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)

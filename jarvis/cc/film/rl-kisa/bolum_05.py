"""Sayfa 5: Bellman denklemi. Klip a: getirinin özyinelemesi. Klip b: değerler arasında bir adımlık bağ."""
from stil import *

import sim

koyu = "#1B232C"
gama = 0.9


def tex(x, basamak=2):
    """Sayıyı MathTex için ondalık virgüllü yazar."""
    if round(x, basamak) == 0:
        x = 0.0
    return ("%.*f" % (basamak, x)).replace(".", "{,}")


def isi(v, en_kotu):
    """Değer rengi: 0 parlak sarı, en_kotu koyu."""
    return interpolate_color(ManimColor(koyu), ManimColor(sari), max(0.0, min(1.0, 1 - v / en_kotu)) ** 1.6)


class Duzlem:
    """Tek eklemin durum düzlemi ızgarası (yatay açı hatası, dikey hız) için çizim yardımcıları."""

    def __init__(self, sol, alt, hx, hy):
        self.sol, self.alt, self.hx, self.hy = sol, alt, hx, hy
        self.gen, self.yuk = sim.iz_sut * hx, sim.iz_sat * hy

    def merkez(self, i, j):
        return np.array([self.sol + (i + 0.5) * self.hx, self.alt + (j + 0.5) * self.hy, 0.0])

    def nokta(self, e, w):
        e = max(-sim.iz_e, min(sim.iz_e, e))
        w = max(-sim.iz_w, min(sim.iz_w, w))
        return np.array([self.sol + (e + sim.iz_e) / (2 * sim.iz_e) * self.gen,
                         self.alt + (w + sim.iz_w) / (2 * sim.iz_w) * self.yuk, 0.0])

    def kare(self, i, j, dolgu, opak=1.0):
        return Rectangle(width=self.hx * 0.94, height=self.hy * 0.94, stroke_width=0, fill_color=dolgu,
                         fill_opacity=opak).move_to(self.merkez(i, j))

    def cerceve(self, i, j, renk=turuncu):
        return Rectangle(width=self.hx, height=self.hy, stroke_width=3, stroke_color=renk, fill_opacity=0).move_to(
            self.merkez(i, j))

    def deger_haritasi(self, v, en_kotu):
        return VGroup(*[self.kare(i, j, isi(v[i][j], en_kotu)) for i in range(sim.iz_sut) for j in range(sim.iz_sat)])

    def politika_haritasi(self, tork):
        """tork(i, j) -> tork; renkler sayfa 4a ile aynı (yeşil ileri, kırmızı geri)."""
        g = VGroup()
        for i in range(sim.iz_sut):
            for j in range(sim.iz_sat):
                m = tork(i, j)
                g.add(self.kare(i, j, yesil if m >= 0 else kirmizi, 0.12 + 0.8 * abs(m) / sim.tork_siniri))
        return g

    def eksen(self):
        return VGroup(Line(self.nokta(-sim.iz_e, 0), self.nokta(sim.iz_e, 0), color=ink, stroke_width=1.2),
                      Line(self.nokta(0, -sim.iz_w), self.nokta(0, sim.iz_w), color=ink, stroke_width=1.2),
                      Dot(self.nokta(0, 0), radius=0.07, color=sari))

    def etiket(self, ust, boy=17):
        return VGroup(
            yazi("açı hatası (hedef − açı 1)  →", boy, dim).move_to([self.sol + self.gen / 2, self.alt - 0.26, 0]),
            yazi("hız  →", boy, dim).rotate(PI / 2).move_to([self.sol - 0.26, self.alt + self.yuk / 2, 0]),
            yazi(ust, boy + 2, ink, True).move_to([self.sol + self.gen / 2, self.alt + self.yuk + 0.28, 0]))


class Bolum05(Kisa):
    no = 5
    baslik = "Bellman denklemi"
    parca = "a"

    def govde(self):
        if self.parca == "a":
            self.klip_a()
        else:
            self.klip_b()

    # ---------- klip a: getirinin özyinelemesi ----------
    def klip_a(self):
        n = sim.adim_sayisi
        kosu = sim.kos(sim.oransal_ajan(14, 7))
        odul = kosu["odul"][1:]
        t = 3
        g_t, r1, g_t1 = sim.iskontolu(kosu, gama, t), kosu["odul"][t + 1], sim.iskontolu(kosu, gama, t + 1)
        assert abs(g_t - (r1 + gama * g_t1)) < 1e-9
        assert abs(round(r1, 2) + gama * round(g_t1, 2) - round(g_t, 2)) < 0.005

        x0, aralik, gen, olcek, y0 = -5.5, 0.38, 0.26, 0.9, 0.5
        cub = VGroup()
        for k, r in enumerate(odul):
            h = max(0.012, olcek * abs(r))
            cub.add(Rectangle(width=gen, height=h, stroke_width=0, fill_color=cizgi, fill_opacity=0.9)
                    .move_to([x0 + k * aralik, y0 - h / 2, 0]))
        taban = Line([x0 - 0.3, y0, 0], [x0 + (n - 1) * aralik + 0.3, y0, 0], color=cizgi, stroke_width=1.5)
        ad = yazi("dengeli ajanın ödülleri, adım 1'den 30'a", 18, dim).move_to(
            [x0 + (n - 1) * aralik + 0.3, y0 - 1.0, 0], aligned_edge=RIGHT)
        self.play(FadeIn(taban), FadeIn(cub), FadeIn(ad), run_time=0.8)
        self.anlat("Dengeli ajanın otuz ödülü. Getiri: bundan sonraki ödüllerin iskontolu toplamı. Gama 0,9.",
                   bekle=3.8)

        xc = x0 + (t - 1) * aralik + aralik / 2
        imlec = DashedLine([xc, y0 + 0.3, 0], [xc, y0 - 1.75, 0], color=dim, stroke_width=2, dash_length=0.08)
        imlec_yazi = yazi("şimdi: adım t = %d" % t, 18, dim).move_to([xc - 0.12, y0 - 1.6, 0], aligned_edge=RIGHT)

        def ayrac(k1, k2, y):
            """k1..k2 (1'den sayılan adımlar) çubuklarının üstünde yukarı bakan ayraç."""
            a = np.array([x0 + (k1 - 1) * aralik - gen / 2 - 0.04, y, 0])
            b = np.array([x0 + (k2 - 1) * aralik + gen / 2 + 0.04, y, 0])
            return BraceBetweenPoints(b, a, color=ink, buff=0)

        dis = ayrac(t + 1, n, y0 + 1.42).set_color(sari)
        dis_y = VGroup(yazi("adım %d'ten sonraki getiri" % t, 20, sari, True),
                       MathTex(r"G_{%d} = %s" % (t, tex(g_t)), font_size=34, color=sari)).arrange(RIGHT, buff=0.3)
        dis_y.next_to(dis, UP, buff=0.1)
        self.play(Create(imlec), FadeIn(imlec_yazi), run_time=0.5)
        self.play(LaggedStart(*[cub[k].animate.set_fill(sari) for k in range(t, n)], lag_ratio=0.03),
                  FadeIn(dis), FadeIn(dis_y), run_time=1.4)
        self.anlat("Adım %d'ten sonraki getiri: sarı çubukların iskontolu toplamı, %s." % (t, virgullu(g_t)), bekle=3.6)

        ic1 = ayrac(t + 1, t + 1, y0 + 0.08).set_color(turuncu)
        ic1_y = VGroup(yazi("ilk ödül", 18, turuncu, True),
                       MathTex(r"R_{%d} = %s" % (t + 1, tex(r1)), font_size=30, color=turuncu)).arrange(DOWN, buff=0.08)
        ic1_y.next_to(ic1, UP, buff=0.08)
        ic2 = ayrac(t + 2, n, y0 + 0.08).set_color(mavi)
        ic2_y = VGroup(MathTex(r"\gamma \times", font_size=32, color=ink),
                       yazi("geri kalanın getirisi", 18, mavi, True),
                       MathTex(r"G_{%d} = %s" % (t + 1, tex(g_t1)), font_size=30, color=mavi)).arrange(RIGHT, buff=0.2)
        ic2_y.next_to(ic2, UP, buff=0.1)
        self.play(cub[t].animate.set_fill(turuncu), *[cub[k].animate.set_fill(mavi) for k in range(t + 1, n)],
                  FadeIn(ic1), FadeIn(ic1_y), FadeIn(ic2), FadeIn(ic2_y[1:]), run_time=1.0)
        self.anlat("Bu toplamı ikiye ayıralım: ilk ödül (turuncu) ve geri kalan çubuklar (mavi).", bekle=3.6)
        self.play(FadeIn(ic2_y[0]), run_time=0.4)
        self.anlat("Mavi çubuklar da bir getiridir: bir adım sonrasının getirisi. Bir adım uzakta olduğu için gama ile çarpılır.",
                   bekle=5.0)

        formul = MathTex(r"G_t", r"=", r"R_{t+1}", r"+", r"\gamma\,", r"G_{t+1}", font_size=44, color=ink)
        formul[0].set_color(sari)
        formul[2].set_color(turuncu)
        formul[5].set_color(mavi)
        formul.move_to([-2.2, -1.75, 0])
        sayi = MathTex(tex(r1), r"+", r"0{,}9 \times (", tex(g_t1), r")", r"=", tex(g_t), font_size=38, color=ink)
        sayi[0].set_color(turuncu)
        sayi[3].set_color(mavi)
        sayi[6].set_color(sari)
        sayi.move_to([3.2, -1.75, 0])
        self.play(Write(formul), run_time=1.2)
        self.anlat("Getiri = ilk ödül + gama çarpı bir sonraki adımın getirisi.", bekle=3.4)
        self.play(FadeIn(sayi, shift=UP * 0.1), run_time=0.5)
        self.anlat("Sayılarla: %s + 0,9 × (%s) = %s. Eşitlik tutuyor."
                   % (virgullu(r1), virgullu(g_t1), virgullu(g_t)), bekle=3.8)
        self.play(Create(SurroundingRectangle(formul, color=turuncu, buff=0.14, corner_radius=0.08, stroke_width=2.5)),
                  run_time=0.4)
        self.anlat("Getiri kendi cinsinden yazılabiliyor: buna özyineleme denir. Bellman denklemi buradan doğar.",
                   bekle=4.2, renk=turuncu)

    # ---------- klip b: Bellman denklemi ----------
    def klip_b(self):
        pol = sim.tek_politika(14, 7)
        dz = Duzlem(-6.2, -1.95, 0.38, 0.35)
        v = [[sim.tek_getiri(pol, *sim.iz_merkez(i, j), gama) for j in range(sim.iz_sat)] for i in range(sim.iz_sut)]
        en_kotu = min(min(s) for s in v)
        i0, j0 = 14, 8
        e, w = sim.iz_merkez(i0, j0)
        m = pol(e, w)
        e2, w2 = sim.tek_adim(e, w, m)
        r = sim.tek_odul(e2)
        v1, v2 = v[i0][j0], sim.tek_getiri(pol, e2, w2, gama)
        i2, j2 = sim.iz_kare(e2, w2)
        assert abs(v1 - (r + gama * v2)) < 1e-6
        assert abs(round(r, 2) + gama * round(v2, 2) - round(v1, 2)) < 0.005

        harita = dz.deger_haritasi(v, en_kotu)
        eksen, etiket = dz.eksen(), dz.etiket("1. eklemin durum düzlemi · politika: dengeli")
        xs = 3.55
        tanim = VGroup(
            VGroup(yazi("ödül:", 20, dim), MathTex(r"R = -\,|", font_size=32, color=sari),
                   yazi("varılan açı hatası", 19, sari), MathTex(r"|", font_size=32, color=sari)).arrange(RIGHT, buff=0.1),
            VGroup(yazi("iskonto:", 20, dim), MathTex(r"\gamma = 0{,}9", font_size=32, color=ink)).arrange(RIGHT, buff=0.15),
        ).arrange(DOWN, buff=0.14).move_to([xs, 2.25, 0])
        self.play(FadeIn(harita), FadeIn(eksen), FadeIn(etiket), run_time=0.8)
        self.anlat("Sayfa 4'teki durum düzlemi: yatayda açı hatası, dikeyde hız. Parlak kare: yüksek değer.", bekle=3.8)
        self.play(FadeIn(tanim), run_time=0.4)
        self.anlat("Bu düzlemde ödül: varılan durumun eksi mutlak açı hatası. Hedefte sıfır, uzakta eksi.", bekle=4.0)

        c1 = dz.cerceve(i0, j0, turuncu)
        s1 = VGroup(yazi("bu karenin değeri", 19, turuncu, True),
                    MathTex(r"V(s) = %s" % tex(v1), font_size=34, color=turuncu)).arrange(DOWN, buff=0.1).move_to([xs, 1.1, 0])
        self.play(Create(c1), FadeIn(s1), run_time=0.5)
        self.anlat("Bir kare seçelim. Değeri %s: buradan dengeli politikayla koşunca toplanan getiri." % virgullu(v1),
                   bekle=4.0)

        ok = Arrow(dz.merkez(i0, j0), dz.nokta(e2, w2), color=yesil, stroke_width=5, buff=0,
                   max_tip_length_to_length_ratio=0.3)
        c2 = dz.cerceve(i2, j2, mavi)
        vardi = Dot(dz.nokta(e2, w2), radius=0.07, color=mavi)
        s2 = VGroup(
            VGroup(yazi("adımın ödülü", 19, sari, True), MathTex(r"R = %s" % tex(r), font_size=34, color=sari)).arrange(
                DOWN, buff=0.1),
            VGroup(yazi("varılan durumun değeri", 19, mavi, True),
                   MathTex(r"V(s') = %s" % tex(v2), font_size=34, color=mavi)).arrange(DOWN, buff=0.1),
        ).arrange(RIGHT, buff=0.5).move_to([xs, -0.05, 0])
        self.play(GrowArrow(ok), run_time=0.7)
        self.play(FadeIn(vardi), Create(c2), FadeIn(s2), run_time=0.5)
        self.anlat("Politika bir adım atar (yeşil ok). Adımın ödülü %s; varılan durumun değeri %s."
                   % (virgullu(r), virgullu(v2)), bekle=4.6)

        formul = MathTex(r"V^{\pi}(s)", r"=", r"R", r"+", r"\gamma\,", r"V^{\pi}(s')", font_size=40, color=ink)
        formul[0].set_color(turuncu)
        formul[2].set_color(sari)
        formul[5].set_color(mavi)
        sayi = MathTex(tex(v1), r"=", tex(r), r"+", r"0{,}9 \times (", tex(v2), r")", font_size=36, color=ink)
        sayi[0].set_color(turuncu)
        sayi[2].set_color(sari)
        sayi[5].set_color(mavi)
        fs = VGroup(formul, sayi).arrange(DOWN, buff=0.22).move_to([xs, -1.45, 0])
        kutu = SurroundingRectangle(fs, color=turuncu, buff=0.16, corner_radius=0.08, stroke_width=2.5)
        self.play(Write(formul), run_time=1.2)
        self.anlat("Bellman denklemi: bu karenin değeri = adımın ödülü + gama çarpı varılan durumun değeri.", bekle=4.4,
                   renk=turuncu)
        self.play(FadeIn(sayi, shift=UP * 0.1), Create(kutu), run_time=0.6)
        self.anlat("Sayılarla: %s + 0,9 × (%s) = %s. Tutuyor." % (virgullu(r), virgullu(v2), virgullu(v1)), bekle=3.6)

        oklar = VGroup()
        for i in range(0, sim.iz_sut, 2):
            for j in range(1, sim.iz_sat, 2):
                a, b = sim.iz_merkez(i, j)
                a2, b2 = sim.tek_adim(a, b, pol(a, b))
                if abs(a2) < sim.iz_e and abs(b2) < sim.iz_w and (i, j) != (i0, j0):
                    p, q = dz.merkez(i, j), dz.nokta(a2, b2)
                    if np.linalg.norm(q - p) > 0.12:
                        oklar.add(Arrow(p, q, color=ink, stroke_width=2.2, buff=0, tip_length=0.11,
                                        max_tip_length_to_length_ratio=0.5, max_stroke_width_to_length_ratio=20)
                                  .set_opacity(0.75))
        self.play(LaggedStart(*[GrowArrow(o) for o in oklar], lag_ratio=0.03), run_time=1.6)
        self.anlat("Aynı bağ her karede geçerli: her değer, okun vardığı yerin değerine bağlıdır.", bekle=4.2)


class Bolum05a(Bolum05):
    parca = "a"


class Bolum05b(Bolum05):
    parca = "b"

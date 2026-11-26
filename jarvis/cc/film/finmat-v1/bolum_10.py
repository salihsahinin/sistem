from stil import *

# Girdi (senaryo bölüm 10)
ARTISLAR = [+1, +1, -1, +1, -1, -1, -1, +1, +1, +1, +1]
N_LISTESI = [4, 16, 64, 256]
TOHUM = 7


def yuruyus_degerleri(artislar):
    w = [0]
    for a in artislar:
        w.append(w[-1] + a)
    return w


class Bolum10(Bolum):
    NO = 10
    BASLIK = "Sürekli zaman limiti"
    HAFTA = "hafta 4"

    def govde(self):
        self.sahne_bolme()
        self.sahne_log_getiri()
        self.sahne_olcekleme()
        self.sahne_xi()
        self.sahne_yuruyus()
        self.sahne_fiyat()
        self.sahne_limit()

    # 1. [0, 1] aralığını N parçaya bölme
    def sahne_bolme(self):
        L = 11.0
        sol = np.array([-L / 2, -0.2, 0])
        sag = np.array([L / 2, -0.2, 0])
        dogru = Line(sol, sag, color=INK, stroke_width=4)
        e0 = formul("0", boy=40).next_to(sol, DOWN, buff=0.35)
        e1 = formul("1", boy=40).next_to(sag, DOWN, buff=0.35)

        def centikler(n):
            return VGroup(*[Line(sol + RIGHT * L * k / n + DOWN * 0.175, sol + RIGHT * L * k / n + UP * 0.175,
                                 color=SARI if 0 < k < n else INK, stroke_width=2.5) for k in range(n + 1)])

        self.anlat("Ağaçta zaman adım adım ilerliyordu.", bekle=1.8)
        self.anlat("Gerçek piyasada fiyat günde binlerce kez değişir.", bekle=0)
        self.play(Create(dogru), FadeIn(e0), FadeIn(e1), run_time=1.0)
        self.wait(0.8)
        self.anlat("O hâlde adımı küçültelim: bir birim zamanı N parçaya böl.", bekle=0)
        c = centikler(4)
        sayac = formul("N", "=", "4", boy=44).move_to([0, 1.6, 0])
        self.play(LaggedStart(*[Create(x) for x in c], lag_ratio=0.15), FadeIn(sayac), run_time=0.8)
        for n in (8, 16):
            c2 = centikler(n)
            s2 = formul("N", "=", str(n), boy=44).move_to(sayac)
            self.play(ReplacementTransform(c, c2), TransformMatchingTex(sayac, s2), run_time=0.8)
            c, sayac = c2, s2
            self.wait(0.3)
        self.anlat("Her adımın süresi tau = 1/N. Sonra N'yi sonsuza göndereceğiz.", bekle=0)
        tau = formul(r"\tau", "=", r"\dfrac{1}{N}", boy=50).move_to([-1.9, 1.6, 0])
        tau[0].set_color(SARI)
        # tek adımın boyu: ilk parçayı vurgula
        parca = Line(sol, sol + RIGHT * L / 16, color=SARI, stroke_width=8)
        self.play(FadeOut(sayac, shift=UP * 0.2), Write(tau), Create(parca), run_time=1.0)
        self.wait(0.4)
        limit = formul(r"N \to \infty", boy=50).next_to(tau, RIGHT, buff=0.9)
        self.play(Write(limit), run_time=0.7)
        self.wait(0.8)
        self.temizle(sure=0.5)

    # 2. logaritmik getiri iki değer alır
    def sahne_log_getiri(self):
        self.anlat("Logaritmik getiriyle çalışacağız, çünkü adımlar toplanıyor.", bekle=0)
        k = formul(r"k(n) = \ln(1 + K(n)) = \begin{cases} \ln(1+u) & \tfrac{1}{2} \\ \ln(1+d) & \tfrac{1}{2} \end{cases}",
                   boy=50).move_to([0, 0.5, 0])
        if k.width > 12:
            k.scale_to_fit_width(12)
        etiket = yazi("logaritmik getiri (log return)", 28, DIM).next_to(k, DOWN, buff=0.5)
        self.play(Write(k), run_time=1.4)
        self.wait(1.2)
        self.anlat("Her adımda yarı yarıya iki değerden birini alsın.", bekle=0)
        self.play(FadeIn(etiket, shift=UP * 0.1), run_time=0.5)
        self.wait(1.3)
        self.temizle(sure=0.5)

    # 3-4. birim zamandaki ortalama/varyanstan tek adıma (türetme bloğuyla)
    def sahne_olcekleme(self):
        self.anlat("Bir birim zamandaki toplam getirinin ortalamasına m diyelim.", bekle=0)
        f1 = formul(r"m", "=", r"E\big(k(1) + \cdots + k(N)\big)", "=", r"N\,E(k(n))", boy=44)
        f2 = formul(r"\sigma^{2}", "=", r"N\,\mathrm{Var}(k(n))", boy=44)
        if f1.width > 12:
            f1.scale_to_fit_width(12)
        f1.move_to([0, 2.0, 0])
        f2.move_to([0, 1.0, 0])
        f1[0].set_color(YESIL)
        f2[0].set_color(MOR)
        self.play(Write(f1), run_time=1.2)
        self.wait(1.4)
        self.anlat("Varyansına da sigma kare.", bekle=0)
        self.play(Write(f2), run_time=1.0)
        self.wait(0.8)
        self.anlat("Toplam N bağımsız adımdan oluşur; ortalama ve varyans N katına çıkar.", bekle=0)
        self.play(Indicate(f1[4], color=TURUNCU), Indicate(f2[2], color=TURUNCU), run_time=0.8)
        self.wait(1.6)

        # türetme bloğuna yer aç: iki formül biraz yukarı
        self.anlat("Tersinden: tek adımın ortalaması m·tau.", bekle=0)
        self.play(f1.animate.move_to([0, 2.45, 0]), f2.animate.move_to([0, 1.62, 0]), run_time=0.6)
        self.wait(1.2)
        self.anlat("Tek adımın standart sapması sigma·kök tau.", bekle=0)
        self.play(Indicate(f2[0], color=MOR), run_time=0.8)
        self.wait(1.0)

        r0 = formul(r"m = N\,E(k(n))", r"\;\Rightarrow\;", r"E(k(n))", "=", r"\dfrac{m}{N}", "=", r"m\tau", boy=42)
        r1 = formul(r"\sigma^{2} = N\,\mathrm{Var}(k(n))", r"\;\Rightarrow\;", r"\mathrm{Var}(k(n))", "=",
                    r"\dfrac{\sigma^{2}}{N}", "=", r"\sigma^{2}\tau", boy=42)
        r2 = formul(r"\sqrt{\mathrm{Var}(k(n))}", "=", r"\sigma\sqrt{\tau}", boy=42)
        r0[6].set_color(YESIL)
        r1[6].set_color(MOR)
        r2[2].set_color(MOR)
        t = Turetme(r0, r1, r2, aralik=0.3)
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        ust = f2.get_bottom()[1] - 0.25
        alt = -2.32  # iki satırlı anlatım cümlesine pay
        if t.height > ust - alt:
            t.scale_to_fit_height(ust - alt)
        t.move_to([0, (ust + alt) / 2, 0])

        self.play(FadeIn(t.cubuk), FadeIn(t.etiket), run_time=0.5)
        self.anlat("Nereden geliyor? İki yanı N'ye böl; 1/N zaten tau.", bekle=0)
        self.play(Write(r0), run_time=1.2)
        self.play(Indicate(r0[4], color=SARI), run_time=0.6)
        self.wait(0.8)
        self.anlat("Varyans için de aynısı: sigma kare çarpı tau.", bekle=0)
        self.play(Write(r1), run_time=1.2)
        self.wait(0.6)
        self.anlat("Standart sapma varyansın kareköküdür: sigma çarpı kök tau.", bekle=0)
        self.play(TransformFromCopy(r1[2], r2[0]), TransformFromCopy(r1[6], r2[2]), FadeIn(r2[1]), run_time=1.0)
        self.wait(1.6)
        self.anlat("Yarı yarıya iki değer alan değişken,\nortalamadan tam bir standart sapma uzaktadır.", bekle=0)
        self.play(Indicate(r0[6], color=YESIL), Indicate(r2[2], color=MOR), run_time=0.8)
        self.wait(1.7)

        # blok söner, iki formül yerine döner, kutulu k(n) gelir
        self.play(FadeOut(t), f1.animate.move_to([0, 2.0, 0]), f2.animate.move_to([0, 1.0, 0]), run_time=0.6)
        self.anlat("Yani her adım: m·tau artı ya da eksi sigma·kök tau.", bekle=0)
        h = formul(r"k(n)", "=", r"m\tau", r"\pm", r"\sigma\sqrt{\tau}", boy=50).move_to([0, -1.0, 0])
        h[2].set_color(YESIL)
        h[4].set_color(MOR)
        self.play(Write(h), run_time=1.0)
        k = kutu(h)
        self.play(Create(k), run_time=0.6)
        self.wait(2.2)  # kutulu sonuç okunsun
        self.temizle(sure=0.5)

    # 5. rastgeleliği ayırma
    def sahne_xi(self):
        self.anlat("Kesin kısmı ve rastgele kısmı ayıralım.", bekle=0)
        xi = formul(r"\xi(n)", "=", r"\pm\sqrt{\tau}", boy=50).move_to([0, 1.5, 0])
        xi[0].set_color(MOR)
        k = formul(r"k(n)", "=", r"m\tau", "+", r"\sigma\,\xi(n)", boy=54).move_to([0, 0, 0])
        k[2].set_color(YESIL)
        k[4].set_color(MOR)
        self.play(Write(xi), run_time=1.0)
        self.wait(0.8)
        self.anlat("ksi(n): yarı yarıya artı ya da eksi kök tau. Yazı tura gibi.", bekle=0)
        self.play(Indicate(xi[2], color=MOR), run_time=0.6)
        self.play(Write(k), run_time=1.0)
        self.wait(1.0)
        b1 = Brace(k[2], DOWN, buff=0.12, color=YESIL)
        b2 = Brace(k[4], DOWN, buff=0.12, color=MOR)
        e1 = yazi("sürüklenme (drift)", 28, YESIL).next_to(b1, DOWN, buff=0.18)
        e1.shift(RIGHT * (b1.get_center()[0] - e1.get_right()[0] + 0.3))
        e2 = yazi("rastgele kısım", 28, MOR).next_to(b2, DOWN, buff=0.18)
        e2.shift(RIGHT * (b2.get_center()[0] - e2.get_left()[0] - 0.3))
        self.anlat("m·tau kısmına sürüklenme (drift) denir.", bekle=0)
        self.play(GrowFromCenter(b1), FadeIn(e1, shift=UP * 0.1), run_time=0.8)
        self.play(GrowFromCenter(b2), FadeIn(e2, shift=UP * 0.1), run_time=0.8)
        self.wait(0.8)
        self.temizle(sure=0.5)

    # 6. simetrik rastgele yürüyüş, adım adım
    def sahne_yuruyus(self):
        self.anlat("Yazı turaları art arda topla: w(n).", bekle=0)
        w = formul(r"w(n) = \xi(1) + \xi(2) + \cdots + \xi(n), \quad w(0) = 0", boy=44).move_to([0, 2.3, 0])
        etiket = yazi("simetrik rastgele yürüyüş (symmetric random walk)", 26, DIM).next_to(w, DOWN, buff=0.18)
        self.play(Write(w), FadeIn(etiket), run_time=1.2)
        self.wait(0.6)

        deg = yuruyus_degerleri(ARTISLAR)
        n_adim = len(ARTISLAR)
        ymin, ymax = min(deg) - 1, max(deg) + 1
        ax = Axes(x_range=[0, n_adim, 1], y_range=[ymin, ymax, 1], x_length=11, y_length=3.8,
                  axis_config={"color": CIZGI, "stroke_width": 2, "include_tip": False},
                  y_axis_config={"numbers_to_include": list(range(ymin, ymax + 1)), "font_size": 28},
                  x_axis_config={"numbers_to_include": list(range(0, n_adim + 1)), "font_size": 28})
        ax.move_to([0, -0.4, 0])
        xl = formul("n", boy=34).next_to(ax.x_axis.get_right(), RIGHT, buff=0.15)
        yl = formul("w(n)", boy=34).next_to(ax.y_axis.get_top(), RIGHT, buff=0.2)
        self.anlat("Her adımda bir yukarı ya da bir aşağı.", bekle=0)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)

        nokta = Dot(ax.c2p(0, 0), color=MAVI, radius=0.1)
        self.play(FadeIn(nokta, scale=0.5), run_time=0.3)
        yol = VGroup()
        for i in range(n_adim):
            a, b = ax.c2p(i, deg[i]), ax.c2p(i + 1, deg[i + 1])
            seg = Line(a, b, color=MAVI, stroke_width=4)
            yol.add(seg)
            self.play(Create(seg), nokta.animate.move_to(b), run_time=0.28, rate_func=linear)
        self.anlat("Buna simetrik rastgele yürüyüş (symmetric random walk) denir.", bekle=0)
        self.play(Indicate(etiket, color=INK, scale_factor=1.05), run_time=0.8)
        self.wait(1.8)
        self.yuruyus = VGroup(ax, xl, yl, yol, nokta)
        self.w_formul = VGroup(w, etiket)

    # 7. fiyatın kapalı biçimi (türetme bloğuyla)
    def sahne_fiyat(self):
        self.anlat("Logaritmik getiriler toplandığı için fiyat kapalı biçimde yazılır.", bekle=0)
        self.play(FadeOut(self.w_formul, shift=UP * 0.2),
                  self.yuruyus.animate.scale(0.55).move_to([0, 1.4, 0]), run_time=1.0)
        self.wait(1.2)

        r0 = formul(r"\ln\dfrac{S(t)}{S(0)}", "=", r"k(1) + k(2) + \cdots + k(n)", boy=44)
        r1 = formul("=", r"n\,m\tau", "+", r"\sigma\,\big(\xi(1) + \cdots + \xi(n)\big)", boy=44)
        r2 = formul("=", r"m\,t", "+", r"\sigma\,w(t)", boy=44)
        r0[0].set_color(MAVI)
        r1[1].set_color(YESIL)
        r1[3].set_color(MOR)
        r2[1].set_color(YESIL)
        r2[3].set_color(MOR)
        t = Turetme(r0, r1, r2, aralik=0.36)
        # eşittirler alt alta
        for r in (r1, r2):
            r.shift(RIGHT * (r0[1].get_left()[0] - r[0].get_left()[0]))
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        t.move_to([0, 0.15, 0])

        # yer aç: yürüyüş grafiği geçici söner
        self.play(FadeOut(self.yuruyus), FadeIn(t.cubuk), FadeIn(t.etiket), run_time=0.6)
        self.anlat("Nereden geliyor? Toplam logaritmik getiri, adımların toplamıdır.", bekle=0)
        self.play(Write(r0), run_time=1.2)
        self.wait(1.4)
        self.anlat("Her adım m·tau + sigma·ksi.\nn tane m·tau, m·t eder; çünkü t = n·tau.", bekle=0)
        self.play(Write(r1), run_time=1.2)
        self.wait(1.3)
        self.anlat("ksi'lerin toplamı yürüyüşün kendisidir: w(t).", bekle=0)
        self.play(TransformFromCopy(r1[1], r2[1]), TransformFromCopy(r1[3], r2[3]),
                  FadeIn(r2[0]), FadeIn(r2[2]), run_time=1.0)
        self.wait(0.8)
        self.anlat("İki yanın üstelini al: fiyat formülü çıkar.", bekle=0)
        self.play(Indicate(r0[0], color=MAVI), Indicate(r2[1:], color=TURUNCU), run_time=0.6)
        self.wait(1.2)

        # blok söner, yürüyüş geri gelir, kutulu S(t)
        self.play(FadeOut(t), FadeIn(self.yuruyus), run_time=0.6)
        self.anlat("S(t) = S(0) çarpı e üzeri (m·t + sigma·w(t)).", bekle=0)
        S = formul(r"S(t)", "=", r"S(0)", r"\,e^{\,mt + \sigma w(t)}", r",\quad t = n\tau", boy=54)
        S.move_to([0, -1.35, 0])
        S[0].set_color(MAVI)
        S[2].set_color(MAVI)
        self.play(Write(S), run_time=1.2)
        self.play(Create(kutu(S)), run_time=0.6)
        self.wait(2.4)  # kutulu fiyat formülü okunsun
        self.temizle(sure=0.5)

    # 8. N büyürken yollar
    def sahne_limit(self):
        self.anlat("Şimdi N'yi büyütelim: 4, 16, 64, 256.", bekle=0)
        ax = Axes(x_range=[0, 1, 0.25], y_range=[-2, 2, 1], x_length=10.2, y_length=4.2,
                  axis_config={"color": CIZGI, "stroke_width": 2, "include_tip": False},
                  x_axis_config={"numbers_to_include": [0.25, 0.5, 0.75, 1], "font_size": 24,
                                 "decimal_number_config": {"num_decimal_places": 2}},
                  y_axis_config={"numbers_to_include": [-2, -1, 1, 2], "font_size": 24})
        ax.move_to([-0.4, -0.05, 0])
        # x ekseni sayıları ondalık virgülle
        for m in list(ax.x_axis.numbers):
            v = m.get_value()
            yeni = formul(sayi(v), boy=24).move_to(m)
            ax.x_axis.numbers.remove(m)
            ax.x_axis.numbers.add(yeni)
        xl = formul("t", boy=32).next_to(ax.x_axis.get_right(), RIGHT, buff=0.2)
        yl = formul("w(t)", boy=32).next_to(ax.y_axis.get_top(), UP, buff=0.12)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)

        np.random.seed(TOHUM)
        yollar = []
        for N in N_LISTESI:
            adim = np.random.choice([-1.0, 1.0], size=N) / sqrt(N)
            w = np.concatenate([[0.0], np.cumsum(adim)])
            w = np.clip(w, -2, 2)
            noktalar = [ax.c2p(i / N, w[i]) for i in range(N + 1)]
            p = VMobject(color=MAVI, stroke_width=3.5 if N <= 16 else 2.5)
            p.set_points_as_corners(noktalar)
            yollar.append(p)

        sayac = formul("N", "=", str(N_LISTESI[0]), boy=40).move_to([5.75, 2.45, 0])
        sayac[2].set_color(TURUNCU)
        self.play(FadeIn(sayac), Create(yollar[0]), run_time=1.2, rate_func=linear)
        self.wait(0.3)
        onceki = yollar[0]
        anlatimlar = {16: "Adımlar küçülür ve sıklaşır.",
                      256: "Yol, borsa grafiğine benzeyen tanıdık bir şekle yakınsar."}
        for N, yol in zip(N_LISTESI[1:], yollar[1:]):
            if N in anlatimlar:
                self.anlat(anlatimlar[N], bekle=0)
            s2 = formul("N", "=", str(N), boy=40).move_to(sayac)
            s2[2].set_color(TURUNCU)
            self.play(ReplacementTransform(onceki, yol), TransformMatchingTex(sayac, s2), run_time=1.2)
            sayac, onceki = s2, yol
            self.wait(0.3)
        self.play(Indicate(onceki, color=MAVI, scale_factor=1.0), run_time=0.8)
        self.wait(0.6)

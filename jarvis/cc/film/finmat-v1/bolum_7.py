from stil import *


class Bolum7(Bolum):
    NO = 7
    BASLIK = "Binom ağacı modeli"
    HAFTA = "hafta 3"

    def sat(self, metin, *anims, rt=1.0, oku=None, **kw):
        """Anlatım satırını göster, animasyonu oynat, satırın ekranda kalma süresini tamamla.

        En az kalma: 1.8 sn; 50 karakterden uzun satırda 2.6 sn. `oku` verilirse o süre hedeflenir.
        """
        uzunluk = len(metin.replace("\n", " "))
        en_az = 2.6 if uzunluk > 50 else 1.8
        hedef = max(en_az, oku if oku is not None else en_az)
        self.anlat(metin, bekle=0)
        harcanan = 0.0
        if anims:
            self.play(*anims, run_time=rt, **kw)
            harcanan = rt
        kalan = hedef - harcanan
        if kalan > 0.05:
            self.wait(kalan)

    def govde(self):
        # ---- 1 ----
        etiket = yazi("binom ağacı modeli (binomial tree model)", 38, TURUNCU, True).move_to([0, 0.15, 0])
        self.sat("Tek adımı gördük. Şimdi adımları art arda dizelim.")
        self.sat("Ortaya çıkan yapı: binom ağacı modeli (binomial tree model).",
                 FadeIn(etiket, shift=UP * 0.2), rt=1.0)
        self.sat("İki koşulla tanımlanır.")

        # ---- 2 ----
        self.play(etiket.animate.scale(0.7).move_to([0, 2.2, 0]), run_time=0.7)
        k = formul(r"K(n)=\begin{cases}", "u", "&", "p", r"\\", "d", "&", "1-p", r"\end{cases}", boy=60)
        k[1].set_color(YESIL)
        k[3].set_color(MOR)
        k[5].set_color(KIRMIZI)
        k[7].set_color(MOR)
        k.move_to([0, 0.7, 0])
        kos = VGroup(formul("-1<d<u", boy=44), formul("0<p<1", boy=44)).arrange(RIGHT, buff=1.5).move_to([0, -1.5, 0])
        self.sat("Bir: her adımda hisse ya u kadar yükselir ya d kadar düşer.",
                 FadeIn(k, shift=UP * 0.2), rt=1.2)
        self.sat("Yükselme olasılığı p, düşme olasılığı 1-p; her adımda aynı.",
                 FadeIn(kos, shift=UP * 0.2), rt=1.0)
        self.sat("Adımlar bağımsızdır: dünkü hareket bugünü etkilemez.")

        # ---- 3 ----
        self.temizle(etiket, k, kos, sure=0.01)
        self.play(FadeOut(k), FadeOut(kos), FadeOut(etiket), run_time=0.6)
        dr = formul("d", "<", "r", "<", "u", boy=80)
        dr[0].set_color(KIRMIZI)
        dr[2].set_color(SARI)
        dr[4].set_color(YESIL)
        dr.move_to([0, 0.6, 0])
        not_ = yazi("bölüm 2'deki önerme", 28, DIM).next_to(dr, DOWN, buff=0.7)
        self.sat("İki: risksiz getiri r de her adımda aynıdır.",
                 FadeIn(dr, shift=UP * 0.2), rt=1.0)
        self.sat("Arbitraj olmasın diye d < r < u. Bölüm 2'de gördük.",
                 FadeIn(not_, shift=UP * 0.2), rt=0.8)

        # ---- 4 ----
        self.temizle(sure=0.5)
        S0, u, d = 100, 0.10, -0.05
        ag = Agac(binom_agac_seviyeleri(S0, u, d, 3), birlesen=True, dx=2.0, dy=1.5, boy=44)
        ag.move_to([-1.5, 0.15, 0])
        pe = ag.dal_etiket(0, 0, "u", "p", boy=30)
        qe = ag.dal_etiket(0, 0, "d", "1-p", boy=30)
        self.sat("Örnek: hisse 100 dolar, u yüzde 10, d eksi yüzde 5.",
                 FadeIn(ag.duzey(0)), rt=0.8)
        self.anlat("Bir adım sonra: 110 ya da 95.", bekle=0)
        self.play(FadeIn(ag.duzey(1)), run_time=1.0)
        self.play(FadeIn(pe), FadeIn(qe), run_time=0.7)
        self.wait(0.6)

        # ---- 5 ----
        etiketler = VGroup()
        for i, tex in enumerate([r"p^{2}", r"2p(1-p)", r"(1-p)^{2}"]):
            e = formul(tex, boy=40, renk=MOR).next_to(ag.dugum[2][i], RIGHT, buff=0.35)
            etiketler.add(e)
        self.sat("İkinci adımda dört yol var.", FadeIn(ag.duzey(2)), rt=1.1)
        d1 = ag.dal[(1, 1, "u")]
        d2 = ag.dal[(1, 0, "d")]
        self.anlat("Ama yukarı-aşağı ile aşağı-yukarı aynı fiyata varır: 104,5.", bekle=0)
        self.play(d1.animate.set_color(TURUNCU).set_stroke(width=5), run_time=0.7)
        self.wait(0.4)
        self.play(d1.animate.set_color(CIZGI).set_stroke(width=2.5),
                  d2.animate.set_color(TURUNCU).set_stroke(width=5), run_time=0.7)
        self.wait(0.9)
        self.sat("Bu yüzden üç farklı fiyat var; ortadakine iki yol çıkar.",
                 d2.animate.set_color(CIZGI).set_stroke(width=2.5), FadeIn(etiketler), rt=0.8)

        # ---- 6 ----
        self.anlat("Üçüncü adımda sekiz yol, ama yalnız dört fiyat.", bekle=0)
        self.play(FadeOut(etiketler), FadeOut(pe), FadeOut(qe), run_time=0.5)
        self.play(FadeIn(ag.duzey(3)), run_time=1.2)
        self.wait(0.8)
        self.sat("Fiyatı yolun sırası değil, kaç kez yukarı gidildiği belirler.")

        # ---- 7 ----
        f1 = formul("S(n)", "=", "S(0)", r"\,(1+", "u", r")^{i}", r"\,(1+", "d", r")^{n-i}", boy=40)
        f1[0].set_color(MAVI)
        f1[2].set_color(MAVI)
        f1[4].set_color(YESIL)
        f1[7].set_color(KIRMIZI)
        f2 = formul("P", "=", r"\binom{n}{i}", r"\,p^{i}", r"\,(1-p)^{n-i}", boy=40)
        f2[0].set_color(MOR)
        f2[3].set_color(MOR)
        f2[4].set_color(MOR)
        f2b = formul(r"i=0,1,\dots,n", boy=40)
        for f in (f1, f2):
            if f.width > 5.7:
                f.scale_to_fit_width(5.7)
        yigin = VGroup(f1, f2, f2b).arrange(DOWN, buff=0.55).move_to([3.35, 0.15, 0])
        self.sat("Genel kural: n adımda i kez yukarı, n-i kez aşağı.",
                 ag.animate.scale(0.86).move_to([-3.5, 0.15, 0]), rt=1.0)
        self.sat("Fiyat: S(0) çarpı (1+u) üzeri i çarpı (1+d) üzeri n-i.",
                 FadeIn(f1, shift=LEFT * 0.2), rt=1.0)

        # ---- 8 ----
        self.sat("Bu fiyata kaç yol çıkar? n adımdan i tanesini seçme sayısı kadar.")

        # ---- T: nereden geliyor? (ağaç ve genel formül geçici söner) ----
        n_ornek, i_ornek = 3, 2
        yol_sayisi = comb(n_ornek, i_ornek)
        yollar = VGroup()
        for dizi in ("uud", "udu", "duu"):
            y = formul(*[r"\uparrow" if c == "u" else r"\downarrow" for c in dizi], boy=46)
            for j, c in enumerate(dizi):
                y[j].set_color(YESIL if c == "u" else KIRMIZI)
            yollar.add(y)
        yollar.arrange(RIGHT, buff=0.9)
        s0 = VGroup(formul(r"n=%s,\; i=%s" % (sayi(n_ornek, 0), sayi(i_ornek, 0)), boy=44), yollar
                    ).arrange(RIGHT, buff=1.1)
        s1 = formul(r"p\cdot p\cdot(1-p)", "=", r"p^{2}(1-p)", boy=44)
        s1[0].set_color(MOR)
        s1[2].set_color(MOR)
        s2 = formul(r"\binom{3}{2}", "=", sayi(yol_sayisi, 0), r"\;\Rightarrow\;", "P", "=",
                    sayi(yol_sayisi, 0), r"\,p^{2}(1-p)", boy=44)
        s2[2].set_color(TURUNCU)
        s2[4].set_color(MOR)
        s2[6].set_color(TURUNCU)
        s2[7].set_color(MOR)
        t = Turetme(s0, s1, s2, aralik=0.55)
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        t.move_to([0, 0.15, 0])
        self.play(FadeOut(ag), FadeOut(f1), run_time=0.5)
        self.play(FadeIn(t.cubuk), FadeIn(t.etiket), run_time=0.5)
        self.sat("Nereden geliyor? Küçük bir örnek: üç adımda iki yukarı.",
                 Write(s0), rt=1.2)
        self.sat("Üç farklı sıra var; her sıranın olasılığı aynı: p kare çarpı (1-p).",
                 TransformFromCopy(yollar[0], s1[0]), rt=1.2)
        self.play(Write(s1[1]), Write(s1[2]), run_time=0.8)
        self.wait(0.6)
        self.anlat("Sıra sayısı 3'ün 2'lisi, yani 3. Olasılıklar toplanır: 3 p kare (1-p).", bekle=0)
        self.play(Write(s2[0:3]), Indicate(yollar, color=TURUNCU), run_time=1.2)
        self.play(Write(s2[3:6]), TransformFromCopy(s2[2], s2[6]), TransformFromCopy(s1[2], s2[7]), run_time=1.2)
        self.wait(1.2)
        self.play(FadeOut(t), run_time=0.5)
        self.play(FadeIn(ag), FadeIn(f1), run_time=0.5)

        self.sat("Her yolun olasılığı p üzeri i çarpı (1-p) üzeri n-i.",
                 FadeIn(f2, shift=UP * 0.2), rt=1.0)
        self.sat("İkisini çarp: fiyatın olasılığı binom dağılımıdır.",
                 FadeIn(f2b), Create(kutu(VGroup(f1, f2), TURUNCU, 0.25)), rt=1.0)
        self.wait(1.4)  # kutulu sonuç okunacak kadar dursun

        # ---- 9 ----
        self.temizle(sure=0.5)
        degerler = binom_degerler(1, 0.1, -0.1, 10)
        olas = binom_olasiliklar(0.5, 10)
        ax = Axes(x_range=[0.2, 2.8, 0.2], y_range=[0, 0.28, 0.05], x_length=10.4, y_length=4.15,
                  tips=False, axis_config={"color": CIZGI, "include_ticks": False}).move_to([-0.2, 0.2, 0])
        barlar = VGroup()
        for x, y in zip(degerler, olas):
            w = abs(ax.c2p(x + 0.03, 0)[0] - ax.c2p(x - 0.03, 0)[0])
            h = ax.c2p(0, y)[1] - ax.c2p(0, 0)[1]
            b = Rectangle(width=w, height=h, color=MAVI, fill_color=MAVI, fill_opacity=0.85, stroke_width=1)
            b.move_to(ax.c2p(x, 0), aligned_edge=DOWN)
            barlar.add(b)
        xe = formul("S(10)", boy=36).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15)
        xe[0].set_color(MAVI)
        xcent = VGroup()
        for v, t in [(0.5, "0{,}5"), (1, "1"), (1.5, "1{,}5"), (2, "2"), (2.5, "2{,}5")]:
            pt = ax.c2p(v, 0)
            xcent.add(Line(pt + DOWN * 0.08, pt + UP * 0.08, color=CIZGI))
            xcent.add(formul(t, boy=28, renk=DIM).next_to(pt, DOWN, buff=0.15))
        ycent = VGroup()
        for v, t in [(0.25, "0{,}25"), (0.10, "0{,}10")]:
            pt = ax.c2p(0.2, v)
            ycent.add(Line(pt + LEFT * 0.1, pt + RIGHT * 0.1, color=CIZGI))
            ycent.add(formul(t, boy=34, renk=DIM).next_to(pt + LEFT * 0.1, LEFT, buff=0.1))
        zirve = formul(r"0{,}246", boy=40, renk=MOR).next_to(barlar[5], UP, buff=0.2)
        self.anlat("On adım sonra on bir olası fiyat var.", bekle=0)
        self.play(FadeIn(ax), FadeIn(xe), FadeIn(xcent), FadeIn(ycent), run_time=0.8)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barlar], lag_ratio=0.15), run_time=1.8)
        self.sat("Ortadakiler olası, uçlar nadir: çan eğrisi şimdiden görünüyor.",
                 FadeIn(zirve), Indicate(barlar[5], color=TURUNCU), rt=1.0)

from stil import *

K08A = '''
import cv2
goruntu = cv2.imread("ornek.jpg")
h, w = goruntu.shape[:2]
merkez = (w / 2, h / 2)
M = cv2.getRotationMatrix2D(merkez, 25, 1.0)
sonuc = cv2.warpAffine(goruntu, M, (w, h))
print(M.round(2))
'''

K08B = '''
import cv2
goruntu = cv2.imread("ornek.jpg")
yatay = cv2.flip(goruntu, 1)
dikey = cv2.flip(goruntu, 0)
iki_eksen = cv2.flip(goruntu, -1)
'''

K08C = '''
import cv2
import numpy as np
goruntu = cv2.imread("ornek.jpg")
kaynak = np.float32([[50, 50], [200, 50],
                     [50, 200]])
hedef = np.float32([[70, 80], [220, 60],
                    [90, 230]])
M = cv2.getAffineTransform(kaynak, hedef)
h, w = goruntu.shape[:2]
sonuc = cv2.warpAffine(goruntu, M, (w, h))
print(M.round(2))
'''

K08D = '''
import cv2
import numpy as np
goruntu = cv2.imread("belge.jpg")
kaynak = np.float32([[120, 40], [400, 80],
                     [430, 320], [70, 290]])
hedef = np.float32([[0, 0], [400, 0],
                    [400, 300], [0, 300]])
H = cv2.getPerspectiveTransform(
    kaynak, hedef)
sonuc = cv2.warpPerspective(goruntu, H,
                            (400, 300))
print(H.shape)
'''


class Bolum8(Bolum):
    NO = 8
    BASLIK = "Döndürme, aynalama, affine, perspektif"
    HAFTA = "hafta 3-4"

    # ---------- yardımcılar ----------
    def ve(self, metin, sure=0.0, *anim, ek=0.0):
        """Cümleyi verir, animasyonu oynatır, kalan okuma süresini (artı ek) bekler."""
        self.anlat(metin, bekle=0)
        if anim:
            self.play(*anim, run_time=sure)
        kalan = max(1.8, len(metin.replace("\n", " ")) / 17.0) - (sure if anim else 0.0)
        self.wait(max(kalan, 0.0) + ek)

    def gec(self, *yeni, sure=0.9, kalsin=(), ardisik=False):
        """Eski içeriği söndürürken yenisini aynı play içinde getirir (boş ekran yok)."""
        tut = set(self.sabit.get_family())
        if self._alt is not None:
            tut |= set(self._alt.get_family())
        for k in kalsin:
            tut |= set(k.get_family())
        git = [m for m in self.mobjects if m not in tut and not (set(m.get_family()) & tut)]
        if ardisik:
            self.play(*[FadeOut(m) for m in git], run_time=sure * 0.45)
            self.play(*[FadeIn(y) for y in yeni], run_time=sure * 0.55)
            return
        self.play(*[FadeOut(m) for m in git], *[FadeIn(y) for y in yeni], run_time=sure)

    def govde(self):
        self.ekran1()
        self.ekran2()
        self.ekran3()
        self.ekran4()
        self.ekran5()
        self.ekran6()
        self.ekran7()

    # ---------- ekran 1: döndürme formülü ----------
    def ekran1(self):
        O = np.array([3.45, 0.0, 0.0])
        eks_x = Arrow(O + LEFT * 3.0, O + RIGHT * 3.0, buff=0, color=CIZGI, stroke_width=2.5, tip_length=0.2)
        eks_y = Arrow(O + DOWN * 2.2, O + UP * 2.4, buff=0, color=CIZGI, stroke_width=2.5, tip_length=0.2)
        v0 = np.array([2.7, 0.6, 0.0])
        a0 = math.atan2(v0[1], v0[0])
        r0 = float(np.linalg.norm(v0[:2]))
        t = ValueTracker(0.001)

        def nokta():
            a = a0 + t.get_value()
            return O + np.array([r0 * math.cos(a), r0 * math.sin(a), 0.0])

        p0 = O + v0
        eski = VGroup(DashedLine(O, p0, color=MAVI, stroke_width=3), Dot(p0, radius=0.1, color=MAVI))
        e_et = formul(r"(x,y)", boy=34, renk=MAVI).next_to(p0, DOWN, buff=0.15)
        yeni_cizgi = always_redraw(lambda: Line(O, nokta(), color=YESIL, stroke_width=4))
        yeni_nokta = always_redraw(lambda: Dot(nokta(), radius=0.11, color=YESIL))
        yay = always_redraw(lambda: Arc(radius=1.6, start_angle=a0, angle=t.get_value(), arc_center=O,
                                        color=SARI, stroke_width=4))
        y_et = always_redraw(lambda: formul(r"(x',y')", boy=34, renk=YESIL).next_to(nokta(), UP, buff=0.15))
        th = formul(r"\theta=25^\circ", boy=30, renk=SARI).move_to(O + np.array([1.9, 0.85, 0.0]))
        sahne1 = Group(eks_x, eks_y, eski, e_et)
        self.anlat("Döndürme bir noktayı orijin etrafında θ açısı kadar çevirir.", bekle=0)
        self.play(FadeIn(sahne1), run_time=0.8)
        self.add(yeni_cizgi, yeni_nokta, yay, y_et)
        self.play(t.animate.set_value(math.radians(25)), run_time=1.6)
        self.play(FadeIn(th), run_time=0.6)
        self.wait(0.5)

        f = formul(r"\begin{bmatrix}x'\\y'\end{bmatrix}=\begin{bmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}",
                   boy=52)
        if f.width > 6.2:
            f.scale_to_fit_width(6.2)
        f.move_to([-3.35, 0.15, 0])
        self.anlat("Matris kosinüs ve sinüslerden oluşur.", bekle=0)
        self.play(FadeIn(f, shift=RIGHT * 0.2), run_time=1.4)
        self.wait(1.6)

    # ---------- ekran 2: kod ve çıktı (döndürme) ----------
    def ekran2(self):
        ad, metin = kos(K08A)
        k = kod(K08A).scale_to_fit_width(6.3)
        c = cikti(metin).next_to(k, DOWN, buff=0.4, aligned_edge=LEFT)
        Group(k, c).move_to(SOL)
        g1 = goruntu(ad["goruntu"], yuk=3.0).move_to([1.65, 0.85, 0])
        g2 = goruntu(ad["sonuc"], yuk=3.0).move_to([4.95, 0.85, 0])
        e1 = yazi("goruntu", 20, DIM).move_to([1.65, -0.85, 0])
        e2 = yazi("sonuc", 20, DIM).move_to([4.95, -0.85, 0])
        par = VGroup(yazi("merkez", 22, SARI), yazi("açı 25", 22, SARI), yazi("ölçek 1,0", 22, SARI))
        for p, x in zip(par, [1.0, 3.3, 5.6]):
            p.move_to([x, -1.8, 0])
        fc = formul(r"\cos 25^\circ \approx %s,\quad \sin 25^\circ \approx %s" %
                    (sayi(math.cos(math.radians(25))), sayi(math.sin(math.radians(25)))), boy=36)
        fc.move_to([3.3, -1.8, 0])
        # kesilen köşeler: görüntü içinden köşelere KIRMIZI oklar
        oklar = VGroup()
        for sx, sy in [(-1, 1), (1, 1), (1, -1), (-1, -1)]:
            kose = g2.get_center() + np.array([sx * 1.5, sy * 1.5, 0.0])
            oklar.add(Arrow(kose + np.array([-sx * 0.65, -sy * 0.65, 0.0]), kose + np.array([-sx * 0.08, -sy * 0.08, 0.0]),
                            buff=0, color=KIRMIZI, stroke_width=5, tip_length=0.2))
        self.anlat("Görüntüyü merkezinden döndürmek için getRotationMatrix2D kullanılır.", bekle=0)
        self.gec(k, g1, e1, sure=1.1, ardisik=True)
        v = satir_vurgu(k, 4)
        self.play(Create(v), run_time=0.7)
        self.wait(max(1.8, 72 / 17.0) - 0.7)
        self.anlat("Üç parametre alır: merkez, açı ve ölçek.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 3, 4)), FadeIn(par), run_time=0.9)
        self.wait(1.2)
        self.anlat("Ürettiği M yine 2 x 3'tür; warpAffine ile uygulanır.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 5)), FadeIn(g2, shift=RIGHT * 0.3), FadeIn(e2), run_time=1.0)
        self.play(Transform(v, satir_vurgu(k, 6)), FadeIn(c), run_time=0.8)
        self.wait(1.2)
        self.anlat("M'nin ilk sayıları cos 25° ve sin 25° değerleridir.", bekle=0)
        self.play(FadeOut(par), FadeIn(fc), run_time=0.9)
        self.play(Indicate(c[1], color=TURUNCU, scale_factor=1.05), run_time=1.0)
        self.wait(1.0)
        self.anlat("Çıktı boyutu aynı kalırsa dönen görüntünün köşeleri kesilir.", bekle=0)
        self.play(FadeIn(oklar), run_time=0.8)
        self.wait(max(1.8, 66 / 17.0) - 0.8 + 1.0)

    # ---------- ekran 3: aynalama ----------
    def ekran3(self):
        ad, metin = kos(K08B)
        k = kod(K08B).scale_to_fit_width(6.3)
        if k.height > 1.6:
            k.scale_to_fit_height(1.6)
        k.move_to([0, 1.9, 0])
        xs = [-3.0, 0.0, 3.0]
        gy = -0.8
        gs = [goruntu(ad[a], yuk=2.7).move_to([x, gy, 0]) for a, x in zip(["yatay", "dikey", "iki_eksen"], xs)]
        et = [yazi(s, 22, SARI).move_to([x, -2.3, 0]) for s, x in zip(["flipCode 1", "flipCode 0", "flipCode -1"], xs)]
        ay = 0.78
        yon = VGroup(
            DoubleArrow([xs[0] - 0.5, ay, 0], [xs[0] + 0.5, ay, 0], buff=0, color=SARI, stroke_width=4),
            DoubleArrow([xs[1], ay - 0.2, 0], [xs[1], ay + 0.2, 0], buff=0, color=SARI, stroke_width=4),
            VGroup(DoubleArrow([xs[2] - 0.5, ay, 0], [xs[2] + 0.5, ay, 0], buff=0, color=SARI, stroke_width=4),
                   DoubleArrow([xs[2], ay - 0.2, 0], [xs[2], ay + 0.2, 0], buff=0, color=SARI, stroke_width=4)))
        self.anlat("Aynalamayı cv2.flip yapar; ikinci parametre yönü seçer.", bekle=0)
        self.gec(k, sure=1.0)
        v = satir_vurgu(k, 2)
        self.play(Create(v), run_time=0.6)
        self.wait(1.6)
        self.anlat("1 sağ ile solu, 0 üst ile altı değiştirir.", bekle=0)
        self.play(FadeIn(gs[0]), FadeIn(et[0]), FadeIn(yon[0]), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 3)), FadeIn(gs[1]), FadeIn(et[1]), FadeIn(yon[1]), run_time=0.9)
        self.wait(0.6)
        self.anlat("-1 iki ekseni birden çevirir; 180° döndürmeyle aynı eşlemedir.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 4)), FadeIn(gs[2]), FadeIn(et[2]), FadeIn(yon[2]), run_time=0.9)
        self.play(Indicate(gs[2], color=TURUNCU, scale_factor=1.04), run_time=1.0)
        self.wait(1.0)

    # ---------- ekran 4: affine genel biçim ----------
    def ekran4(self):
        C = np.array([0.0, -0.55, 0.0])
        yan = 3.0
        sayi_c = 6

        def izgara(renk, kalin):
            g = VGroup()
            for i in range(sayi_c + 1):
                d = -yan / 2 + yan * i / sayi_c
                g.add(Line(C + [d, -yan / 2, 0], C + [d, yan / 2, 0], color=renk, stroke_width=kalin))
                g.add(Line(C + [-yan / 2, d, 0], C + [yan / 2, d, 0], color=renk, stroke_width=kalin))
            return g

        hayalet = izgara(MAVI, 2).set_opacity(0.45)
        gr = izgara(YESIL, 3)
        f = formul(r"\begin{bmatrix}x'\\y'\end{bmatrix}=\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}+\begin{bmatrix}t_x\\t_y\end{bmatrix}",
                   boy=44).move_to([0, 1.95, 0])
        liste = VGroup(*[yazi(s, 24, INK) for s in ["öteleme", "döndürme", "ölçekleme", "kaydırma"]]).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT).move_to([-4.9, -0.55, 0])
        kf = formul(r"x'=x+ky,\quad y'=y", boy=36).move_to([4.5, -0.1, 0])
        ke = yazi("kaydırma (shear)", 22, SARI).move_to([4.5, -1.0, 0])
        self.anlat("Affine dönüşüm öteleme, döndürme, ölçekleme ve kaydırmayı birleştirir.", bekle=0)
        self.gec(f, hayalet, gr, liste, sure=1.0)
        self.wait(max(1.8, 77 / 17.0) - 1.0 + 0.3)
        self.anlat("Kaydırmada (shear) x, y ile orantılı kayar: x' = x + ky.", bekle=0)
        self.play(gr.animate.apply_matrix([[1, 0.5], [0, 1]], about_point=C), FadeIn(kf), FadeIn(ke), run_time=1.6)
        self.wait(max(1.8, 55 / 17.0) - 1.6 + 0.6)
        self.anlat("Affine'de paralel doğrular paralel kalır; açılar korunmayabilir.", bekle=0)
        self.play(Indicate(VGroup(gr[0], gr[2], gr[4]), color=SARI, scale_factor=1.0), run_time=1.2)
        self.wait(max(1.8, 66 / 17.0) - 1.2 + 1.2)

    # ---------- ekran 5: affine 3 nokta ----------
    def ekran5(self):
        ad, metin = kos(K08C)
        k = kod(K08C).scale_to_fit_width(6.3).move_to(SOL + UP * 0.2)
        g1 = goruntu(ad["goruntu"], yuk=2.9).move_to([1.6, 1.25, 0])
        g2 = goruntu(ad["sonuc"], yuk=2.9).move_to([4.9, 1.25, 0])
        e1 = yazi("goruntu", 20, DIM).move_to([1.6, -0.35, 0])
        e2 = yazi("sonuc", 20, DIM).move_to([4.9, -0.35, 0])
        s = 2.9 / 512

        def yer(g, p):
            return g.get_center() + np.array([(p[0] - 256) * s, (256 - p[1]) * s, 0.0])

        kay = [yer(g1, p) for p in ad["kaynak"]]
        hed = [yer(g2, p) for p in ad["hedef"]]
        kn = VGroup(*[Dot(p, radius=0.09, color=MAVI, stroke_color=INK, stroke_width=2) for p in kay])
        hn = VGroup(*[Dot(p, radius=0.09, color=YESIL, stroke_color=INK, stroke_width=2) for p in hed])
        kt = Polygon(*kay, color=MAVI, stroke_width=3)
        ht = Polygon(*hed, color=YESIL, stroke_width=3)
        oklar = VGroup(*[Arrow(a, b, buff=0.1, color=SARI, stroke_width=3, tip_length=0.18)
                         for a, b in zip(kay, hed)])
        mm = PikselIzgara(ad["M"], hucre=0.8, boy=18, ton=False, bicim="%.2f")
        mm.move_to([2.0, -1.5, 0])
        ml = formul(r"M", boy=34, renk=TURUNCU).next_to(mm, LEFT, buff=0.2)
        den = VGroup(yazi("3 nokta → 6 denklem", 22, TURUNCU), yazi("→ 6 bilinmeyen", 22, TURUNCU)).arrange(
            DOWN, buff=0.12, aligned_edge=LEFT).move_to([5.0, -1.5, 0])
        self.anlat("Affine'i belirlemek için üç nokta eşleşmesi yeter.", bekle=0)
        self.gec(k, g1, e1, g2, e2, sure=1.0)
        v = satir_vurgu(k, 3, 4)
        self.play(Create(v), FadeIn(kn), FadeIn(kt), run_time=0.9)
        self.wait(1.4)
        self.anlat("Üç nokta altı denklem verir; 2 x 3 matrisin altı bilinmeyeni çözülür.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 5, 6)), FadeIn(hn), FadeIn(ht), FadeIn(oklar), run_time=1.1)
        self.play(FadeIn(den), run_time=0.8)
        self.wait(1.6)
        self.anlat("getAffineTransform bu matrisi hesaplar.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 7)), FadeIn(mm), FadeIn(ml), run_time=1.0)
        self.wait(1.4)
        self.anlat("Kaynak noktalar aynı doğru üzerinde olmamalıdır.", bekle=0)
        self.play(Indicate(kt, color=KIRMIZI, scale_factor=1.03), run_time=1.2)
        self.wait(1.4)

    # ---------- ekran 6: perspektif 4 nokta ----------
    def ekran6(self):
        ad, metin = kos(K08D)
        k = kod(K08D).scale_to_fit_width(6.3).move_to(SOL + UP * 0.2)
        y1 = 2.45
        g1 = goruntu(ad["goruntu"], yuk=y1).move_to([1.45, 1.2, 0])
        g2 = goruntu(ad["sonuc"], yuk=y1).move_to([4.8, 1.2, 0])
        e1 = yazi("belge", 20, DIM).move_to([1.45, -0.2, 0])
        e2 = yazi("sonuc", 20, DIM).move_to([4.8, -0.2, 0])
        s1 = y1 / 360
        s2 = y1 / 300

        def yer1(p):
            return g1.get_center() + np.array([(p[0] - 240) * s1, (180 - p[1]) * s1, 0.0])

        def yer2(p):
            return g2.get_center() + np.array([(p[0] - 200) * s2, (150 - p[1]) * s2, 0.0])

        kay = [yer1(p) for p in ad["kaynak"]]
        hed = [yer2(p) for p in ad["hedef"]]
        nk = VGroup()
        for i, p in enumerate(kay):
            nk.add(Dot(p, radius=0.09, color=MAVI, stroke_color=INK, stroke_width=2))
        no = VGroup(*[yazi(str(i + 1), 22, MAVI, True).next_to(p, d, buff=0.08)
                      for i, (p, d) in enumerate(zip(kay, [UL, UR, DR, DL]))])
        kt = Polygon(*kay, color=MAVI, stroke_width=3)
        hd = VGroup(*[Dot(p, radius=0.09, color=YESIL, stroke_color=INK, stroke_width=2) for p in hed])
        ht = Polygon(*hed, color=YESIL, stroke_width=3)
        oklar = VGroup(*[Arrow(a, b, buff=0.12, color=SARI, stroke_width=2.5, tip_length=0.16)
                         for a, b in zip(kay, hed)])
        f = formul(r"\lambda\begin{bmatrix}x'\\y'\\1\end{bmatrix}=H\begin{bmatrix}x\\y\\1\end{bmatrix}", boy=40)
        if f.width > 6.3:
            f.scale_to_fit_width(6.3)
        if f.height > 1.25:
            f.scale_to_fit_height(1.25)
        f.move_to([3.1, -1.05, 0])
        et = yazi("9 eleman, ölçek ortak: 8 serbestlik → 4 nokta", 20, TURUNCU).move_to([3.1, -2.15, 0])
        c = cikti(metin, boy=20).scale(0.9).move_to([-3.6, -2.15, 0])
        self.anlat("Perspektif dönüşümü eğik çekilmiş bir düzlemi karşıdan görünür yapar.", bekle=0)
        self.gec(k, g1, e1, sure=1.0)
        v = satir_vurgu(k, 3, 4)
        self.play(Create(v), FadeIn(nk), FadeIn(no), FadeIn(kt), run_time=1.0)
        self.wait(1.6)
        self.anlat("Perspektifte paralellik korunmak zorunda değildir.", bekle=0)
        self.play(Indicate(kt, color=KIRMIZI, scale_factor=1.03), run_time=1.2)
        self.wait(0.8)
        self.anlat("3 x 3 homografinin dokuz elemanı var ama ölçek ortak: sekiz serbestlik.", bekle=0)
        self.play(FadeIn(f), FadeIn(et), run_time=1.1)
        self.wait(max(1.8, 73 / 17.0) - 1.1 + 0.8)
        self.anlat("Bu yüzden dört nokta eşleşmesi gerekir.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 5, 6)), FadeIn(g2), FadeIn(e2), FadeIn(hd), FadeIn(ht),
                  FadeIn(oklar), run_time=1.3)
        self.wait(1.0)
        self.anlat("getPerspectiveTransform H'yi bulur, warpPerspective uygular.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 7, 8)), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 9, 10)), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 11)), FadeIn(c), run_time=0.8)
        self.wait(1.0)

    # ---------- ekran 7: karşılaştırma tablosu ----------
    def ekran7(self):
        xs = [-4.1, -0.3, 3.9]
        ys = [1.9, 1.05, 0.2, -0.65, -1.5]
        veri = [("özellik", "affine", "perspektif"),
                ("paralel doğrular", "paralel kalır", "korunmayabilir"),
                ("nokta", "3", "4"),
                ("matris", "2x3", "3x3"),
                ("fonksiyon", "warpAffine", "warpPerspective")]
        renk = [DIM, SARI, TURUNCU]
        satirlar = []
        for i, r in enumerate(veri):
            g = VGroup()
            for j, s in enumerate(r):
                ren = renk[j] if i == 0 else (INK if j == 0 else (YESIL if j == 1 else INK))
                f = MONO if (i == 4 and j > 0) else "Segoe UI"
                t = yazi(s, 30, ren, kalin=(i == 0), font=f).move_to([xs[j], ys[i], 0])
                g.add(t)
            satirlar.append(g)
        cizgi = Line([-6.3, ys[0] - 0.4, 0], [6.3, ys[0] - 0.4, 0], color=CIZGI, stroke_width=2)
        notu = sinav_notu("perspektifte nokta sırası yanlışsa sonuç bozulur").move_to([0, -2.2, 0])
        self.anlat("Özet: affine 3 nokta ve 2 x 3; perspektif 4 nokta ve 3 x 3.", bekle=0)
        self.gec(satirlar[0], cizgi, sure=0.9)
        for g in satirlar[1:]:
            self.play(FadeIn(g, shift=UP * 0.1), run_time=0.7)
            self.wait(0.35)
        self.wait(0.8)
        self.play(FadeIn(notu), run_time=0.8)
        self.wait(3.2)

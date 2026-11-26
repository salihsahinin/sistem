"""Bölüm 16: Kontur, şekil ölçüleri, ROI, işlem hattı (hafta 5-6). Hedef 90 sn."""
from stil import *

K16A = '''
img = cv2.imread("maske.png",
                 cv2.IMREAD_GRAYSCALE)
_, binary = cv2.threshold(
    img, 127, 255, cv2.THRESH_BINARY)
contours, hierarchy = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
print("Kontur sayısı:", len(contours))
'''
K16B = '''
# girdi: contours (K16a sonucu)
import math
for i, contour in enumerate(contours):
    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour, True)
    circularity = 4 * math.pi * area / (
        perimeter ** 2)
    print(i, round(area), round(perimeter),
          round(circularity, 2))
'''
K16C = '''
img = cv2.imread("sekiller.png")
gray = cv2.cvtColor(img,
                    cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(
    gray, 250, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
'''
K16D = '''
# girdi: img, contours (K16c sonucu)
output = img.copy()
for contour in contours:
    x, y, w, h = cv2.boundingRect(contour)
    cv2.rectangle(output, (x, y),
        (x + w, y + h), (0, 255, 0), 2)
    box = cv2.boxPoints(
        cv2.minAreaRect(contour))
    cv2.polylines(output, [box.astype(
        "int32")], True, (255, 0, 0), 2)
'''
K16F = '''
# girdi: output, contours (K16d sonucu)
for contour in contours:
    M = cv2.moments(contour)
    if M["m00"] == 0:
        continue
    cx = int(M["m10"] / M["m00"])
    cy = int(M["m01"] / M["m00"])
    cv2.circle(output, (cx, cy), 5,
               (0, 0, 255), -1)
'''
K16E = '''
img = cv2.imread("goruntu.jpg")
x, y, w, h = 100, 80, 300, 200
roi = img[y:y+h, x:x+w]
print(roi.shape)
'''


def sar(m):
    """Uzun cümleyi en yakın boşlukta iki satıra böler (sözcük değişmez)."""
    if "\n" in m or len(m) <= 62:
        return m
    mid = len(m) // 2
    sol = m.rfind(" ", 0, mid + 1)
    sag = m.find(" ", mid)
    i = sol if (sag < 0 or (sol >= 0 and mid - sol <= sag - mid)) else sag
    return m[:i] + "\n" + m[i + 1:]


def px(g, x, y, W):
    """Görüntü pikseli (x, y) merkezinin sahnedeki noktası; g = goruntu(...) Group'u, W = görüntü genişliği."""
    m = g[0]
    s = m.width / W
    return m.get_corner(UL) + RIGHT * (x + 0.5) * s + DOWN * (y + 0.5) * s


def kontur_cizgi(g, c, W, renk, kal=3):
    pts = [px(g, int(p[0]), int(p[1]), W) for p in c.reshape(-1, 2)]
    return Polygon(*pts, color=renk, stroke_width=kal)


class Bolum16(Bolum):
    NO = 16
    BASLIK = "Kontur, şekil ölçüleri, ROI"
    HAFTA = "hafta 5-6"

    def anlat(self, metin, bekle=None, **kw):
        return super().anlat(sar(metin), bekle=bekle, **kw)

    def govde(self):
        self.ekran1()
        self.ekran2()
        self.ekran3()
        self.ekran4()
        self.ekran5()
        self.ekran6()

    # ---------- 16.1 findContours ----------
    def ekran1(self):
        ad, out = kos(K16A)
        self.ad_a = ad
        k = kod(K16A, boy=20).scale_to_fit_width(6.3)
        if k.height > 4.9:
            k.scale_to_fit_height(4.9)
        k.move_to(SOL)
        W = ad["img"].shape[1]
        g = goruntu(ad["img"], yuk=2.6).move_to([3.45, 1.4, 0])
        eg = yazi("maske.png", 18, DIM).next_to(g, LEFT, buff=0.12).align_to(g, UP)
        c = cikti(out, boy=20).move_to([3.45, -0.55, 0])
        n = sinav_notu("findContours ikili görüntü ister", boy=20).move_to([3.45, -1.85, 0])
        kl = VGroup(*[kontur_cizgi(g, cc, W, YESIL, 3) for cc in ad["contours"]])

        self.anlat("Kontur (contour), bir nesnenin sınırını oluşturan noktalar dizisidir.", bekle=0)
        self.play(FadeIn(k), FadeIn(g), run_time=0.8)
        self.play(Create(kl), run_time=1.2)
        self.wait(1.4)
        v = satir_vurgu(k, 2, 3)
        self.anlat("cv2.findContours ikili görüntü ister; önce eşikleme yapılır.", bekle=0)
        self.play(Create(v), FadeIn(n), run_time=0.7)
        self.wait(2.6)
        self.anlat("RETR_EXTERNAL yalnız en dış konturları, CHAIN_APPROX_SIMPLE gereksiz ara noktaları atar.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 4, 8)), run_time=0.7)
        self.wait(3.8)
        self.anlat("İki şey döner: kontur listesi ve hiyerarşi.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 9)), FadeIn(c), run_time=0.7)
        self.wait(1.6)
        self.temizle()

    # ---------- 16.2 ızgarada alan ve çevre ----------
    def ekran2(self):
        b = np.zeros((6, 6), np.uint8)
        b[1:5, 1:5] = 255
        cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cn = cs[0]
        P = cn.reshape(-1, 2)
        A = cv2.contourArea(cn)
        Pe = cv2.arcLength(cn, True)
        C = 4 * math.pi * A / Pe ** 2
        npix = int((b > 0).sum())
        kenar = [float(np.linalg.norm(P[(i + 1) % len(P)] - P[i])) for i in range(len(P))]
        kk = int(round(kenar[0]))

        iz = PikselIzgara(b, hucre=0.72, boy=20).move_to([-3.4, 0.15, 0])
        nokta = VGroup(*[Dot(iz.hucre[int(p[1])][int(p[0])].get_center(), radius=0.1, color=YESIL) for p in P])
        cizgi = Polygon(*[d.get_center() for d in nokta], color=YESIL, stroke_width=4)
        ke = VGroup()
        for i in range(len(P)):
            a, bb = nokta[i].get_center(), nokta[(i + 1) % len(P)].get_center()
            orta = (a + bb) / 2
            yon = orta - iz.get_center()
            yon = yon / np.linalg.norm(yon)
            t = Text(str(int(round(kenar[i]))), font=MONO, font_size=22, color=YESIL, weight=BOLD)
            bg = BackgroundRectangle(t, color=BG, fill_opacity=0.85, buff=0.05)
            ke.add(VGroup(bg, t).move_to(iz.get_center() + yon * (iz.width / 2 + 0.3)))
        # kenar etiketleri kenar çizgisinin üstüne, hücre ortasına
        fa = formul("A", "=", str(kk), r"\cdot", str(kk), "=", "%d" % round(A), boy=44)
        fp = formul("P", "=", "4", r"\cdot", str(kk), "=", "%d" % round(Pe), boy=44)
        fc = formul(r"C=\frac{4\pi A}{P^2}=\frac{%d\pi}{%d}\approx" % (round(4 * A), round(Pe ** 2)),
                    sayi(C, 2), boy=44)
        sag = VGroup(fa, fp, fc).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([3.0, 0.3, 0])
        pe = yazi("piksel sayısı %d" % npix, 20, MAVI).next_to(fa, RIGHT, buff=0.4)
        if pe.get_right()[0] > 6.5:
            pe.next_to(fa, DOWN, buff=0.12, aligned_edge=LEFT)
            fp.shift(DOWN * 0.25)
            fc.shift(DOWN * 0.25)

        self.anlat("Küçük bir örnek: 4x4 beyaz kare, yalnız dört köşe noktası tutulur.", bekle=0)
        self.play(FadeIn(iz), run_time=0.7)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in nokta], lag_ratio=0.25), run_time=1.2)
        self.wait(1.6)
        self.anlat("Noktalar piksel merkezlerindedir; kenar uzunluğu 3 olur.", bekle=0)
        self.play(Create(cizgi), run_time=0.9)
        self.play(FadeIn(ke), run_time=0.6)
        self.wait(1.6)
        self.anlat("contourArea 9 verir, piksel sayısı 16 olduğu hâlde: alan sınırın içidir.", bekle=0)
        self.play(FadeIn(fa[0:2]), TransformFromCopy(ke[0][1], fa[2]), TransformFromCopy(ke[1][1], fa[4]),
                  FadeIn(fa[3]), run_time=1.0)
        ra = SurroundingRectangle(fa[6], color=YESIL, buff=0.1, stroke_width=3)
        self.play(FadeIn(fa[5:]), Create(ra), cizgi.animate.set_fill(YESIL, opacity=0.25), run_time=0.7)
        self.play(FadeIn(pe), run_time=0.5)
        self.wait(2.0)
        self.anlat("arcLength çevreyi 12 verir; dairesellik 4πA bölü P kare, 0,79.", bekle=0)
        self.play(FadeIn(fp[0:4]), TransformFromCopy(ke[2][1], fp[4]), run_time=0.8)
        rp = SurroundingRectangle(fp[6], color=YESIL, buff=0.1, stroke_width=3)
        self.play(FadeIn(fp[5:]), Create(rp), run_time=0.6)
        self.play(FadeIn(fc[0]), run_time=0.8)
        rc = SurroundingRectangle(fc[1], color=YESIL, buff=0.1, stroke_width=3)
        self.play(FadeIn(fc[1]), Create(rc), run_time=0.6)
        self.wait(1.4)
        self.temizle()

    # ---------- 16.3 gerçek şekiller ----------
    def ekran3(self):
        cts = self.ad_a["contours"]
        ad, out = kos(K16B, contours=cts)
        satirlar = out.split("\n")
        dg = [float(s.split()[-1]) for s in satirlar]
        en = int(np.argmax(dg))

        f = formul(r"C = \frac{4\pi A}{P^2}", boy=44)
        k = kod(K16B, boy=20).scale_to_fit_width(6.3)
        sol = VGroup(f, k).arrange(DOWN, buff=0.3)
        if sol.height > 5.1:
            k.scale_to_fit_height(5.1 - f.height - 0.3)
            sol.arrange(DOWN, buff=0.3)
        sol.move_to(SOL)
        img = self.ad_a["img"]
        W = img.shape[1]
        g = goruntu(img, yuk=2.6).move_to([3.45, 1.4, 0])
        nums = VGroup()
        for i, c in enumerate(cts):
            M = cv2.moments(c)
            p = px(g, M["m10"] / M["m00"], M["m01"] / M["m00"], W)
            nums.add(Text(str(i), font=MONO, font_size=24, color=BG, weight=BOLD).move_to(p))
        c = cikti(out, boy=20).move_to([3.45, -1.25, 0])
        for s in c[1]:
            s.set_opacity(0)
        cer = [kontur_cizgi(g, cc, W, TURUNCU, 4) for cc in cts]

        self.anlat("Gerçek şekillerde alan ve çevre piksel birimindedir, santimetre değil.", bekle=0)
        self.play(FadeIn(sol), FadeIn(g), FadeIn(nums), run_time=0.8)
        v = satir_vurgu(k, 2, 3)
        self.play(Create(v), FadeIn(c[0]), FadeIn(c[2]), run_time=0.6)
        self.wait(2.4)
        self.anlat("arcLength'teki True, konturun kapalı olduğunu söyler.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 4)), run_time=0.6)
        self.wait(1.2)
        self.play(Transform(v, satir_vurgu(k, 7, 8)), run_time=0.5)
        for i in range(len(satirlar)):
            self.play(c[1][i].animate.set_opacity(1), Create(cer[i]), run_time=0.45)
            if i > 0:
                cer[i - 1].set_stroke(opacity=0.35)
        self.wait(0.3)
        self.anlat("Daire 1'e en yakın dairesellik değerini alır; üçgen en düşüğünü.", bekle=0)
        r = SurroundingRectangle(c[1][en], color=YESIL, buff=0.06, stroke_width=3)
        self.play(c[1][en].animate.set_color(YESIL), cer[en].animate.set_stroke(YESIL, opacity=1),
                  Create(r), run_time=0.7)
        self.wait(2.8)
        self.temizle()

    # ---------- 16.4 eşik şeridi ----------
    def ekran4(self):
        ad250, _ = kos(K16C)
        ad127, _ = kos(K16C.replace("250", "127"))
        img = ad250["img"]
        gray = ad250["gray"]
        W = img.shape[1]

        k = kod(K16C, boy=20).scale_to_fit_width(6.3)
        if k.height > 4.9:
            k.scale_to_fit_height(4.9)
        k.move_to(SOL)
        k.code_lines[3][5:8].set_color(SARI)
        g = goruntu(img, yuk=3.4).move_to(SAG)
        # 127 ile kaybolan şekil: 250 konturlarından 127 maskesinde beyaz olmayan
        kayip = None
        for cc in ad250["contours"]:
            M = cv2.moments(cc)
            cx, cy = int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"])
            if ad127["binary"][cy, cx] == 0:
                kayip = (cc, cx, cy)
        cc, cx, cy = kayip
        gv = int(gray[cy, cx])
        lb = yazi("gri değer %d" % gv, 20, MOR, kalin=True)
        lb.next_to(g, DOWN, buff=0.15).align_to(px(g, cx, cy, W), RIGHT)
        okk = Arrow(lb.get_top(), px(g, cx, cy, W), buff=0.08, color=MOR, stroke_width=3,
                    max_tip_length_to_length_ratio=0.2)

        self.anlat("Beyaz zeminde koyu şekiller var; BINARY_INV şekilleri beyaz yapar.", bekle=0)
        self.play(FadeIn(k), FadeIn(g), run_time=0.8)
        v = satir_vurgu(k, 2, 3)
        self.play(Create(v), FadeIn(lb), GrowArrow(okk), run_time=0.7)
        self.wait(2.4)
        self.temizle()

        def ciz(ad):
            m = cv2.cvtColor(ad["binary"], cv2.COLOR_GRAY2BGR)
            cv2.drawContours(m, ad["contours"], -1, (103, 193, 131), 4)
            return m

        g1 = goruntu(ciz(ad127), yuk=3.5).move_to([-3.3, 0.45, 0])
        g2 = goruntu(ciz(ad250), yuk=3.5).move_to([3.3, 0.45, 0])

        def et(gg, t, n):
            e = VGroup(yazi("eşik ", 22, INK), yazi(str(t), 22, SARI, kalin=True),
                       yazi(": %d kontur" % n, 22, INK)).arrange(RIGHT, buff=0.08)
            e[1].align_to(e[0], DOWN)
            e[2].align_to(e[0], DOWN)
            return e.next_to(gg, DOWN, buff=0.2)

        e1 = et(g1, 127, len(ad127["contours"]))
        e2 = et(g2, 250, len(ad250["contours"]))
        hl = DashedVMobject(kontur_cizgi(g1, cc, W, KIRMIZI, 3), num_dashes=36)
        kt = yazi("elips kayboldu (%d > 127)" % gv, 20, KIRMIZI).next_to(g1, UP, buff=0.12).align_to(g1, RIGHT)
        self.anlat("Eşik 127 olunca gri değeri 190 olan sarı elips kaybolur.", bekle=0)
        self.play(FadeIn(g1), FadeIn(g2), FadeIn(e1), FadeIn(e2), run_time=0.8)
        self.play(Create(hl), FadeIn(kt), run_time=0.8)
        self.wait(1.8)
        self.anlat("Eşikleme yanlışsa konturlar da yanlıştır.", bekle=0)
        self.play(Indicate(e1, color=KIRMIZI), run_time=1.0)
        self.wait(1.2)
        self.temizle()

    # ---------- 16.5 sınır kutusu, döndürülmüş kutu, merkez ----------
    def ekran5(self):
        ad, _ = kos(K16C)
        img, cts = ad["img"], ad["contours"]
        ilk6 = "\n".join(K16D.strip("\n").split("\n")[:6])
        ad_r, _ = kos(ilk6, img=img, contours=cts)
        ad_d, _ = kos(K16D, img=img, contours=cts)
        ad_f, _ = kos(K16F, output=ad_d["output"].copy(), contours=cts)

        k = kod(K16D, boy=20).scale_to_fit_width(6.3)
        if k.height > 4.9:
            k.scale_to_fit_height(4.9)
        k.move_to(SOL)
        g0 = goruntu(img, yuk=3.6).move_to(SAG)
        g1 = goruntu(ad_r["output"], yuk=3.6).move_to(SAG)
        g2 = goruntu(ad_d["output"], yuk=3.6).move_to(SAG)
        g3 = goruntu(ad_f["output"], yuk=3.6).move_to(SAG)
        eo = yazi("output", 18, DIM).next_to(g0, DOWN, buff=0.12)

        self.anlat("boundingRect eksenlere paralel kutuyu x, y, w, h olarak verir.", bekle=0)
        self.play(FadeIn(k), FadeIn(g0), FadeIn(eo), run_time=0.7)
        v = satir_vurgu(k, 3, 5)
        self.play(Create(v), run_time=0.5)
        self.play(FadeIn(g1), run_time=0.6)
        self.remove(g0)
        self.wait(1.8)
        self.anlat("minAreaRect eğik nesneye daha sıkı oturan döndürülmüş kutuyu bulur.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 6, 9)), run_time=0.6)
        self.play(FadeIn(g2), run_time=0.6)
        self.remove(g1)
        self.wait(2.4)
        k2 = kod(K16F, boy=20).scale_to_fit_width(6.3)
        if k2.height > 4.9:
            k2.scale_to_fit_height(4.9)
        k2.move_to(SOL)
        self.anlat("Momentlerden ağırlık merkezi çıkar: cx = m10 / m00, cy = m01 / m00.", bekle=0)
        self.play(FadeOut(k), FadeOut(v), FadeIn(k2), run_time=0.7)
        v2 = satir_vurgu(k2, 2, 6)
        self.play(Create(v2), run_time=0.5)
        self.play(Transform(v2, satir_vurgu(k2, 7, 8)), FadeIn(g3), run_time=0.7)
        self.remove(g2)
        self.wait(2.4)
        self.temizle()

    # ---------- 16.6 ROI ve işlem hattı ----------
    def ekran6(self):
        ad, out = kos(K16E)
        img = ad["img"]
        x, y, w, h = ad["x"], ad["y"], ad["w"], ad["h"]
        W = img.shape[1]

        k = kod(K16E, boy=20).scale_to_fit_width(5.2)
        k.move_to([-6.5 + k.width / 2, 2.7 - k.height / 2, 0])
        c = cikti(out, boy=20).next_to(k, DOWN, buff=0.45, aligned_edge=LEFT)
        g = goruntu(img, yuk=3.3).move_to([0.75, 0.15, 0])
        s = g[0].width / W
        ul = g[0].get_corner(UL) + RIGHT * x * s + DOWN * y * s
        rr = Rectangle(width=w * s, height=h * s, color=SARI, stroke_width=3)
        rr.move_to(ul + RIGHT * w * s / 2 + DOWN * h * s / 2)
        gr = goruntu(ad["roi"], yuk=2.6)
        gr.move_to([6.5 - gr.width / 2, 0.15, 0])
        er = yazi("roi", 18, DIM).next_to(gr, DOWN, buff=0.1)
        okr = Arrow(rr.get_right(), gr.get_left(), buff=0.12, color=SARI, stroke_width=3,
                    max_tip_length_to_length_ratio=0.12)
        n = sinav_notu("ROI dilimi img[y:y+h, x:x+w]: önce satır", boy=20)
        n.next_to(c, DOWN, buff=0.45).align_to(k, LEFT)
        if n.get_right()[0] > g.get_left()[0] - 0.15:
            n.scale_to_fit_width(g.get_left()[0] - 0.15 + 6.5).align_to(k, LEFT)

        self.anlat("ROI (region of interest), görüntünün yalnız ilgilendiğimiz bölgesidir.", bekle=0)
        self.play(FadeIn(k), FadeIn(g), run_time=0.7)
        v = satir_vurgu(k, 1)
        self.play(Create(v), Create(rr), run_time=0.7)
        self.wait(2.2)
        self.anlat("NumPy diliminde önce satır gelir: img[y:y+h, x:x+w].", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 2)), GrowArrow(okr), FadeIn(gr), FadeIn(er), run_time=0.8)
        self.play(Transform(v, satir_vurgu(k, 3)), FadeIn(c), FadeIn(n), run_time=0.7)
        self.wait(1.6)
        t0 = yazi("(0, 0)", 20, YESIL, kalin=True).next_to(gr, UP, buff=0.08).align_to(gr, LEFT)
        d0 = Dot(gr[0].get_corner(UL), radius=0.07, color=YESIL)
        t1 = yazi("(%d, %d)" % (x, y), 20, SARI, kalin=True)
        t1b = BackgroundRectangle(t1, color=BG, fill_opacity=0.8, buff=0.05)
        tt1 = VGroup(t1b, t1).next_to(rr.get_corner(UL), UP, buff=0.06).align_to(rr, LEFT)
        d1 = Dot(rr.get_corner(UL), radius=0.07, color=SARI)
        self.anlat("ROI'de bulunan kontur ROI koordinatındadır; orijinale çizerken x ve y eklenir.", bekle=0)
        self.play(FadeIn(t0), FadeIn(d0), run_time=0.6)
        self.play(FadeIn(tt1), FadeIn(d1), run_time=0.6)
        self.wait(3.0)
        self.temizle()

        adlar = ["oku", "renk\nuzayı", "gürültü\nazalt", "eşikle", "maskeyi\ntemizle", "kontur", "ölç", "kaydet"]
        kutular = VGroup()
        for a in adlar:
            t = VGroup(*[yazi(sat, 22, INK) for sat in a.split("\n")]).arrange(DOWN, buff=0.08)
            r = RoundedRectangle(width=1.36, height=1.5, corner_radius=0.1, stroke_color=CIZGI,
                                 stroke_width=2, fill_color=PANEL, fill_opacity=1)
            t.set_z_index(2)
            kutular.add(VGroup(r, t.move_to(r)))
        kutular.arrange(RIGHT, buff=0.26).move_to(ORTA)
        oklar = VGroup(*[Arrow(kutular[i].get_right(), kutular[i + 1].get_left(), buff=0.03, color=CIZGI,
                               stroke_width=2.5, max_tip_length_to_length_ratio=0.35)
                         for i in range(len(kutular) - 1)])
        bas = yazi("işlem hattı (pipeline)", 24, TURUNCU, kalin=True).next_to(kutular, UP, buff=0.6)
        self.anlat("Gerçek projede bu adımlar bir işlem hattıdır; her adımın çıktısı kontrol edilir.", bekle=0)
        self.play(FadeIn(kutular), FadeIn(oklar), FadeIn(bas), run_time=0.6)
        self.play(LaggedStart(*[kb[0].animate.set_stroke(TURUNCU, width=3.5).set_fill("#3A2A1C")
                                for kb in kutular], lag_ratio=0.35), run_time=2.4)
        self.wait(1.6)

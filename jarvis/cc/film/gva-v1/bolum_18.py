"""Bölüm 18: Köşe tespiti: Harris (senaryo-B.md, Bölüm 18)."""
from stil import *

K18A = '''
goruntu = cv2.imread("satranc.png")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
gri_float = np.float32(gri)
R = cv2.cornerHarris(
    gri_float,
    blockSize=2,
    ksize=3,
    k=0.04
)
sonuc = goruntu.copy()
sonuc[R > 0.01 * R.max()] = [0, 0, 255]
'''

K18B = '''
goruntu = cv2.imread("goruntu.jpg")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
R = cv2.cornerHarris(np.float32(gri),
                     2, 3, 0.04)
for c in (0.001, 0.01, 0.1):
    print(c, (R > c * R.max()).sum())
'''

KK = 0.04
HC = 0.57  # 9x9 ızgara güvenli alan yüksekliğine (5,2) sığsın diye


def harris_M(Ix, Iy, r, c):
    x = Ix[r:r + 3, c:c + 3]
    y = Iy[r:r + 3, c:c + 3]
    return np.array([[(x * x).sum(), (x * y).sum()], [(x * y).sum(), (y * y).sum()]], dtype=float)


def R_deger(M):
    return float(np.linalg.det(M) - KK * np.trace(M) ** 2)


class Bolum18(Bolum):
    NO = 18
    BASLIK = "Köşe tespiti: Harris"
    HAFTA = "hafta 7"

    def govde(self):
        I = np.zeros((9, 9))
        I[4:, 4:] = 1
        I32 = I.astype(np.float32)
        Ix = cv2.Sobel(I32, cv2.CV_32F, 1, 0, ksize=3)
        Iy = cv2.Sobel(I32, cv2.CV_32F, 0, 1, ksize=3)
        pencereler = [("düz", 0, 0), ("kenar", 6, 3), ("köşe", 3, 3)]

        # ---------- 18.1 üç pencere ----------
        iz = PikselIzgara(I, hucre=HC, boy=18, vmax=1).move_to([-2.6, 0.15, 0])
        self.anlat("Köşe, yoğunluğun iki farklı yönde birden değiştiği yerdir.", bekle=0)
        self.play(LaggedStart(*[FadeIn(m) for m in iz], lag_ratio=0.004), run_time=1.4)
        self.wait(2.2)

        Ip = np.pad(I, 1, mode="edge")
        yonler = [(UP, -1, 0), (DOWN, 1, 0), (LEFT, 0, -1), (RIGHT, 0, 1)]
        etiket_metin = {"düz": "düz: değişim yok", "kenar": "kenar: bir yönde", "köşe": "köşe: iki yönde"}
        etiket_renk = {"düz": DIM, "kenar": SARI, "köşe": TURUNCU}
        etiketler = VGroup()
        cumle = {"düz": ("Küçük bir pencereyi her yöne kaydıralım.", "Düz bölgede hiçbir yönde değişim olmaz."),
                 "kenar": ("Kenarda yalnız kenara dik yönde değişim olur.", None),
                 "köşe": ("Köşede her yönde değişim olur; köşe ayırt edicidir.", None)}
        for n, (ad, r, c) in enumerate(pencereler):
            p = iz.pencere(r, c)
            ilk, ikinci = cumle[ad]
            self.anlat(ilk, bekle=0)
            self.play(Create(p), run_time=0.6)
            oklar = VGroup()
            for yon, dr, dc in yonler:
                once = Ip[r + 1:r + 4, c + 1:c + 4]
                sonra = Ip[r + 1 + dr:r + 4 + dr, c + 1 + dc:c + 4 + dc]
                degisti = not np.array_equal(once, sonra)
                renk = TURUNCU if degisti else DIM
                bas = p.get_center() + yon * 0.12
                o = Arrow(bas, bas + yon * 0.72, buff=0, color=renk, stroke_width=7,
                          max_tip_length_to_length_ratio=0.4)
                oklar.add(o)
                self.play(p.animate(rate_func=there_and_back).shift(yon * HC), FadeIn(o), run_time=0.7)
            e = yazi(etiket_metin[ad], 26, etiket_renk[ad], kalin=True)
            e.move_to([3.6, 1.6 - n * 1.25, 0])
            etiketler.add(e)
            if ikinci:
                self.anlat(ikinci, bekle=0)
            self.play(FadeIn(e, shift=LEFT * 0.2), run_time=0.6)
            self.wait(1.6)
            if n < 2:
                self.play(FadeOut(p), FadeOut(oklar), run_time=0.6)
        self.wait(1.2)
        self.temizle()

        # ---------- 18.2 yapı tensörü ----------
        gx = PikselIzgara(Ix, hucre=HC, boy=18, ton=False, renk=MAVI).move_to([-3.4, 0.15, 0])
        gy = PikselIzgara(Iy, hucre=HC, boy=18, ton=False, renk=MAVI).move_to([3.4, 0.15, 0])
        ex = yazi("Ix", 22, MAVI, kalin=True).next_to(gx, LEFT, buff=0.2)
        ey = yazi("Iy", 22, MAVI, kalin=True).next_to(gy, RIGHT, buff=0.2)
        px, py = gx.pencere(3, 3), gy.pencere(3, 3)
        self.anlat("Önce her pikselin yatay ve dikey türevi alınır: Ix ve Iy.", bekle=0)
        self.play(FadeIn(gx), FadeIn(ex), run_time=0.8)
        self.play(FadeIn(gy), FadeIn(ey), run_time=0.8)
        self.play(Create(px), Create(py), run_time=0.6)
        self.wait(1.2)

        # Iy sağdan çekilir, Ix sola, sağda formül
        self.play(FadeOut(gy), FadeOut(ey), FadeOut(py), run_time=0.6)
        Mf = formul(r"M = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix}",
                    boy=44)
        Mf.move_to([2.95, 1.75, 0])
        if Mf.width > 6.6:
            Mf.scale_to_fit_width(6.6)
        self.anlat("Pencere içindeki türev çarpımları toplanır; bu 2x2 matrise yapı tensörü denir.", bekle=0)
        self.play(Write(Mf), run_time=1.4)
        self.wait(1.4)

        Mk = harris_M(Ix, Iy, 3, 3)
        kareler = [int(round(Ix[3 + a, 3 + b] ** 2)) for a in range(3) for b in range(3)]
        parca = []
        for i, v in enumerate(kareler):
            parca.append(str(v))
            parca.append("+" if i < 8 else "=")
        parca.append(str(int(round(Mk[0, 0]))))
        top = formul(*parca, boy=34).move_to([2.95, 0.15, 0])
        if top.width > 6.6:
            top.scale_to_fit_width(6.6)
        terimler = [top[2 * i] for i in range(9)]
        kaynak = [gx.sayi[3 + a][3 + b] for a in range(3) for b in range(3)]
        self.anlat("Köşe penceresinde Ix kareler toplamı 52, Iy kareler toplamı 52, çapraz toplam 16.", bekle=0)
        self.play(*[TransformFromCopy(s, t) for s, t in zip(kaynak, terimler)], run_time=1.4)
        self.play(*[FadeIn(top[2 * i + 1]) for i in range(9)], FadeIn(top[18]), run_time=0.6)
        top[18].set_color(YESIL)

        Mn = Matrix([[str(int(round(Mk[0, 0]))), str(int(round(Mk[0, 1])))],
                     [str(int(round(Mk[1, 0]))), str(int(round(Mk[1, 1])))]],
                    element_to_mobject=lambda s: MathTex(s, font_size=40, color=INK),
                    h_buff=1.3, v_buff=0.8)
        Mn.set_color(INK)
        Mlbl = formul("M =", boy=40)
        Mgrup = VGroup(Mlbl, Mn).arrange(RIGHT, buff=0.25).move_to([2.95, -1.55, 0])
        ent = Mn.get_entries()
        self.play(FadeIn(Mlbl), FadeIn(Mn.get_brackets()), run_time=0.6)
        self.play(TransformFromCopy(top[18], ent[0]), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(ent[i], scale=1.3) for i in (1, 2, 3)], lag_ratio=0.3), run_time=0.9)
        ck = kutu(ent[0], renk=YESIL, pay=0.1)
        self.play(Create(ck), run_time=0.6)
        self.wait(1.0)

        ev = np.linalg.eigvalsh(Mk)
        ozd = formul(r"\lambda_1 = %d,\ \lambda_2 = %d" % (round(ev[0]), round(ev[1])), boy=34, renk=TURUNCU)
        ozd.next_to(Mgrup, DOWN, buff=0.3)
        self.anlat("M'nin iki özdeğeri, iki ana yöndeki değişimin büyüklüğüdür.", bekle=0)
        self.play(FadeOut(top), Mgrup.animate.shift(UP * 0.9), FadeOut(ck), run_time=0.8)
        ozd.next_to(Mgrup, DOWN, buff=0.35)
        self.play(Write(ozd), run_time=1.0)
        self.wait(2.4)
        self.temizle()

        # ---------- 18.3 özdeğer ve R ----------
        Rf = formul(r"R = \det(M) - k\,[\mathrm{trace}(M)]^2", boy=44).move_to([0, 2.3, 0])
        self.anlat("Harris özdeğerleri tek tek hesaplamaz; R = det(M) - k·iz(M)² kullanır.", bekle=0)
        self.play(Write(Rf), run_time=1.4)
        self.wait(2.4)
        dt = formul(r"\det(M) = \lambda_1 \lambda_2,\qquad \mathrm{trace}(M) = \lambda_1 + \lambda_2",
                    boy=34).move_to([0, 1.25, 0])
        self.anlat("det(M) iki özdeğerin çarpımı, iz(M) toplamıdır.", bekle=0)
        self.play(FadeIn(dt, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)

        Rk = R_deger(Mk)
        tr = int(round(np.trace(Mk)))
        acil = formul(r"%d \cdot %d - %d^2 - 0{,}04 \cdot %d^2 =" % (Mk[0, 0], Mk[1, 1], Mk[0, 1], tr),
                      sayi(Rk, 1), boy=34).move_to([0, 1.25, 0])
        acil[1].set_color(TURUNCU)
        self.anlat("Köşe penceresinde R = 2015: büyük pozitif, güçlü köşe.", bekle=0)
        self.play(ReplacementTransform(dt, acil), run_time=1.0)
        self.play(Create(kutu(acil[1], pay=0.1)), run_time=0.6)

        # tablo (sol) ve λ1-λ2 düzlemi (sağ)
        veriler = {}
        for ad, r, c in pencereler:
            M = harris_M(Ix, Iy, r, c)
            veriler[ad] = (np.linalg.eigvalsh(M), R_deger(M))
        sut_x = [-5.7, -3.9, -2.0]
        satir_y = {"baslik": 0.35, "düz": -0.45, "kenar": -1.2, "köşe": -1.95}
        bas = VGroup(yazi("pencere", 22, DIM, kalin=True).move_to([sut_x[0], satir_y["baslik"], 0]),
                     yazi("λ1, λ2", 22, DIM, kalin=True).move_to([sut_x[1], satir_y["baslik"], 0]),
                     yazi("R", 22, DIM, kalin=True).move_to([sut_x[2], satir_y["baslik"], 0]))
        cizgi = Line([-6.5, 0.05, 0], [-1.1, 0.05, 0], color=CIZGI, stroke_width=2)
        renkler = {"düz": DIM, "kenar": SARI, "köşe": TURUNCU}

        def satir(ad):
            ev_, R_ = veriler[ad]
            rs = "0" if abs(R_) < 1e-6 else sayi_d(R_, 1)
            evs = "%d, %d" % (round(ev_[0]) + 0, round(ev_[1]) + 0)
            y = satir_y[ad]
            return VGroup(yazi(ad, 24, renkler[ad], kalin=True).move_to([sut_x[0], y, 0]),
                          yazi(evs, 24, INK, font=MONO).move_to([sut_x[1], y, 0]),
                          yazi(rs, 24, renkler[ad], font=MONO).move_to([sut_x[2], y, 0]))

        ax = Axes(x_range=[0, 100, 25], y_range=[0, 100, 25], x_length=3.0, y_length=3.0,
                  axis_config={"color": CIZGI, "stroke_width": 2, "include_ticks": False},
                  tips=False).move_to([3.3, -0.85, 0])
        axl = VGroup(formul(r"\lambda_1", boy=30, renk=DIM).next_to(ax.x_axis, DOWN, buff=0.1),
                     formul(r"\lambda_2", boy=30, renk=DIM).next_to(ax.y_axis, LEFT, buff=0.1))
        e_ = 25

        def bolge(x0, y0, x1, y1, renk):
            return Polygon(ax.c2p(x0, y0), ax.c2p(x1, y0), ax.c2p(x1, y1), ax.c2p(x0, y1),
                           stroke_width=0, fill_color=renk, fill_opacity=0.22)

        b_duz = bolge(0, 0, e_, e_, DIM)
        b_ken = VGroup(bolge(0, e_, e_, 100, SARI), bolge(e_, 0, 100, e_, SARI))
        b_kos = bolge(e_, e_, 100, 100, TURUNCU)
        bl = VGroup(yazi("düz", 18, DIM).move_to(ax.c2p(12.5, 12.5)),
                    yazi("kenar", 18, SARI).rotate(PI / 2).move_to(ax.c2p(12.5, 75)),
                    yazi("kenar", 18, SARI).move_to(ax.c2p(62, 12.5)),
                    yazi("köşe", 20, TURUNCU, kalin=True).move_to(ax.c2p(70, 85)))

        def nokta(ad):
            ev_, _ = veriler[ad]
            return Dot(ax.c2p(ev_[0], ev_[1]), radius=0.09, color=renkler[ad])

        self.play(FadeIn(bas), Create(cizgi), Create(ax), FadeIn(axl),
                  FadeIn(b_duz), FadeIn(b_ken), FadeIn(b_kos), run_time=0.8)
        s_kos = satir("köşe")
        self.play(FadeIn(s_kos, shift=RIGHT * 0.2), FadeIn(nokta("köşe"), scale=2), run_time=0.7)
        self.wait(0.6)
        self.anlat("Kenar penceresinde bir özdeğer sıfır, R negatif: -368,6.", bekle=0)
        self.play(FadeIn(satir("kenar"), shift=RIGHT * 0.2), FadeIn(nokta("kenar"), scale=2), run_time=0.7)
        self.wait(2.6)
        self.anlat("Düz pencerede iki özdeğer de sıfır, R sıfır.", bekle=0)
        self.play(FadeIn(satir("düz"), shift=RIGHT * 0.2), FadeIn(nokta("düz"), scale=2), run_time=0.7)
        self.wait(2.0)
        self.anlat("Kural: büyük pozitif R köşe, negatif R kenar, sıfıra yakın R düz bölge.", bekle=0)
        self.play(FadeIn(bl), run_time=0.8)
        self.play(Indicate(b_kos, color=TURUNCU, scale_factor=1.0), run_time=1.0)
        self.wait(2.6)
        self.temizle()

        # ---------- 18.4 OpenCV ile Harris ----------
        ad, _ = kos(K18A)
        k = kod(K18A, boy=20).scale_to_fit_width(6.1).move_to([-3.4, 0.15, 0])
        gR = goruntu(ad["R"], yuk=2.9).move_to([1.85, 0.6, 0])
        gS = goruntu(ad["sonuc"], yuk=2.9).move_to([4.95, 0.6, 0])
        eR, eS = etiket(gR, "R haritası"), etiket(gS, "sonuc")
        not1 = sinav_notu("cornerHarris float32 ister").move_to([3.4, -1.95, 0])
        self.anlat("cv2.cornerHarris tek kanallı float32 görüntü ister; np.float32 bunu yapar.", bekle=0)
        self.play(FadeIn(k), run_time=0.8)
        v = satir_vurgu(k, 0, 2)
        self.play(Create(v), run_time=0.6)
        self.wait(0.8)
        self.play(Transform(v, satir_vurgu(k, 3, 3, renk=KIRMIZI)), FadeIn(not1), run_time=0.7)
        self.wait(2.6)
        self.anlat("blockSize komşuluk boyutu, ksize Sobel çekirdeği, k Harris sabitidir.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 4, 9)), run_time=0.7)
        self.wait(3.0)
        self.anlat("k genellikle 0,04 ile 0,06 arasında seçilir.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 8, 8)), run_time=0.6)
        self.wait(2.2)
        self.anlat("Sonuç her piksel için bir R değeridir; parlak noktalar köşedir.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 4, 9)), FadeIn(gR), FadeIn(eR), run_time=0.8)
        self.wait(2.8)
        self.anlat("R, en büyük yanıtın yüzde 1'inden büyükse piksel kırmızıya boyanır.", bekle=0)
        self.play(Transform(v, satir_vurgu(k, 10, 11)), FadeIn(gS), FadeIn(eS), run_time=0.8)
        self.wait(3.0)
        self.temizle()

        # ---------- 18.5 eşik şeridi (önce resim, sonra kod) ----------
        adb, ciktib = kos(K18B)
        Rb, grib = adb["R"], adb["gri"]
        serit = Group()
        for c in (0.001, 0.01, 0.1):
            maske = (Rb > c * Rb.max())
            goster = cv2.dilate(maske.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0  # görünür olsun diye kalınlaştırma
            renkli = cv2.cvtColor(grib, cv2.COLOR_GRAY2BGR)
            renkli[goster] = [0, 0, 255]
            g = goruntu(renkli, yuk=3.5)
            et = VGroup(yazi("c = " + sayi_d(c, 3).rstrip("0"), 22, SARI, kalin=True),
                        yazi("%d aday piksel" % int(maske.sum()), 20, INK)).arrange(DOWN, buff=0.08)
            serit.add(Group(g, et.next_to(g, DOWN, buff=0.14)))
        serit.arrange(RIGHT, buff=0.45).move_to([0, 0.75, 0])
        not2 = sinav_notu("0,01 evrensel değil, deneysel seçim").move_to([0, -2.1, 0])
        self.anlat("Eşik katsayısı küçülürse aday sayısı artar, yanlış köşe de artar.", bekle=0)
        self.play(LaggedStart(*[FadeIn(s) for s in serit], lag_ratio=0.35), run_time=1.6)
        self.play(Indicate(serit[0][1], color=KIRMIZI), run_time=1.0)
        self.wait(1.4)
        self.anlat("Katsayı büyürse zayıf köşeler kaçar.", bekle=0)
        self.play(Indicate(serit[2][1], color=KIRMIZI), run_time=1.0)
        self.wait(1.2)
        self.anlat("R'nin büyüklüğü kontrasta bağlıdır; tek eşik her görüntüye uymaz.", bekle=0)
        self.play(FadeIn(not2, shift=UP * 0.2), run_time=0.7)
        self.wait(3.6)
        self.temizle()

        kb = kod(K18B, boy=20).scale_to_fit_width(6.1).move_to([-3.4, 0.15, 0])
        cb = cikti(ciktib, boy=24).move_to([3.4, 0.15, 0])
        self.anlat("blockSize büyürse yakın köşeler birbirinden zor ayrılır.", bekle=0)
        self.play(FadeIn(kb), run_time=0.8)
        vb = satir_vurgu(kb, 3, 4)
        self.play(Create(vb), run_time=0.6)
        self.wait(1.8)
        self.anlat("ksize pozitif tek sayıdır: 3, 5 ya da 7.", bekle=0)
        self.play(Transform(vb, satir_vurgu(kb, 4, 4)), run_time=0.6)
        self.wait(1.8)
        self.anlat("Harris, gürültü ve ölçek değişiminden etkilenir.", bekle=0)
        self.play(Transform(vb, satir_vurgu(kb, 5, 6)), FadeIn(cb), run_time=0.8)
        self.wait(2.2)
        ozet = VGroup(yazi("R > 0, büyük: köşe", 24, TURUNCU, kalin=True),
                      yazi("R < 0: kenar", 24, SARI, kalin=True),
                      yazi("R ≈ 0: düz", 24, DIM, kalin=True)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        ozet.next_to(cb, DOWN, buff=0.5)
        self.anlat("Sınavda R'nin işaretinden bölge türünü okumak sorulabilir.", bekle=0)
        self.play(VGroup(cb).animate.shift(UP * 1.1), run_time=0.6)
        ozet.next_to(cb, DOWN, buff=0.45)
        self.play(FadeIn(ozet, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)

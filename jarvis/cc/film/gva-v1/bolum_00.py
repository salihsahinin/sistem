from stil import *

W, H = 2.9, 2.25          # kutu boyu
ARA = 0.4                 # kutular arası boşluk


def _ham(ad, bayrak=cv2.IMREAD_UNCHANGED):
    return cv2.imread(os.path.join(VERI, ad), bayrak)


class Bolum0(Bolum):
    NO = 0
    BASLIK = "Açılış: dört haftanın haritası"
    HAFTA = "hafta 2-7"

    def govde(self):
        kam = _ham("kamera.png", cv2.IMREAD_GRAYSCALE)
        sek = _ham("sekiller.png", cv2.IMREAD_COLOR)

        # ---- gerçek işlemler (senaryodaki çağrılar) ----
        img = kam
        h, w = img.shape[:2]
        M = cv2.getRotationMatrix2D((w / 2, h / 2), 25, 1.0)
        don = cv2.warpAffine(img, M, (w, h))
        blur = cv2.GaussianBlur(img, (15, 15), 0)
        kenar = cv2.Canny(img, 100, 200)
        _, esik = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
        sg = cv2.cvtColor(sek, cv2.COLOR_BGR2GRAY)
        _, ikili = cv2.threshold(sg, 127, 255, cv2.THRESH_BINARY_INV if sg[0, 0] > 127 else cv2.THRESH_BINARY)
        kont, _ = cv2.findContours(ikili, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if len(kont) == 0:
            _, ikili = cv2.threshold(sg, 127, 255, cv2.THRESH_BINARY_INV)
            kont, _ = cv2.findContours(ikili, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cizim = sek.copy()
        cv2.drawContours(cizim, kont, -1, (0, 200, 0), 5)   # BGR yeşil
        alan = max(cv2.contourArea(c) for c in kont)
        vek = [[float(img.mean()), float(img.std()), float(alan), float((kenar > 0).mean())]]

        # ---- kutu içerikleri ----
        gr = PikselIzgara(img[:5, :5], hucre=0.32, boy=13)
        vz = PikselIzgara(vek, hucre=0.68, boy=17, ton=False, renk=YESIL)
        # 1x4 vektör: sayılar kendi biçimiyle
        for j, (v, b) in enumerate(zip(vek[0], [1, 1, 0, 2])):
            s = ("%.*f" % (b, v)).replace(".", ",")
            vz.sayi[0][j].become(Text(s, font=MONO, font_size=17, color=YESIL).move_to(vz.hucre[0][j]))
            if vz.sayi[0][j].width > 0.64 * 0.9:
                vz.sayi[0][j].scale_to_fit_width(0.64 * 0.9)
        vz.scale_to_fit_width(2.6)

        icerik = [
            goruntu(img, yuk=1.3),
            gr,
            goruntu(don, yuk=1.3),
            goruntu(blur, yuk=1.3),
            goruntu(kenar, yuk=1.3),
            goruntu(esik, yuk=1.3),
            goruntu(cizim, yuk=1.3, bgr=True),
            vz,
        ]
        adlar = ["görüntü", "dizi", "dönüşüm", "filtre", "kenar", "eşik", "kontur", "öznitelik"]
        haftalar = ["hafta 2", "hafta 2", "hafta 3-4", "hafta 3-4", "hafta 5-6", "hafta 5-6", "hafta 5-7", "hafta 5-7"]
        renkler = [MAVI, MAVI, SARI, SARI, YESIL, MOR, YESIL, TURUNCU]

        kutular = []
        for i in range(8):
            r, c = divmod(i, 4)
            x = (c - 1.5) * (W + ARA)
            y = 1.625 if r == 0 else -1.325
            cerceve = RoundedRectangle(width=W, height=H, corner_radius=0.12, stroke_color=renkler[i],
                                       stroke_width=2, fill_color=PANEL, fill_opacity=1)
            hf = yazi(haftalar[i], 15, DIM)
            ic = icerik[i]
            ad = yazi("%d  %s" % (i + 1, adlar[i]), 20, INK, True)
            hf.move_to([0, H / 2 - 0.22, 0])
            ad.move_to([0, -H / 2 + 0.24, 0])
            ic.move_to([0, 0.0, 0])
            g = Group(cerceve, hf, ic, ad)
            g.move_to([x, y, 0])
            kutular.append(g)

        # oklar: aynı satırda kutu sağından sonrakinin soluna; satır sonunda dirsekli yol
        oklar = []
        for i in range(7):
            a, b = kutular[i], kutular[i + 1]
            if i == 3:
                p0 = a.get_bottom()
                p3 = b.get_top() + LEFT * 1.0
                ym = (p0[1] + p3[1]) / 2
                yol = VMobject(color=CIZGI, stroke_width=3)
                yol.set_points_as_corners([p0, [p0[0], ym, 0], [p3[0], ym, 0], p3])
                yol.add_tip(tip_length=0.18) if hasattr(yol, "add_tip") else None
                oklar.append(yol)
            else:
                oklar.append(Arrow(a.get_right(), b.get_left(), buff=0.02, color=CIZGI, stroke_width=3,
                                   max_tip_length_to_length_ratio=0.6, tip_length=0.15))

        # ---- S1: kutular belirir ----
        self.anlat("Bu film dört haftalık konuyu sıfırdan, sınav sırasıyla anlatır.", bekle=0)
        anim = []
        for i in range(8):
            anim.append(FadeIn(kutular[i], shift=UP * 0.15))
            if i < 7:
                anim.append(FadeIn(oklar[i]))
        self.play(LaggedStart(*anim, lag_ratio=0.12), run_time=2.4)
        isik = Dot(kutular[0].get_center(), radius=0.13, color=SARI)
        isik.set_z_index(10)
        self.wait(1.0)
        self.add(isik)

        def hop(i, sure=0.7):
            if i == 3:
                yol = oklar[3]
                self.play(MoveAlongPath(isik, yol, rate_func=smooth), run_time=sure + 0.3)
                self.play(isik.animate.move_to(kutular[4].get_center()), run_time=0.4)
            else:
                self.play(isik.animate.move_to(kutular[i + 1].get_center()), run_time=sure)

        # ---- S2: görüntü -> dizi ----
        self.anlat("Görüntü önce bir sayı tablosu olur; sonra o tablo üzerinde işlem yaparız.", bekle=0)
        hop(0, 0.9)
        self.wait(3.2)

        # ---- S3: dönüşüm, filtre, kenar, eşik ----
        self.anlat("Dönüşüm, filtre, kenar ve eşik görüntüyü adım adım sadeleştirir.", bekle=0)
        for i in (1, 2, 3, 4):
            hop(i, 0.6)
        self.wait(1.0)

        # ---- S4: kontur, öznitelik ----
        self.anlat("Kontur nesneyi bulur; öznitelik onu bir sayı vektörüne çevirir.", bekle=0)
        hop(5, 0.7)
        hop(6, 0.7)
        self.wait(1.8)

        # ---- S5 ----
        self.anlat("Film ilerledikçe ayrıntı artar: başta tanım, sonda elle hesap.")

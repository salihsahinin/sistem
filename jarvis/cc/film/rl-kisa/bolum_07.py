"""Sayfa 7: modelsiz kestirim. Klip a: Monte Carlo kestirimi. Klip b: zamansal fark öğrenmesi, TD(0).

v2 (2026-12-02, kılavuz v2): klipler görsel tasvirdir. Sayı sayı zincir sayfadaki adım adım çizimlere taşındı.
Klip a: aynı kareden çıkan gürültülü yolların yelpazesi ve getirilerin yığılması (iki boyut).
Klip b: değer tablosu üç boyutlu yüzey; her adımda bastığı yer hedefe doğru bir tutam çekilir (ThreeDScene).
"""
import math
import random

from stil import *

import sim
from bolum_05 import Duzlem, gama, isi, tex

ornek = (14, 8)          # 5b ve 6a'daki çerçeveli kare
mc_n = 500               # Monte Carlo koşu sayısı
mc_tohum = 1
alfa = 0.1
td_bolum = 5000
td_kayit = (500, 1000, 2000, 5000)
td_secim = 921           # klipte ve sayfada adım adım gösterilen güncellemenin bölümü
td_film = (30, 100, 250, 500, 920, 1000, 1500, 2000, 3000, 5000)   # klip b'deki yüzey kareleri


def hesap():
    """İki klibin ve sayfa metninin bütün sayıları."""
    pol = sim.tek_politika(14, 7)
    sup = sim.iz_degerlendir(pol, gama, 40)[40]
    e0, w0 = sim.iz_merkez(*ornek)
    r = random.Random(mc_tohum)
    kosular = [sim.mc_kosu(pol, e0, w0, gama, r) for _ in range(mc_n)]
    G = [k[0] for k in kosular]
    ort, s = [], 0.0
    for n, x in enumerate(G, 1):
        s += x
        ort.append(s / n)
    sd = (sum((x - ort[-1]) ** 2 for x in G) / mc_n) ** 0.5
    r2 = random.Random(99)
    buyuk = sum(sim.mc_getiri(pol, e0, w0, gama, r2) for _ in range(20000)) / 20000
    kayit = tuple(sorted(set(td_kayit) | set(td_film)))
    yol, an = [], {}

    def gozcu(b, x, v):
        if b == td_secim:
            if not yol:
                an["v"] = [s_[:] for s_ in v]
            yol.append(x)

    v, goruntu, dokum = sim.td_degerlendir(pol, gama, alfa, td_bolum, kayit=kayit, izle=[ornek], gozcu=gozcu)
    kareler = [(i, j) for i in range(sim.iz_sut) for j in range(sim.iz_sat)]
    td_fark = {b: sum(abs(goruntu[b][i][j] - sup[i][j]) for i, j in kareler) / len(kareler) for b in goruntu}
    secim = [x for x in dokum if x["k"] == ornek and x["b"] == td_secim][0]
    ornek_iz = [(x["b"], x["yeni"]) for x in dokum if x["k"] == ornek]
    return {"pol": pol, "sup": sup, "e0": e0, "w0": w0, "kosular": kosular, "G": G, "ort": ort, "sd": sd,
            "buyuk": buyuk, "gurultusuz": sim.tek_getiri(pol, e0, w0, gama), "v": v, "goruntu": goruntu,
            "td_fark": td_fark, "secim": secim, "ornek_iz": ornek_iz, "ornek_ziyaret": len(ornek_iz),
            "hic": sum(1 for i, j in kareler if v[i][j] == 0.0), "yol": yol, "yol_v": an["v"]}


# ---------- üç boyutlu değer yüzeyi (klip 7b, klip 8a) ----------
en_kotu_v = -1.7575       # 6a haritasının en düşük değeri (iz_degerlendir, 40 süpürme); yükseklik ölçeği
kx, ky, kz = 8.0, 1.2, 2.6


def p3(e, w, v=None, z=None):
    """Durum (e, w) ve değer v için sahne noktası; z verilirse doğrudan yükseklik."""
    if z is None:
        z = kz * (1 + v / -en_kotu_v)
    return np.array([kx * e, ky * w, z])


def yuzey(v, opak=0.95):
    """Kare merkezlerindeki değerlerden (v[i][j]) çift doğrusal yüzey; yüz rengi yüksekliğe göre (Sayfa 6 renkleri)."""
    u0, u1 = sim.iz_merkez(0, 0)[0], sim.iz_merkez(sim.iz_sut - 1, 0)[0]
    w0, w1 = sim.iz_merkez(0, 0)[1], sim.iz_merkez(0, sim.iz_sat - 1)[1]
    s = Surface(lambda a, b: p3(a, b, sim.iz_ara(v, a, b)), u_range=[u0, u1], v_range=[w0, w1],
                resolution=(sim.iz_sut - 1, sim.iz_sat - 1), stroke_width=0.4, stroke_color="#0C1014",
                fill_opacity=opak, checkerboard_colors=False)
    for yuz in s:
        z = yuz.get_center()[2]
        yuz.set_fill(isi((z / kz - 1) * -en_kotu_v, en_kotu_v), opacity=opak)
    return s


def ag(v, renk=turuncu, kalin=1.6):
    """Değer yüzeyinin tel kafesi (karşılaştırma için)."""
    g = VGroup()
    for j in range(sim.iz_sat):
        g.add(VMobject(stroke_color=renk, stroke_width=kalin).set_points_as_corners(
            [p3(*sim.iz_merkez(i, j), v[i][j]) for i in range(sim.iz_sut)]))
    for i in range(sim.iz_sut):
        g.add(VMobject(stroke_color=renk, stroke_width=kalin).set_points_as_corners(
            [p3(*sim.iz_merkez(i, j), v[i][j]) for j in range(sim.iz_sat)]))
    return g


def taban(renk="#1B232C"):
    """Durum düzleminin tabanı (z = 0) ve eksen çizgileri."""
    g = VGroup(Polygon(p3(-sim.iz_e, -sim.iz_w, z=0), p3(sim.iz_e, -sim.iz_w, z=0), p3(sim.iz_e, sim.iz_w, z=0),
                       p3(-sim.iz_e, sim.iz_w, z=0), stroke_width=1.5, stroke_color=cizgi, fill_opacity=0),
               Line(p3(-sim.iz_e, 0, z=0.005), p3(sim.iz_e, 0, z=0.005), color=dim, stroke_width=1.5),
               Line(p3(0, -sim.iz_w, z=0.005), p3(0, sim.iz_w, z=0.005), color=dim, stroke_width=1.5))
    return g


def yuz(m, phi, theta):
    """Düz metni kameraya çevirir (phi, theta: kamera açıları)."""
    m.rotate(phi, axis=RIGHT, about_point=m.get_center())
    m.rotate(theta + PI / 2, axis=OUT, about_point=m.get_center())
    return m


class Bolum07(Kisa):
    no = 7
    baslik = "Modelsiz kestirim"
    parca = "a"

    def govde(self):
        self.klip_a(hesap())

    # ---------- klip a: Monte Carlo kestirimi ----------
    def klip_a(self, d):
        sup = d["sup"]
        dz = Duzlem(-6.3, -1.6, 0.3, 0.3)
        i0, j0 = ornek
        zemin = VGroup(*[dz.kare(i, j, "#1B232C") for i in range(sim.iz_sut) for j in range(sim.iz_sat)])
        eksen, etiket = dz.eksen(), dz.etiket("aynı kareden koşular · model yok", 15)
        cerceve = dz.cerceve(i0, j0, turuncu)
        s_nokta = Dot(dz.nokta(d["e0"], d["w0"]), radius=0.08, color=turuncu)

        # sağ panel: getirilerin yığını (her koşu bir kare)
        G, ort = d["G"], d["ort"]
        g_alt, g_ust = -1.35, -0.5
        x0, x1, y0 = 0.9, 6.4, -1.55
        kutu = 0.025
        nb = int(round((g_ust - g_alt) / kutu))
        bw = (x1 - x0) / nb
        sayim = [0] * nb
        konum = []
        for g in G:
            b = max(0, min(nb - 1, int((g - g_alt) / kutu)))
            konum.append((b, sayim[b]))
            sayim[b] += 1
        bh = min(0.11, 3.55 / max(sayim))

        def gx(g):
            return x0 + (g - g_alt) / (g_ust - g_alt) * (x1 - x0)

        def tas(k, renk=dim):
            b, h = konum[k]
            return Square(side_length=1, stroke_width=0, fill_color=renk, fill_opacity=0.85).stretch_to_fit_width(
                bw * 0.86).stretch_to_fit_height(bh * 0.86).move_to([x0 + (b + 0.5) * bw, y0 + (h + 0.5) * bh, 0])

        taslar = VGroup(*[tas(k) for k in range(mc_n)])
        eksen_g = VGroup(Line([x0, y0, 0], [x1, y0, 0], color=cizgi, stroke_width=1.5))
        for g in (-1.3, -1.1, -0.9, -0.7, -0.5):
            eksen_g.add(Line([gx(g), y0, 0], [gx(g), y0 - 0.07, 0], color=cizgi, stroke_width=1.5),
                        yazi(virgullu(g, 1), 14, dim).move_to([gx(g), y0 - 0.22, 0]))
        eksen_g.add(yazi("bir koşunun getirisi G  →", 15, dim).move_to([(x0 + x1) / 2, y0 - 0.5, 0]))
        y_ust = y0 + bh * max(sayim) + 0.15
        ref = DashedLine([gx(sup[i0][j0]), y0, 0], [gx(sup[i0][j0]), y_ust, 0], color=turuncu, stroke_width=2,
                         dash_length=0.08)
        ref_y = yazi("Sayfa 6, modelle", 15, turuncu).next_to(ref.get_end(), LEFT, buff=0.15).shift(DOWN * 0.35)

        def ort_cizgi(n):
            x = gx(ort[n - 1])
            return VGroup(Line([x, y0, 0], [x, y_ust, 0], color=sari, stroke_width=4),
                          Triangle(color=sari, fill_opacity=1, stroke_width=0).scale(0.08).rotate(PI).move_to(
                              [x, y_ust + 0.06, 0]))

        def sayac(n):
            return yazi("koşu sayısı: %d" % n, 18, ink, True).move_to([x0 + 0.85, 2.55, 0])

        self.play(FadeIn(zemin), FadeIn(eksen), FadeIn(etiket), run_time=0.7)
        self.anlat("Sayfa 6'da model vardı. Şimdi yok: değeri öğrenmenin tek yolu kolu gerçekten koşturmak.",
                   bekle=3.4)
        self.play(Create(cerceve), FadeIn(s_nokta), FadeIn(eksen_g), run_time=0.6)

        def yol_ciz(k, renk, kalin, opak):
            return VMobject(stroke_color=renk, stroke_width=kalin, stroke_opacity=opak).set_points_smoothly(
                [dz.nokta(e, w) for e, w in d["kosular"][k][1][:41]])

        bir = yol_ciz(0, turuncu, 3, 1)
        tas0 = tas(0, turuncu)
        self.anlat("Bu kareden bir koşu. Kol hedefe (sarı nokta) sarmal çizerek varır. Getirisi sağda tek bir kare.",
                   bekle=0)
        self.play(Create(bir), run_time=1.6)
        self.play(TransformFromCopy(s_nokta, tas0), run_time=0.7)
        self.wait(1.4)
        self.anlat("Motorda gürültü var: aynı kare, aynı politika, ama her koşu başka bir yol, başka bir getiri.",
                   bekle=0)
        yollar = VGroup(*[yol_ciz(k, mavi, 1.4, 0.4) for k in range(1, 40)])
        sayac_m = sayac(1)
        self.play(FadeIn(sayac_m), run_time=0.3)
        self.play(LaggedStart(*[Create(y) for y in yollar], lag_ratio=0.12),
                  LaggedStart(*[FadeIn(taslar[k], shift=DOWN * 0.3) for k in range(1, 40)], lag_ratio=0.12),
                  sayac_m.animate.become(sayac(40)), run_time=4.2)
        self.anlat("Yollar bir yelpaze gibi açılıyor; getiriler bir tepe gibi yığılıyor.", bekle=2.6)

        o_m = ort_cizgi(40)
        o_y = VGroup(MathTex(r"V(s)\approx", font_size=30, color=sari), yazi("ortalama", 17, sari, True)).arrange(
            RIGHT, buff=0.1)
        o_y.add_updater(lambda m: m.next_to(o_m[1], RIGHT, buff=0.1))
        self.play(FadeIn(o_m), FadeIn(o_y), run_time=0.5)
        self.anlat("Tek koşu bu karenin değeri değil. Değer, yığının ortası: getirilerin ortalaması.", bekle=3.6,
                   renk=sari)
        self.anlat("Az koşuda orta nokta oynar; koşu arttıkça yerine oturur.", bekle=0)
        onceki = 40
        for n, sure in ((100, 1.2), (250, 1.2), (500, 1.4)):
            anim = [LaggedStart(*[FadeIn(taslar[k]) for k in range(onceki, n)], lag_ratio=0.02),
                    o_m.animate.become(ort_cizgi(n)), sayac_m.animate.become(sayac(n))]
            if n == 100:
                anim.append(FadeOut(yollar))
            self.play(*anim, run_time=sure)
            onceki = n
        self.play(Create(ref), FadeIn(ref_y), run_time=0.6)
        self.anlat("500 koşunun ortası, Sayfa 6'da modelle bulunan değerin hemen yanında. Modele hiç bakılmadı.",
                   bekle=4.0, renk=turuncu)
        self.anlat("Bedeli: yığındaki her kare, bir koşunun sonuna kadar beklemenin ürünü.", bekle=3.4)


class Bolum07a(Bolum07):
    parca = "a"


class Bolum07b(Kisa3B):
    """Klip b: değer yüzeyi; her adım bastığı noktayı hedefe doğru bir tutam çeker."""
    no = 7
    baslik = "Zamansal fark: adım adım düzeltme"
    phi, theta = 62 * DEGREES, -108 * DEGREES

    def govde(self):
        d = hesap()
        g, sup, x = d["goruntu"], d["sup"], d["secim"]
        self.set_camera_orientation(phi=self.phi, theta=self.theta, zoom=0.82, frame_center=[0, 0.3, 0.9])
        zem = taban()
        yz = yuzey(g[0])
        eks = VGroup(
            yuz(yazi("açı hatası  →", 26, dim), self.phi, self.theta).move_to(p3(0, -sim.iz_w - 0.55, z=0)),
            yuz(yazi("hız  →", 26, dim), self.phi, self.theta).move_to(p3(sim.iz_e + 0.12, 0, z=0)),
            yuz(yazi("yükseklik: V", 26, sari), self.phi, self.theta).move_to(p3(-sim.iz_e - 0.1, sim.iz_w, z=2.9)))
        hedef = Dot3D(p3(0, 0, z=0.02), radius=0.07, color=sari, resolution=(6, 6))
        self.play(FadeIn(zem), FadeIn(eks), FadeIn(hedef), run_time=0.7)
        self.play(FadeIn(yz), run_time=0.8)
        self.anlat("Değer tablosu yüzey olarak: yerde açı hatası ve hız, yükseklik V. Başta her yer 0, yüzey dümdüz.",
                   bekle=3.4)

        # bölüm 920'ye kadar hızlı ileri
        self.anlat("Kol bölüm bölüm koşuyor. Her adımda bastığı yer biraz aşağı çekiliyor.", bekle=0)
        for b in (30, 100, 250, 500, 920):
            self.play(Transform(yz, yuzey(g[b])), run_time=0.6)
        self.wait(0.3)

        # bir bölüm: 30 adım, bastığı yerler
        v0 = d["yol_v"]
        izler = VGroup(*[Dot3D(p3(y["e"], y["w"], sim.iz_ara(v0, y["e"], y["w"])) + np.array([0, 0, 0.06]),
                               radius=0.045, color=mavi, resolution=(5, 5)) for y in d["yol"]])
        self.anlat("Bir bölüm: kol 30 adım atar. Mavi noktalar bastığı yerler; her biri bir düzeltme alır.", bekle=0)
        self.play(LaggedStart(*[FadeIn(n) for n in izler], lag_ratio=0.15), run_time=2.4)
        self.wait(0.4)

        # tek çekiş, yakından
        s_v, hedef_v, yeni_v = x["eski"], x["R"] + gama * x["v2"], x["yeni"]
        ust = np.array([0, 0, 0.06])
        ps = p3(*sim.iz_merkez(*x["k"]), s_v) + ust
        ph = p3(*sim.iz_merkez(*x["k"]), hedef_v) + ust
        ps2 = p3(*sim.iz_merkez(*x["k2"]), x["v2"]) + ust
        self.play(FadeOut(izler[1:]), FadeOut(eks), FadeOut(hedef), run_time=0.3)
        self.move_camera(zoom=1.3, frame_center=ps + np.array([-1.2, 0.2, -0.5]),
                         added_anims=[Transform(yz, yuzey(v0, opak=0.5))], run_time=1.3)
        n_s = Dot3D(ps, radius=0.09, color=turuncu, resolution=(8, 8))
        n_s2 = Dot3D(ps2, radius=0.09, color=mavi, resolution=(8, 8))
        ok = Line(ps, ps2, color=yesil, stroke_width=4)
        n_h = Dot3D(ph, radius=0.09, color=sari, resolution=(8, 8))
        cek = DashedLine(ps, ph, color=sari, stroke_width=3, dash_length=0.05)
        lej = VGroup(
            VGroup(Dot(color=turuncu, radius=0.07), yazi("turuncu: tablonun eski tahmini V(s)", 17, turuncu)),
            VGroup(Dot(color=mavi, radius=0.07), yazi("mavi: kolun gerçekten vardığı s′, yüksekliği V(s′)", 17, mavi)),
            VGroup(Dot(color=sari, radius=0.07), yazi("sarı: hedef, R + γ V(s′)", 17, sari)))
        for satir in lej:
            satir.arrange(RIGHT, buff=0.15)
        lej.arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([0, 0, 0]).to_edge(LEFT, buff=0.4).set_y(2.35)
        for satir in lej:
            satir.add_to_back(BackgroundRectangle(satir, color=zemin_rengi, fill_opacity=0.85, buff=0.06))
        lej.set_z_index(20)
        self.play(FadeOut(izler[0]), FadeIn(n_s), run_time=0.4)
        self.play(FadeIn(self.sabit(lej[0])), run_time=0.3)
        self.anlat("Bölümün ilk adımı. Turuncu nokta: kolun durduğu karede tablonun eski tahmini.", bekle=2.3)
        self.play(Create(ok), FadeIn(n_s2), FadeIn(self.sabit(lej[1])), run_time=0.8)
        self.anlat("Kol torku uyguladı, yeni duruma vardı, ödül geldi. Bunları ölçtük; model hesaplamadı.", bekle=2.7)
        self.play(Create(cek), FadeIn(n_h), FadeIn(self.sabit(lej[2])), run_time=0.8)
        self.anlat("Hedef: bir adımlık gerçek ödül artı varılan yerin tahmini. Eski tahmin hedeften yüksekte kaldı.",
                   bekle=3.0, renk=sari)
        v_yeni = [s_[:] for s_ in v0]
        v_yeni[x["k"][0]][x["k"][1]] = yeni_v
        self.play(n_s.animate.move_to(p3(*sim.iz_merkez(*x["k"]), yeni_v) + ust), Transform(yz, yuzey(v_yeni, opak=0.5)),
                  run_time=1.2)
        self.anlat("Nokta hedefe doğru farkın yalnız onda biri kadar çekildi (α = 0,1). Koşunun sonu beklenmedi.",
                   bekle=3.6, renk=turuncu)

        # uzaktan: yüzey yerine oturuyor
        self.play(FadeOut(VGroup(n_s, n_s2, ok, n_h, cek)), FadeOut(lej), run_time=0.4)
        self.move_camera(zoom=0.82, frame_center=[0, 0.3, 0.9], added_anims=[Transform(yz, yuzey(v_yeni))],
                         run_time=1.2)
        self.play(FadeIn(eks), FadeIn(hedef), run_time=0.3)
        self.anlat("Binlerce adım, binlerce küçük çekiş. Yüzey yavaş yavaş biçimini buluyor.", bekle=0)
        self.begin_ambient_camera_rotation(rate=0.07)
        for b in (1000, 1500, 2000, 3000, 5000):
            self.play(Transform(yz, yuzey(g[b])), run_time=0.65)
        tel = ag(sup)
        self.play(Create(tel), run_time=1.2)
        self.anlat("Turuncu ağ: Sayfa 6'da modelle hesaplanan yüzey. Öğrenilen yüzey ona oturdu, model kullanılmadan.",
                   bekle=3.8, renk=turuncu)
        self.stop_ambient_camera_rotation()


if __name__ == "__main__":
    d = hesap()
    o = d["ort"]
    print("sup ornek", round(d["sup"][ornek[0]][ornek[1]], 4), "e0 w0", round(d["e0"], 4), round(d["w0"], 4))
    print("ilk3 G", [round(g, 3) for g in d["G"][:3]])
    print("ort n", {n: round(o[n - 1], 4) for n in (1, 2, 3, 5, 10, 20, 40, 50, 100, 200, 250, 500)})
    print("sd", round(d["sd"], 4), "min", round(min(d["G"]), 3), "max", round(max(d["G"]), 3),
          "buyuk", round(d["buyuk"], 4), "gurultusuz", round(d["gurultusuz"], 4))
    print("td fark", {b: round(v, 4) for b, v in d["td_fark"].items()}, "hic ziyaret", d["hic"])
    print("td ornek son", round(d["v"][ornek[0]][ornek[1]], 4), "ziyaret", d["ornek_ziyaret"])
    print("secim", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in d["secim"].items()})
    print("ornek iz ilk", [(b, round(v, 3)) for b, v in d["ornek_iz"][:5]])

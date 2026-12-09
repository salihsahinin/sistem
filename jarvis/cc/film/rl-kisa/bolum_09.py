"""Sayfa 9: fonksiyon yaklaşımı. Klip a: tablo neden yetmez, genelleme. Klip b: doğrusal yaklaşım, tümsekler, yarı gradyan TD.

Kılavuz v2 (2026-12-02): klipler görsel tasvirdir; sayı zinciri sayfadaki adım adım çizimlerde.
Klip a (ThreeDScene): yan yana iki yüzey, solda tablo, sağda 20 ağırlıklı fonksiyon. Tek güncellemenin ayak izi
(tabloda tek nokta, fonksiyonda çevresiyle birlikte), sonra aynı deneyimle ikisinin dolması.
Klip b (ThreeDScene): 20 tümsek, ağırlıklarla toplanıp yüzey olur; öğrenme boyunca yüzey 6a ağına oturur;
kötü özellikle (yalnız açı hatası) oturmaz.
Deneyim akışı td_degerlendir ile aynı (tohum 7): iki öğrenici aynı adımları yaşar.
"""
import math

from stil import *

import sim
from bolum_05 import gama, isi
from bolum_07 import ag as tel_ag, en_kotu_v, kx, ky, kz, p3, taban, yuz

alfa = 0.1
n_e, n_w, gen_kat = 5, 4, 0.5      # tümsek ızgarası 5 × 4, σ = komşu merkez aralığının yarısı
lin_bolum = 5000
kayit = (10, 30, 50, 100, 200, 300, 500, 1000, 2000, 3000, 5000)
secim_b = 72             # kol kare (14, 8)'e ilk kez bu bölümde uğradı (7b devam, Çizim 7b-2)
ornek = (14, 8)
iz_esik = 0.1            # ayak izi: değişimi en büyük değişimin en az onda biri olan kareler


def ozellik(n1=n_e, n2=n_w, kat=gen_kat):
    m, gen = sim.tumsek_merkez(n1, n2)
    gen = (None if gen[0] is None else gen[0] * kat, None if gen[1] is None else gen[1] * kat)
    return m, gen, sim.tumsek_ozellik(m, gen)


def hesap():
    pol = sim.tek_politika(14, 7)
    sup = sim.iz_degerlendir(pol, gama, 40)[40]
    v_t, g_t, dokum = sim.td_degerlendir(pol, gama, alfa, lin_bolum, kayit=kayit, izle=[ornek])
    merkez, gen, phi = ozellik()
    an = {}

    def gozcu(b, x, a):
        if b == secim_b and "x" not in an and sim.iz_kare(x["e"], x["w"]) == ornek:
            an["x"], an["a"] = x, a[:]
    w_l, g_l = sim.lin_td(pol, gama, alfa, lin_bolum, phi, kayit=kayit, gozcu=gozcu)
    kareler = [(i, j) for i in range(sim.iz_sut) for j in range(sim.iz_sat)]
    lin_iz = {b: sim.lin_izgara(g_l[b], phi) for b in g_l}
    t_fark = {b: sim.ort_mutlak_fark(g_t[b], sup) for b in g_t}
    l_fark = {b: sim.ort_mutlak_fark(lin_iz[b], sup) for b in lin_iz}
    hic = {b: sum(1 for i, j in kareler if g_t[b][i][j] == 0.0) for b in g_t}
    # 7b'deki adım: tabloda ve doğrusal öğrenicide
    t_secim = [x for x in dokum if x["k"] == ornek and x["b"] == secim_b][0]
    x, a0 = an["x"], an["a"]
    f = x["f"]
    a1 = [a + alfa * x["fark"] * fk for a, fk in zip(a0, f)]
    yeni_v = sum(a * fk for a, fk in zip(a1, f))
    # ayak izi: kare c'deki değişim = alfa fark φ(s)·φ(c)
    K = lambda c: sum(p * q for p, q in zip(f, phi(*sim.iz_merkez(*c))))
    kss = sum(p * p for p in f)
    oran = {c: K(c) / kss for c in kareler}
    ayak = sum(1 for c in kareler if abs(oran[c]) >= iz_esik)
    # kötü özellik: yalnız açı hatası (hız ekseninde sabit), 5 tümsek
    _, _, phi_k = ozellik(n_e, 1)
    w_k, g_k = sim.lin_td(pol, gama, alfa, lin_bolum, phi_k, kayit=kayit)
    k_iz = sim.lin_izgara(w_k, phi_k)
    # en iyi uyum (en küçük kareler) sınırı: bu özelliklerle 6a yüzeyine en çok ne kadar yaklaşılabilir
    np_ = np
    y = np_.array([sup[i][j] for i, j in kareler])
    uyum = {}
    for ad, ph in (("iyi", phi), ("kotu", phi_k)):
        X = np_.array([ph(*sim.iz_merkez(i, j)) for i, j in kareler])
        ww = np_.linalg.lstsq(X, y, rcond=None)[0]
        uyum[ad] = float(np_.mean(np_.abs(X @ ww - y)))
    return {"pol": pol, "sup": sup, "g_t": g_t, "t_fark": t_fark, "hic": hic, "merkez": merkez, "gen": gen,
            "phi": phi, "g_l": g_l, "lin_iz": lin_iz, "l_fark": l_fark, "w_l": w_l, "t_secim": t_secim, "x": x,
            "a0": a0, "a1": a1, "yeni_v": yeni_v, "oran": oran, "ayak": ayak, "phi_k": phi_k, "w_k": w_k,
            "k_iz": k_iz, "k_fark": sim.ort_mutlak_fark(k_iz, sup), "uyum": uyum}


def renkli(s, z_den_v, opak=0.95):
    """Yüzey parçalarını yüksekliğe karşılık gelen değerin rengine boyar (Sayfa 6 renkleri)."""
    for parca in s:
        parca.set_fill(isi(z_den_v(parca.get_center()[2]), en_kotu_v), opacity=opak)
    return s


# ---------- klip a: yan yana iki yüzey ----------
KX, KY, KZ = 5.0, 0.78, 1.55
OX = 3.0


def q3(e, w, v, ox):
    return np.array([ox + KX * e, KY * w, KZ * (1 + v / -en_kotu_v)])


def zv(z):
    return (z / KZ - 1) * -en_kotu_v


def yzy(fonk, ox, opak=0.95, coz=(20, 15)):
    u0, u1 = sim.iz_merkez(0, 0)[0], sim.iz_merkez(sim.iz_sut - 1, 0)[0]
    w0, w1 = sim.iz_merkez(0, 0)[1], sim.iz_merkez(0, sim.iz_sat - 1)[1]
    s = Surface(lambda a, b: q3(a, b, fonk(a, b), ox), u_range=[u0, u1], v_range=[w0, w1], resolution=coz,
                stroke_width=0.3, stroke_color="#0C1014", fill_opacity=opak, checkerboard_colors=False)
    return renkli(s, zv, opak)


def tablo_f(v):
    return lambda a, b: sim.iz_ara(v, a, b)


def tel(v, ox, renk=turuncu):
    g = VGroup()
    for j in range(0, sim.iz_sat):
        g.add(VMobject(stroke_color=renk, stroke_width=1.3).set_points_as_corners(
            [q3(*sim.iz_merkez(i, j), v[i][j], ox) for i in range(sim.iz_sut)]))
    for i in range(0, sim.iz_sut):
        g.add(VMobject(stroke_color=renk, stroke_width=1.3).set_points_as_corners(
            [q3(*sim.iz_merkez(i, j), v[i][j], ox) for j in range(sim.iz_sat)]))
    return g


def zemin(ox):
    return Polygon(q3(-sim.iz_e, -sim.iz_w, en_kotu_v, ox), q3(sim.iz_e, -sim.iz_w, en_kotu_v, ox),
                   q3(sim.iz_e, sim.iz_w, en_kotu_v, ox), q3(-sim.iz_e, sim.iz_w, en_kotu_v, ox),
                   stroke_width=1.2, stroke_color=cizgi, fill_opacity=0)


class Bolum09a(Kisa3B):
    """Klip a: tek güncellemenin ayak izi; aynı deneyimle tablo ve fonksiyon."""
    no = 9
    baslik = "Tablo neden yetmez: genelleme"
    phi_k, theta_k = 62 * DEGREES, -90 * DEGREES

    def govde(self):
        d = hesap()
        phi = d["phi"]
        self.set_camera_orientation(phi=self.phi_k, theta=self.theta_k, zoom=0.95, frame_center=[0, 0.25, 0.75])
        sifir = [[0.0] * sim.iz_sat for _ in range(sim.iz_sut)]
        sol = yzy(tablo_f(sifir), -OX)
        sag = yzy(lambda a, b: 0.0, OX)
        zl, zr = zemin(-OX), zemin(OX)
        bas_l = yazi("tablo: kare başına bir sayı · 192 sayı", 19, ink, True).move_to([-3.3, 2.5, 0])
        bas_r = yazi("fonksiyon: 20 ağırlık", 19, ink, True).move_to([3.3, 2.5, 0])
        self.add_fixed_in_frame_mobjects(bas_l, bas_r)
        self.remove(bas_l, bas_r)
        self.play(FadeIn(zl), FadeIn(zr), FadeIn(sol), FadeIn(sag), FadeIn(bas_l), FadeIn(bas_r), run_time=0.9)
        self.anlat("İki öğrenici, aynı değer yüzeyi. Yerde açı hatası ve hız, yükseklik V. Başta ikisi de dümdüz.",
                   bekle=3.2)

        # tek güncellemenin ayak izi (derinlik büyütülmüş)
        es, ws = d["x"]["e"], d["x"]["w"]
        derin = 0.55
        nl = Dot3D(q3(es, ws, 0.0, -OX) + OUT * 0.05, radius=0.07, color=turuncu, resolution=(8, 8))
        nr = Dot3D(q3(es, ws, 0.0, OX) + OUT * 0.05, radius=0.07, color=turuncu, resolution=(8, 8))
        self.play(FadeIn(nl), FadeIn(nr), run_time=0.4)
        self.anlat("Kol bir adım attı, turuncu noktadaki durum için bir düzeltme geldi: bu nokta aşağı çekilmeli.",
                   bekle=3.0)
        tek = [r[:] for r in sifir]
        tek[ornek[0]][ornek[1]] = -derin
        f = d["x"]["f"]
        kss = sum(p * p for p in f)
        cek = lambda a, b: -derin * sum(p * q for p, q in zip(f, phi(a, b))) / kss
        self.play(Transform(sol, yzy(tablo_f(tek), -OX)), nl.animate.move_to(q3(es, ws, tablo_f(tek)(es, ws), -OX) + OUT * 0.05),
                  run_time=1.2)
        self.anlat("Tabloda yalnız o kare iner. Komşu kareler hiçbir şey öğrenmez.", bekle=2.6, renk=kirmizi)
        self.play(Transform(sag, yzy(cek, OX)), nr.animate.move_to(q3(es, ws, cek(es, ws), OX) + OUT * 0.05),
                  run_time=1.2)
        self.anlat("Fonksiyonda ağırlıklar değişir; noktayla birlikte çevresi de iner. Buna genelleme denir.",
                   bekle=3.2, renk=turuncu)
        not_ = yazi("çekiş derinliği görünsün diye büyütüldü", 14, dim).move_to([0, 2.05, 0])
        self.add_fixed_in_frame_mobjects(not_)
        self.wait(1.2)
        self.remove(not_)

        # aynı deneyimle dolma
        self.play(FadeOut(nl), FadeOut(nr), Transform(sol, yzy(tablo_f(sifir), -OX)), Transform(sag, yzy(lambda a, b: 0.0, OX)),
                  run_time=0.6)

        def pano(b):
            return VGroup(yazi("bölüm %d · %d adım" % (b, 30 * b), 18, ink, True).move_to([0, -2.25, 0]),
                          yazi("dokunulmamış kare: %d / 192 · 6a'dan ort. fark %s" % (d["hic"][b],
                                                                                     virgullu(d["t_fark"][b])),
                               16, kirmizi).move_to([-3.3, 2.05, 0]),
                          yazi("6a'dan ort. fark %s" % virgullu(d["l_fark"][b]), 16, turuncu).move_to([3.3, 2.05, 0]))

        p = pano(10)
        self.add_fixed_in_frame_mobjects(p)
        self.remove(p)
        self.anlat("Şimdi ikisine aynı deneyimi verelim: aynı kol, aynı adımlar.", bekle=0)
        for k, b in enumerate((10, 30, 100, 300)):
            yeni_p = pano(b)
            self.add_fixed_in_frame_mobjects(yeni_p)
            self.remove(yeni_p)
            lf = d["phi"]
            wl = d["g_l"][b]
            self.play(Transform(sol, yzy(tablo_f(d["g_t"][b]), -OX)),
                      Transform(sag, yzy(lambda a, c, wl=wl: sim.lin_deger(wl, lf, a, c), OX)),
                      FadeOut(p) if k else FadeIn(yeni_p), FadeIn(yeni_p) if k else Wait(0.01), run_time=0.9)
            p = yeni_p
            self.wait(0.9)
        self.anlat("Tabloda kol uğramadığı kare 0'da kalır: sivri tepeler. Fonksiyon boşlukları komşulardan doldurur.",
                   bekle=3.4)
        t1, t2 = tel(d["sup"], -OX), tel(d["sup"], OX)
        self.play(Create(t1), Create(t2), run_time=1.0)
        self.anlat("Turuncu ağ: 6a'da modelle hesaplanan yüzey. 9000 adımda sağdaki ona yaklaştı, soldaki daha uzak.",
                   bekle=3.6, renk=turuncu)
        self.anlat("Tek eklemde tablo sonunda yetişir. İki eklemde aynı ızgara 36 864 kare olur; tablo yetişemez.",
                   bekle=3.6)


# ---------- klip b: tümsekler ve ağırlıklar ----------
class Bolum09b(Kisa3B):
    """Klip b: 20 tümsek ağırlıklarla toplanıp yüzey olur; öğrenme; kötü özellik."""
    no = 9
    baslik = "Doğrusal yaklaşım: tümsekler ve ağırlıklar"
    phi_k, theta_k = 62 * DEGREES, -108 * DEGREES

    def govde(self):
        d = hesap()
        phi, merkez = d["phi"], d["merkez"]
        se, sw = d["gen"]
        self.set_camera_orientation(phi=self.phi_k, theta=self.theta_k, zoom=0.82, frame_center=[0, 0.3, 0.9])
        zem = taban()
        eks = VGroup(
            yuz(yazi("açı hatası  →", 26, dim), self.phi_k, self.theta_k).move_to(p3(0, -sim.iz_w - 0.55, z=0)),
            yuz(yazi("hız  →", 26, dim), self.phi_k, self.theta_k).move_to(p3(sim.iz_e + 0.12, 0, z=0)))
        self.play(FadeIn(zem), FadeIn(eks), run_time=0.6)
        noktalar = VGroup(*[Dot3D(p3(a, b, z=0.02), radius=0.05, color=mavi, resolution=(6, 6)) for a, b in merkez])
        self.play(LaggedStart(*[FadeIn(n) for n in noktalar], lag_ratio=0.05), run_time=1.0)
        self.anlat("Durum düzlemine 20 nokta serdik: açı hatası yönünde 5, hız yönünde 4.", bekle=2.6)

        yuk = 1.3

        def tumsek(k, olcek=1.0, renk=mavi, opak=0.55):
            a, b = merkez[k]
            e0, e1 = max(-sim.iz_e, a - 2.5 * se), min(sim.iz_e, a + 2.5 * se)
            w0, w1 = max(-sim.iz_w, b - 2.5 * sw), min(sim.iz_w, b + 2.5 * sw)
            return Surface(lambda u, v: p3(u, v, z=0.02 + yuk * olcek * math.exp(
                -((u - a) ** 2 / (2 * se * se) + (v - b) ** 2 / (2 * sw * sw)))),
                u_range=[e0, e1], v_range=[w0, w1], resolution=(10, 8), fill_color=renk, fill_opacity=opak,
                stroke_width=0.3, stroke_color="#0C1014", checkerboard_colors=False)

        k0 = 13
        bir = tumsek(k0, renk=mavi, opak=0.8)
        self.play(FadeIn(bir), run_time=0.8)
        self.anlat("Her noktaya bir tümsek: durum o noktaya yakınsa 1'e yakın, uzaksa 0. Bu sayı bir özelliktir.",
                   bekle=3.4, renk=mavi)
        hepsi = VGroup(*[tumsek(k) for k in range(len(merkez)) if k != k0])
        self.play(FadeIn(hepsi), run_time=1.0)
        self.anlat("20 tümsek düzlemi örter. Her durum, 20 özellik sayısından oluşan bir liste olur: φ(s).", bekle=3.2)

        # ağırlıklarla toplam: öğrenilmiş ağırlıklar
        w_son = d["g_l"][lin_bolum]
        tumsekler = VGroup(bir, *hepsi)
        self.play(FadeOut(tumsekler), run_time=0.6)
        sira = [k0] + [k for k in range(len(merkez)) if k != k0]

        def agirlik_nokta(w):
            return VGroup(*[Dot3D(p3(merkez[k][0], merkez[k][1], max(en_kotu_v, w[k])), radius=0.06, color=sari,
                                  resolution=(6, 6)) for k in range(len(merkez))])

        def lin_yuzey(w, opak=0.9):
            s = Surface(lambda u, v: p3(u, v, sim.lin_deger(w, phi, u, v)),
                        u_range=[sim.iz_merkez(0, 0)[0], sim.iz_merkez(sim.iz_sut - 1, 0)[0]],
                        v_range=[sim.iz_merkez(0, 0)[1], sim.iz_merkez(0, sim.iz_sat - 1)[1]], resolution=(22, 16),
                        stroke_width=0.4, stroke_color="#0C1014", fill_opacity=opak, checkerboard_colors=False)
            return renkli(s, lambda z: (z / kz - 1) * -en_kotu_v, opak)

        sifir = [0.0] * len(merkez)
        yz = lin_yuzey(sifir)
        an = agirlik_nokta(sifir)
        self.play(FadeIn(yz), FadeIn(an), run_time=0.8)
        self.anlat("Her tümseği bir ağırlıkla çarpıp topla: yüzey bu. V̂(s) = w · φ(s). Ağırlıklar 0 iken dümdüz.",
                   bekle=3.4, renk=sari)
        self.anlat("Sarı noktalar 20 ağırlık; yükseklikleri ağırlığın değeri. Öğrenme yalnız bu 20 sayıyı oynatır.",
                   bekle=0)
        for b in (10, 30, 100, 300, 1000, lin_bolum):
            w = d["g_l"][b]
            self.play(Transform(yz, lin_yuzey(w)), Transform(an, agirlik_nokta(w)), run_time=0.7)
        self.wait(1.2)
        t_ag = tel_ag(d["sup"])
        self.play(Create(t_ag), run_time=1.0)
        self.anlat("Turuncu ağ: 6a'nın modelle bulduğu yüzey. 20 ağırlıklı yüzey ona oturdu; tabloda 192 sayı vardı.",
                   bekle=3.6, renk=turuncu)

        # kötü özellik
        phi_k = d["phi_k"]

        def kotu_yuzey(w, opak=0.9):
            s = Surface(lambda u, v: p3(u, v, sim.lin_deger(w, phi_k, u, v)),
                        u_range=[sim.iz_merkez(0, 0)[0], sim.iz_merkez(sim.iz_sut - 1, 0)[0]],
                        v_range=[sim.iz_merkez(0, 0)[1], sim.iz_merkez(0, sim.iz_sat - 1)[1]], resolution=(22, 16),
                        stroke_width=0.4, stroke_color="#0C1014", fill_opacity=opak, checkerboard_colors=False)
            return renkli(s, lambda z: (z / kz - 1) * -en_kotu_v, opak)

        self.play(FadeOut(an), Transform(yz, kotu_yuzey(d["w_k"])), run_time=1.2)
        self.anlat("Kötü özellik: tümsekler yalnız açı hatasına baksın, hızı görmesin. Yüzey hız yönünde düz kalır.",
                   bekle=3.4, renk=kirmizi)
        self.anlat("Ağa oturmaz. Özellikleri elle seçmek gerekir; yanlış seçim öğrenmeyi bozar.", bekle=3.2,
                   renk=kirmizi)


if __name__ == "__main__":
    d = hesap()
    print("t_fark", {b: round(v, 3) for b, v in d["t_fark"].items()})
    print("l_fark", {b: round(v, 3) for b, v in d["l_fark"].items()})
    print("hic", d["hic"])
    print("ayak", d["ayak"], "kotu fark", round(d["k_fark"], 3), "uyum", {k: round(v, 4) for k, v in d["uyum"].items()})
    print("t_secim", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in d["t_secim"].items()})
    x = d["x"]
    print("x", {k: round(v, 4) for k, v in x.items() if isinstance(v, float)})
    f = x["f"]
    top = sorted(range(len(f)), key=lambda k: -f[k])[:6]
    for k in top:
        print(" ozellik", k, [round(c, 3) for c in d["merkez"][k]], "phi", round(f[k], 4), "w", round(d["a0"][k], 4),
              "->", round(d["a1"][k], 4), "dw", round(d["a1"][k] - d["a0"][k], 4))
    print("sum phi", round(sum(f), 4), "sum phi2", round(sum(p * p for p in f), 4), "yeni v", round(d["yeni_v"], 4))
    print("v(s) yeniden", round(sum(a * b for a, b in zip(d["a0"], f)), 4), "v2", round(x["v2"], 4))
    print("gen", d["gen"], "merkez", [(round(a, 3), round(b, 3)) for a, b in d["merkez"]])
    print("w son", [round(v, 3) for v in d["w_l"]])
    print("oran ornek komsu", {c: round(d["oran"][c], 3) for c in [(14, 8), (13, 8), (15, 8), (14, 7), (14, 9), (12, 8), (13, 7)]})

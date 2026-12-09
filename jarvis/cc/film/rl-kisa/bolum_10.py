"""Sayfa 10: sinir ağıyla Q (deep Q-network). Klip a: ağın çizdiği Q yüzeyi eğitimle biçim bulur.
Klip b: neden kararsız; deneyim tekrarı ve hedef ağ.

Kılavuz v2 (2026-12-02): klipler görsel tasvirdir; sayı zinciri sayfadaki adım adım çizimlerde.
Uzun eğitimler veri_10_uret.py ile bir kez koşar ve veri_10.json'a yazılır; burası yalnız okur ve kısa hesaplar yapar.
Klip a (ThreeDScene): max Q yüzeyi eğitim boyunca; 8b tablosunun tel ağıyla karşılaştırma; yüzeyin politika rengi.
Klip b (iki boyut): bir yığının durum düzlemindeki yeri (ardışık ve bellekten); kaçan hedef; öğrenme eğrileri.
"""
import json
import os
import random

from stil import *

import sim
from bolum_05 import Duzlem, gama, isi
from bolum_07 import en_kotu_v, kz, p3, taban, yuz

burasi = os.path.dirname(os.path.abspath(__file__))
ornek_s = (0.3262, 0.9308)       # 7b'deki durum (kare 14, 8), dört basamağa yuvarlanmış
kovalama_oran = 0.01             # çizim 10a-1 ve kovalama: tek örnekle düz gradyan adımı, öğrenme oranı
kovalama_n = 12
yigin = 32


def veri():
    with open(os.path.join(burasi, "veri_10.json"), encoding="utf-8") as f:
        return json.load(f)


def ag_yukle(d):
    a = sim.Ag(tuple(d["katman"]), 0)
    a.W = [np.array(w) for w in d["W"]]
    a.b = [np.array(b) for b in d["b"]]
    return a


def tek_ornek_adim(ag, hedef, s, a, R, s2, oran):
    """Tek geçiş için kayıp ½ (y − Q(s, a))² ve bir düz gradyan adımı. Dönen ayrıntı sözlüğü."""
    q, ara = ag.ileri(np.array([sim.ag_giris(*s)]), sakla=True)
    q2h = hedef.ileri(np.array([sim.ag_giris(*s2)]))[0]
    y = R + gama * q2h.max()
    dq = np.zeros_like(q)
    dq[0, a] = q[0, a] - y
    dW, db = ag.gradyan(ara, dq)
    norm = float(np.sqrt(sum((g * g).sum() for g in dW + db)))
    ag.sgd(dW, db, oran)
    return {"q": [float(x) for x in q[0]], "q2h": [float(x) for x in q2h], "y": float(y), "fark": float(y - q[0, a]),
            "kayip": float(0.5 * (y - q[0, a]) ** 2), "norm": norm}


def hesap():
    d = veri()
    sonuc = {"v": d}
    ag250 = ag_yukle({"katman": d["katman"], **d["agirlik250"]})
    # tek güncelleme: 7b durumundan, ağın açgözlü torku, gürültülü adım (tohum 21)
    s = ornek_s
    q0 = sim.ag_q(ag250, *s)
    sira = sorted(range(5), key=lambda k: abs(sim.tork_secenek[k]))
    a = sira[0]
    for k in sira:
        if q0[k] > q0[a] + 1e-12:
            a = k
    r = random.Random(21)
    s2 = sim.tek_adim_gurultu(s[0], s[1], sim.tork_secenek[a], r)
    R = sim.tek_odul(s2[0])
    komsu = sim.iz_merkez(13, 8)
    uzak = sim.iz_merkez(2, 3)
    once = {"s": list(sim.ag_q(ag250, *s)), "s2": list(sim.ag_q(ag250, *s2)), "komsu": list(sim.ag_q(ag250, *komsu)),
            "uzak": list(sim.ag_q(ag250, *uzak))}
    ag1 = ag250.kopya()
    hedef = ag250.kopya()
    ayr = tek_ornek_adim(ag1, hedef, s, a, R, s2, kovalama_oran)
    sonra = {"s": list(sim.ag_q(ag1, *s)), "s2": list(sim.ag_q(ag1, *s2)), "komsu": list(sim.ag_q(ag1, *komsu)),
             "uzak": list(sim.ag_q(ag1, *uzak))}
    y_sonra_cevrimici = R + gama * max(sonra["s2"])
    # kaç kare Q(·, a) değişimi, s'deki değişimin en az onda biri
    deg_s = sonra["s"][a] - once["s"][a]
    g0, g1 = sim.ag_izgara(ag250), sim.ag_izgara(ag1)
    ayak = sum(1 for i in range(sim.iz_sut) for j in range(sim.iz_sat)
               if abs(g1[i][j][a] - g0[i][j][a]) >= 0.1 * abs(deg_s))
    sonuc["tek"] = {"s": s, "a": a, "m": sim.tork_secenek[a], "s2": s2, "R": R, "ayr": ayr, "once": once, "sonra": sonra,
                    "y1": y_sonra_cevrimici, "ayak": ayak, "komsu": komsu, "uzak": uzak}
    # kovalama: aynı geçişte tekrar tekrar adım; hedef çevrimiçi ağdan ve dondurulmuş ağdan
    kov = {}
    for ad in ("cevrimici", "donuk"):
        ag_k = ag250.kopya()
        donuk = ag250.kopya()
        iz = []
        for n in range(kovalama_n + 1):
            q = sim.ag_q(ag_k, *s)[a]
            h = donuk if ad == "donuk" else ag_k
            y = R + gama * max(sim.ag_q(h, *s2))
            iz.append((float(q), float(y)))
            if n < kovalama_n:
                tek_ornek_adim(ag_k, h, s, a, R, s2, kovalama_oran)
        kov[ad] = iz
    sonuc["kov"] = kov
    # bir gizli birimin hesabı (çizim 10a-2): s girişi, birinci katmanın 0. birimi ve en etkin birimi
    x = np.array(sim.ag_giris(*s))
    z1 = x @ ag250.W[0] + ag250.b[0]
    h1 = np.maximum(z1, 0)
    k_pos = int(np.argmax(z1))
    k_neg = int(np.argmin(z1))
    sonuc["birim"] = {"x": x.tolist(), "pos": {"k": k_pos, "w": ag250.W[0][:, k_pos].tolist(), "b": float(ag250.b[0][k_pos]),
                                               "z": float(z1[k_pos])},
                      "neg": {"k": k_neg, "w": ag250.W[0][:, k_neg].tolist(), "b": float(ag250.b[0][k_neg]),
                              "z": float(z1[k_neg])}, "etkin": int((h1 > 0).sum())}
    # yığınlar: son ağla 2000 adımlık deneyim, son 32 ardışık geçiş ve bellekten rastgele 32
    son = ag_yukle({"katman": d["katman"], **d["agirlik"]})
    p = sim.ag_politika(son)
    r = random.Random(5)
    bellek = []
    for b in range(70):
        e, w = sim.rastgele_durum(r)
        for _ in range(30):
            m = p(e, w) if r.random() >= 0.1 else r.choice(sim.tork_secenek)
            e2, w2 = sim.tek_adim_gurultu(e, w, m, r)
            bellek.append((e, w))
            e, w = e2, w2
    g = np.random.RandomState(8)
    sonuc["ardisik"] = bellek[-yigin:]
    sonuc["rastgele"] = [bellek[k] for k in g.randint(0, len(bellek), size=yigin)]
    sonuc["bellek"] = bellek
    # 8b tablosu: max Q ve politika (karşılaştırma)
    q8, _, _ = sim.q_ogren(gama, 0.1, 0.1, 20000)
    sonuc["q8"] = q8
    sonuc["param"] = d["parametre"]
    return sonuc


def ozet(d, duzen, alan):
    """Bir düzenin beş tohumunda, kayıt bölümlerinde alan ortalaması, en küçüğü, en büyüğü."""
    v = d["duzen"][duzen]
    out = {}
    for b in d["kayit"]:
        xs = [v[t][str(b)][alan] for t in v]
        out[b] = (sum(xs) / len(xs), min(xs), max(xs))
    return out


def maxq(qq):
    return [[max(qq[i][j]) for j in range(sim.iz_sat)] for i in range(sim.iz_sut)]


def yuzey_iz(v, renk_f=None, opak=0.92):
    """Kare merkezi değerlerinden yüzey (bolum_07.yuzey gibi); renk_f(e, w) verilirse yüz rengi ondan."""
    u0, u1 = sim.iz_merkez(0, 0)[0], sim.iz_merkez(sim.iz_sut - 1, 0)[0]
    w0, w1 = sim.iz_merkez(0, 0)[1], sim.iz_merkez(0, sim.iz_sat - 1)[1]
    s = Surface(lambda a, b: p3(a, b, max(en_kotu_v * 1.05, min(0.25, sim.iz_ara(v, a, b)))), u_range=[u0, u1],
                v_range=[w0, w1], resolution=(sim.iz_sut - 1, sim.iz_sat - 1), stroke_width=0.4,
                stroke_color="#0C1014", fill_opacity=opak, checkerboard_colors=False)
    for parca in s:
        c = parca.get_center()
        if renk_f is None:
            parca.set_fill(isi(min(0.0, (c[2] / kz - 1) * -en_kotu_v), en_kotu_v), opacity=opak)
        else:
            parca.set_fill(renk_f(c[0] / 8.0, c[1] / 1.2), opacity=opak)
    return s


def tel(v, renk=turuncu, kalin=1.6):
    g = VGroup()
    for j in range(sim.iz_sat):
        g.add(VMobject(stroke_color=renk, stroke_width=kalin).set_points_as_corners(
            [p3(*sim.iz_merkez(i, j), v[i][j]) for i in range(sim.iz_sut)]))
    for i in range(sim.iz_sut):
        g.add(VMobject(stroke_color=renk, stroke_width=kalin).set_points_as_corners(
            [p3(*sim.iz_merkez(i, j), v[i][j]) for j in range(sim.iz_sat)]))
    return g


class Bolum10a(Kisa3B):
    """Klip a: ağın max Q yüzeyi eğitimle biçim bulur; 8b tablosuyla karşılaştırma; politika rengi."""
    no = 10
    baslik = "Sinir ağıyla Q"
    phi_k, theta_k = 62 * DEGREES, -108 * DEGREES

    def govde(self):
        d = hesap()
        v = d["v"]
        film = v["film"]
        self.set_camera_orientation(phi=self.phi_k, theta=self.theta_k, zoom=0.82, frame_center=[0, 0.3, 0.9])
        zem = taban()
        eks = VGroup(
            yuz(yazi("açı hatası  →", 26, dim), self.phi_k, self.theta_k).move_to(p3(0, -sim.iz_w - 0.55, z=0)),
            yuz(yazi("hız  →", 26, dim), self.phi_k, self.theta_k).move_to(p3(sim.iz_e + 0.12, 0, z=0)))
        yk = self.sabit(yazi("yükseklik: beş Q'nun en büyüğü", 19, sari).move_to([-4.3, 2.4, 0]))
        self.play(FadeIn(zem), FadeIn(eks), FadeIn(yk), run_time=0.6)
        self.anlat("Tablo yerine bir sinir ağı: durumu (açı hatası, hız) alır, beş torkun her biri için bir Q verir.",
                   bekle=3.6)
        yz = yuzey_iz(maxq(film["0"]))
        self.play(FadeIn(yz), run_time=0.8)
        self.anlat("Yüzeyin yüksekliği: her durumda beş Q'nun en büyüğü. Başta ağırlıklar rastgele; yüzey anlamsız.",
                   bekle=3.6)

        def pano(b):
            n = 30 * b
            ns = ("%d %03d" % (n // 1000, n % 1000)) if n >= 10000 else str(n)
            return yazi("bölüm %d · %s adım" % (b, ns), 20, ink, True).move_to([4.2, 2.4, 0])

        p = self.sabit(pano(0))
        self.play(FadeIn(p), run_time=0.3)
        self.anlat("Her adımda kayıp hesaplanır, ağırlıklar biraz itilir. Yüzeyin tamamı birlikte biçim değiştirir.",
                   bekle=0)
        for b in (25, 50, 100, 250, 500, 1000, 2000, 3000):
            yeni = self.sabit(pano(b))
            self.add(yeni)
            self.remove(p)
            p = yeni
            self.play(Transform(yz, yuzey_iz(maxq(film[str(b)]))), run_time=0.75)
            self.wait(0.25)
        self.wait(0.8)
        t8 = tel(maxq(d["q8"]))
        self.play(Create(t8), run_time=1.1)
        self.anlat("Turuncu ağ: 8b'deki Q tablosunun en büyük değerleri, 20 000 bölümde. Ağın yüzeyi 3000 bölümde ona yakın.",
                   bekle=3.8, renk=turuncu)
        son = film[str(v["bolum"])]
        sira = sorted(range(5), key=lambda k: abs(sim.tork_secenek[k]))

        def pol_renk(e, w):
            i, j = sim.iz_kare(e, w)
            q = son[i][j]
            en = sira[0]
            for k in sira:
                if q[k] > q[en] + 1e-12:
                    en = k
            m = sim.tork_secenek[en]
            taban_r = ManimColor("#1B232C")
            return interpolate_color(taban_r, ManimColor(yesil if m >= 0 else kirmizi), 0.25 + 0.75 * abs(m) / 8)

        self.play(FadeOut(t8), Transform(yz, yuzey_iz(maxq(son), renk_f=pol_renk)), run_time=1.0)
        self.begin_ambient_camera_rotation(rate=0.06)
        self.anlat("Şimdi renk: en büyük Q'yu veren tork. Yeşil artı tork, kırmızı eksi; bu, ağın politikası.",
                   bekle=3.6, renk=yesil)
        self.anlat("Ağ, tablo gibi kare kare değil; komşu durumlar aynı ağırlıkları paylaşır, birlikte öğrenir.", bekle=3.4)
        self.stop_ambient_camera_rotation()


class Bolum10b(Kisa):
    """Klip b: yığının durum düzlemindeki yeri; kaçan hedef; öğrenme eğrileri."""
    no = 10
    baslik = "Kararsızlık ve iki çare"

    def govde(self):
        d = hesap()
        v = d["v"]
        # --- bölüm 1: ardışık yığın ve bellekten yığın ---
        da = Duzlem(-6.2, -1.25, 0.3, 0.27)
        db = Duzlem(1.6, -1.25, 0.3, 0.27)
        zem_a = VGroup(*[da.kare(i, j, "#1B232C") for i in range(sim.iz_sut) for j in range(sim.iz_sat)])
        zem_b = VGroup(*[db.kare(i, j, "#1B232C") for i in range(sim.iz_sut) for j in range(sim.iz_sat)])
        ta, tb = da.etiket("son 32 adım, sırayla", 15), db.etiket("bellekten rastgele 32 adım", 15)
        self.play(FadeIn(zem_a), FadeIn(zem_b), FadeIn(da.eksen()), FadeIn(db.eksen()), run_time=0.6)
        bellek = VGroup(*[Dot(db.nokta(e, w), radius=0.025, color=dim, fill_opacity=0.5) for e, w in d["bellek"]])
        ard = d["ardisik"]
        kes = len(ard) - 30          # bellek bölüm bölüm (30 adım) dolduğu için son 30 adım tek bölüm
        yol = VGroup(VMobject(stroke_color=mavi, stroke_width=2.5).set_points_as_corners([da.nokta(e, w) for e, w in ard[:kes]]),
                     VMobject(stroke_color=mavi, stroke_width=2.5).set_points_as_corners([da.nokta(e, w) for e, w in ard[kes:]]))
        nok_a = VGroup(*[Dot(da.nokta(e, w), radius=0.05, color=mavi) for e, w in d["ardisik"]])
        self.play(FadeIn(ta), Create(yol), LaggedStart(*[FadeIn(n) for n in nok_a], lag_ratio=0.05), run_time=1.6)
        self.anlat("Ağ her adımda bir yığın örnekle eğitilir. Solda: son 32 adım. Hepsi bir iki yolun üstünde, yan yana.",
                   bekle=3.2)
        self.anlat("Ağ art arda hep aynı köşeyi görür; o köşeye uyarken öbür köşeleri bozar.", bekle=2.6, renk=kirmizi)
        nok_b = VGroup(*[Dot(db.nokta(e, w), radius=0.05, color=mavi) for e, w in d["rastgele"]])
        self.play(FadeIn(tb), FadeIn(bellek), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(n, scale=1.5) for n in nok_b], lag_ratio=0.04), run_time=1.2)
        self.anlat("Deneyim tekrarı: geçişler bir bellekte birikir (gri), yığın oradan rastgele çekilir. Düzlemin her yeri.",
                   bekle=3.6, renk=turuncu)
        self.clear_board()

        # --- bölüm 2: kaçan hedef ---
        kov = d["kov"]
        n = len(kov["cevrimici"]) - 1
        tum = [x for ad in kov for qy in kov[ad] for x in qy]
        lo, hi = min(tum) - 0.02, max(tum) + 0.02
        x0, x1 = -5.6, 5.6
        y0, y1 = -1.9, 2.2

        def X(k):
            return x0 + (x1 - x0) * k / n

        def Y(val):
            return y0 + (y1 - y0) * (val - lo) / (hi - lo)

        eksen = VGroup(Line([x0, y0, 0], [x1, y0, 0], color=cizgi, stroke_width=1.5),
                       Line([x0, y0, 0], [x0, y1, 0], color=cizgi, stroke_width=1.5),
                       yazi("aynı örnek üzerinde gradyan adımı  →", 15, dim).move_to([0, y0 - 0.3, 0]),
                       yazi("değer", 15, dim).rotate(PI / 2).move_to([x0 - 0.95, (y0 + y1) / 2, 0]))
        for k in range(0, n + 1, 4):
            eksen.add(yazi(str(k), 13, dim).move_to([X(k), y0 - 0.15, 0]))
        eksen[2].move_to([0, y0 - 0.45, 0])
        for t in np.arange(math.ceil(lo * 10) / 10, hi, 0.1):
            eksen.add(yazi(virgullu(t, 1), 13, dim).move_to([x0 - 0.45, Y(t), 0]))
        self.play(FadeIn(eksen), run_time=0.5)

        def egri(ad, k, renk, kalin=3.5, kesik=False):
            pts = [[X(i), Y(kov[ad][i][k]), 0] for i in range(n + 1)]
            m = VMobject(stroke_color=renk, stroke_width=kalin).set_points_as_corners(pts)
            return DashedVMobject(m, num_dashes=40) if kesik else m

        q_on, y_on = egri("cevrimici", 0, turuncu), egri("cevrimici", 1, sari, 3, True)
        lj = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.4, color=turuncu, stroke_width=4), yazi("Q(s, a): ağın tahmini", 16, turuncu)).arrange(RIGHT, buff=0.12),
                    VGroup(DashedLine(ORIGIN, RIGHT * 0.4, color=sari, stroke_width=3, dash_length=0.06), yazi("hedef y = R + γ max Q(s′)", 16, sari)).arrange(RIGHT, buff=0.12)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.4, 2.45, 0])
        self.play(FadeIn(lj), run_time=0.3)
        self.anlat("Tek bir geçiş, aynı örnekle adım adım eğitim. Hedef, güncellenen ağın kendisinden hesaplanırsa:",
                   bekle=0)
        self.play(Create(q_on), Create(y_on), run_time=2.4)
        self.anlat("Q hedefe doğru iner, ama hedef de iner: s′, s'ye komşu, aynı ağırlıkları paylaşır. Hedef kaçar.",
                   bekle=3.2, renk=kirmizi)
        q_d, y_d = egri("donuk", 0, mavi), egri("donuk", 1, mavi, 2.5, True)
        lj2 = VGroup(Line(ORIGIN, RIGHT * 0.4, color=mavi, stroke_width=4), yazi("hedef ağ: hedef dondurulur", 16, mavi)).arrange(RIGHT, buff=0.12).next_to(lj, DOWN, aligned_edge=LEFT, buff=0.1)
        self.play(FadeIn(lj2), Create(q_d), Create(y_d), run_time=2.0)
        self.anlat("Hedef ağ: y, ara ara kopyalanan dondurulmuş bir ağdan okunur. Hedef durur, Q ona varır.",
                   bekle=3.2, renk=mavi)
        self.clear_board()

        # --- bölüm 3: öğrenme eğrileri ---
        kay = v["kayit"]
        bmax = v["bolum"]
        gx0, gx1, gy0, gy1 = -5.2, 5.4, -1.9, 2.0
        alt, ust = 100, 192

        def GX(b):
            return gx0 + (gx1 - gx0) * b / bmax

        def GY(a):
            return gy0 + (gy1 - gy0) * (max(alt, a) - alt) / (ust - alt)

        ek = VGroup(Line([gx0, gy0, 0], [gx1, gy0, 0], color=cizgi, stroke_width=1.5),
                    Line([gx0, gy0, 0], [gx0, gy1, 0], color=cizgi, stroke_width=1.5),
                    yazi("bölüm  →", 15, dim).move_to([0, gy0 - 0.55, 0]),
                    yazi("6b ile aynı tork (192 kareden; 100'ün altı kenara kırpıldı)", 15, dim).move_to(
                        [gx0 + 2.6, gy1 + 0.25, 0]))
        for b in (0, 1000, 2000, 3000):
            ek.add(yazi(str(b), 13, dim).move_to([GX(b), gy0 - 0.22, 0]))
        for a in (100, 125, 150, 175, 192):
            ek.add(yazi(str(a), 13, dim).move_to([gx0 - 0.3, GY(a), 0]))
        self.play(FadeIn(ek), run_time=0.5)

        def tohum_egri(duzen, t, renk, kalin, opak):
            pts = [[GX(b), GY(v["duzen"][duzen][t][str(b)]["a6"]), 0] for b in kay]
            return VMobject(stroke_color=renk, stroke_width=kalin, stroke_opacity=opak).set_points_as_corners(pts)

        def ort_egri(duzen, renk):
            o = ozet(v, duzen, "a6")
            return VMobject(stroke_color=renk, stroke_width=5).set_points_as_corners([[GX(b), GY(o[b][0]), 0] for b in kay])

        hic = VGroup(*[tohum_egri("hicbiri", t, kirmizi, 1.4, 0.45) for t in v["duzen"]["hicbiri"]])
        iki = VGroup(*[tohum_egri("ikisi", t, yesil, 1.4, 0.45) for t in v["duzen"]["ikisi"]])
        oh, oi = ort_egri("hicbiri", kirmizi), ort_egri("ikisi", yesil)
        lj3 = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.4, color=kirmizi, stroke_width=5), yazi("çaresiz: ardışık yığın, hedef ağ yok", 16, kirmizi)).arrange(RIGHT, buff=0.12),
                     VGroup(Line(ORIGIN, RIGHT * 0.4, color=yesil, stroke_width=5), yazi("iki çare: deneyim tekrarı + hedef ağ", 16, yesil)).arrange(RIGHT, buff=0.12)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.9, -1.1, 0])
        self.play(FadeIn(lj3[0]), Create(hic), Create(oh), run_time=1.6)
        self.anlat("Beş tohumla eğitim, ince çizgiler tek koşu, kalın çizgi ortalama. Kırmızı: çaresiz eğitim.", bekle=3.0)
        self.play(FadeIn(lj3[1]), Create(iki), Create(oi), run_time=1.6)
        o_h, o_i = ozet(v, "hicbiri", "a6")[bmax][0], ozet(v, "ikisi", "a6")[bmax][0]
        self.anlat("Yeşil: iki çareyle. Başta daha yavaş; sonda ortalama %s kareye karşı %s kare." % (
            virgullu(o_i, 0), virgullu(o_h, 0)), bekle=3.4, renk=yesil)
        self.anlat("Bu küçük problemde fark büyük değil; ama çareli eğri daha düzgün, koşular birbirine daha yakın.",
                   bekle=3.0)

    def clear_board(self):
        """Alt bant dışındaki her şeyi siler."""
        kalan = [m for m in self.mobjects if m is not self._alt and not (isinstance(m, Text) and m.font_size < 14)]
        damga = [m for m in self.mobjects if isinstance(m, Text) and "film" in getattr(m, "original_text", m.text)]
        ust = [m for m in self.mobjects if isinstance(m, Text) and "sayfa" in getattr(m, "original_text", m.text)]
        sil = [m for m in kalan if m not in damga and m not in ust]
        if sil:
            self.play(*[FadeOut(m) for m in sil], run_time=0.4)


if __name__ == "__main__":
    d = hesap()
    v = d["v"]
    t = d["tek"]
    print("param", d["param"], "tek a", t["a"], "m", t["m"], "s2", [round(x, 4) for x in t["s2"]], "R", round(t["R"], 4))
    print("ayr", {k: (round(x, 4) if isinstance(x, float) else [round(y, 4) for y in x]) for k, x in t["ayr"].items()})
    for k in ("s", "s2", "komsu", "uzak"):
        print(k, "once", [round(x, 4) for x in t["once"][k]], "sonra", [round(x, 4) for x in t["sonra"][k]])
    print("y1 (cevrimici, adim sonrasi)", round(t["y1"], 4), "ayak", t["ayak"], "komsu", t["komsu"], "uzak", t["uzak"])
    for ad, iz in d["kov"].items():
        print("kov", ad, [(k, round(iz[k][0], 4), round(iz[k][1], 4)) for k in (0, 1, 2, 5, 10, 20, 40, 60)])
    print("birim", d["birim"])
    for duz in v["duzen"]:
        for alan in ("a6", "a8", "getiri", "fark8"):
            o = ozet(v, duz, alan)
            print(duz, alan, {b: tuple(round(x, 3) for x in o[b]) for b in (100, 250, 500, 1000, 2000, 3000)})
    print("ana tohum son", {k: v["duzen"]["ikisi"][str(v["ana_tohum"])][str(v["bolum"])][k] for k in ("a6", "a8", "getiri", "fark8")})

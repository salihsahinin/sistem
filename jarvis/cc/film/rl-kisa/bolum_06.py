"""Sayfa 6: dinamik programlama. Klip a: iteratif politika değerlendirme. Klip b: politika iyileştirme."""
import json
import os

from stil import *

import sim
from bolum_05 import Duzlem, gama, isi, tex

supurme = 40
ornek = (14, 8)                                   # 5b'de seçilen kare
bas = (sim.hedef_aci[0] - sim.baslangic[0], 0.0)  # her zamanki başlangıç: açı 1 = 10 derece, hız sıfır


def hesap():
    """İki klibin bütün sayıları (tek yerde; sayfa metni de buradan okur)."""
    pol = sim.tek_politika(14, 7)
    h = sim.iz_degerlendir(pol, gama, supurme)
    n = sim.iz_sut * sim.iz_sat
    kareler = [(i, j) for i in range(sim.iz_sut) for j in range(sim.iz_sat)]
    degisim = [0.0] + [max(abs(h[k][i][j] - h[k - 1][i][j]) for i, j in kareler) for k in range(1, supurme + 1)]
    gercek = [[sim.tek_getiri(pol, *sim.iz_merkez(i, j), gama) for j in range(sim.iz_sat)] for i in range(sim.iz_sut)]
    sapma = [abs(h[supurme][i][j] - gercek[i][j]) for i, j in kareler]
    tablo = sim.iz_acgozlu(h[supurme], gama)
    yeni = sim.iz_politika(tablo)
    eski_g, yeni_g = sim.tek_getiri(pol, bas[0], bas[1], gama), sim.tek_getiri(yeni, bas[0], bas[1], gama)
    iyi = sum(1 for i, j in kareler
              if sim.tek_getiri(yeni, *sim.iz_merkez(i, j), gama) > gercek[i][j] + 1e-9)
    return {"pol": pol, "h": h, "degisim": degisim, "gercek": gercek, "ort_sapma": sum(sapma) / n,
            "en_sapma": max(sapma), "tablo": tablo, "yeni": yeni, "eski_g": eski_g, "yeni_g": yeni_g,
            "iyi": iyi, "n": n, "uc": sum(1 for i, j in kareler if abs(tablo[i][j]) == sim.tork_siniri)}


class Bolum06(Kisa):
    no = 6
    baslik = "Dinamik programlama"
    parca = "a"

    def govde(self):
        d = hesap()
        if self.parca == "a":
            self.klip_a(d)
        else:
            self.klip_b(d)

    # ---------- klip a: iteratif politika değerlendirme ----------
    def klip_a(self, d):
        h = d["h"]
        en_kotu = min(min(s) for s in h[supurme])
        dz = Duzlem(-6.2, -1.95, 0.38, 0.35)
        i0, j0 = ornek
        xs = 3.55

        harita = dz.deger_haritasi(h[0], en_kotu)
        eksen, etiket = dz.eksen(), dz.etiket("1. eklemin durum düzlemi · politika: dengeli")
        cerceve = dz.cerceve(i0, j0, turuncu)

        def pano(k):
            return VGroup(
                yazi("süpürme: %d" % k, 34, turuncu, True),
                yazi("en büyük değişim: %s" % virgullu(d["degisim"][k], 4), 20, ink),
                yazi("çerçeveli karenin değeri: %s" % virgullu(h[k][i0][j0]), 20, sari),
            ).arrange(DOWN, buff=0.2).move_to([xs, 1.55, 0])

        pano_m = pano(0)
        renkler = VGroup(
            VGroup(Square(0.2, stroke_width=0, fill_color=sari, fill_opacity=1), yazi("parlak: değer 0 (en yüksek)", 16, dim)).arrange(
                RIGHT, buff=0.12),
            VGroup(Square(0.2, stroke_width=1, stroke_color=cizgi, fill_color=isi(en_kotu, en_kotu), fill_opacity=1),
                   yazi("koyu: değer %s" % virgullu(en_kotu), 16, dim)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([xs, -1.9, 0])
        kural = MathTex(r"V(s)", r"\leftarrow", r"R", r"+", r"\gamma\,", r"V(s')", font_size=42, color=ink)
        kural[0].set_color(turuncu)
        kural[2].set_color(sari)
        kural[5].set_color(mavi)
        kural.move_to([xs, -0.35, 0])
        kural_y = yazi("her kare için, bir kez", 18, dim).next_to(kural, DOWN, buff=0.18)

        def git(k, sure):
            harita.become(dz.deger_haritasi(h[k], en_kotu))
            pano_m.become(pano(k))
            self.wait(sure)

        self.play(FadeIn(harita), FadeIn(eksen), FadeIn(etiket), FadeIn(pano_m), FadeIn(renkler), run_time=0.8)
        self.anlat("Aynı düzlem, aynı politika. Bu kez koşu yok: bütün değerleri sıfırdan başlatıyoruz.", bekle=4.0)
        self.play(Write(kural), FadeIn(kural_y), Create(cerceve), run_time=1.0)
        self.anlat("Bir süpürme: her kareye Bellman denklemini bir kez uygula. Varılan yerin değerini eldeki haritadan oku.",
                   bekle=4.8)
        self.anlat("Birinci süpürme: her kare yalnız tek adımın ödülünü görür.", bekle=0)
        git(1, 2.8)
        self.anlat("Her süpürmede bir adım daha uzağın bilgisi eklenir. Hedeften uzak kareler koyulaşır.", bekle=0)
        for k in range(2, 7):
            git(k, 0.75)
        self.anlat("Değişim her süpürmede küçülür; harita oturur.", bekle=0)
        for k in range(7, supurme + 1):
            git(k, 0.13)
        self.wait(1.0)
        self.anlat("%d süpürmede oturdu. Hiçbir kareden sonuna kadar koşmadık: öbür karelerin değeri yetti." % supurme,
                   bekle=4.6, renk=turuncu)
        self.anlat("Izgara bir yaklaşımdır: koşuyla bulunan değerden ortalama %s, en çok %s sapıyor."
                   % (virgullu(d["ort_sapma"]), virgullu(d["en_sapma"])), bekle=4.6)

    # ---------- klip b: politika iyileştirme ----------
    def klip_b(self, d):
        v = d["h"][supurme]
        en_kotu = min(min(s) for s in v)
        pol, tablo = d["pol"], d["tablo"]
        da = Duzlem(-6.15, -1.3, 0.3, 0.27)
        db = Duzlem(1.6, -1.3, 0.3, 0.27)

        eski_h = da.politika_haritasi(lambda i, j: pol(*sim.iz_merkez(i, j)))
        deger_h = db.deger_haritasi(v, en_kotu)
        yeni_h = db.politika_haritasi(lambda i, j: tablo[i][j])
        ea, eb = da.eksen(), db.eksen()
        ta, tb = da.etiket("eski politika: dengeli", 15), db.etiket("dengelinin değer haritası (6a)", 15)
        tb_yeni = yazi("yeni politika: açgözlü seçim", 17, turuncu, True).move_to(tb[2])
        orta = -0.05
        gosterge = VGroup(
            VGroup(Square(0.2, stroke_width=0, fill_color=yesil, fill_opacity=0.9), yazi("ileri it", 16, yesil)).arrange(
                RIGHT, buff=0.12),
            VGroup(Square(0.2, stroke_width=0, fill_color=kirmizi, fill_opacity=0.9), yazi("geri it", 16, kirmizi)).arrange(
                RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([orta, 1.35, 0])

        self.play(FadeIn(eski_h), FadeIn(ea), FadeIn(ta), FadeIn(deger_h), FadeIn(eb), FadeIn(tb), FadeIn(gosterge),
                  run_time=0.8)
        self.anlat("Solda dengeli politika. Sağda onun 6a'da oturan değer haritası.", bekle=3.4)

        # bir karede beş tork seçeneği
        i0, j0 = 13, 6
        e, w = sim.iz_merkez(i0, j0)
        cerceve = db.cerceve(i0, j0, turuncu)
        yelpaze, q = VGroup(), {}
        for m in sim.tork_secenek:
            e2, w2 = sim.tek_adim(e, w, m)
            q[m] = sim.tek_odul(e2) + gama * sim.iz_ara(v, e2, w2)
            renk = yesil if m > 0 else (kirmizi if m < 0 else ink)
            p, s = db.merkez(i0, j0), db.nokta(e2, w2)
            parca = VGroup(Dot(s, radius=0.06, color=renk))
            if np.linalg.norm(s - p) > 0.1:
                parca.add(Line(p, s, color=renk, stroke_width=3))
            yelpaze.add(parca)
        sec = tablo[i0][j0]
        assert abs(q[sec] - max(q.values())) < 1e-9
        e2, w2 = sim.tek_adim(e, w, sec)
        halka = Circle(radius=0.15, color=turuncu, stroke_width=3).move_to(db.nokta(e2, w2))
        liste = VGroup(yazi("tork → ödül + γ·değer", 15, dim))
        for m in sim.tork_secenek:
            liste.add(yazi("%s → %s" % (virgullu(m, 0, m != 0), virgullu(q[m])), 17, turuncu if m == sec else ink,
                           m == sec))
        liste.arrange(DOWN, buff=0.09).move_to([orta, -0.1, 0])
        self.play(Create(cerceve), LaggedStart(*[FadeIn(y) for y in yelpaze], lag_ratio=0.15), run_time=1.2)
        self.anlat("Bir karede beş tork seçeneğini deneyelim. Her biri kolu başka bir duruma götürür.", bekle=4.0)
        self.play(FadeIn(liste), Create(halka), run_time=0.6)
        self.anlat("Ödül + gama çarpı varılan değer hangisinde en yüksekse onu seç: burada tork %s. Buna açgözlü seçim denir."
                   % virgullu(sec, 0, True), bekle=5.0)

        self.anlat("Aynı seçimi her karede yap: yeni bir politika haritası çıkar.", bekle=0)
        self.play(FadeOut(yelpaze), FadeOut(halka), FadeOut(cerceve), FadeOut(liste), run_time=0.4)
        self.play(Transform(deger_h, yeni_h), Transform(tb[2], tb_yeni), run_time=1.6)
        self.wait(1.4)
        self.anlat("Yeni haritada %d karenin %d tanesinde tork en uçta: sınıra kadar tam it, sonra tam frenle."
                   % (d["n"], d["uc"]), bekle=4.4)

        eg, yg = d["eski_g"], d["yeni_g"]
        sonuc = VGroup(
            yazi("aynı başlangıç", 16, dim), yazi("(hata %s; hız 0)" % virgullu(bas[0]), 16, dim),
            yazi("eski getiri: %s" % virgullu(eg), 19, ink, True),
            yazi("yeni getiri: %s" % virgullu(yg), 19, turuncu, True),
        ).arrange(DOWN, buff=0.1).move_to([orta, -0.15, 0])
        self.play(FadeIn(sonuc), run_time=0.5)
        if round(yg, 2) > round(eg, 2):
            hukum = "Yeni politika daha yüksek getiri topluyor."
        elif round(yg, 2) < round(eg, 2):
            hukum = "Yeni politika burada daha düşük getiri topluyor: iyileşme çıkmadı."
        else:
            hukum = "İki politikanın getirisi burada aynı: iyileşme çıkmadı."
        self.anlat("Aynı başlangıçtan getiri: eski %s, yeni %s. %s" % (virgullu(eg), virgullu(yg), hukum), bekle=4.6)
        self.anlat("Değerlendir, iyileştir, yeniden değerlendir. Bu döngünün adı: politika iterasyonu.", bekle=4.2,
                   renk=turuncu)


class Bolum06a(Bolum06):
    parca = "a"


class Bolum06b(Bolum06):
    parca = "b"


if __name__ == "__main__":
    d = hesap()
    print(json.dumps({k: d[k] for k in ("ort_sapma", "en_sapma", "eski_g", "yeni_g", "iyi", "n", "uc")}, indent=1))
    print("degisim", [round(x, 4) for x in d["degisim"][1:8]], round(d["degisim"][supurme], 5))
    print("ornek kare", [round(d["h"][k][ornek[0]][ornek[1]], 3) for k in (1, 2, 5, 10, 40)],
          "kosuyla", round(d["gercek"][ornek[0]][ornek[1]], 3), "min", round(min(min(s) for s in d["h"][supurme]), 3))
    print("bas", bas, "izgara tahmini", round(sim.iz_ara(d["h"][supurme], *bas), 3))
    for m in sim.tork_secenek:
        e2, w2 = sim.tek_adim(*sim.iz_merkez(13, 6), m)
        print(m, round(sim.tek_odul(e2) + gama * sim.iz_ara(d["h"][supurme], e2, w2), 4), sim.iz_kare(e2, w2))

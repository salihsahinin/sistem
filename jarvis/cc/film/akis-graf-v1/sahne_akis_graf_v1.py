"""Akış grafı filmi v1 (Manim 0.20.1; deterministik).

Yöntem: herakles-film-factory (kaynak -> sahne -> MP4 -> makbuz).
Ekrandaki her sayı kaynak/akis-graf.snapshot-2026-11-20.json dosyasından
hesaplanır; sahne koduna elle sayı yazılmaz.
Koşum: manim -qm --fps 30 --disable_caching -o akis-graf-v1.mp4 sahne_akis_graf_v1.py AkisGrafV1
"""
import collections
import json
import os

from manim import *

KOK = os.path.dirname(os.path.abspath(__file__))
GRAF = json.load(open(os.path.join(KOK, "kaynak", "akis-graf.snapshot-2026-11-20.json"), encoding="utf-8"))
KUTUK = [json.loads(s) for s in open(os.path.join(KOK, "kaynak", "durum-olay.ilk-4-satir.jsonl"), encoding="utf-8")]
D = {d["id"]: d for d in GRAF["dugumler"]}
K = GRAF["kenarlar"]
TUR = collections.Counter(d["tur"] for d in GRAF["dugumler"])
KTUR = collections.Counter(e["tur"] for e in K)
DURUM = collections.Counter(d.get("durum") for d in GRAF["dugumler"] if d["tur"] != "seans")
ACIK_IS = sum(1 for d in GRAF["dugumler"] if d["tur"] == "is" and d.get("durum") == "acik")
SIRADA = sum(1 for d in GRAF["dugumler"] if d.get("sirada"))

BG = "#070A0F"
INK = "#E8E2D7"
DIM = "#9BA7B4"
CYAN = "#86D8FF"
GREEN = "#6EE7A8"
RED = "#FF6B6B"
AMBER = "#F5C86B"
SLAB = "#243447"
RENK = {"tamam": GREEN, "acik": AMBER, "bayat": RED, "islemde": CYAN, "tuketildi": DIM}


def yazi(s, boy=20, renk=INK, kalin=False):
    return Text(s, font="Consolas", font_size=boy, color=renk, weight=BOLD if kalin else NORMAL)


def kisalt(s, n):
    return s if len(s) <= n else s[: n - 1] + "…"


def is_kutu(no, etiket, renk, gen=3.4):
    kutu = RoundedRectangle(width=gen, height=0.9, corner_radius=0.1, stroke_color=renk, stroke_width=2.2)
    kutu.set_fill(SLAB, 0.9)
    ic = VGroup(yazi("#%s" % no, 18, renk, True), yazi(kisalt(etiket, 30), 13, INK)).arrange(DOWN, buff=0.08)
    ic.move_to(kutu)
    return VGroup(kutu, ic)


def ok(a, b, renk=DIM, kalinlik=2.5):
    return Arrow(a, b, buff=0.08, stroke_width=kalinlik, color=renk, max_tip_length_to_length_ratio=0.12)


class AkisGrafV1(Scene):
    def baslik(self, metin, eski=None):
        yeni = yazi(metin, 26, CYAN, True).to_edge(UP, buff=0.4)
        if eski is None:
            self.play(FadeIn(yeni), run_time=0.5)
        else:
            self.play(FadeOut(eski), FadeIn(yeni), run_time=0.5)
        return yeni

    def construct(self):
        self.camera.background_color = BG

        # ---------- I. Açılış ----------
        ad = yazi("AKIŞ GRAFI", 54, INK, True).shift(UP * 0.7)
        alt = yazi("iş nerede, sırada ne var: tek haritada", 22, DIM).next_to(ad, DOWN, buff=0.3)
        damga = yazi("kaynak: ortak/durum-olay.jsonl · görüntü tarihi %s" % GRAF["meta"]["tarih"], 14, "#778492")
        damga.to_edge(DOWN, buff=0.3)
        cizgi = Line([-5, 0, 0], [5, 0, 0], color=CYAN, stroke_width=3).next_to(alt, DOWN, buff=0.35)
        self.play(FadeIn(ad), run_time=0.6)
        self.play(FadeIn(alt), Create(cizgi), run_time=0.6)
        self.add(damga)
        self.wait(1.6)
        self.play(FadeOut(VGroup(ad, alt, cizgi)), run_time=0.5)

        # ---------- II. Doğruluk kaynağı: olay kütüğü ----------
        b = self.baslik("1 · Kaynak: olay kütüğü")
        satirlar = VGroup()
        for o in KUTUK:
            s = '{"olay":"%s","id":%s,"alan":"%s","is":"%s"}' % (o["olay"], o["id"], o["alan"], kisalt(o["is"], 26))
            satirlar.add(yazi(s, 16, INK))
        satirlar.arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(UP * 0.9)
        cerceve = SurroundingRectangle(satirlar, color=SLAB, buff=0.3, stroke_width=2).set_fill("#0B1016", 0.9)
        self.play(FadeIn(cerceve), run_time=0.3)
        for s in satirlar:
            self.play(FadeIn(s, shift=UP * 0.1), run_time=0.35)
        n1 = yazi("Her satır bir olaydır. Satır eklenir; silinmez, düzeltilmez.", 20, AMBER)
        n1.next_to(cerceve, DOWN, buff=0.45)
        self.play(Write(n1), run_time=0.9)
        self.wait(1.4)
        n2 = yazi("Olaylar sırayla katlanır  →  her işin güncel durumu çıkar", 20, CYAN)
        n2.next_to(n1, DOWN, buff=0.3)
        d1 = D["is:1"]
        dugum = is_kutu(1, d1["etiket"], RENK[d1["durum"]]).next_to(n2, DOWN, buff=0.4)
        self.play(FadeIn(n2), run_time=0.5)
        self.play(ReplacementTransform(satirlar[0].copy(), dugum), run_time=1.0)
        durum1 = yazi("durum: %s" % d1["durum"], 16, RENK[d1["durum"]]).next_to(dugum, RIGHT, buff=0.3)
        self.play(FadeIn(durum1), run_time=0.4)
        self.wait(1.6)
        self.play(FadeOut(VGroup(cerceve, satirlar, n1, n2, dugum, durum1)), run_time=0.5)

        # ---------- III. Üç düğüm türü ----------
        b = self.baslik("2 · Düğüm: üç tür", b)
        kutu = RoundedRectangle(width=2.6, height=1.1, corner_radius=0.1, stroke_color=AMBER, stroke_width=2.5).set_fill(SLAB, 0.9)
        alti = RegularPolygon(6, stroke_color=CYAN, stroke_width=2.5).set_fill(SLAB, 0.9).scale(0.8)
        sayfa = Rectangle(width=1.5, height=1.9, stroke_color=INK, stroke_width=2.5).set_fill(SLAB, 0.9)
        sekiller = VGroup(kutu, alti, sayfa).arrange(RIGHT, buff=2.0).shift(UP * 0.8)
        adlar = [("İŞ", "yapılacak tek parça", TUR["is"], AMBER),
                 ("HEDEF", "işlerin hizmet ettiği amaç", TUR["hedef"], CYAN),
                 ("SEANS", "bir çalışma oturumu", TUR["seans"], INK)]
        for sek, (a, acik, sayi, renk) in zip(sekiller, adlar):
            et = VGroup(yazi(a, 24, renk, True), yazi(acik, 15, DIM), yazi("%d adet" % sayi, 20, INK, True))
            et.arrange(DOWN, buff=0.14).next_to(sek, DOWN, buff=0.35)
            self.play(FadeIn(sek), run_time=0.4)
            self.play(FadeIn(et, shift=UP * 0.1), run_time=0.5)
            self.wait(0.9)
            sek.add(et)
        toplam = yazi("toplam %d düğüm" % GRAF["meta"]["dugum_sayisi"], 22, INK, True).to_edge(DOWN, buff=1.0)
        self.play(FadeIn(toplam), run_time=0.4)
        self.wait(1.5)
        self.play(FadeOut(VGroup(sekiller, toplam)), run_time=0.5)

        # ---------- IV. Beş kenar türü ----------
        b = self.baslik("3 · Kenar: beş tür", b)
        s1 = VGroup(Rectangle(width=1.2, height=1.5, stroke_color=INK, stroke_width=2.2).set_fill(SLAB, 0.9))
        s1.add(yazi("seans", 14, INK).move_to(s1))
        s2 = s1.copy()
        i1 = VGroup(RoundedRectangle(width=1.7, height=0.8, corner_radius=0.1, stroke_color=AMBER, stroke_width=2.2).set_fill(SLAB, 0.9))
        i1.add(yazi("iş A", 16, AMBER).move_to(i1))
        i2 = VGroup(RoundedRectangle(width=1.7, height=0.8, corner_radius=0.1, stroke_color=AMBER, stroke_width=2.2).set_fill(SLAB, 0.9))
        i2.add(yazi("iş B", 16, AMBER).move_to(i2))
        h1 = VGroup(RegularPolygon(6, stroke_color=CYAN, stroke_width=2.2).set_fill(SLAB, 0.9).scale(0.62))
        h1.add(yazi("hedef", 14, CYAN).move_to(h1))
        s1.move_to([-5.2, 1.6, 0]); s2.move_to([-5.2, -1.6, 0])
        i1.move_to([-2.2, 1.6, 0]); i2.move_to([-2.2, -1.6, 0]); h1.move_to([0.6, 1.6, 0])
        self.play(*[FadeIn(x) for x in (s1, s2, i1, i2, h1)], run_time=0.6)
        tanim = [
            ("acti", "açtı", "seans → iş: bu seans işi kayda açtı", INK, ok(s1.get_right(), i1.get_left(), INK)),
            ("bitirdi", "bitirdi", "seans → iş: bu seans işi bitirdi", GREEN, ok(s2.get_right(), i2.get_left(), GREEN)),
            ("hizmet", "hizmet", "iş → hedef: iş bu amaca yarar", CYAN, ok(i1.get_right(), h1.get_left(), CYAN)),
            ("girdi", "girdi", "iş → iş: A bitmeden B başlamaz", AMBER, ok(i1.get_bottom(), i2.get_top(), AMBER)),
            ("sonra", "sonra", "seans → seans: zaman sırası", DIM, ok(s1.get_bottom(), s2.get_top(), DIM)),
        ]
        liste = VGroup()
        for anahtar, adi, acik, renk, o in tanim:
            ust = VGroup(yazi(adi, 20, renk, True), yazi("%d kenar" % KTUR[anahtar], 18, INK, True)).arrange(RIGHT, buff=0.3)
            satir = VGroup(ust, yazi(acik, 15, DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            liste.add(satir)
        liste.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([4.3, 0.3, 0])
        for (anahtar, adi, acik, renk, o), satir in zip(tanim, liste):
            self.play(GrowArrow(o), FadeIn(satir, shift=LEFT * 0.15), run_time=0.7)
            self.wait(1.0)
            self.add(o)
        ktop = yazi("toplam %d kenar" % GRAF["meta"]["kenar_sayisi"], 20, INK, True).next_to(liste, DOWN, buff=0.35)
        self.play(FadeIn(ktop), run_time=0.4)
        self.wait(1.4)
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (b, damga)], run_time=0.5)

        # ---------- V. "Sırada" kuralı (gerçek örnek) ----------
        b = self.baslik("4 · Kural: hangi iş sırada?", b)
        kural = yazi("sırada  =  iş açık  ve  hiçbir girdisi açık değil", 21, INK, True).next_to(b, DOWN, buff=0.4)
        self.play(Write(kural), run_time=1.0)
        a22, a36, a21, a35 = D["is:22"], D["is:36"], D["is:21"], D["is:35"]
        sol_g = is_kutu(22, a22["etiket"], RENK[a22["durum"]]).move_to([-3.5, 0.6, 0])
        sol_i = is_kutu(36, a36["etiket"], RENK[a36["durum"]]).move_to([-3.5, -1.5, 0])
        sag_g = is_kutu(21, a21["etiket"], RENK[a21["durum"]]).move_to([3.5, 0.6, 0])
        sag_i = is_kutu(35, a35["etiket"], RENK[a35["durum"]]).move_to([3.5, -1.5, 0])
        o1 = ok(sol_g.get_bottom(), sol_i.get_top(), AMBER)
        o2 = ok(sag_g.get_bottom(), sag_i.get_top(), AMBER)
        self.play(FadeIn(sol_g), FadeIn(sol_i), GrowArrow(o1), run_time=0.8)
        e1 = yazi("girdi: %s" % a22["durum"], 16, RENK[a22["durum"]]).next_to(sol_g, UP, buff=0.12)
        self.play(FadeIn(e1), run_time=0.3)
        self.wait(0.6)
        r1 = yazi("SIRADA" if a36["sirada"] else "BEKLER", 22, GREEN if a36["sirada"] else RED, True).next_to(sol_i, DOWN, buff=0.2)
        self.play(Indicate(sol_i, color=GREEN, scale_factor=1.06), FadeIn(r1), run_time=0.9)
        self.wait(1.0)
        self.play(FadeIn(sag_g), FadeIn(sag_i), GrowArrow(o2), run_time=0.8)
        e2 = yazi("girdi: %s" % a21["durum"], 16, RENK[a21["durum"]]).next_to(sag_g, UP, buff=0.12)
        self.play(FadeIn(e2), run_time=0.3)
        self.wait(0.6)
        r2 = yazi("SIRADA" if a35["sirada"] else "BEKLER  ← #21", 22, GREEN if a35["sirada"] else RED, True).next_to(sag_i, DOWN, buff=0.2)
        self.play(Indicate(sag_i, color=RED, scale_factor=1.06), FadeIn(r2), run_time=0.9)
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (b, damga)], run_time=0.5)

        # ---------- VI. Gerçek graf ----------
        b = self.baslik("5 · Bugünkü graf: %d düğüm, %d kenar" % (GRAF["meta"]["dugum_sayisi"], GRAF["meta"]["kenar_sayisi"]), b)
        seanslar = sorted((d for d in GRAF["dugumler"] if d["tur"] == "seans"), key=lambda d: (d["ac_ts"], d["id"]))
        acan = {}
        for e in K:
            if e["tur"] == "acti" and e["h"] not in acan:
                acan[e["h"]] = e["k"]
        SATIR = 9
        gruplar = [(s["id"], [d["id"] for d in GRAF["dugumler"] if d["tur"] == "is" and acan.get(d["id"]) == s["id"]]) for s in seanslar]
        yetim = [d["id"] for d in GRAF["dugumler"] if d["tur"] == "is" and d["id"] not in acan]
        if yetim:
            gruplar.append((None, yetim))
        kolon = [max(1, -(-len(u) // SATIR)) for _, u in gruplar]
        ADIM, ARA = 0.3, 0.16
        gen = sum(kolon) * ADIM + (len(gruplar) - 1) * ARA
        x = -gen / 2
        yer = {}
        for (sid, uyeler), kn in zip(gruplar, kolon):
            if sid:
                yer[sid] = [x + (kn - 1) * ADIM / 2, 1.55, 0]
            for j, u in enumerate(uyeler):
                yer[u] = [x + (j // SATIR) * ADIM, 0.9 - (j % SATIR) * 0.36, 0]
            x += kn * ADIM + ARA
        hedefler = [d["id"] for d in GRAF["dugumler"] if d["tur"] == "hedef"]
        for j, h in enumerate(hedefler):
            yer[h] = [-gen / 2 + (j + 0.5) * gen / len(hedefler), 2.45, 0]
        nokta = {}
        for d in GRAF["dugumler"]:
            p = yer[d["id"]]
            if d["tur"] == "seans":
                m = Rectangle(width=0.16, height=0.22, stroke_color=INK, stroke_width=1.5).set_fill(SLAB, 1)
            elif d["tur"] == "hedef":
                m = RegularPolygon(6, stroke_color=RENK[d["durum"]], stroke_width=2).set_fill(SLAB, 1).scale(0.16)
            else:
                m = Dot(radius=0.085, color=RENK[d["durum"]])
            nokta[d["id"]] = m.move_to(p)
        KR = {"acti": ("#3A4656", 0.9), "bitirdi": (GREEN, 0.8), "hizmet": (CYAN, 0.9), "girdi": (AMBER, 2.2), "sonra": (INK, 1.6)}
        cizgiler = {t: VGroup() for t in KR}
        for e in K:
            r, w = KR[e["tur"]]
            cizgiler[e["tur"]].add(Line(yer[e["k"]], yer[e["h"]], color=r, stroke_width=w, stroke_opacity=0.75))
        self.play(LaggedStart(*[FadeIn(nokta[s["id"]]) for s in seanslar], lag_ratio=0.08), run_time=1.2)
        self.play(Create(cizgiler["sonra"]), run_time=0.8)
        acik1 = yazi("soldan sağa zaman: %d seans" % TUR["seans"], 18, INK).to_edge(DOWN, buff=1.25)
        self.play(FadeIn(acik1), run_time=0.3)
        self.wait(1.0)
        isler = [d["id"] for d in GRAF["dugumler"] if d["tur"] == "is"]
        self.play(Create(cizgiler["acti"]), LaggedStart(*[FadeIn(nokta[i]) for i in isler], lag_ratio=0.02), run_time=2.2)
        acik2 = yazi("her seansın altında açtığı işler: %d iş" % TUR["is"], 18, INK).move_to(acik1)
        self.play(FadeOut(acik1), FadeIn(acik2), run_time=0.4)
        self.wait(1.2)
        self.play(LaggedStart(*[FadeIn(nokta[h]) for h in hedefler], lag_ratio=0.1), Create(cizgiler["hizmet"]), run_time=1.4)
        acik3 = yazi("üstte hedefler: %d hedef, %d hizmet kenarı" % (TUR["hedef"], KTUR["hizmet"]), 18, CYAN).move_to(acik1)
        self.play(FadeOut(acik2), FadeIn(acik3), run_time=0.4)
        self.wait(1.2)
        self.play(Create(cizgiler["girdi"]), Create(cizgiler["bitirdi"]), run_time=1.2)
        gosterge = VGroup(
            VGroup(Dot(radius=0.09, color=GREEN), yazi("tamam %d" % DURUM["tamam"], 17, GREEN)).arrange(RIGHT, buff=0.12),
            VGroup(Dot(radius=0.09, color=AMBER), yazi("açık %d" % DURUM["acik"], 17, AMBER)).arrange(RIGHT, buff=0.12),
            VGroup(Dot(radius=0.09, color=RED), yazi("bayat %d" % DURUM["bayat"], 17, RED)).arrange(RIGHT, buff=0.12),
        ).arrange(RIGHT, buff=0.7).move_to(acik1)
        self.play(FadeOut(acik3), FadeIn(gosterge), run_time=0.4)
        self.wait(1.5)
        siradakiler = [nokta[d["id"]] for d in GRAF["dugumler"] if d.get("sirada")]
        halka = VGroup(*[Circle(radius=0.15, color=INK, stroke_width=2.5).move_to(m) for m in siradakiler])
        sn = yazi("sırada olan iş: %d" % SIRADA, 20, INK, True).next_to(gosterge, DOWN, buff=0.22)
        self.play(LaggedStart(*[Create(c) for c in halka], lag_ratio=0.05), FadeIn(sn), run_time=1.4)
        self.wait(2.6)
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (b, damga)], run_time=0.6)

        # ---------- VII. Çıktılar ve sınır ----------
        b = self.baslik("6 · Aynı graftan beş çıktı", b)
        cikti = [
            ("ortak/akis-graf.json", "ajan okur: tüm düğüm ve kenarlar"),
            ("durum oturum-basi", "ajan okur: seans başı kısa brif"),
            ("ortak/graf/akis-*.d2 · .svg", "Salih okur: çizim"),
            ("ortak/SALIH-OZET.md", "Salih okur: tek sayfa özet"),
            ("akis-graf-interaktif.html", "Salih okur: tıklanabilir graf"),
        ]
        tablo = VGroup()
        for a, c in cikti:
            tablo.add(VGroup(yazi(a, 19, CYAN, True), yazi(c, 16, DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.07))
        tablo.arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(UP * 0.45)
        for t in tablo:
            self.play(FadeIn(t, shift=RIGHT * 0.15), run_time=0.45)
            self.wait(0.5)
        sinir = yazi("Graf türetilmiş görünümdür. Doğruluk kaynağı olay kütüğüdür.", 20, AMBER, True)
        sinir.to_edge(DOWN, buff=1.15)
        kalan = yazi("Bilinmeyen kalır: %d açık işin hangisi önce? Kararı Salih verir." % ACIK_IS, 17, INK)
        kalan.next_to(sinir, DOWN, buff=0.2)
        self.play(Write(sinir), run_time=1.0)
        self.play(FadeIn(kalan), run_time=0.5)
        self.wait(3.0)

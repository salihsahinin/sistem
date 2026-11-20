"""Akış grafı filmi v2 (Manim; deterministik). Üslup: atölye (shoe-studio-baba-v1 gramerinden uyarlama).

Ekrandaki her sayı ve durum ..\\akis-graf-v1\\kaynak\\ altındaki veriden hesaplanır; koda elle sayı yazılmaz.
Koşum: manim -qm --fps 30 --disable_caching -o akis-graf-v2.mp4 sahne_akis_graf_v2.py AkisGrafV2
"""
import collections
import json
import os

from manim import *

KOK = os.path.dirname(os.path.abspath(__file__))
KAYNAK = os.path.join(KOK, "..", "akis-graf-v1", "kaynak")
GRAF = json.load(open(os.path.join(KAYNAK, "akis-graf.snapshot-2026-11-20.json"), encoding="utf-8"))
KUTUK = [json.loads(s) for s in open(os.path.join(KAYNAK, "durum-olay.ilk-4-satir.jsonl"), encoding="utf-8") if s.strip()]
D = {d["id"]: d for d in GRAF["dugumler"]}
K = GRAF["kenarlar"]
TUR = collections.Counter(d["tur"] for d in GRAF["dugumler"])
KTUR = collections.Counter(e["tur"] for e in K)
DURUM = collections.Counter(d.get("durum") for d in GRAF["dugumler"] if d["tur"] != "seans")
SIRADA = sum(1 for d in GRAF["dugumler"] if d.get("sirada"))

BG = "#0B0D10"
INK = "#E8E2D7"
AMBER = "#E7B86A"
GREEN = "#6EE7A8"
RED = "#FF6B6B"
CYAN = "#86D8FF"
SLATE = "#778492"
SKIN = "#E9D3B4"
PANEL = "#10161B"
SLAB = "#243447"
BELT = "#2A3540"
WOOD = "#4A3A2A"
RENK = {"tamam": GREEN, "acik": AMBER, "bayat": RED, "islemde": CYAN, "tuketildi": SLATE}
DURUM_AD = {"tamam": "tamam", "acik": "açık", "bayat": "bayat", "islemde": "işlemde"}
FONT = "Consolas"


def kisalt(s, n):
    return s if len(s) <= n else s[: n - 1] + "…"


def girdiler(no):
    return [e["k"] for e in K if e["tur"] == "girdi" and e["h"] == no]


class AkisGrafV2(Scene):
    # ---------------- yardımcılar ----------------
    def txt(self, s, size=16, color=INK, bold=False):
        return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL)

    def fit(self, mob, max_w):
        if mob.width > max_w:
            mob.scale(max_w / mob.width)
        return mob

    def panel(self, w, h, color=AMBER, fill=PANEL, opacity=0.98, sw=3):
        return RoundedRectangle(width=w, height=h, corner_radius=0.14, fill_color=fill, fill_opacity=opacity,
                                stroke_color=color, stroke_width=sw)

    def clamp(self, mob, xmax=6.3):
        if mob.get_right()[0] > xmax:
            mob.shift(LEFT * (mob.get_right()[0] - xmax))
        if mob.get_left()[0] < -xmax:
            mob.shift(RIGHT * (-xmax - mob.get_left()[0]))
        return mob

    def bubble(self, lines, width=5.6, color=INK, size=16):
        rows = VGroup(*[self.txt(l, size=size, color=color) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        self.fit(rows, width - 0.5)
        box = self.panel(rows.width + 0.5, rows.height + 0.42, color=color, opacity=0.96, sw=2)
        rows.move_to(box.get_center())
        return VGroup(box, rows)

    def stamp(self, text, color, size=20, angle=-5):
        t = self.txt(text, size=size, color=color, bold=True)
        box = RoundedRectangle(width=t.width + 0.7, height=t.height + 0.44, corner_radius=0.08, stroke_color=color,
                               stroke_width=4, fill_color=BG, fill_opacity=0.9)
        g = VGroup(box, t)
        g.rotate(angle * DEGREES)
        return g

    def slam(self, mob, rt=0.22):
        self.play(FadeIn(mob, scale=1.6), run_time=rt)

    def squish(self, mob, sx=1.1, sy=0.88, rt=0.15):
        self.play(mob.animate.stretch(sx, 0).stretch(sy, 1), run_time=rt)
        self.play(mob.animate.stretch(1 / sx, 0).stretch(1 / sy, 1), run_time=rt)

    def clear(self, rt=0.5):
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=rt)

    def iris(self, start, end, run_time=0.9, keep=False):
        tr = ValueTracker(start)
        ring = always_redraw(lambda: Annulus(inner_radius=max(tr.get_value(), 0.02), outer_radius=12.0,
                                             fill_color=BG, fill_opacity=1.0, stroke_color=INK, stroke_width=2))
        self.add(ring)
        self.play(tr.animate.set_value(end), run_time=run_time)
        if not keep:
            self.remove(ring)
        return ring

    def tick(self, pos, color=GREEN):
        a = Line(pos + LEFT * 0.1 + UP * 0.0, pos + LEFT * 0.03 + DOWN * 0.1, color=color, stroke_width=5)
        b = Line(pos + LEFT * 0.03 + DOWN * 0.1, pos + RIGHT * 0.13 + UP * 0.12, color=color, stroke_width=5)
        return VGroup(a, b)

    def cross(self, pos, color=RED):
        a = Line(pos + LEFT * 0.1 + UP * 0.1, pos + RIGHT * 0.1 + DOWN * 0.1, color=color, stroke_width=5)
        b = Line(pos + LEFT * 0.1 + DOWN * 0.1, pos + RIGHT * 0.1 + UP * 0.1, color=color, stroke_width=5)
        return VGroup(a, b)

    def kart(self, no, w=4.0, durum_satiri=None):
        d = D["is:%s" % no]
        box = self.panel(w, 1.3, color=RENK[d["durum"]], sw=3)
        a = self.txt("#%s" % no, 22, RENK[d["durum"]], True)
        b = self.txt(kisalt(d["etiket"], 34), 14, INK)
        rows = VGroup(a, b)
        if durum_satiri:
            rows.add(self.txt(durum_satiri, 14, SLATE))
        rows.arrange(DOWN, buff=0.1)
        self.fit(rows, w - 0.4)
        rows.move_to(box.get_center())
        return VGroup(box, rows)

    def figure(self, kind):
        if kind == "salih":
            skin, hair, shirt = SKIN, "#3B2F26", "#1C2229"
            head = Circle(radius=0.40, fill_color=skin, fill_opacity=1, stroke_color=INK, stroke_width=2)
            crown = Arc(radius=0.40, start_angle=10 * DEGREES, angle=160 * DEGREES, color=hair, stroke_width=11)
            crown.move_arc_center_to(head.get_center())
            extra = [crown]
        else:
            skin, shirt = "#BFD9E6", "#2E4A3F"
            head = RoundedRectangle(width=0.8, height=0.74, corner_radius=0.18, fill_color=skin, fill_opacity=1,
                                    stroke_color=INK, stroke_width=2)
            ant = VGroup(Line(head.get_top(), head.get_top() + UP * 0.2, color=INK, stroke_width=2),
                         Dot(head.get_top() + UP * 0.22, radius=0.05, color=AMBER))
            extra = [ant]
        c = head.get_center()
        eyes = [Dot(c + LEFT * 0.13 + UP * 0.05, radius=0.03, color="#10161B"),
                Dot(c + RIGHT * 0.13 + UP * 0.05, radius=0.03, color="#10161B")]
        smile = Arc(radius=0.16, start_angle=205 * DEGREES, angle=130 * DEGREES, color="#10161B", stroke_width=3)
        smile.move_arc_center_to(c + DOWN * 0.02)
        torso = RoundedRectangle(width=0.88, height=0.98, corner_radius=0.22, fill_color=shirt, fill_opacity=1,
                                 stroke_color=INK, stroke_width=2).next_to(head, DOWN, buff=0.05)
        parts = [head, *extra, *eyes, smile, torso]
        if kind != "salih":
            parts.append(Rectangle(width=0.5, height=0.5, fill_color=PANEL, fill_opacity=1, stroke_color=AMBER,
                                   stroke_width=1.5).move_to(torso.get_center() + DOWN * 0.05))
        arm = RoundedRectangle(width=0.17, height=0.62, corner_radius=0.08, fill_color=shirt, fill_opacity=1,
                               stroke_color=INK, stroke_width=2)
        arm.rotate(-28 * DEGREES).next_to(torso, RIGHT, buff=-0.06).shift(DOWN * 0.16)
        parts.append(arm)
        parts.append(Circle(radius=0.10, fill_color=skin, fill_opacity=1, stroke_color=INK, stroke_width=1.5)
                     .move_to(arm.get_bottom() + DOWN * 0.06 + RIGHT * 0.04))
        return VGroup(*parts).scale(1.1)

    def workshop(self):
        floor = Rectangle(width=15.0, height=1.6, fill_color="#0E1216", fill_opacity=1, stroke_width=0).move_to(DOWN * 3.2)
        bench = RoundedRectangle(width=13.4, height=0.4, corner_radius=0.06, fill_color=WOOD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=2).move_to(DOWN * 2.85)
        lamp = VGroup(
            Line([2.2, 4.1, 0], [2.2, 3.1, 0], color=SLATE, stroke_width=3),
            Circle(radius=0.22, fill_color=AMBER, fill_opacity=1, stroke_color=INK, stroke_width=2).move_to([2.2, 2.9, 0]),
            Circle(radius=0.75, fill_color=AMBER, fill_opacity=0.13, stroke_width=0).move_to([2.2, 3.0, 0]),
        )
        window = VGroup(
            Rectangle(width=2.9, height=2.0, fill_color="#0E1418", fill_opacity=1, stroke_color=SLATE, stroke_width=3).move_to([-3.2, 2.3, 0]),
            Line([-3.2, 1.3, 0], [-3.2, 3.3, 0], color=SLATE, stroke_width=3),
            Line([-4.65, 2.3, 0], [-1.75, 2.3, 0], color=SLATE, stroke_width=3),
        )
        return VGroup(floor, bench, lamp, window)

    def bolum(self, text, alt):
        box = self.panel(8.4, 1.72, sw=3)
        rows = VGroup(self.txt(text, 28, AMBER, True), self.txt(alt, 16, SLATE)).arrange(DOWN, buff=0.22)
        self.fit(rows, 7.8)
        rows.move_to(box.get_center())
        line = Line(LEFT * 3.3, RIGHT * 3.3, color=AMBER, stroke_width=3).next_to(box, DOWN, buff=0.2)
        card = VGroup(box, rows, line)
        self.play(FadeIn(card, scale=0.97), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(card, shift=UP * 0.2), run_time=0.4)

    def baslik(self, s):
        t = self.txt(s, 24, AMBER, True).move_to(UP * 3.0)
        self.play(FadeIn(t, shift=DOWN * 0.1), run_time=0.4)
        return t

    # ---------------- akış ----------------
    def construct(self):
        self.camera.background_color = BG
        self.a_baslik()
        self.bolum("I. Atölye", "kütük, kart, bant")
        self.a_atolye()
        self.a_olay_satiri()
        self.a_bant()
        self.bolum("II. Kural", "girdisi bitmeyen iş sıraya girmez")
        self.a_kapi()
        self.a_dugum()
        self.a_kenar()
        self.bolum("III. Harita", "bugünkü graf")
        self.a_harita()
        self.a_kapanis()

    def a_baslik(self):
        self.iris(0.0, 12.0, 0.9)
        box = self.panel(9.6, 3.0, sw=4)
        rows = VGroup(self.txt("Akış grafı atölyesi", 36, AMBER, True), self.txt("bir iş = bir kart", 20, INK)).arrange(DOWN, buff=0.3)
        rows.move_to(box.get_center())
        card = VGroup(box, rows)
        self.play(FadeIn(card, scale=0.96), run_time=0.7)
        self.wait(1.4)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.5)

    def a_atolye(self):
        shop = self.workshop()
        self.add(shop)
        self.play(FadeIn(shop, shift=DOWN * 0.2), run_time=1.0)
        sal = self.figure("salih").move_to(LEFT * 3.4 + DOWN * 0.8)
        jar = self.figure("jarvis").move_to(RIGHT * 2.8 + DOWN * 0.8)
        n1 = VGroup(self.txt("Salih", 20, AMBER, True), self.txt("karar veren", 14, SLATE)).arrange(DOWN, buff=0.06).move_to([-3.4, -2.2, 0])
        n2 = VGroup(self.txt("Jarvis", 20, AMBER, True), self.txt("işi yürüten ajan", 14, SLATE)).arrange(DOWN, buff=0.06).move_to([2.8, -2.2, 0])
        self.play(FadeIn(sal, shift=RIGHT * 0.3), FadeIn(jar, shift=LEFT * 0.3), FadeIn(n1), FadeIn(n2), run_time=0.9)
        b1 = self.bubble(["İş nerede?", "Sırada ne var?"], width=4.4, size=18).next_to(sal, UP, buff=0.2)
        self.clamp(b1)
        self.play(FadeIn(b1, shift=UP * 0.12), run_time=0.5)
        self.squish(sal)
        self.wait(2.2)
        self.play(FadeOut(b1), run_time=0.35)
        b2 = self.bubble(["Her olay kütüğe bir satır yazılır.", "Satır silinmez."], width=7.2, size=18, color=AMBER).next_to(jar, UP, buff=0.2)
        self.clamp(b2)
        self.play(FadeIn(b2, shift=UP * 0.12), run_time=0.5)
        self.squish(jar)
        self.wait(2.6)
        self.play(FadeOut(b2), FadeOut(sal), FadeOut(jar), FadeOut(n1), FadeOut(n2), run_time=0.5)

    def a_olay_satiri(self):
        o = KUTUK[0]
        box = self.panel(8.6, 3.4, sw=3).move_to(UP * 0.35)
        head = self.txt("Olay satırı", 24, AMBER, True)
        satirlar = [("olay", str(o["olay"])), ("id", str(o["id"])), ("alan", str(o["alan"])), ("iş", kisalt(str(o["is"]), 36))]
        rows = VGroup(*[VGroup(self.txt("%-5s:" % a, 18, SLATE), self.txt(b, 18, INK)).arrange(RIGHT, buff=0.25) for a, b in satirlar])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        g = VGroup(head, rows).arrange(DOWN, buff=0.35)
        self.fit(g, 7.8)
        g.move_to(box.get_center())
        kaynak = self.txt("kütüğün ilk satırı: ortak/durum-olay.jsonl", 15, SLATE).move_to(DOWN * 1.9)
        self.play(FadeIn(box, shift=DOWN * 0.4), FadeIn(head), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.12) for r in rows], lag_ratio=0.25), run_time=1.2)
        self.play(FadeIn(kaynak), run_time=0.3)
        st = self.stamp("Eklendi, silinmez", GREEN, 20).move_to(DOWN * 2.45)
        self.wait(1.5)
        self.slam(st)
        self.wait(1.4)
        self.play(FadeOut(VGroup(box, g, kaynak, st)), run_time=0.5)

    def a_bant(self):
        belt = Rectangle(width=12.2, height=0.55, fill_color=BELT, fill_opacity=1, stroke_color=INK, stroke_width=2).move_to(DOWN * 1.4)
        rollers = VGroup(*[Circle(radius=0.15, fill_color="#1B232B", fill_opacity=1, stroke_color=SLATE, stroke_width=2).move_to([-5.6 + 1.6 * i, -1.4, 0]) for i in range(8)])
        ist = [(-3.6, "durum: açık", AMBER, "ac"), (0.0, "durum: işlemde", CYAN, "al"), (3.6, "durum: tamam", GREEN, "bitir")]
        etk = VGroup()
        for x, ad, renk, ev in ist:
            etk.add(self.txt(ad.split(": ")[1], 22, renk, True).move_to([x, 1.0, 0]))
        self.play(FadeIn(VGroup(belt, rollers), shift=UP * 0.15), LaggedStart(*[FadeIn(e) for e in etk], lag_ratio=0.2), run_time=1.0)
        d1 = D["is:1"]
        kart = self.kart(1, w=2.8)
        kart[0].stretch_to_fit_height(0.9)
        kart.scale(0.8)
        durum = self.txt("", 12)
        kart.move_to([-5.0, -0.7, 0])
        self.play(FadeIn(kart, scale=0.8), run_time=0.4)
        for i, (x, ad, renk, ev) in enumerate(ist):
            self.play(kart.animate.move_to([x, -0.7, 0]), run_time=0.9)
            chip = self.stamp("olay: %s" % ev, renk, 17, angle=0).move_to([x, 0.38, 0])
            self.play(FadeIn(chip, scale=1.4), kart[0].animate.set_stroke(renk), run_time=0.3)
            self.squish(kart, 1.06, 0.94, 0.12)
            self.wait(0.9)
        cap = self.txt("Olaylar sırayla işlenir; kartın güncel durumu çıkar.", 18, INK).move_to(DOWN * 2.2)
        self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.5)
        self.wait(2.6)
        self.clear()

    def a_kapi(self):
        gx = 3.0
        gate = self.panel(5.2, 3.0, color=INK, sw=3).move_to([gx, 0.3, 0])
        gh = self.txt("Sıra kapısı", 22, AMBER, True).next_to(gate.get_top(), DOWN, buff=0.2)
        sat = []
        for s in ("iş açık mı?", "bütün girdileri bitti mi?"):
            sat.append(self.txt(s, 17, INK))
        kutu = []
        for t in sat:
            kutu.append(Square(side_length=0.3, stroke_color=SLATE, stroke_width=2))
        rows = VGroup(*[VGroup(k, t).arrange(RIGHT, buff=0.2) for k, t in zip(kutu, sat)]).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        rows.next_to(gh, DOWN, buff=0.5).align_to(gate, LEFT).shift(RIGHT * 0.5)
        self.play(FadeIn(gate, shift=UP * 0.2), FadeIn(gh), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), run_time=0.8)
        self.wait(0.6)
        for no in (36, 35):
            d = D["is:%d" % no]
            gi = girdiler("is:%d" % no)
            bekleyen = [g for g in gi if D[g]["durum"] != "tamam"]
            acik_mi = d["durum"] == "acik"
            bitti = len(bekleyen) == 0
            g0 = gi[0].split(":")[1]
            kart = self.kart(no, w=4.0, durum_satiri="girdi #%s: %s" % (g0, DURUM_AD.get(D[gi[0]]["durum"], D[gi[0]]["durum"]))).move_to([-4.2, 0.3, 0])
            self.play(FadeIn(kart, shift=RIGHT * 0.3), run_time=0.5)
            self.play(kart.animate.move_to([-2.4, 0.3, 0]), run_time=0.8)
            m1 = self.tick(kutu[0].get_center()) if acik_mi else self.cross(kutu[0].get_center())
            self.play(Create(m1), Indicate(rows[0], color=GREEN if acik_mi else RED, scale_factor=1.05), run_time=0.6)
            self.wait(0.5)
            m2 = self.tick(kutu[1].get_center()) if bitti else self.cross(kutu[1].get_center())
            self.play(Create(m2), Indicate(rows[1], color=GREEN if bitti else RED, scale_factor=1.05), run_time=0.6)
            if d.get("sirada"):
                st = self.stamp("Sırada", GREEN, 24)
            else:
                n = bekleyen[0].split(":")[1] if bekleyen else "?"
                st = self.stamp("Bekler: girdi #%s açık" % n, RED, 20)
            st.move_to([gx, -2.0, 0])
            self.fit(st, 5.4)
            self.slam(st)
            self.wait(1.8)
            self.play(FadeOut(kart), FadeOut(m1), FadeOut(m2), FadeOut(st), run_time=0.5)
        self.clear()

    def a_dugum(self):
        h = self.baslik("Düğüm: üç tür")
        kutu = RoundedRectangle(width=2.6, height=1.1, corner_radius=0.1, stroke_color=AMBER, stroke_width=2.5).set_fill(SLAB, 0.9)
        alti = RegularPolygon(6, stroke_color=CYAN, stroke_width=2.5).set_fill(SLAB, 0.9).scale(0.8)
        sayfa = Rectangle(width=1.5, height=1.9, stroke_color=INK, stroke_width=2.5).set_fill(SLAB, 0.9)
        sek = VGroup(kutu, alti, sayfa).arrange(RIGHT, buff=2.4).shift(UP * 0.7)
        ad = [("iş", "yapılacak tek parça", TUR["is"], AMBER), ("hedef", "işlerin hizmet ettiği amaç", TUR["hedef"], CYAN),
              ("seans", "bir çalışma oturumu", TUR["seans"], INK)]
        grup = VGroup()
        for s, (a, ac, n, r) in zip(sek, ad):
            et = VGroup(self.txt(a, 24, r, True), self.txt(ac, 14, SLATE), self.txt("%d adet" % n, 20, INK, True)).arrange(DOWN, buff=0.14)
            et.next_to(s, DOWN, buff=0.35)
            self.fit(et, 3.6)
            self.play(FadeIn(s), run_time=0.4)
            self.play(FadeIn(et, shift=UP * 0.1), run_time=0.5)
            self.wait(1.0)
            grup.add(s, et)
        top = self.txt("toplam %d düğüm" % GRAF["meta"]["dugum_sayisi"], 22, INK, True).move_to(DOWN * 2.6)
        self.play(FadeIn(top), run_time=0.4)
        self.wait(1.6)
        self.clear()

    def a_kenar(self):
        h = self.baslik("Kenar: beş tür")
        tanim = [("açtı", "acti", "seans → iş: seans işi kayda açtı", INK),
                 ("bitirdi", "bitirdi", "seans → iş: seans işi bitirdi", GREEN),
                 ("hizmet", "hizmet", "iş → hedef: iş bu amaca yarar", CYAN),
                 ("girdi", "girdi", "iş → iş: A bitmeden B başlamaz", AMBER),
                 ("sonra", "sonra", "seans → seans: zaman sırası", SLATE)]
        grup = VGroup()
        for i, (ad, an, ac, r) in enumerate(tanim):
            y = 1.8 - i * 0.8
            nokta = Line([-6.1, y, 0], [-5.5, y, 0], color=r, stroke_width=5)
            a = self.txt(ad, 20, r, True).move_to([-5.3, y, 0], aligned_edge=LEFT)
            n = self.txt("%d kenar" % KTUR[an], 18, INK, True).move_to([-3.3, y, 0], aligned_edge=LEFT)
            m = self.txt(ac, 16, SLATE)
            self.fit(m, 6.4)
            m.move_to([-1.0, y, 0], aligned_edge=LEFT)
            satir = VGroup(nokta, a, n, m)
            self.play(FadeIn(satir, shift=RIGHT * 0.15), run_time=0.5)
            self.wait(1.0)
            grup.add(satir)
        top = self.txt("toplam %d kenar" % GRAF["meta"]["kenar_sayisi"], 22, INK, True).move_to(DOWN * 2.5)
        self.play(FadeIn(top), run_time=0.4)
        self.wait(1.6)
        self.clear()

    def a_harita(self):
        h = self.baslik("Bugünkü graf: %d düğüm, %d kenar" % (GRAF["meta"]["dugum_sayisi"], GRAF["meta"]["kenar_sayisi"]))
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
        ARA = 0.16
        ADIM = min(0.3, (12.2 - (len(gruplar) - 1) * ARA) / sum(kolon))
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
        for j, hd in enumerate(hedefler):
            yer[hd] = [-gen / 2 + (j + 0.5) * gen / len(hedefler), 2.4, 0]
        nokta = {}
        for d in GRAF["dugumler"]:
            if d["tur"] == "seans":
                m = Rectangle(width=0.16, height=0.22, stroke_color=INK, stroke_width=1.5).set_fill(SLAB, 1)
            elif d["tur"] == "hedef":
                m = RegularPolygon(6, stroke_color=RENK.get(d.get("durum"), INK), stroke_width=2).set_fill(SLAB, 1).scale(0.16)
            else:
                m = Dot(radius=0.085, color=RENK.get(d.get("durum"), INK))
            nokta[d["id"]] = m.move_to(yer[d["id"]])
        KR = {"acti": ("#3A4656", 0.9), "bitirdi": (GREEN, 0.8), "hizmet": (CYAN, 0.9), "girdi": (AMBER, 2.2), "sonra": (INK, 1.6)}
        cizgi = {t: VGroup() for t in KR}
        for e in K:
            r, w = KR[e["tur"]]
            cizgi[e["tur"]].add(Line(yer[e["k"]], yer[e["h"]], color=r, stroke_width=w, stroke_opacity=0.75))
        self.play(LaggedStart(*[FadeIn(nokta[s["id"]]) for s in seanslar], lag_ratio=0.08), run_time=1.2)
        self.play(Create(cizgi["sonra"]), run_time=0.8)
        a1 = self.txt("soldan sağa zaman: %d seans" % TUR["seans"], 18, INK).move_to(DOWN * 2.7)
        self.play(FadeIn(a1), run_time=0.3)
        self.wait(1.0)
        isler = [d["id"] for d in GRAF["dugumler"] if d["tur"] == "is"]
        self.play(Create(cizgi["acti"]), LaggedStart(*[FadeIn(nokta[i]) for i in isler], lag_ratio=0.02), run_time=2.2)
        a2 = self.txt("her seansın altında açtığı işler: %d iş" % TUR["is"], 18, INK).move_to(a1)
        self.play(FadeOut(a1), FadeIn(a2), run_time=0.4)
        self.wait(1.2)
        self.play(LaggedStart(*[FadeIn(nokta[hd]) for hd in hedefler], lag_ratio=0.1), Create(cizgi["hizmet"]), run_time=1.4)
        a3 = self.txt("üstte hedefler: %d hedef, %d hizmet kenarı" % (TUR["hedef"], KTUR["hizmet"]), 18, CYAN).move_to(a1)
        self.play(FadeOut(a2), FadeIn(a3), run_time=0.4)
        self.wait(1.2)
        self.play(Create(cizgi["girdi"]), Create(cizgi["bitirdi"]), run_time=1.2)

        def gos(renk, s):
            return VGroup(Dot(radius=0.09, color=renk), self.txt(s, 17, renk)).arrange(RIGHT, buff=0.12)
        gosterge = VGroup(gos(GREEN, "tamam %d" % DURUM["tamam"]), gos(AMBER, "açık %d" % DURUM["acik"]),
                          gos(RED, "bayat %d" % DURUM["bayat"])).arrange(RIGHT, buff=0.7).move_to(a1)
        self.play(FadeOut(a3), FadeIn(gosterge), run_time=0.4)
        self.wait(1.5)
        sir = [nokta[d["id"]] for d in GRAF["dugumler"] if d.get("sirada")]
        halka = VGroup(*[Circle(radius=0.15, color=INK, stroke_width=2.5).move_to(m) for m in sir])
        sn = self.txt("halkalı: sırada olan iş %d" % SIRADA, 18, INK, True).move_to(DOWN * 3.15)
        self.play(LaggedStart(*[Create(c) for c in halka], lag_ratio=0.05), FadeIn(sn), run_time=1.4)
        self.wait(3.0)
        self.clear(0.6)

    def a_kapanis(self):
        box = self.panel(10.6, 3.4, sw=4)
        rows = VGroup(self.txt("Graf türetilmiş görünümdür.", 28, AMBER, True),
                      self.txt("Doğruluk kaynağı olay kütüğüdür.", 22, INK),
                      self.txt("Sıra kararını Salih verir.", 22, INK)).arrange(DOWN, buff=0.35)
        self.fit(rows, 9.8)
        rows.move_to(box.get_center())
        card = VGroup(box, rows)
        damga = self.txt("veri: %s görüntüsü, ortak/durum-olay.jsonl" % GRAF["meta"]["tarih"], 13, SLATE).move_to(DOWN * 2.7)
        self.play(FadeIn(card, scale=0.97), run_time=0.7)
        self.wait(2.2)
        self.play(FadeIn(damga), run_time=0.3)
        self.wait(1.4)
        ring = self.iris(12.0, 0.02, 0.9, keep=True)
        self.remove(card, damga)
        self.remove(ring)
        self.wait(0.3)

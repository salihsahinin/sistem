import json

from stil import *

AYLAR = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]


def tarih(gun):
    y, a, g = gun.split("-")
    return "%d %s" % (int(g), AYLAR[int(a) - 1])


def sigdir(m, genislik):
    if m.width > genislik:
        m.scale_to_fit_width(genislik)
    return m


class Bolum5(Bolum):
    NO = 5
    BASLIK = "Aynı fikir, bir iş sisteminde"

    def govde(self):
        with open(os.path.join(KOK, "kaynak", "akis-faz-yorunge-2026-11-21.json"), encoding="utf-8") as f:
            veri = json.load(f)
        yor = veri["yorunge"]
        gun = veri["gun_sonu"]
        xmax = max(p["acik"] for p in yor)
        ymax = max(p["tamam"] for p in yor)
        son = yor[-1]

        # 1. soru
        soru = yazi("Faz uzayı yalnız fizik için mi?", 34, INK, True).move_to([0, 0.6, 0])
        self.play(FadeIn(soru), run_time=0.6)
        al = self.altyazi("Hayır. Durumu sayıyla yazılan her sistem için çizilir.")
        self.wait(1.9)

        # 2. sistem
        self.play(FadeOut(soru), run_time=0.4)
        k1 = VGroup(RoundedRectangle(corner_radius=0.1, width=2.6, height=0.8, color=CYAN),
                    yazi("iş açılır", 22, CYAN)).move_to([-2.2, 1.9, 0])
        k2 = VGroup(RoundedRectangle(corner_radius=0.1, width=2.6, height=0.8, color=GREEN),
                    yazi("iş biter", 22, GREEN)).move_to([2.2, 1.9, 0])
        ok = Arrow(k1.get_right(), k2.get_left(), buff=0.1, color=DIM)
        al = self.altyazi("Bir iş takip sistemi: her iş açılır, sonra biter.", eski=al)
        self.play(FadeIn(k1), GrowArrow(ok), FadeIn(k2), run_time=1.0)
        self.wait(1.8)
        t1 = yazi("x = açık iş sayısı", 24, CYAN).move_to([0, 0.6, 0])
        t2 = yazi("y = tamamlanan iş sayısı", 24, GREEN).move_to([0, -0.1, 0])
        al = self.altyazi("Durum olarak iki sayıyı seçiyoruz.", eski=al)
        self.play(FadeIn(t1), run_time=0.5)
        self.play(FadeIn(t2), run_time=0.5)
        self.wait(1.8)
        t3 = yazi("Durum = (açık, tamam)", 28, AMBER, True).move_to([0, -1.1, 0])
        al = self.altyazi("İki sayı, yani iki boyutlu faz uzayı.", eski=al)
        self.play(FadeIn(t3), run_time=0.5)
        self.wait(1.9)
        self.play(*[FadeOut(m) for m in (k1, k2, ok, t1, t2, t3)], run_time=0.5)

        # 3. eksenler
        ek = Axes(x_range=[0, xmax * 1.1, max(1, round(xmax / 5))], y_range=[0, ymax * 1.1, max(1, round(ymax / 5))],
                  x_length=6.4, y_length=4.0,
                  axis_config={"color": DIM, "stroke_width": 2, "include_ticks": True, "tick_size": 0.05},
                  tips=False)
        ek.move_to([-2.5, 0.2, 0])
        et = VGroup(yazi("açık iş", 18, CYAN).next_to(ek.x_axis, DOWN, buff=0.15),
                    yazi("tamamlanan iş", 18, GREEN).rotate(PI / 2).next_to(ek.y_axis, LEFT, buff=0.15))
        al = self.altyazi("Her gün sonu bir nokta: yatay açık iş, düşey tamamlanan iş.", eski=al)
        self.play(Create(ek), FadeIn(et), run_time=1.2)
        self.wait(1.2)

        r1 = VGroup(Arrow(ORIGIN, RIGHT * 0.9, buff=0, color=CYAN),
                    yazi("iş açıldı:\nbir adım sağa", 18, CYAN)).arrange(RIGHT, buff=0.2)
        r2 = VGroup(Arrow(ORIGIN, UP * 0.7 + LEFT * 0.7, buff=0, color=GREEN),
                    yazi("iş bitti: bir adım\nsola ve bir adım yukarı", 18, GREEN)).arrange(RIGHT, buff=0.2)
        reg = VGroup(r1, r2).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([4.2, 1.0, 0])
        sigdir(reg, 4.6)
        reg.set_x(4.2)
        al = self.altyazi("Hareket kuralı: açılan iş sağa, biten iş sola ve yukarı iter.", eski=al)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(1.8)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(1.8)

        # 4. gerçek yörünge
        noktalar = [ek.c2p(p["acik"], p["tamam"]) for p in yor]
        cizgi = VMobject(color=AMBER, stroke_width=3).set_points_as_corners(noktalar)
        nokta = Dot(noktalar[0], radius=0.09, color=AMBER)
        al = self.altyazi("Kütükteki %d olayın her biri bir adım: gerçek yörünge." % len(yor), eski=al)
        self.play(FadeOut(reg), run_time=0.4)
        self.play(Create(cizgi), MoveAlongPath(nokta, cizgi), run_time=8.0, rate_func=linear)
        self.wait(0.5)

        # gün etiketleri
        g0, gS = gun[0], gun[-1]
        for g, yon in ((g0, DR), (gS, UL)):
            p = ek.c2p(g["acik"], g["tamam"])
            d = Dot(p, radius=0.07, color=INK)
            e = yazi(tarih(g["gun"]), 16, INK).next_to(d, yon, buff=0.1)
            self.add(d, e)
        al = self.altyazi("Etiketler: ilk gün %s, son gün %s." % (tarih(g0["gun"]), tarih(gS["gun"])), eski=al)
        self.wait(1.8)

        # 5. iki olay (gun_sonu farkları)
        onceki = [{"acik": 0, "tamam": 0}] + gun[:-1]
        fa = [gun[i]["acik"] - onceki[i]["acik"] for i in range(len(gun))]
        ft = [gun[i]["tamam"] - onceki[i]["tamam"] for i in range(len(gun))]
        ia = max(range(len(gun)), key=lambda i: fa[i])
        it = max(range(len(gun)), key=lambda i: ft[i])
        ca = Line(ek.c2p(onceki[ia]["acik"], onceki[ia]["tamam"]), ek.c2p(gun[ia]["acik"], gun[ia]["tamam"]),
                  color=CYAN, stroke_width=7)
        ct = Line(ek.c2p(onceki[it]["acik"], onceki[it]["tamam"]), ek.c2p(gun[it]["acik"], gun[it]["tamam"]),
                  color=GREEN, stroke_width=7)
        ya = yazi("%s\nbir günde %d iş açıldı" % (tarih(gun[ia]["gun"]), fa[ia]), 20, CYAN)
        yt = yazi("%s\nbir günde %d iş bitti" % (tarih(gun[it]["gun"]), ft[it]), 20, GREEN)
        panel = VGroup(ya, yt).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([4.4, 0.8, 0])
        sigdir(panel, 4.4)
        al = self.altyazi("Birinci olay: açık sayısının bir günde en çok arttığı gün.", eski=al)
        self.play(Create(ca), FadeIn(ya), run_time=1.2)
        self.wait(1.9)
        al = self.altyazi("İkinci olay: tamamlananın bir günde en çok arttığı gün.", eski=al)
        self.play(Create(ct), FadeIn(yt), run_time=1.2)
        self.wait(1.9)

        # 6. kapanma oranı
        oran = 100.0 * son["tamam"] / (son["tamam"] + son["acik"])
        pson = ek.c2p(son["acik"], son["tamam"])
        dogru = DashedLine(ek.c2p(0, 0), pson, color=RED, stroke_width=3)
        self.play(FadeOut(panel), run_time=0.4)
        fo = yazi("kapanma oranı\n= tamam / (tamam + açık)\n= %.1f%%" % oran, 20, RED).move_to([4.4, 0.8, 0])
        sigdir(fo, 4.4)
        al = self.altyazi("Verim ölçüsü: açılan işlerin yüzde kaçı bitti.", eski=al)
        self.play(FadeIn(fo), run_time=0.6)
        self.wait(1.9)
        al = self.altyazi("Nokta ne kadar dik bir doğrunun üstündeyse, açılan işlerin o kadar çoğu bitmiştir.",
                          eski=al, boy=15)
        self.play(Create(dogru), run_time=1.2)
        self.wait(2.4)

        # 7. sınır
        al = self.altyazi("Bu ölçü yalnız sayar; işin büyüklüğünü ve süresini görmez.", AMBER, eski=al)
        self.wait(2.2)

        # 8. kapanış
        al = self.altyazi("Faz uzayı: sistemin durumunu bir nokta, geçmişini bir eğri yapar.", CYAN, eski=al, boy=18)
        self.wait(2.2)

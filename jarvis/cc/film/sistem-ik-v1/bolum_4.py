from stil import *


class Bolum4(Bolum):
    NO = 4
    BASLIK = "Karar nasıl alınır"

    def govde(self):
        o = olgular()
        xs = [-5.2, -2.6, 0.0, 2.6, 5.2]
        adlar = ["Ajan durur", "Çelişki kapısı", "Seçenek sunumu", "Karar masası", "Karar defteri"]
        kutular = []
        for x, ad in zip(xs, adlar):
            k = kutu(ad, gen=2.3, yuk=0.7, boy=15)
            k.move_to([x, 2.3, 0])
            kutular.append(k)
        oklar = [Arrow(kutular[i].get_right(), kutular[i + 1].get_left(), buff=0.05, color=DIM, stroke_width=3,
                       max_tip_length_to_length_ratio=0.5) for i in range(4)]

        alt = self.altyazi("Bir kararın yolculuğu soldan sağa beş duraktan geçer.")
        self.play(*[FadeIn(k) for k in kutular], run_time=1.0)
        self.play(*[GrowArrow(a) for a in oklar], run_time=0.8)
        self.wait(2.0)

        def vurgu(i, renk=AMBER):
            return [kutular[j][0].animate.set_stroke(color=renk if j == i else CYAN, width=4 if j == i else 2.5) for j in range(5)]

        # 1 ajan durur
        self.play(*vurgu(0), run_time=0.4)
        alt = self.altyazi("Ajan karar gerektiren noktaya gelince durur; kararı kendisi vermez.", eski=alt, boy=17)
        d1 = yazi("Ajan: işi yapan yazılım çalışanı", 20, INK).move_to([0, 0.7, 0])
        d2 = yazi("Karar noktası: yetkisinin dışında kalan seçim", 20, INK).move_to([0, 0.0, 0])
        d3 = yazi("Bekler; karar Salih'e gider.", 20, AMBER).move_to([0, -0.7, 0])
        self.play(FadeIn(d1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeIn(d2), run_time=0.5)
        self.wait(1.5)
        self.play(FadeIn(d3), run_time=0.5)
        self.wait(2.0)
        self.play(FadeOut(VGroup(d1, d2, d3)), run_time=0.4)

        # 2 çelişki kapısı
        self.play(*vurgu(1), run_time=0.4)
        alt = self.altyazi("Çelişki kapısı: yeni öneriyi önceki kararlarla karşılaştıran kontrol.", eski=alt, boy=17)
        yeni = kutu("Yeni öneri", gen=2.4, yuk=0.7, boy=16, renk=AMBER).move_to([-4.6, 0.6, 0])
        tara = kutu("Önceki kararlarla tara", gen=3.4, yuk=0.7, boy=16).move_to([-0.9, 0.6, 0])
        ok1 = Arrow(yeni.get_right(), tara.get_left(), buff=0.05, color=DIM, stroke_width=3)
        self.play(FadeIn(yeni), run_time=0.5)
        self.play(GrowArrow(ok1), FadeIn(tara), run_time=0.6)
        self.wait(1.5)
        yok = kutu("Çelişki yok: devam", gen=3.0, yuk=0.7, boy=15, renk=GREEN).move_to([4.5, 1.2, 0])
        var = kutu("Çelişki var: dur", gen=3.0, yuk=0.7, boy=15, renk=RED).move_to([4.5, -0.1, 0])
        ok2 = Arrow(tara.get_right(), yok.get_left(), buff=0.05, color=GREEN, stroke_width=3)
        ok3 = Arrow(tara.get_right(), var.get_left(), buff=0.05, color=RED, stroke_width=3)
        self.play(GrowArrow(ok2), FadeIn(yok), GrowArrow(ok3), FadeIn(var), run_time=0.8)
        self.wait(1.5)
        sunum = yazi("Önce çelişki, artı ve eksi, plan sunulur.", 18, RED).move_to([2.3, -1.0, 0])
        self.play(FadeIn(sunum), run_time=0.5)
        self.wait(2.5)
        g2 = VGroup(yeni, tara, ok1, yok, var, ok2, ok3, sunum)
        self.play(FadeOut(g2), run_time=0.4)

        # 3 seçenek sunumu
        self.play(*vurgu(2), run_time=0.4)
        alt = self.altyazi("Her seçenek aynı beş başlıkla yazılır; önerilen seçenek ilk sırada.", eski=alt, boy=17)
        cer = RoundedRectangle(width=7.6, height=3.3, corner_radius=0.12, color=AMBER, stroke_width=2.5,
                               fill_color=PANEL, fill_opacity=1).move_to([-2.3, -0.2, 0])
        bas = yazi("Seçenek A · önerilen, ilk sırada", 18, AMBER, True).move_to([-2.3, 1.15, 0])
        satirlar = [("ne demek", "seçenek tek cümlede"),
                    ("ne yaparım", "atılacak adımlar"),
                    ("artı", "kazanılan şey"),
                    ("eksi", "ödenen bedel"),
                    ("öneri ve gerekçe", "neden bu seçenek")]
        sg = VGroup()
        for i, (a, b) in enumerate(satirlar):
            y = 0.6 - i * 0.42
            ta = yazi(a, 17, CYAN, True).move_to([-4.3, y, 0], aligned_edge=LEFT) if False else yazi(a, 17, CYAN, True)
            ta.move_to([-5.9 + ta.width / 2, y, 0])
            tb = yazi(b, 17, INK)
            tb.move_to([-1.9 + tb.width / 2 - 0.2, y, 0])
            sg.add(ta, tb)
        ghost = kutu("Seçenek B", gen=2.2, yuk=0.7, boy=16, renk=DIM).move_to([4.7, 0.6, 0])
        gtxt = yazi("aynı beş başlık", 15, DIM).move_to([4.7, -0.1, 0])
        self.play(FadeIn(cer), FadeIn(bas), run_time=0.6)
        self.play(FadeIn(sg, lag_ratio=0.2), run_time=1.8)
        self.wait(1.5)
        self.play(FadeIn(ghost), FadeIn(gtxt), run_time=0.5)
        self.wait(2.5)
        g3 = VGroup(cer, bas, sg, ghost, gtxt)
        self.play(FadeOut(g3), run_time=0.4)

        # 4 karar masası
        self.play(*vurgu(3), run_time=0.4)
        alt = self.altyazi("Karar masası: bekleyen kararlar tek sayfada toplanır; Salih işaretler.", eski=alt, boy=17)
        sayfa = RoundedRectangle(width=6.2, height=2.6, corner_radius=0.12, color=CYAN, stroke_width=2.5,
                                 fill_color=PANEL, fill_opacity=1).move_to([-2.4, -0.1, 0])
        sbas = yazi("Bekleyen kararlar", 18, CYAN, True).move_to([-2.4, 0.9, 0])
        sat = VGroup()
        for i in range(3):
            y = 0.35 - i * 0.55
            cb = Square(0.3, color=INK, stroke_width=2).move_to([-4.8, y, 0])
            tx = yazi("bekleyen karar, seçenekleriyle", 16, INK)
            tx.move_to([-4.4 + tx.width / 2, y, 0])
            sat.add(cb, tx)
        self.play(FadeIn(sayfa), FadeIn(sbas), FadeIn(sat), run_time=0.8)
        self.wait(1.5)
        isaret = VGroup(*[Line(sat[i * 2].get_corner(UL), sat[i * 2].get_corner(DR), color=GREEN, stroke_width=4) for i in (0, 1)])
        self.play(Create(isaret), run_time=0.8)
        say = yazi("Salih işaretler: kabul ya da ret", 17, GREEN).move_to([4.0, 0.3, 0])
        self.play(FadeIn(say), run_time=0.5)
        self.wait(1.5)
        acik = yazi("Bugüne kadar masa %d kez açıldı." % o["karar_masasi"], 18, AMBER).move_to([4.0, -0.5, 0])
        self.play(FadeIn(acik), run_time=0.5)
        self.wait(2.5)
        g4 = VGroup(sayfa, sbas, sat, isaret, say, acik)
        self.play(FadeOut(g4), run_time=0.4)

        # 5 karar defteri
        self.play(*vurgu(4), run_time=0.4)
        alt = self.altyazi("Karar defteri: verilen her karar numarasıyla tek deftere yazılır.", eski=alt, boy=17)
        defter = RoundedRectangle(width=6.2, height=2.4, corner_radius=0.12, color=GREEN, stroke_width=2.5,
                                  fill_color=PANEL, fill_opacity=1).move_to([-2.4, -0.1, 0])
        dbas = yazi("Karar defteri", 18, GREEN, True).move_to([-2.4, 0.8, 0])
        dsat = VGroup()
        for i in range(3):
            tx = yazi("karar numarası ___ · karar metni", 16, INK)
            tx.move_to([-5.2 + tx.width / 2, 0.25 - i * 0.5, 0])
            dsat.add(tx)
        self.play(FadeIn(defter), FadeIn(dbas), FadeIn(dsat, lag_ratio=0.3), run_time=1.2)
        self.wait(1.5)
        sonra = kutu("Sonraki iş", gen=2.2, yuk=0.7, boy=16, renk=AMBER).move_to([4.7, -0.1, 0])
        atif = Arrow(sonra.get_left(), defter.get_right(), buff=0.05, color=AMBER, stroke_width=3)
        atx = yazi("numaraya atıf", 16, AMBER).move_to([4.7, -0.8, 0])
        self.play(FadeIn(sonra), GrowArrow(atif), FadeIn(atx), run_time=0.8)
        self.wait(3.0)
        g5 = VGroup(defter, dbas, dsat, sonra, atif, atx)
        self.play(FadeOut(g5), run_time=0.4)

        # İK karşılığı
        self.play(*[kutular[j][0].animate.set_stroke(color=CYAN, width=2.5) for j in range(5)], run_time=0.3)
        alt = self.altyazi("İK karşılığı: ilk üç durak onay akışı, son iki durak karar tutanağı.", eski=alt, boy=17)
        c1 = Line([-6.4, 1.6, 0], [1.3, 1.6, 0], color=AMBER, stroke_width=4)
        c2 = Line([1.3 + 0.1, 1.6, 0], [6.4, 1.6, 0], color=GREEN, stroke_width=4)
        t1 = yazi("Onay akışı", 22, AMBER, True).move_to([-2.6, 1.05, 0])
        t1b = yazi("öneri gelir, kontrol edilir, onaya sunulur", 16, INK).move_to([-2.6, 0.5, 0])
        t2 = yazi("Karar tutanağı", 22, GREEN, True).move_to([3.9, 1.05, 0])
        t2b = yazi("kim, neyi, ne zaman kararlaştırdı", 16, INK).move_to([3.9, 0.5, 0])
        self.play(Create(c1), Create(c2), run_time=0.6)
        self.play(FadeIn(t1), FadeIn(t1b), run_time=0.5)
        self.wait(2.0)
        self.play(FadeIn(t2), FadeIn(t2b), run_time=0.5)
        self.wait(2.5)

        # kapanış
        self.play(FadeOut(alt), run_time=0.4)
        k1 = yazi("Sonucu değiştirmeyecek soru sorulmaz.", 24, INK, True).move_to([0, -0.7, 0])
        k2 = yazi("Ajan, onaylı iş içindeki küçük kararları kendi verir.", 20, AMBER).move_to([0, -1.5, 0])
        self.play(FadeIn(k1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeIn(k2), run_time=0.5)
        self.wait(3.0)

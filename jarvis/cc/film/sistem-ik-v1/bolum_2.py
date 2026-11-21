from stil import *


class Bolum2(Bolum):
    NO = 2
    BASLIK = "Roller ve organizasyon"

    def not_(self, metin, y, boy=16, renk=DIM):
        t = yazi(metin, boy, renk)
        t.move_to([4.55, y, 0])
        if t.width > 3.9:
            t.scale(3.9 / t.width)
        return t

    def govde(self):
        o = olgular()
        alan = [a for a in o["ajan_dizinleri"] if a not in ("jarvis", "friday")]
        uzman = {
            "tart": "ölçme ve\ndeğerlendirme",
            "gard": "güvenlik",
            "span": "bağlam",
            "calc": "hesaplama",
            "deci": "karar modelleri",
            "vega": "nicel analiz",
            "sage": "felsefe",
        }

        y_salih, y_jarvis, y_friday, y_alan, y_isci = 2.6, 1.6, 0.55, -0.45, -1.85

        # 1. Salih
        salih = kutu("Salih", 3.4, 0.55, AMBER).move_to([0, y_salih, 0])
        n1 = self.not_("ajan: görev tanımı yazılı\nyapay zekâ çalışan", y_salih, 16, DIM)
        self.play(FadeIn(salih), run_time=0.6)
        a = self.altyazi("Salih tek karar verici; durdurma hakkı ondadır.")
        self.play(FadeIn(n1), run_time=0.4)
        self.wait(4.5)

        # 2. Jarvis
        jarvis = kutu("Jarvis", 3.4, 0.55, CYAN).move_to([0, y_jarvis, 0])
        ok1 = DoubleArrow(salih.get_bottom(), jarvis.get_top(), buff=0.05, stroke_width=3, color=DIM, tip_length=0.15)
        n2 = self.not_("ana ajan: asıl koordinatör.\nSalih'in tek temas noktası;\ndiğer ajanlar Salih'e\ndoğrudan yazmaz.", y_jarvis - 0.1, 16, DIM)
        self.play(FadeOut(n1), FadeIn(jarvis), GrowFromCenter(ok1), run_time=0.8)
        a = self.altyazi("Jarvis işi böler ve kuralların bakımını yapar.", eski=a)
        self.play(FadeIn(n2), run_time=0.4)
        self.wait(5.5)

        # 3. Friday
        friday = kutu("Friday", 3.4, 0.55, GREEN).move_to([0, y_friday, 0])
        ok2 = Arrow(jarvis.get_bottom(), friday.get_top(), buff=0.05, stroke_width=3, color=DIM, tip_length=0.15)
        n3 = self.not_("alan lideri: alan\najanlarını yönetir", y_friday, 16, DIM)
        self.play(FadeOut(n2), FadeIn(friday), GrowFromCenter(ok2), run_time=0.8)
        a = self.altyazi("Friday alan lideridir; ekip liderliği yapar.", eski=a)
        self.play(FadeIn(n3), run_time=0.4)
        self.wait(4.5)

        # 4. Alan ajanları
        gen, bosluk = 1.5, 0.28
        x0 = -(7 * gen + 6 * bosluk) / 2 + gen / 2
        kutular, etiketler, xs = [], [], []
        for i, ad in enumerate(alan):
            x = x0 + i * (gen + bosluk)
            xs.append(x)
            kutular.append(kutu(ad, gen, 0.5, GREEN, 18).move_to([x, y_alan, 0]))
            et = yazi(uzman[ad], 12, DIM)
            et.next_to(kutular[-1], DOWN, buff=0.08)
            etiketler.append(et)
        bus_y = 0.05
        bus = VGroup(
            Line([xs[0], bus_y, 0], [xs[-1], bus_y, 0], color=DIM, stroke_width=3),
            Line([0, friday.get_bottom()[1], 0], [0, bus_y, 0], color=DIM, stroke_width=3),
            *[Line([x, bus_y, 0], [x, y_alan + 0.25, 0], color=DIM, stroke_width=3) for x in xs],
        )
        self.play(FadeOut(n3), Create(bus), run_time=0.8)
        a = self.altyazi("Alan ajanları: her biri tek bir uzmanlık alanına bakar.", eski=a)
        self.play(LaggedStart(*[FadeIn(k) for k in kutular], lag_ratio=0.15), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(e) for e in etiketler], lag_ratio=0.1), run_time=1.0)
        self.wait(4.5)

        # 5. İşçiler
        isci = kutu("İşçiler", 4.6, 0.55, DIM).move_to([0, y_isci, 0])
        ok3 = Arrow([0, -1.2, 0], isci.get_top(), buff=0.05, stroke_width=3, color=DIM, tip_length=0.15)
        n5 = self.not_("işçi: tek bir işi yapan\ngeçici çalışan", y_isci, 16, DIM)
        self.play(FadeIn(isci), GrowFromCenter(ok3), run_time=0.8)
        a = self.altyazi("İşçiler tek görevlik çalışır; iş bitince kapanır.", eski=a)
        self.play(FadeIn(n5), run_time=0.4)
        self.wait(4.5)

        # 6. İK karşılığı
        a = self.altyazi("İK karşılığı: her ajanın yazılı bir rol tanımı vardır.", renk=AMBER, eski=a)
        self.wait(4.5)

        dash = VGroup()
        for k, y_c, h in [(jarvis, y_jarvis, 0.8), (friday, y_friday, 0.8)]:
            dash.add(DashedVMobject(RoundedRectangle(width=3.6, height=h, corner_radius=0.14, color=AMBER, stroke_width=2).move_to([0, y_c, 0]), num_dashes=40))
        for x in xs:
            dash.add(DashedVMobject(RoundedRectangle(width=1.62, height=1.05, corner_radius=0.1, color=AMBER, stroke_width=2).move_to([x, -0.675, 0]), num_dashes=26))
        ornek = DashedVMobject(RoundedRectangle(width=0.5, height=0.3, corner_radius=0.06, color=AMBER, stroke_width=2), num_dashes=14)
        lej = yazi("kesik çizgi: ajanın kendi klasörü", 16, AMBER)
        lej_g = VGroup(ornek, lej).arrange(RIGHT, buff=0.2).move_to([0, -2.5, 0])
        self.play(FadeOut(n5), LaggedStart(*[Create(d) for d in dash], lag_ratio=0.1), FadeIn(lej_g), run_time=2.0)
        a = self.altyazi("Her ajan yalnız kendi klasöründe çalışır.", renk=AMBER, eski=a)
        self.wait(4.0)
        a = self.altyazi("Başkasının dosyasına yazamaz, başkasının kurallarını okumaz.", renk=AMBER, eski=a, boy=19)
        self.wait(6.0)

        a = self.altyazi("Toplam %d ajan; hepsinin sınırı yazılıdır." % o["ajan_sayisi"], eski=a)
        self.wait(4.0)

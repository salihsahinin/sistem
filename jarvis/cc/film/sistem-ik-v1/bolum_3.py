from stil import *


class Bolum3(Bolum):
    NO = 3
    BASLIK = "Kural kitabı ve yetki"

    def temizle(self, *nesneler):
        self.play(*[FadeOut(n) for n in nesneler], run_time=0.5)

    def govde(self):
        f = olgular()
        n_ortak = str(f["kok_kanon_satir_butcesi"])
        n_jarvis = str(f["jarvis_sozlesme_satir_butcesi"])
        n_lean = str(f["lean_hukum_dosyasi"])

        # 1. Üç katmanlı kural kitabı
        a = self.altyazi("Her ajan, işe başlarken yazılı kural kitabını okur.")
        self.wait(2.2)
        ad = [("1  Ortak kurallar", "herkes okur", "personel yönetmeliği"),
              ("2  Ajanın sözleşmesi", "yalnız o ajan okur", "görev tanımı"),
              ("3  Tüzük", "tam metin", "yönetmeliğin ayrıntılı hali")]
        ust_b = VGroup(yazi("katman", 16, DIM), yazi("kim okur", 16, DIM), yazi("İK karşılığı", 16, CYAN, True))
        ust_b[0].move_to([-3.6, 2.35, 0])
        ust_b[1].move_to([0.4, 2.35, 0])
        ust_b[2].move_to([4.2, 2.35, 0])
        self.play(FadeIn(ust_b), run_time=0.5)
        satirlar = VGroup()
        for i, (k, kim, ik) in enumerate(ad):
            y = 1.4 - i * 1.15
            kt = kutu(k, 4.0, 0.85, CYAN if i < 2 else AMBER, 20).move_to([-3.6, y, 0])
            t1 = yazi(kim, 18, INK).move_to([0.4, y, 0])
            t2 = yazi(ik, 18, GREEN).move_to([4.2, y, 0])
            satirlar.add(kt, t1, t2)
            self.play(FadeIn(kt), FadeIn(t1), FadeIn(t2), run_time=0.8)
            self.wait(0.9)
        a = self.altyazi("Kural kitabının adı kanon: sistemin yazılı kuralları.", eski=a)
        self.wait(2.5)
        self.temizle(ust_b, satirlar)

        # 2. Kasten kısa
        a = self.altyazi("Kural kitabı kasten kısadır: uzun kural okunmaz.", eski=a)
        s1 = kutu("Ortak kurallar", 3.6, 0.8, CYAN, 20).move_to([-3.2, 1.6, 0])
        s2 = kutu("Jarvis sözleşmesi", 3.6, 0.8, CYAN, 20).move_to([3.2, 1.6, 0])
        b1 = yazi(n_ortak, 64, AMBER, True).move_to([-3.2, 0.2, 0])
        b2 = yazi(n_jarvis, 64, AMBER, True).move_to([3.2, 0.2, 0])
        e1 = yazi("satır sınırı", 20, DIM).move_to([-3.2, -0.8, 0])
        e2 = yazi("satır sınırı", 20, DIM).move_to([3.2, -0.8, 0])
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.6)
        self.play(FadeIn(b1), FadeIn(e1), FadeIn(b2), FadeIn(e2), run_time=0.8)
        self.wait(2.3)
        a = self.altyazi("Jarvis: işi dağıtan ana ajan. Sınır aşımı arıza sayılır.", eski=a)
        nt = yazi("sınır aşılırsa: arıza kaydı açılır", 20, RED).move_to([0, -1.8, 0])
        self.play(FadeIn(nt), run_time=0.5)
        self.wait(3.0)
        self.temizle(s1, s2, b1, b2, e1, e2, nt)

        # 3. Yetki: iki katman
        a = self.altyazi("Yetki iki katmanlıdır: kimin neye karar verdiği yazılıdır.", eski=a)
        self.wait(2.0)
        c1 = kutu("Katman 1: yalnız Salih karar verir", 5.8, 0.8, AMBER, 19).move_to([-3.2, 2.3, 0])
        c2 = kutu("Katman 2: ajan yapar, kaydeder", 5.8, 0.8, GREEN, 19).move_to([3.2, 2.3, 0])
        self.play(FadeIn(c1), FadeIn(c2), run_time=0.6)
        sol = ["kurallar", "silme", "geri alınması zor iş", "dışarı çıkan iş", "para", "rol"]
        sag = ["ajan işi yapar", "yaptığını kaydeder", "Salih beğenmezse geri alır"]
        gs = VGroup()
        for i, m in enumerate(sol):
            t = yazi("· " + m, 19, INK)
            t.move_to([-3.2, 1.4 - i * 0.5, 0])
            t.align_to(c1, LEFT).shift(RIGHT * 0.6)
            gs.add(t)
        gg = VGroup()
        for i, m in enumerate(sag):
            t = yazi("· " + m, 19, INK)
            t.move_to([3.2, 1.4 - i * 0.5, 0])
            t.align_to(c2, LEFT).shift(RIGHT * 0.6)
            gg.add(t)
        self.play(LaggedStart(*[FadeIn(t) for t in gs], lag_ratio=0.35), run_time=2.4)
        self.play(LaggedStart(*[FadeIn(t) for t in gg], lag_ratio=0.4), run_time=1.6)
        self.wait(1.0)
        a = self.altyazi("Salih: sistemin tek karar vericisi, yani yönetici.", eski=a)
        self.wait(2.4)
        a = self.altyazi("Katman 1 ve 2 farkı: önce onay mı, sonra geri alma mı.", eski=a)
        self.wait(2.4)
        self.temizle(c1, c2, gs, gg)

        # 4. Ajan kural yazamaz
        a = self.altyazi("Ajan kural yazamaz; yalnız kural adayı sunar.", eski=a)
        adlar = ["Ajan", "Kural adayı", "Salih imzalar", "Kural kitabı"]
        renkler = [CYAN, DIM, AMBER, GREEN]
        kutular = VGroup(*[kutu(m, 2.5, 0.9, r, 19) for m, r in zip(adlar, renkler)])
        kutular.arrange(RIGHT, buff=0.55).move_to([0, 0.6, 0])
        oklar = VGroup(*[Arrow(kutular[i].get_right(), kutular[i + 1].get_left(), buff=0.05, color=INK,
                               stroke_width=3, max_tip_length_to_length_ratio=0.4)
                         for i in range(3)])
        for i in range(4):
            if i > 0:
                self.play(GrowArrow(oklar[i - 1]), FadeIn(kutular[i]), run_time=0.7)
            else:
                self.play(FadeIn(kutular[i]), run_time=0.6)
            self.wait(0.6)
        self.wait(1.0)
        tn = yazi("kural adayı: önerilen kural taslağı", 20, DIM).move_to([0, -1.0, 0])
        self.play(FadeIn(tn), run_time=0.5)
        self.wait(2.2)
        a = self.altyazi("İmza yoksa kural kitabına girmez; Salih imzayı atmadan kural olmaz.", eski=a, boy=19)
        self.wait(2.6)
        self.temizle(kutular, oklar, tn)

        # 5. Makine denetimi
        a = self.altyazi("Bazı kurallar makinenin denetleyebileceği biçimde de yazılıdır.", eski=a, boy=19)
        self.wait(2.0)
        lk = kutu("%s hüküm dosyası" % n_lean, 4.6, 1.0, AMBER, 22).move_to([0, 1.7, 0])
        self.play(FadeIn(lk), run_time=0.6)
        lt = yazi("Lean: kuralı kesin yazan, makinenin okuduğu dil", 18, DIM).move_to([0, 0.8, 0])
        self.play(FadeIn(lt), run_time=0.5)
        self.wait(2.2)
        k1 = kutu("kural çiğnenir", 3.2, 0.9, RED, 20).move_to([-2.6, -0.5, 0])
        k2 = kutu("iş otomatik durur", 3.2, 0.9, GREEN, 20).move_to([2.6, -0.5, 0])
        ok = Arrow(k1.get_right(), k2.get_left(), buff=0.05, color=INK, stroke_width=3,
                   max_tip_length_to_length_ratio=0.4)
        self.play(FadeIn(k1), run_time=0.5)
        self.play(GrowArrow(ok), FadeIn(k2), run_time=0.7)
        self.wait(1.5)
        a = self.altyazi("İnsan fark etmese de makine durdurur: kural kağıtta kalmaz.", eski=a, boy=19)
        self.wait(3.0)

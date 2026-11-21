from stil import *


def virgul(x):
    return ("%.2f" % x).replace(".", ",")


def sigdir(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


class Bolum3(Bolum):
    NO = 3
    BASLIK = "Kategorik değişken ve hedef sızıntısı"

    def govde(self):
        sehirler = []
        for r in VERI:
            if r["sehir"] not in sehirler:
                sehirler.append(r["sehir"])

        # ---------- 1. Sorun ----------
        mini = tablo(["sehir", "aldi"], [[r["sehir"], r["aldi"]] for r in VERI[:4]], 18, 1.6, 0.42)
        mini.move_to([-3.3, 0.9, 0])
        soru = yazi("sehir < ?", 30, AMBER)
        kutu = SurroundingRectangle(soru, color=AMBER, buff=0.3)
        agac = VGroup(soru, kutu).move_to([3.0, 0.9, 0])
        capraz = Cross(kutu, stroke_color=RED, stroke_width=6)
        a = self.altyazi("Karar ağacı \"özellik < eşik\" diye sorar. Şehir sayı değil.")
        self.play(FadeIn(mini), FadeIn(agac), run_time=0.8)
        self.play(Create(capraz), run_time=0.7)
        self.wait(2.0)
        tanim = sigdir(yazi("Kategorik özellik: değeri sayı değil, etiket olan sütun.", 20, GREEN), 12.5)
        tanim.move_to([0, -1.4, 0])
        a = self.altyazi("Böyle sütuna kategorik özellik denir. Örnek: sehir.", eski=a)
        self.play(FadeIn(tanim), run_time=0.6)
        self.wait(2.5)
        self.play(FadeOut(mini), FadeOut(agac), FadeOut(capraz), FadeOut(tanim), FadeOut(a), run_time=0.5)

        # ---------- 2. One-hot ----------
        oh = tablo(["sehir"] + sehirler, [[s] + [1 if s == c else 0 for c in sehirler] for s in sehirler],
                   18, 1.6, 0.46)
        oh.move_to([0, 0.7, 0])
        a = self.altyazi("Kaba çözüm: her şehre ayrı bir 0/1 sütunu (one-hot).")
        self.play(FadeIn(oh), run_time=0.8)
        self.wait(2.0)
        # eşleşen hücreleri vurgula
        for i in range(len(sehirler)):
            hucre = oh[i + 1][i + 1]
            hucre.set_color(GREEN)
        self.play(*[Indicate(oh[i + 1][i + 1], color=GREEN) for i in range(len(sehirler))], run_time=0.8)
        say = sigdir(yazi("%d şehir = %d sütun" % (len(sehirler), len(sehirler)), 24, AMBER), 12)
        say.move_to([0, -1.5, 0])
        self.play(FadeIn(say), run_time=0.5)
        self.wait(1.2)
        a = self.altyazi("Her satırda yalnız bir 1 var. Sütun sayısı kategori sayısı kadar.", eski=a)
        self.wait(2.0)
        coksay = sigdir(yazi("Binlerce kategori = binlerce sütun: tablo şişer.", 24, RED), 12.5)
        coksay.move_to([0, -2.2, 0])
        self.play(FadeIn(coksay), run_time=0.5)
        self.wait(2.5)
        self.play(FadeOut(oh), FadeOut(say), FadeOut(coksay), FadeOut(a), run_time=0.5)

        # ---------- 3. Hedef istatistiği ----------
        kodlar = acgozlu_hedef_istatistigi()
        tb = tablo(["sehir", "aldi", "kod"],
                   [[r["sehir"], r["aldi"], virgul(kodlar[i])] for i, r in enumerate(VERI)],
                   17, 1.5, 0.36)
        tb.move_to([-3.6, 0.2, 0])
        for sg in tb[1:]:
            sg[2].set_color(GREEN)
        a = self.altyazi("Daha iyi fikir: şehri, o şehirdeki hedef ortalamasıyla değiştir.")
        ilk = VGroup(*[VGroup(sg[0], sg[1]) for sg in tb])
        self.play(FadeIn(ilk), run_time=0.8)
        self.wait(1.0)
        self.play(*[FadeIn(sg[2]) for sg in tb], run_time=0.8)
        yan = VGroup(
            yazi("Hedef istatistiği", 22, CYAN, True),
            yazi("(target statistic):", 20, CYAN),
            yazi("sehir yerine, o şehirdeki", 19),
            yazi("aldi ortalaması yazılır.", 19),
            yazi("Bir sayı: ağaç artık", 19),
            yazi("\"kod < eşik\" diye sorabilir.", 19),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        sigdir(yan, 6.2)
        yan.move_to([3.1, 0.7, 0])
        self.play(FadeIn(yan), run_time=0.6)
        self.wait(3.0)

        # ---------- 4. Sızıntı ----------
        k = 6  # Bursa, aldi = 1
        sehir_k = VERI[k]["sehir"]
        ayni = [q["aldi"] for q in VERI if q["sehir"] == sehir_k]
        a = self.altyazi("Kusur: kodu hesaplarken satırın kendi hedefi de kullanıldı.", RED, eski=a)
        cerceve = SurroundingRectangle(tb[k + 1], color=RED, buff=0.08)
        self.play(FadeOut(yan), Create(cerceve), run_time=0.7)
        ok = Arrow(tb[k + 1][1].get_right() + RIGHT * 0.12, tb[k + 1][2].get_left() + LEFT * 0.12,
                   buff=0, color=RED, stroke_width=3, max_tip_length_to_length_ratio=0.3)
        self.play(Create(ok), run_time=0.7)
        liste = " ve ".join(str(v) for v in ayni)
        islem = " + ".join(str(v) for v in ayni)
        sag = VGroup(
            yazi("%s satırlarının aldi değerleri:" % sehir_k, 19),
            yazi(liste, 22, AMBER, True),
            yazi("kod = (%s) / %d = %s" % (islem, len(ayni), virgul(sum(ayni) / len(ayni))), 22, GREEN),
            yazi("Bu satırın kendi aldi değeri (%d)" % VERI[k]["aldi"], 19, RED),
            yazi("ortalamaya girdi: hedef sızıntısı", 19, RED),
            yazi("(target leakage).", 19, RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        sigdir(sag, 6.3)
        sag.move_to([3.2, 0.6, 0])
        self.play(FadeIn(sag), run_time=0.6)
        self.wait(4.0)
        a = self.altyazi("Model cevabın bir kısmını koddan görür. Eğitimde parlak, yeni veride zayıf.", eski=a)
        self.wait(3.0)

        # uç örnek
        self.play(FadeOut(sag), FadeOut(ok), FadeOut(cerceve), run_time=0.5)
        uc = VGroup(
            yazi("Uç örnek: her satırın şehri benzersiz olsaydı", 19),
            yazi("ortalama tek bir değerden çıkardı:", 19),
            formul(r"\mathrm{kod} = \mathrm{aldi}", 36, GREEN),
            yazi("Kod = hedefin kendisi.", 20, AMBER),
            yazi("Eğitimde kusursuz, yeni veride başarısız.", 19, RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        sigdir(uc, 6.3)
        uc.move_to([3.2, 0.6, 0])
        a = self.altyazi("Uç durumda sızıntı tamdır: kod hedefi doğrudan söyler.", eski=a)
        self.play(FadeIn(uc), run_time=0.6)
        self.wait(5.0)

        # ---------- 5. Kapanış sorusu ----------
        self.play(FadeOut(tb), FadeOut(uc), FadeOut(a), run_time=0.5)
        soru = VGroup(
            yazi("Bir satırın kodunu,", 28, AMBER, True),
            yazi("o satırın hedefini görmeden", 28, AMBER, True),
            yazi("nasıl hesaplarız?", 28, AMBER, True),
        ).arrange(DOWN, buff=0.25).move_to([0, 0.4, 0])
        self.play(FadeIn(soru), run_time=0.7)
        a = self.altyazi("Cevap bir sonraki bölümde.")
        self.wait(3.0)

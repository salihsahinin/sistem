from yardim import *


class Bolum3(Soru):
    NO = 3
    BASLIK = "Risk-nötr olasılık var mı, arbitraj var mı · vize 2021, soru 1"
    HAFTA = "hafta 3-4"

    def govde(self):
        r = 0.1
        p = (100 * 1.1 - 80) / (120 - 80)      # 0,75
        q = (120 * 1.1 - 90) / (130 - 90)      # 1,05
        s = (80 * 1.1 - 70) / (82 - 70)        # 1,5
        SOL, UST, GEN, YUK = 0.2, 1.95, 6.3, 4.3

        # ---------- soru: tablo ----------
        tah = formul(r"A(0) = 100,\quad A(1) = 110,\quad A(2) = 121", boy=38, renk=SARI)
        hucre = [yazi("senaryo", 22, DIM), formul("S(0)", boy=32, renk=MAVI), formul("S(1)", boy=32, renk=MAVI),
                 formul("S(2)", boy=32, renk=MAVI)]
        for ad, sat in zip([r"\omega_1", r"\omega_2", r"\omega_3", r"\omega_4"],
                           [(100, 120, 130), (100, 120, 90), (100, 80, 82), (100, 80, 70)]):
            hucre.append(formul(ad, boy=34, renk=MOR))
            hucre += [formul(str(v), boy=34) for v in sat]
        tablo = VGroup(*hucre).arrange_in_grid(rows=5, cols=4, buff=(0.75, 0.28))
        sa = VGroup(yazi("a)", 26, TURUNCU, True), yazi("Mümkünse her senaryonun risk-nötr olasılığını bul.", 26)
                    ).arrange(RIGHT, buff=0.2)
        sb = VGroup(yazi("b)", 26, TURUNCU, True), yazi("Arbitraj fırsatı var mı? Gerekçele.", 26)).arrange(RIGHT, buff=0.2)
        sik = VGroup(sa, sb).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        VGroup(tah, tablo, sik).arrange(DOWN, buff=0.42).move_to([0, 0.15, 0])
        self.adim(tah, "Soru 3: 2021 vizesinin birinci sorusu. Tahvil: 100, 110, 121.")
        self.adim(tablo, "Hisse dört senaryodan birini izler. Her satır bir senaryo: bugün, 1. an, 2. an.")
        self.adim(sik, "a: mümkünse her senaryonun risk-nötr olasılığı. b: arbitraj var mı?",
                  "Öğrenci çözümünde a tam, b yanlıştı: 10 üzerinden 5. b'ye dikkat edeceğiz.")
        self.sil(sik)

        # ---------- tablo -> ağaç ----------
        a = Agac([[100], [120, 80], [130, 90, 82, 70]], birlesen=False, dx=2.0, dy=1.15, boy=32, renk=MAVI)
        a.move_to([0, -0.45, 0])
        a.shift(RIGHT * (-6.45 - a.get_left()[0]))
        D, L = a.dugum, a.dal
        om = VGroup(*[formul(r"\omega_%d" % (i + 1), boy=28, renk=MOR).next_to(D[2][i], RIGHT, buff=0.25)
                      for i in range(4)])
        self.anlat("Tabloyu ağaca çevir. ω1 ve ω2 ilk adımda 120'ye çıkar; ω3 ve ω4 80'e iner.", bekle=0)
        self.play(FadeOut(tablo), tah.animate.scale(0.74).move_to([0, 2.62, 0]), run_time=0.7)
        self.play(FadeIn(a.duzey(0)), FadeIn(a.duzey(1)), run_time=0.7)
        self.play(FadeIn(a.duzey(2)), FadeIn(om), run_time=0.7)
        self.wait(2.6)
        self.anlat("120'den sonra 130 ya da 90. 80'den sonra 82 ya da 70.")

        # ---------- faiz ve kural ----------
        r1 = formul(r"1 + r = \dfrac{A(1)}{A(0)} = \dfrac{110}{100} = 1{,}1", boy=34, renk=SARI)
        r2 = fy(r"\dfrac{A(2)}{A(1)} = \dfrac{121}{110} = 1{,}1", "ikinci adımda da aynı", renk=SARI)
        r3 = formul(r"r = 0{,}1", boy=38, renk=SARI)
        r4 = formul(r"E_*\big(S(n+1) \mid S(n)\big) = S(n)\,(1+r)", boy=34, renk=TURUNCU)
        sutun(r1, r2, r3, r4, sol=SOL, ust=UST, gen=GEN, yuk=YUK, aralik=0.36)
        self.adim(r1, "Önce faizi bul. Tahvil 100'den 110'a çıkıyor: 1 + r = 1,1.")
        self.adim(r2, "İkinci adımda 110'dan 121: yine 1,1.")
        self.adim(r3, "Demek ki her adımda r = 0,1.")
        self.adim(r4, "Risk-nötr olasılığın tanımı: her düğümde beklenen sonraki fiyat = şimdiki fiyat çarpı (1 + r).",
                  "Yani risk-nötr dünyada hisse de ortalamada banka kadar kazandırır.",
                  "Ağaçta dallanan üç düğüm var: 100, 120 ve 80. Üçü için ayrı denklem kuracağız.")
        self.sil(r1, r2, r3)
        self.play(r4.animate.scale(0.8).move_to([SOL, UST, 0], aligned_edge=UL), run_time=0.5)
        ALT = r4.get_bottom()[1] - 0.4

        def odakla(parcalar):
            self.play(a.animate.set_opacity(0.25), om.animate.set_opacity(0.25), run_time=0.4)
            self.play(*[x.animate.set_opacity(1) for x in parcalar], run_time=0.4)

        # ---------- kök düğüm ----------
        e1 = formul(r"120\,p + 80\,(1-p) = 100 \cdot 1{,}1", boy=34)
        e2 = formul(r"120\,p + 80 - 80\,p = 110", boy=34)
        e3 = formul(r"40\,p = 30", boy=34)
        e4 = fy(r"p_* = %s" % kisa(p), "0 ile 1 arasında: uygun", renk=YESIL, boy=38)
        sutun(e1, e2, e3, e4, sol=SOL, ust=ALT, gen=GEN, yuk=3.3, aralik=0.36)
        odakla([D[0][0], D[1][0], D[1][1], L[(0, 0, "u")], L[(0, 0, "d")]])
        self.anlat("Kök düğüm: fiyat 100. Yukarı olasılığına p diyelim; aşağı 1 − p olur.")
        self.adim(e1, "Beklenen sonraki fiyat: 120 çarpı p artı 80 çarpı (1 − p).",
                  "Bu, 100 çarpı 1,1 = 110'a eşit olmalı.")
        self.adim(e2, "Parantezi aç: 120p + 80 − 80p = 110.")
        self.adim(e3, "p'leri topla, 80'i karşıya at: 40p = 30.")
        pu = a.dal_etiket(0, 0, "u", kisa(p), boy=26)
        pd = a.dal_etiket(0, 0, "d", kisa(1 - p), boy=26)
        self.adim(e4, "p = 0,75. Aşağı olasılığı 0,25. Sıfır ile bir arasında: bu düğümde sorun yok.",
                  ek=[FadeIn(pu), FadeIn(pd)])
        self.sil(e1, e2, e3, e4)

        # ---------- 120 düğümü ----------
        f1 = formul(r"130\,q + 90\,(1-q) = 120 \cdot 1{,}1 = 132", boy=34)
        f2 = formul(r"40\,q + 90 = 132 \;\;\Rightarrow\;\; 40\,q = 42", boy=34)
        f3 = fy(r"q_* = %s" % kisa(q), "1'den büyük: olasılık olamaz", renk=KIRMIZI, boy=38)
        f4 = formul(r"u = \dfrac{130}{120} - 1 \approx 0{,}08 \;<\; r = 0{,}1", boy=34, renk=KIRMIZI)
        sutun(f1, f2, f3, f4, sol=SOL, ust=ALT, gen=GEN, yuk=3.3, aralik=0.36)
        odakla([D[1][0], D[2][0], D[2][1], L[(1, 0, "u")], L[(1, 0, "d")], om[0], om[1]])
        self.anlat("120 düğümü. Yukarı olasılığına q diyelim.")
        self.adim(f1, "130q + 90(1 − q), 120 çarpı 1,1 = 132'ye eşit olmalı.")
        self.adim(f2, "Aç ve topla: 40q + 90 = 132. Buradan 40q = 42.")
        qu = a.dal_etiket(1, 0, "u", kisa(q), boy=26, renk=KIRMIZI)
        qd = a.dal_etiket(1, 0, "d", kisa(1 - q), boy=26, renk=KIRMIZI)
        self.adim(f3, "q = 1,05. Olasılık 1'den büyük olamaz! Aşağı dal da −0,05 çıkar.",
                  ek=[FadeIn(qu), FadeIn(qd)])
        self.adim(f4, "Neden? Bu düğümde hissenin en iyi getirisi 130/120 − 1, yaklaşık yüzde 8.",
                  "Faiz yüzde 10. Yani r > u: Soru 2'deki d < r < u koşulu bozuk.",
                  "En iyi durumda hisse 130 eder; banka 132 verir. Ortalama asla 132 olamaz.")
        self.sil(f1, f2, f3, f4)

        # ---------- 80 düğümü ----------
        g1 = formul(r"82\,s + 70\,(1-s) = 80 \cdot 1{,}1 = 88", boy=34)
        g2 = formul(r"12\,s + 70 = 88 \;\;\Rightarrow\;\; 12\,s = 18", boy=34)
        g3 = fy(r"s_* = %s" % kisa(s), "yine 1'den büyük", renk=KIRMIZI, boy=38)
        g4 = formul(r"u = \dfrac{82}{80} - 1 = 0{,}025 \;<\; r = 0{,}1", boy=34, renk=KIRMIZI)
        sutun(g1, g2, g3, g4, sol=SOL, ust=ALT, gen=GEN, yuk=3.3, aralik=0.36)
        odakla([D[1][1], D[2][2], D[2][3], L[(1, 1, "u")], L[(1, 1, "d")], om[2], om[3]])
        self.anlat("80 düğümü. Yukarı olasılığına s diyelim.")
        self.adim(g1, "82s + 70(1 − s), 80 çarpı 1,1 = 88'e eşit olmalı.")
        self.adim(g2, "12s + 70 = 88. Buradan 12s = 18.")
        su = a.dal_etiket(1, 1, "u", kisa(s), boy=26, renk=KIRMIZI)
        sd = a.dal_etiket(1, 1, "d", kisa(1 - s), boy=26, renk=KIRMIZI)
        self.adim(g3, "s = 1,5. Aşağı dal −0,5.", ek=[FadeIn(su), FadeIn(sd)])
        self.adim(g4, "Sebep aynı: en iyi getiri yüzde 2,5; faizin altında.")
        self.sil(g1, g2, g3, g4, r4)
        self.play(a.animate.set_opacity(1), om.animate.set_opacity(1), run_time=0.5)

        # ---------- senaryo olasılıkları ----------
        w0 = yazi("senaryo olasılığı = yol üzerindeki dalların çarpımı", 23, MOR)
        w1 = formul(r"P_*(\omega_1) = p_*\,q_* = 0{,}75 \cdot 1{,}05 = %s" % yuv(p * q), boy=32)
        w2 = formul(r"P_*(\omega_2) = p_*(1-q_*) = 0{,}75 \cdot (-0{,}05) = %s" % yuv(p * (1 - q)), boy=32, renk=KIRMIZI)
        w3 = formul(r"P_*(\omega_3) = (1-p_*)\,s_* = 0{,}25 \cdot 1{,}5 = %s" % yuv((1 - p) * s), boy=32)
        w4 = formul(r"P_*(\omega_4) = (1-p_*)(1-s_*) = 0{,}25 \cdot (-0{,}5) = %s" % yuv((1 - p) * (1 - s)),
                    boy=32, renk=KIRMIZI)
        w5 = yazi("a) Negatif olasılık olmaz: risk-nötr olasılık yoktur.", 24, TURUNCU, True)
        sutun(w0, w1, w2, w3, w4, w5, sol=SOL, ust=UST, gen=GEN, yuk=YUK, aralik=0.38)
        self.adim(w0, "Soru senaryo olasılıklarını istiyor.",
                  "Bir senaryonun olasılığı, yolu üzerindeki dal olasılıklarının çarpımıdır.")
        self.adim(w1, "ω1: yukarı, yukarı. 0,75 çarpı 1,05 = 0,79.")
        self.adim(w2, "ω2: yukarı, aşağı. 0,75 çarpı (1 − 1,05) = 0,75 çarpı (−0,05) = −0,04.")
        self.adim(w3, "ω3: aşağı, yukarı. 0,25 çarpı 1,5 = 0,38.")
        self.adim(w4, "ω4: aşağı, aşağı. 0,25 çarpı (−0,5) = −0,13.")
        self.anlat("Toplamları 1 ediyor; ama ikisi negatif. Negatif olasılık olmaz.")
        self.adim(w5, "a şıkkının cevabı: bu modelde risk-nötr olasılık yoktur. Soru da 'mümkünse' diyordu.",
                  "Hesabı yine de göster: puan hesabın kendisinde.")
        self.cerceve(w5)
        self.wait(0.8)
        self.temizle(a, om, pu, pd, qu, qd, su, sd, tah)

        # ---------- b) arbitraj ----------
        b0 = VGroup(yazi("b)", 27, TURUNCU, True), yazi("Arbitraj var mı?  Evet.", 27, TURUNCU, True)).arrange(RIGHT, buff=0.2)
        b1 = yazi("arbitraj yok  ancak ve ancak  risk-nötr olasılık var", 22, MOR)
        b2 = yazi("1. anda: 1 hisse açığa sat, parayı tahvile yatır.", 23)
        b3 = yf("hisse 120 ise:", r"120 \cdot 1{,}1 = 132", SARI, boy=32, yboy=22)
        b4 = formul(r"132 - 130 = +2 \qquad 132 - 90 = +42", boy=34, renk=YESIL)
        b5 = yf("hisse 80 ise:", r"80 \cdot 1{,}1 = 88", SARI, boy=32, yboy=22)
        b6 = formul(r"88 - 82 = +6 \qquad 88 - 70 = +18", boy=34, renk=YESIL)
        b7 = yazi("Sıfır sermaye, dört senaryoda da kâr: arbitraj.", 24, YESIL, True)
        sutun(b0, b1, b2, b3, b4, b5, b6, b7, sol=SOL, ust=UST, gen=GEN, yuk=YUK, aralik=0.3)
        self.adim(b0, "b şıkkı: arbitraj var mı? Cevap evet.")
        self.adim(b1, "Temel teorem: arbitraj yoktur, ancak ve ancak risk-nötr olasılık varsa.",
                  "Risk-nötr olasılık yok; o hâlde arbitraj var.",
                  "Dikkat: öğrenci burada yalnız teoremi yazıp bırakmış ve puan kaybetmiş. Stratejiyi de göster.")
        self.adim(b2, "Strateji Soru 2'deki Durum 1: r, u'dan büyük. Hisseyi açığa sat, parayı tahvile yatır.",
                  "Bunu 1. anda yap; çünkü koşul 1. andaki düğümlerde bozuk.")
        self.adim(b3, "1. anda hisse 120 ise: sat, 120'yi tahvile koy. 2. anda 132 olur.")
        self.adim(b4, "Hisseyi 130'a ya da 90'a geri alırsın. Elinde 2 ya da 42 dolar kalır.")
        self.adim(b5, "Hisse 80 ise aynısı: 80'i tahvile koy, 88 olur.")
        self.adim(b6, "82'ye ya da 70'e geri alırsın. 6 ya da 18 dolar kalır.")
        self.adim(b7, "Başta hiç para koymadın; dört senaryonun dördünde de kâr ettin. Bu arbitrajdır.")
        self.cerceve(b7, YESIL)
        self.anlat("Özet: a) risk-nötr olasılık yok. b) arbitraj var; kanıtı bu strateji.")

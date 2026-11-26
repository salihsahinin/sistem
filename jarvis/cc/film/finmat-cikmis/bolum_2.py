from yardim import *


class Bolum2(Soru):
    NO = 2
    BASLIK = "Arbitraj ilkesi: d < r < u olduğunu gösteriniz"
    HAFTA = "hafta 1-3"

    def govde(self):
        # ---------- soru kartı ----------
        s1 = yazi("Tek adımlı binom modelinde arbitraj yoksa", 30)
        s2 = formul(r"d < r < u", boy=56, renk=TURUNCU)
        s3 = yazi("olduğunu gösteriniz.", 30)
        m1 = formul(r"S(1) = S(0)(1+u) \;\;\text{ya da}\;\; S(0)(1+d), \qquad d < u", boy=34, renk=MAVI)
        m2 = formul(r"A(1) = A(0)(1+r)", boy=34, renk=SARI)
        kart = VGroup(s1, s2, s3, m1, m2).arrange(DOWN, buff=0.38).move_to([0, 0.2, 0])
        self.adim(VGroup(s1, s2, s3), "Soru 2: sınıfın beklediği soru. Arbitraj ilkesinden d < r < u koşulunu göster.",
                  "Çıkmış sorularda doğrudan yok; ama vize 2021 soru 1 tam bu koşulun bozulduğu örnek.")
        self.adim(m1, "Model: hisse bir adımda ya u kadar kazandırır ya d kadar. d küçük olan.")
        self.adim(m2, "Banka (tahvil) kesin r kadar kazandırır.")
        self.sil(kart)

        # ---------- arbitraj tanımı ----------
        t0 = yazi("Arbitraj: şu üç koşulu sağlayan portföy", 28, TURUNCU, True)
        t1 = fy(r"V(0) = 0", "başlangıçta cepten para çıkmaz", boy=40, yboy=24)
        t2 = fy(r"V(1) \ge 0", "sonda hiçbir senaryoda zarar yok", boy=40, yboy=24)
        t3 = fy(r"V(1) > 0", "en az bir senaryoda kazanç var", boy=40, yboy=24)
        t4 = yazi("Arbitraj ilkesi: piyasada böyle bir portföy yoktur.", 26, YESIL)
        sutun(t0, t1, t2, t3, t4, sol=-4.6, ust=2.3, aralik=0.5, gen=10.5)
        self.adim(t0, "Önce tanım. V, portföyün değeri demek: elindeki hisse artı bankadaki para.",
                  "Arbitraj: parasız başlayıp, hiç zarar etmeden, kazanma ihtimali olan portföy.")
        self.adim(t1, "Bir: başlangıç değeri sıfır. Kendi paranı koymuyorsun.")
        self.adim(t2, "İki: bir adım sonra, hangi senaryo gelirse gelsin değer eksi değil.")
        self.adim(t3, "Üç: en az bir senaryoda değer kesin artı.")
        self.adim(t4, "Arbitraj ilkesi: piyasada bedava para yoktur. İspatta bunu kullanacağız.")
        self.sil(t0, t1, t2, t3, t4)

        # ---------- sezgi: sayı doğrusu ----------
        def X(k):
            return (k - 0.05) * 16.0

        Y = 1.55
        eksen = Line([-5.6, Y, 0], [5.6, Y, 0], color=CIZGI, stroke_width=2.5)
        aralik = Line([X(-0.1), Y, 0], [X(0.2), Y, 0], color=MAVI, stroke_width=9)
        cd = Line([X(-0.1), Y - 0.22, 0], [X(-0.1), Y + 0.22, 0], color=KIRMIZI, stroke_width=4)
        cu = Line([X(0.2), Y - 0.22, 0], [X(0.2), Y + 0.22, 0], color=YESIL, stroke_width=4)
        ld = formul(r"d = -0{,}1", boy=32, renk=KIRMIZI).next_to(cd, DOWN, buff=0.15)
        lu = formul(r"u = 0{,}2", boy=32, renk=YESIL).next_to(cu, DOWN, buff=0.15)
        la = yazi("hissenin getirisi: iki uçtan biri", 20, MAVI).move_to([X(0.05), Y - 0.95, 0])
        nokta = Dot([X(0.1), Y, 0], radius=0.13, color=SARI)
        lr = formul(r"r", boy=40, renk=SARI).next_to(nokta, UP, buff=0.15)
        rg = VGroup(nokta, lr)
        self.adim(VGroup(eksen, aralik, cd, cu, ld, lu, la),
                  "Sezgi için sayı doğrusu. Hissenin getirisi iki uçtan biridir: d ya da u.",
                  "Örnek sayılar: d = −0,1 ve u = 0,2. Hisse bugün 100 dolar olsun.")
        d0 = VGroup(formul(r"d < r < u", boy=40, renk=YESIL), yazi("arbitraj yok", 26, YESIL)).arrange(RIGHT, buff=0.4)
        d0.move_to([0, -0.6, 0])
        self.adim(rg, "Bankanın faizi r kesindir. r aralığın içinde olsun, örneğin 0,1.",
                  "Hisse yükselirse bankayı geçer; düşerse bankanın gerisinde kalır.")
        self.adim(d0, "Kesin kazanan yok. Bedava para da yok.")
        self.sil(d0)
        # r > u
        self.anlat("Şimdi r'yi u'nun sağına taşı: r = 0,25.", bekle=0)
        self.play(rg.animate.shift(RIGHT * (X(0.25) - X(0.1))), run_time=1.0)
        self.wait(1.4)
        a1 = yazi("r > u: banka her durumda hisseyi yener.", 26, KIRMIZI, True)
        a2 = yazi("Hisseyi açığa sat (+100), 100'ü bankaya yatır.", 24)
        a3 = formul(r"100 \cdot 1{,}25 = 125", boy=36, renk=SARI)
        a4 = formul(r"125 - 120 = +5 \qquad\quad 125 - 90 = +35", boy=36, renk=YESIL)
        sutun(a1, a2, a3, a4, sol=-4.2, ust=0.35, aralik=0.3, gen=10, yuk=2.7)
        self.adim(a1, "Banka yüzde 25 veriyor; hisse en iyi durumda yüzde 20. Banka hep önde.")
        self.adim(a2, "Açığa satış: elinde olmayan hisseyi ödünç alıp satmak; sonra geri alıp iade etmek.",
                  "Hisseyi açığa sat, eline 100 dolar geçer. Bunu bankaya yatır.")
        self.adim(a3, "Bir adım sonra banka 125 verir.")
        self.adim(a4, "Hisseyi geri almak için 120 ya da 90 ödersin. Elinde 5 ya da 35 kalır.",
                  "Sıfır parayla başladın, iki durumda da kazandın: arbitraj.")
        self.sil(a1, a2, a3, a4)
        # r < d
        self.anlat("Şimdi r'yi d'nin soluna taşı: r = −0,15.", bekle=0)
        self.play(rg.animate.shift(RIGHT * (X(-0.15) - X(0.25))), run_time=1.2)
        self.wait(1.2)
        b1 = yazi("r < d: hisse her durumda bankayı yener.", 26, KIRMIZI, True)
        b2 = yazi("Bankadan 100 borç al, 1 hisse al.", 24)
        b3 = formul(r"100 \cdot 0{,}85 = 85", boy=36, renk=SARI)
        b4 = formul(r"120 - 85 = +35 \qquad\quad 90 - 85 = +5", boy=36, renk=YESIL)
        sutun(b1, b2, b3, b4, sol=-4.2, ust=0.35, aralik=0.3, gen=10, yuk=2.7)
        self.adim(b1, "Bu kez hisse en kötü durumda bile bankadan iyi.")
        self.adim(b2, "Tersini yap: bankadan 100 borç al, hisse al.")
        self.adim(b3, "Bir adım sonra borcun 85 olur.")
        self.adim(b4, "Hisse 120 ya da 90 eder. Borcu ödeyince 35 ya da 5 kalır: yine arbitraj.")
        self.anlat("Sezgi tamam. Şimdi aynısını harflerle, ispat olarak yazalım.")
        self.temizle()

        # ---------- ispat, durum 1 ----------
        def baslik(no, tex, strateji):
            return VGroup(yazi("Durum %d:" % no, 27, TURUNCU, True), formul(tex, boy=38, renk=TURUNCU),
                          yazi(strateji, 23)).arrange(RIGHT, buff=0.25)

        p0 = baslik(1, r"r \ge u", "olsun.  Strateji: 1 hisse açığa sat, S(0)'ı bankaya yatır.")
        p1 = fy(r"V(0) = -S(0) + S(0) = 0", "eksi bir hisse, artı nakit", boy=36)
        p2 = fy(r"V(1) = S(0)(1+r) - S(1)", "bankadaki para eksi geri alım fiyatı", boy=36)
        p3 = yf("yukarı:", r"V(1) = S(0)(1+r) - S(0)(1+u) = S(0)\,(r-u) \;\ge\; 0", boy=34)
        p4 = yf("aşağı:", r"V(1) = S(0)(1+r) - S(0)(1+d) = S(0)\,(r-d) \;>\; 0", boy=34)
        p5 = yazi("Zarar yok, bir durumda kesin kazanç var: arbitraj.", 26, KIRMIZI, True)
        sutun(p0, p1, p2, p3, p4, p5, sol=-6.3, ust=2.6, aralik=0.42, gen=12.6, yuk=4.9)
        self.adim(p0, "Durum 1: r, u'dan büyük ya da eşit olsun.",
                  "Strateji: bir hisse açığa sat; gelen S(0) kadar parayı bankaya yatır.")
        self.adim(p1, "Başlangıç değeri: eksi bir hisse, artı S(0) nakit. Toplam sıfır.")
        self.adim(p2, "Bir adım sonra bankadaki para S(0)(1 + r) oldu. Hisseyi S(1)'e geri alman gerek.")
        self.adim(p3, "Hisse yükseldiyse S(1) = S(0)(1 + u). S(0) parantezine al: S(0) çarpı (r − u).",
                  "r ≥ u olduğundan bu fark eksi olamaz.")
        self.adim(p4, "Hisse düştüyse fark S(0) çarpı (r − d).",
                  "r ≥ u ve u > d; demek ki r > d. Fark kesin artı.")
        self.adim(p5, "Hiçbir durumda zarar yok, aşağı durumda kesin kazanç var. Bu arbitrajdır.")
        self.sil(p0, p1, p2, p3, p4, p5)

        # ---------- ispat, durum 2 ----------
        q0 = baslik(2, r"r \le d", "olsun.  Strateji: bankadan S(0) borç al, 1 hisse al.")
        q1 = fy(r"V(0) = S(0) - S(0) = 0", "artı bir hisse, eksi borç", boy=36)
        q2 = fy(r"V(1) = S(1) - S(0)(1+r)", "hissenin değeri eksi borç", boy=36)
        q3 = yf("yukarı:", r"V(1) = S(0)(1+u) - S(0)(1+r) = S(0)\,(u-r) \;>\; 0", boy=34)
        q4 = yf("aşağı:", r"V(1) = S(0)(1+d) - S(0)(1+r) = S(0)\,(d-r) \;\ge\; 0", boy=34)
        q5 = yazi("Yine arbitraj.", 26, KIRMIZI, True)
        son = VGroup(yazi("Arbitraj yoksa iki durum da olamaz:", 27), formul(r"d < r < u", boy=46, renk=TURUNCU)
                     ).arrange(RIGHT, buff=0.35)
        sutun(q0, q1, q2, q3, q4, q5, son, sol=-6.3, ust=2.6, aralik=0.36, gen=12.6, yuk=4.95)
        self.adim(q0, "Durum 2: r, d'den küçük ya da eşit olsun.",
                  "Strateji tersine döner: bankadan S(0) borç al, bir hisse al.")
        self.adim(q1, "Başlangıç değeri yine sıfır: bir hisse, eksi S(0) borç.")
        self.adim(q2, "Bir adım sonra: elinde S(1) değerinde hisse, S(0)(1 + r) borç var.")
        self.adim(q3, "Hisse yükseldiyse fark S(0) çarpı (u − r). u > d ≥ r olduğundan kesin artı.")
        self.adim(q4, "Hisse düştüyse fark S(0) çarpı (d − r). r ≤ d olduğundan eksi olamaz.")
        self.adim(q5, "Yine zarar yok, kazanç var: arbitraj.")
        self.adim(son, "İki durumda da arbitraj çıktı. Arbitraj ilkesi bunu yasaklar.",
                  "Demek ki r ne u'dan büyük-eşit ne d'den küçük-eşit olabilir: d < r < u.")
        ks = self.cerceve(son)
        self.anlat("Sınavda bu iki durum yeter. Tam puan için tersini de bir satırda göster.")
        self.sil(q0, q1, q2, q3, q4, q5, son, ks)

        # ---------- tersi ----------
        z0 = VGroup(yazi("Tersi:", 27, TURUNCU, True), formul(r"d < r < u", boy=38, renk=TURUNCU),
                    yazi("ise hiçbir portföy arbitraj olamaz.", 24)).arrange(RIGHT, buff=0.25)
        z1 = formul(r"V(0) = x\,S(0) + y\,A(0) = 0 \;\;\Rightarrow\;\; y\,A(0) = -x\,S(0)", boy=36)
        z2 = formul(r"V(1) = x\,S(1) + y\,A(0)(1+r) = x\,S(1) - x\,S(0)(1+r)", boy=36)
        z3 = VGroup(yf("yukarı:", r"V(1) = x\,S(0)\,(u-r)", boy=36), yf("aşağı:", r"V(1) = x\,S(0)\,(d-r)", boy=36)
                    ).arrange(RIGHT, buff=0.9)
        z4 = formul(r"u - r > 0 \qquad\qquad d - r < 0", boy=38, renk=MOR)
        z5 = yazi("İki sonuç zıt işaretli: biri kazandırıyorsa öbürü kaybettirir. Arbitraj yok.", 25, YESIL, True)
        sutun(z0, z1, z2, z3, z4, z5, sol=-6.3, ust=2.6, aralik=0.44, gen=12.6, yuk=4.9)
        self.adim(z0, "Tersi: d < r < u ise arbitraj yoktur.")
        self.adim(z1, "Herhangi bir portföy al: x hisse, y tahvil. Başlangıç değeri sıfır olsun.",
                  "O zaman tahvil tarafı, hisse tarafının eksisidir.")
        self.adim(z2, "Bir adım sonra hisse S(1) olur, tahvil (1 + r) ile çarpılır. y·A(0) yerine −x·S(0) yaz.")
        self.adim(z3, "S(1) yerine iki olasılığı koy: yukarıda x·S(0)·(u − r), aşağıda x·S(0)·(d − r).")
        self.adim(z4, "d < r < u olduğundan u − r artı, d − r eksi.")
        self.adim(z5, "x artıysa aşağıda zarar; x eksiyse yukarıda zarar; x sıfırsa kazanç yok.",
                  "Zararsız kazanç imkânsız: arbitraj yok. İspat tamam.")
        self.sil(z0, z1, z2, z3, z4, z5)

        # ---------- p* bağlantısı ----------
        r0 = yazi("Aynı koşulun öbür yüzü: risk-nötr olasılık", 27, TURUNCU, True)
        r1 = formul(r"p_* = \dfrac{r - d}{u - d}", boy=46, renk=MOR)
        r2 = formul(r"p_* > 0 \iff r - d > 0 \iff r > d", boy=38)
        r3 = formul(r"p_* < 1 \iff r - d < u - d \iff r < u", boy=38)
        r4 = formul(r"0 < p_* < 1 \iff d < r < u", boy=44, renk=TURUNCU)
        sutun(r0, r1, r2, r3, r4, sol=-4.3, ust=2.5, aralik=0.48, gen=10.5, yuk=4.8)
        self.adim(r0, "Son bağlantı: risk-nötr olasılık p yıldız.")
        self.adim(r1, "Formülü hatırla: (r − d) bölü (u − d). Payda artı, çünkü u > d.")
        self.adim(r2, "p yıldız sıfırdan büyüktür, ancak ve ancak r, d'den büyükse.")
        self.adim(r3, "p yıldız birden küçüktür, ancak ve ancak r, u'dan küçükse.")
        self.adim(r4, "Yani d < r < u demek, p yıldız gerçek bir olasılıktır demek.")
        self.cerceve(r4)
        self.anlat("Koşul bozulursa p yıldız 0-1 aralığından taşar. Soru 3'te tam bunu göreceğiz.")

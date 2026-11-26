---
tip: soru
soru: 3
baslik: "Risk-nötr olasılık var mı, arbitraj var mı"
hafta: "çıkmış soru: vize 2021 soru 1"
ham: "jarvis/cc/film/finmat-cikmis/bolum_3.py (Bolum3)"
durum: video
son_teyit: 2026-11-26
---
# S3 · Senaryo ağacında risk-nötr olasılık ve arbitraj (Scenario Tree, Risk-Neutral Probability and Arbitrage)

## Soru
Vize 2021, soru 1 (S3 soru-tablo). Tahvil: $A(0)=100$, $A(1)=110$, $A(2)=121$. Hisse dört senaryodan birini izler:

| senaryo | $S(0)$ | $S(1)$ | $S(2)$ |
|---|---|---|---|
| $\omega_1$ | 100 | 120 | 130 |
| $\omega_2$ | 100 | 120 | 90 |
| $\omega_3$ | 100 | 80 | 82 |
| $\omega_4$ | 100 | 80 | 70 |

- **a)** Mümkünse her senaryonun risk-nötr olasılığını bul.
- **b)** Arbitraj fırsatı var mı? Gerekçele.

**Not (öğrenci çözümü).** Klasördeki öğrenci çözümü b şıkkında yalnız temel teoremi yazmış ve soru 10 üzerinden 5 almıştır (S3 soru-tablo). Puanın b şıkkından kırıldığı Jarvis'in çıkarımıdır `[?]`; filmde de "a tam, b yanlıştı" diye anlatılır (S3 soru-tablo).

## Çözüm adımları
Kullanılan kavramlar: [[risk-notr-olasilik]], [[d-r-u-kosulu]], [[arbitraj]], [[aciga-satis]], [[binom-agaci]].

**1. Tablodan ağaca (S3 tablo-agac).** $\omega_1$ ve $\omega_2$ ilk adımda 120'ye çıkar; $\omega_3$ ve $\omega_4$ 80'e iner. 120'den sonra 130 ya da 90; 80'den sonra 82 ya da 70. Üç dallanan düğüm: 100, 120, 80.

**2. Faiz (S3 faiz-kural).**
$$1 + r = \frac{A(1)}{A(0)} = \frac{110}{100} = 1{,}1, \qquad \frac{A(2)}{A(1)} = \frac{121}{110} = 1{,}1, \qquad r = 0{,}1$$

**3. Risk-nötr kural (S3 faiz-kural).** Her düğümde:
$$E_*\big(S(n+1) \mid S(n)\big) = S(n)\,(1+r)$$
Yani risk-nötr dünyada hisse ortalamada banka kadar kazandırır. Üç düğüm için ayrı denklem kurulur. Bkz. [[kosullu-beklenen-deger]].

**4. Kök düğüm, fiyat 100 (S3 kok-dugum).** Yukarı olasılığı $p$, aşağı $1-p$:
$$120\,p + 80\,(1-p) = 100\cdot 1{,}1$$
$$120\,p + 80 - 80\,p = 110$$
$$40\,p = 30 \;\Rightarrow\; p_* = 0{,}75$$
Aşağı olasılığı $0{,}25$. Sıfır ile bir arasında: bu düğümde sorun yok.

**5. 120 düğümü (S3 dugum-120).** Yukarı olasılığı $q$:
$$130\,q + 90\,(1-q) = 120\cdot 1{,}1 = 132$$
$$40\,q + 90 = 132 \;\Rightarrow\; 40\,q = 42 \;\Rightarrow\; q_* = 1{,}05$$
1'den büyük: olasılık olamaz; aşağı dal $-0{,}05$ çıkar. Neden: bu düğümde hissenin en iyi getirisi
$$u = \frac{130}{120} - 1 \approx 0{,}08 \;<\; r = 0{,}1$$
Yani $r > u$; $d<r<u$ koşulu bozuk. En iyi durumda hisse 130 eder, banka 132 verir; ortalama 132 olamaz.

**6. 80 düğümü (S3 dugum-80).** Yukarı olasılığı $s$:
$$82\,s + 70\,(1-s) = 80\cdot 1{,}1 = 88$$
$$12\,s + 70 = 88 \;\Rightarrow\; 12\,s = 18 \;\Rightarrow\; s_* = 1{,}5$$
Aşağı dal $-0{,}5$. Sebep aynı: en iyi getiri $\tfrac{82}{80}-1 = 0{,}025 < r = 0{,}1$.

**7. Senaryo olasılıkları (S3 senaryo-olasiliklari).** Senaryo olasılığı, yol üzerindeki dal olasılıklarının çarpımıdır:
$$P_*(\omega_1) = p_*\,q_* = 0{,}75\cdot 1{,}05 = 0{,}79$$
$$P_*(\omega_2) = p_*(1-q_*) = 0{,}75\cdot(-0{,}05) = -0{,}04$$
$$P_*(\omega_3) = (1-p_*)\,s_* = 0{,}25\cdot 1{,}5 = 0{,}38$$
$$P_*(\omega_4) = (1-p_*)(1-s_*) = 0{,}25\cdot(-0{,}5) = -0{,}13$$
Toplamları 1 eder, ama ikisi negatiftir. Negatif olasılık olmaz.

**8. Cevap a (S3 senaryo-olasiliklari).** Bu modelde risk-nötr olasılık yoktur. Soru "mümkünse" diyordu; hesap yine de gösterilir, puan hesabın kendisindedir.

**9. Cevap b, strateji (S3 b-arbitraj).** Temel teorem: arbitraj yoktur ancak ve ancak risk-nötr olasılık vardır. Risk-nötr olasılık yok; o hâlde arbitraj var. Teoremi yazıp bırakmak yetmez; strateji de gösterilir. Strateji, [[s2-no-arbitrage-d-r-u]] Durum 1'dir ($r$, $u$'dan büyük): **1. anda** 1 hisse açığa sat, parayı tahvile yatır (koşul 1. andaki düğümlerde bozuk olduğu için).
- Hisse 120 ise: $120\cdot 1{,}1 = 132$. Hisseyi 130'a geri alırsan $132-130 = +2$; 90'a geri alırsan $132-90 = +42$.
- Hisse 80 ise: $80\cdot 1{,}1 = 88$. Hisseyi 82'ye geri alırsan $88-82 = +6$; 70'e geri alırsan $88-70 = +18$.

Başta sermaye yok, dört senaryonun dördünde de kâr var: arbitraj.

## Sınavda yazılacak cevap
**a)** Faiz $r = 0{,}1$. Risk-nötr kural her düğümde $E_*(S(n+1)\mid S(n)) = S(n)(1+r)$. Kök: $p_* = 0{,}75$. 120 düğümü: $q_* = 1{,}05 > 1$. 80 düğümü: $s_* = 1{,}5 > 1$. Senaryo olasılıkları $0{,}79,\ -0{,}04,\ 0{,}38,\ -0{,}13$; ikisi negatif. **Risk-nötr olasılık yoktur.**

**b)** Risk-nötr olasılık olmadığı için temel teoreme göre **arbitraj vardır**. Strateji: 1. anda hisseyi açığa sat, parayı tahvile yatır. Hisse 120 ise sonuç $+2$ ya da $+42$; hisse 80 ise $+6$ ya da $+18$. Sıfır sermaye, dört senaryoda da kâr.

## Tuzaklar
- b şıkkında yalnız teoremi yazmak puan kaybettirmiş görünür; strateji ve dört kazanç sayısı da yazılmalıdır (S3 b-arbitraj).
- $q_*>1$ ya da $s_*>1$ olması "hesap hatası" değil, o düğümde $r>u$ olmasının işaretidir (S3 dugum-120, S3 dugum-80).
- Senaryo olasılıklarının toplamı 1 olması, olasılık olduklarını kanıtlamaz; negatif olan varsa olasılık değildir (S3 senaryo-olasiliklari).

## Kavramlar
[[risk-notr-olasilik]] · [[d-r-u-kosulu]] · [[arbitraj]] · [[aciga-satis]] · [[binom-agaci]] · [[kosullu-beklenen-deger]] · [[08-expected-price-and-risk-neutral-probability]] · [[s2-no-arbitrage-d-r-u]]

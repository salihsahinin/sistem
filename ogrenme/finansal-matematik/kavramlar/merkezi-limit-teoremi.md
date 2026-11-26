---
tip: kavram
terim_en: "central limit theorem"
kaynak_bolumler: [F11, S4]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Merkezi limit teoremi (central limit theorem)

## Tanım
Bağımsız, aynı dağılımlı çok sayıda değişkenin toplamı, uygun ölçeklenince normal dağılıma yaklaşır (F11 m2). Formülle:
$$\frac{x(1)+x(2)+\cdots+x(n)}{\sqrt{n}} \longrightarrow X \sim N(0,1)$$

## Sembol tablosu
| sembol | anlam |
|---|---|
| $x(i)$ | i. değişken; burada ölçeklenmiş adım, $x(n) = \dfrac{k(n)-m\tau}{\sigma\sqrt{\tau}} = \pm 1$ (F11 m2) |
| $n$ | toplanan değişken sayısı |
| $X$ | standart normal değişken; ortalama 0, varyans 1 (F11 m2) |
| $N(0,1)$ | ortalaması 0, varyansı 1 olan normal dağılım |

## Çekirdek
- Kaynakta teoremin kanıtı yoktur; kullanımı vardır. Adımlar bağımsız ve aynı dağılımlı, ortalama 0, varyans 1 olduğundan koşullar sağlanır (F11 m2).
- Görsel doğrulama: t = 1 anında yürüyüşün değerleri N = 4, 16, 64 için çubuk olarak çizilir; N büyüdükçe çubuklar standart normal yoğunluk $\tfrac{1}{\sqrt{2\pi}}e^{-x^{2}/2}$ eğrisine oturur (F11 m3, F11 m4).
- Sonuç: $w_N(t) = \sqrt{t}\cdot\dfrac{x(1)+\cdots+x(Nt)}{\sqrt{Nt}} \to \sqrt{t}\,X = W(t)$ (F11 T). Bkz. [[wiener-sureci]].
- Binom dağılımının normale yaklaşmasının köprüsü budur (S4 farklar). Bkz. [[binom-dagilimi]].

## Kanonik örnek
N = 4, t = 1: olası değerler $(2j-N)/\sqrt{N}$, $j=0,\dots,4$ (beş değer); çubuk yoğunluğu $\binom{N}{j}2^{-N}\cdot\sqrt{N}/2$ (F11 m3).

## Tuzaklar
- Sonlu N'de yürüyüş normal değildir; normallik limitte gelir (F11 m6).
- Toplam $\sqrt{n}$'e bölünmeden normale yaklaşmaz; $\sqrt{Nt}$ paydası bu yüzden zorunludur (F11 T).

## Bağlantılar
- Önkoşul: [[rastgele-yuruyus]] · [[binom-dagilimi]]
- Bunu kullanan: [[wiener-sureci]] · [[lognormal-dagilim]]
- Geçtiği bölümler: [[11-central-limit-theorem-and-wiener-process]] · [[s4-wiener-process-vs-random-walk]]

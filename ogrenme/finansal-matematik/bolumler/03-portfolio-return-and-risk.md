---
tip: bolum
bolum: 3
baslik: "Portföy, getiri, risk"
hafta: "hafta 1"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 3 · Portföy, getiri ve risk"
durum: kitap+video
son_teyit: 2026-11-26
---
# F03 · Portföy, getiri ve risk (Portfolio, return and risk)

## Tek cümle
Portföyün getirisi kazancın başlangıç değerine oranıdır; beklenen getiri olasılık ağırlıklı ortalama, risk ise getirinin standart sapmasıdır ve risk, getirinin bedelidir (F03 m4, F03 m5, F03 m6, F03 m8).

## Ana fikirler
- Portföy: $x$ adet hisse ve $y$ adet tahvil; değeri $V(n) = x\,S(n) + y\,A(n)$ (F03 m1). Bkz. [[portfoy]].
- Yarın iki durum olduğu için portföyün de iki değeri olur (F03 m3).
- Getiri (return): $K_V = \dfrac{V(1) - V(0)}{V(0)}$ (F03 m4).
- Beklenen getiri, iki getirinin olasılıklarla tartılmış ortalamasıdır (F03 m5). Bkz. [[beklenen-getiri-ve-risk]].
- Risk, getirinin standart sapmasıdır: getiri ortalamadan ne kadar saçılıyor (F03 m6). Bkz. [[beklenen-getiri-ve-risk]].
- Her sapmanın karesi alınır, olasılıkla tartılır, karekök alınır (F03 m7).
- Tamamı tahvil portföyünde risk sıfırdır; daha yüksek beklenen getiri için risk üstlenmek gerekir (F03 m8). Bkz. [[risksiz-varlik]].

## Akış
1. **Tanım.** $V(n) = x\,S(n) + y\,A(n)$ (F03 m1).
2. **Bugünkü değer.** $40$ hisse, $42$ tahvil: $7000$ (F03 m2).
3. **Yarın.** Portföy ağacı $7000 \to 8630,\ 7230$; olasılıklar $0{,}65$ ve $0{,}35$ (F03 m3).
4. **Getiri.** Uç düğümlerde $0{,}23$ ve $0{,}03$ (F03 m4).
5. **Beklenen getiri.** Yaklaşık yüzde 16 (F03 m5).
6. **Risk tanımı.** Sayı doğrusunda saçılma (F03 m6).
7. **Risk değeri.** Yaklaşık yüzde 9,5 (F03 m7).
8. **Tahvil karşılaştırması.** Getiri $0{,}15$, risk $0$ (F03 m8).

## Formüller ve örnekler
Girdi: $A(0) = 100$, $A(1) = 115$, $S(0) = 70$, $S(1) = 95$ (olasılık $0{,}65$) ya da $60$ (olasılık $0{,}35$); $x = 40$, $y = 42$ (F03 girdi).

1. Bugünkü değer: $V(0) = 40 \cdot 70 + 42 \cdot 100 = 2800 + 4200 = 7000$ (F03 m2).
2. İyi durum: $V(1) = 40 \cdot 95 + 42 \cdot 115 = 8630$ (F03 m3).
3. Kötü durum: $V(1) = 40 \cdot 60 + 42 \cdot 115 = 7230$ (F03 m3).
4. Getiriler: $K_V = 0{,}2329$ ve $K_V = 0{,}0329$ (F03 denetim); film bunları $0{,}23$ ve $0{,}03$ olarak gösterir (F03 m4).
5. Beklenen getiri:
$$E(K_V) = 0{,}65 \cdot 0{,}2329 + 0{,}35 \cdot 0{,}0329 = 0{,}1629 \approx \%16$$
(F03 m5)
6. Risk:
$$\sigma_V = \sqrt{0{,}65\,(0{,}2329 - 0{,}1629)^2 + 0{,}35\,(0{,}0329 - 0{,}1629)^2} \approx 0{,}095$$
(F03 m7). Denetim değeri $0{,}0954$ (F03 denetim).
7. Tamamı tahvil: getiri $\%15$, $\sigma = 0$ (F03 m8).

Denetim sayıları: $8630$, $7230$, $0{,}2329$, $0{,}0329$, $0{,}1629$, $0{,}0954$ (F03 denetim).

## Tuzaklar
- Ders notunda risk $0{,}05$ yazıyor; aynı girdilerle hesap $0{,}0954$ veriyor; film hesaplanan değeri kullanır (F03 denetim).
- Ortalama tek başına yeterli değildir; gerçekleşen getirinin ortalamadan uzaklaşması risktir (F03 m6).

## Sonraki bölüme köprü
Portföy fikri bir sözleşmeye uygulanır: forward sözleşmesinde fiyat bugünden sabitlenir ve arbitraj yok ilkesi o fiyatı belirler. Bkz. [[04-forward-contracts]].

## Kavramlar
[[portfoy]] · [[beklenen-getiri-ve-risk]] · [[risksiz-varlik]] · [[riskli-varlik]]

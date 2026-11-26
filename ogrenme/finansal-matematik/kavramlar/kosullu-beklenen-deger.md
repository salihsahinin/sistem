---
tip: kavram
terim_en: "conditional expectation"
kaynak_bolumler: [F09, S1]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Koşullu beklenen değer (conditional expectation)

## Tanım
Bugünkü fiyat bilindiğine göre yarınki fiyatın ortalamasıdır. $E(S(n+1)\mid S(n))$ okunuşu: $S(n)$ bilindiğinde $S(n+1)$'in beklenen değeri (F09 m2, S1 c).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $S(n)$ | hissenin $n$ anındaki fiyatı |
| $S(n+1)$ | bir adım sonraki fiyat; iki değer alır |
| $\mid$ | "bilindiğine göre" demektir; çizginin sağı sabit kabul edilir |
| $E_*$ | risk-nötr olasılıkla ortalama |
| $p_*$ | yukarı gitmenin risk-nötr olasılığı |

## Çekirdek
Her adımı sade tut:
1. Çizginin sağındaki değer biliniyor: örneğin $S(2)=89{,}1$. Ağaçta tek düğümdesin (S1 c).
2. O düğümden yalnız iki yere gidilir: yukarı ve aşağı (S1 c).
3. Her sonucu olasılığıyla çarp, topla: $E_*=p_*\cdot(\text{yukarı değer})+(1-p_*)\cdot(\text{aşağı değer})$ (S1 c).
4. Gerçek $p$ değil, risk-nötr $p_*=\frac{r-d}{u-d}$ kullanılır; yıldız bunu gösterir (S1 c). Bkz. [[risk-notr-olasilik]].
5. Fiyat $x$ ise sonuç $x(1+u)$ ve $x(1+d)$'dir. Ortalama $p_*x(1+u)+(1-p_*)x(1+d)=x(1+r)$ çıkar; sebep $p_*u+(1-p_*)d=r$ olmasıdır (F09 m3, F09 T).
6. Kısa yol: $E_*(S(n+1)\mid S(n))=S(n)(1+r)$ (F09 m2, S1 kısa-yol).

## Kanonik örnek
Ağaç: $u=0{,}4$, $d=-0{,}1$, $r=0{,}1$; $p_*=\frac25$ (F09 m4). Düğüm 140; bir adım sonra 196 ya da 126 (F09 m5).
$$\tfrac25\cdot196+\tfrac35\cdot126=154$$
Kısa yol: $140\cdot1{,}1=154$ (F09 m6).

Çıkmış soru: düğüm 89,1; $p_*=\frac23$; $\frac23\cdot106{,}92+\frac13\cdot80{,}19=98{,}01$; kısa yol $89{,}1\cdot1{,}1=98{,}01$ (S1 c).

## Tuzaklar
- Yıldızı atlayıp $p=0{,}4$ ile hesaplamak: 90,88, yanlış (S1 kısa-yol).
- Koşul düğümünü unutup tüm ağaçta ortalama almak; koşul tek düğüme indirger (S1 c).

## Bağlantılar
- Önkoşul: [[risk-notr-olasilik]] · [[binom-agaci]]
- Bunu kullanan: [[martingale]]
- Geçtiği bölümler: [[09-martingale-property]] · [[s1-three-step-binomial-tree]]

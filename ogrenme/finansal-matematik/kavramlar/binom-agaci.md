---
tip: kavram
terim_en: "binomial tree"
kaynak_bolumler: [F07, F09, S1]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# Binom ağacı (binomial tree)

## Tanım
Her adımda fiyatın ya $u$ kadar yükseldiği ya $d$ kadar düştüğü, adımların art arda dizildiği modeldir (F07 m1, F07 m2). Yukarı-aşağı ile aşağı-yukarı aynı düğüme vardığı için ağaç birleşir (F07 m5).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $S(0)$ | başlangıç fiyatı |
| $u$, $d$ | yukarı ve aşağı getiri, $-1<d<u$ (F07 m2) |
| $p$ | yukarı olasılığı, $0<p<1$; her adımda aynı (F07 m2) |
| $r$ | risksiz getiri, $d<r<u$ (F07 m3) |
| $i$ | $n$ adımdaki yukarı adım sayısı (F07 m7) |

## Çekirdek
- Her adımda fiyat $(1+u)$ ya da $(1+d)$ ile çarpılır; çarpmada sıra önemsiz olduğundan fiyatı yolun sırası değil $i$ belirler (F07 m6, S1 a).
- Genel fiyat: $S(n)=S(0)(1+u)^i(1+d)^{n-i}$ (F07 m7).
- $i$ yukarı adımlı yol sayısı $\binom{n}{i}$, her yolun olasılığı $p^i(1-p)^{n-i}$ (F07 m8). Bkz. [[binom-dagilimi]].
- Adımlar bağımsızdır; dünkü hareket bugünü etkilemez (F07 m2).

## Kanonik örnek
$S(0)=100$, $u=0{,}10$, $d=-0{,}05$ (F07 m4). Adım 1: 110, 95. Adım 2: 121; 104,5; 90,25; ortadaki düğüme iki yol çıkar (F07 m5). Adım 3: 133,1; 114,95; 99,28; 85,74 (F07 m6).

## Tuzaklar
- Üçüncü adımda sekiz yol vardır ama yalnız dört fiyat (F07 m6, anlatım v2).
- $d<r<u$ sağlanmazsa model arbitrajlıdır (F07 m3). Bkz. [[d-r-u-kosulu]].

## Bağlantılar
- Önkoşul: [[getiri]] · [[risksiz-varlik]] · [[riskli-varlik]]
- Bunu kullanan: [[binom-dagilimi]] · [[risk-notr-olasilik]] · [[martingale]]
- Geçtiği bölümler: [[07-binomial-tree-model]] · [[09-martingale-property]] · [[s1-three-step-binomial-tree]]

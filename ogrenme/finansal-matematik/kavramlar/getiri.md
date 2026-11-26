---
tip: kavram
terim_en: "rate of return"
kaynak_bolumler: [F06, F07, F08]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# Getiri (rate of return)

## Tanım
Getiri, fiyat farkının başlangıç fiyatına oranıdır: yatırılan her liraya ne kadar kazanıldığını söyler (F06 m1). $n$ anından $m$ anına $K(n,m)=\frac{S(m)-S(n)}{S(n)}$.

## Sembol tablosu
| sembol | anlam |
|---|---|
| $S(n)$ | hissenin $n$ anındaki fiyatı |
| $K(n,m)$ | $n$ anından $m$ anına getiri (F06 m1) |
| $K(n)$ | tek adımlık getiri (F06 m2) |
| $u$, $d$ | binom modelde tek adımlık getirinin iki değeri: yukarı, aşağı (F07 m2) |

## Çekirdek
- Fiyat her adımda $(1+K)$ ile çarpılır: $S(n)=S(n-1)(1+K(n))$ (F06 m2).
- Getiriler toplanmaz, çarpılır: $1+K(n,m)=(1+K(n+1))\cdots(1+K(m))$ (F06 m4).
- Neden: her çarpan ardışık iki fiyatın oranıdır; her kesrin paydası bir öncekinin payını götürür, geriye $\frac{S(m)}{S(n)}$ kalır (F06 m5).
- Tek adımlık getiriler bağımsızsa $1+E(K(n,m))$ da çarpanlara ayrılır (F06 m9).

## Kanonik örnek
$S(0)=100$, $S(1)=110$, $S(2)=99$ (F06 m1). Çarpanlar $1{,}10$ ve $0{,}90$; $1{,}10\cdot0{,}90=0{,}99$, yani $K(0,2)=-0{,}01$ (F06 m3). Fiyat yüzde 10 artıp yüzde 10 düşünce başlangıca dönmez.

## Tuzaklar
- Yüzde 10 ve eksi yüzde 10'u toplayıp sıfır sanmak; doğru toplam eksi yüzde 1 (F06 m3).
- Toplanabilir olan getirinin kendisi değil, logaritmik getiridir (F06 m6, F06 m7).

## Bağlantılar
- Önkoşul: [[riskli-varlik]]
- Bunu kullanan: [[logaritmik-getiri]] · [[binom-agaci]] · [[risk-notr-olasilik]]
- Geçtiği bölümler: [[06-return-and-log-return]] · [[07-binomial-tree-model]] · [[08-expected-price-and-risk-neutral-probability]]

---
tip: kavram
terim_en: "logarithmic return"
kaynak_bolumler: [F06]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# Logaritmik getiri (logarithmic return)

## Tanım
Fiyat oranının doğal logaritmasıdır: $k(n,m)=\ln\frac{S(m)}{S(n)}$ (F06 m6). Çarpımı toplamaya çevirdiği için çok adımlı getiriyi adımların toplamı yapar.

## Sembol tablosu
| sembol | anlam |
|---|---|
| $k(n,m)$ | $n$ anından $m$ anına logaritmik getiri (F06 m6) |
| $k(n)$ | tek adımlık logaritmik getiri |
| $K(n,m)$ | olağan getiri; köprü $1+K(n,m)=e^{k(n,m)}$ (F06 m6) |
| $\mathrm{div}(n)$ | $n$ anında ödenen temettü (dividend) (F06 m8) |

## Çekirdek
- Olağan getiriler çarpılır; logaritma çarpımı toplamaya çevirir: $\ln(ab)=\ln a+\ln b$ (F06 T).
- Toplam oran tek adımlık oranların çarpımıdır; her terimin logaritması bir adımın logaritmik getirisidir (F06 T).
- Sonuç, temettü yoksa: $k(n,m)=k(n+1)+\cdots+k(m)$ (F06 m7).
- Temettü varsa paya eklenir: $k(n)=\ln\frac{S(n)+\mathrm{div}(n)}{S(n-1)}$ (F06 m8).
- Beklenen değer de toplanır: $E(k(n,m))=E(k(n+1))+\cdots+E(k(m))$ (F06 m9).

## Kanonik örnek
Fiyatlar 100, 110, 99 (F06 m1). $\ln1{,}10=0{,}0953$, $\ln0{,}90=-0{,}1054$, toplam $-0{,}0101=\ln0{,}99$ (F06 m7). Olağan getiri aynı şeyi çarpımla verir: $1{,}10\cdot0{,}90=0{,}99$ (F06 m3).

## Tuzaklar
- Düz toplama yalnız logaritmik getiride geçerlidir; olağan getiriyi toplama (F06 m4).
- Temettü ödeniyorsa $S(n)$ yerine $S(n)+\mathrm{div}(n)$ kullan (F06 m8).

## Bağlantılar
- Önkoşul: [[getiri]]
- Bunu kullanan: [[lognormal-dagilim]] [kaynak dışı: bağlantı önerisi] · [[wiener-sureci]] [kaynak dışı: bağlantı önerisi]
- Geçtiği bölümler: [[06-return-and-log-return]]

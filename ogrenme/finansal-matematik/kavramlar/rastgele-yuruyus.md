---
tip: kavram
terim_en: "random walk"
kaynak_bolumler: [F10, F11, S4]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Rastgele yürüyüş (random walk)

## Tanım
Her adımda yazı tura atıp bir yukarı ya da bir aşağı giden yolun konumudur. Formülle: adımların toplamı, $w(n) = \xi(1)+\cdots+\xi(n)$, $w(0)=0$ (F10 m6).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\tau = 1/N$ | bir adımın süresi; N, bir birim zamandaki adım sayısı (F10 m1) |
| $\xi(n)$ | n. adımın rastgele kısmı: yarı yarıya $+\sqrt{\tau}$ ya da $-\sqrt{\tau}$ (F10 m5) |
| $w(n)$ | n adım sonraki konum (F10 m6) |
| $w_N(t)$ | ölçekli yürüyüş: $t$ anına kadar $Nt$ adım, her adım $\pm 1/\sqrt{N}$ (F11 m1) |
| $x(i)$ | ölçeklenmiş adım, $\pm 1$ (S4 tanimlar) |

## Çekirdek
- Adım adım: yazı gelirse yukarı, tura gelirse aşağı; her adım öncekinden bağımsız (F10 m6, F10 T).
- Ölçekli biçimde $w_N(t) = \dfrac{x(1)+\cdots+x(Nt)}{\sqrt{N}}$. Adım boyunun $1/\sqrt{N}$ olması, varyansın N'ye bağlı olmayıp $t$ çıkmasını sağlar: $\mathrm{Var}(w_N(t)) = Nt\cdot\tfrac{1}{N} = t$ (F11 T, S4 benzerlikler).
- Logaritmik getiriler toplandığı için fiyat yürüyüşle yazılır: $S(t) = S(0)\,e^{\,mt+\sigma w(t)}$ (F10 m7). Bkz. [[logaritmik-getiri]].
- N büyüdükçe adımlar küçülür ve yol Wiener sürecine yaklaşır (F10 m8, F11 m5). Bkz. [[wiener-sureci]].

## Kanonik örnek
Artışlar $+1,+1,-1,+1,-1,-1,-1,+1,+1,+1,+1$ ise konumlar $0,1,2,1,2,1,0,-1,0,1,2,3$ (F10 m6).

## Tuzaklar
- Yürüyüş yalnız $t=n/N$ anlarında tanımlıdır, limitte normaldir; Wiener süreci her an tanımlı ve tam normaldir (F11 m6, S4 farklar).
- Ders notu örneğinde adım 1 birimdir; limit grafiklerinde $\pm 1/\sqrt{N}$ (F10 m6, F10 m8).

## Bağlantılar
- Önkoşul: [[logaritmik-getiri]] · [[binom-dagilimi]]
- Bunu kullanan: [[merkezi-limit-teoremi]] · [[wiener-sureci]] · [[stokastik-diferansiyel-denklem]]
- Geçtiği bölümler: [[10-random-walk]] · [[11-central-limit-theorem-and-wiener-process]] · [[s4-wiener-process-vs-random-walk]]

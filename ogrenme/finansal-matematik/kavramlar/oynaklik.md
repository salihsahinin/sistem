---
tip: kavram
terim_en: "volatility"
kaynak_bolumler: [F10, F11, F12]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Oynaklık (volatility)

## Tanım
Fiyatın ne kadar sallandığını ölçen $\sigma$ sayısıdır. Bir birim zamandaki toplam logaritmik getirinin varyansı $\sigma^{2}$'dir (F10 m3, F11 m8).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\sigma$ | oynaklık (volatility) |
| $\sigma^{2}$ | bir birim zamandaki toplam logaritmik getirinin varyansı (F10 m3) |
| $\tau$ | bir adımın süresi, $1/N$ |
| $\sigma\sqrt{\tau}$ | tek adımın standart sapması (F10 m4) |

## Çekirdek
- N bağımsız adımın varyansı toplanır: $\sigma^{2}=N\,\mathrm{Var}(k(n))$; tek adım için $\mathrm{Var}(k(n))=\sigma^{2}\tau$, standart sapma $\sigma\sqrt{\tau}$ (F10 T).
- Her adım $m\tau\pm\sigma\sqrt{\tau}$; rastgele kısım $\sigma\,\xi(n)$ (F10 m5). Bkz. [[rastgele-yuruyus]].
- Fiyat formülünde $\sigma$, Wiener sürecinin çarpanıdır: $S(t)=S(0)\,e^{\,mt+\sigma W(t)}$ (F11 m8). Bkz. [[lognormal-dagilim]].
- Denklemde ikinci terimin büyüklüğünü $\sigma$ belirler: $\sigma\,S(t)\,dW(t)$; ayrıca $\tfrac{1}{2}\sigma^{2}$ düzeltmesi $\sigma$'ya bağlıdır (F12 m5, F12 m8). Bkz. [[stokastik-diferansiyel-denklem]].

## Kanonik örnek
Kaynakta $\sigma$ için sayısal değer verilmez; yalnız formüller vardır. Örnek biçim: $N=4$ ise $\tau=\tfrac14$ ve tek adımın standart sapması $\sigma\sqrt{1/4}=\sigma/2$ [kaynak dışı, F10 T formülünün özel durumu].

## Tuzaklar
- $\sigma$ tek adımın değil bir birim zamanın toplam getirisi ölçeğindedir; tek adım için $\sigma\sqrt{\tau}$ kullanılır (F10 m3, F10 m4).

## Bağlantılar
- Önkoşul: [[logaritmik-getiri]] · [[beklenen-getiri-ve-risk]]
- Bunu kullanan: [[lognormal-dagilim]] · [[stokastik-diferansiyel-denklem]]
- Geçtiği bölümler: [[10-random-walk]] · [[11-central-limit-theorem-and-wiener-process]] · [[12-stochastic-differential-equation]]

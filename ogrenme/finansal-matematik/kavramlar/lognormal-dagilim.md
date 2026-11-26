---
tip: kavram
terim_en: "lognormal distribution"
kaynak_bolumler: [F10, F11]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Lognormal dağılım (lognormal distribution)

## Tanım
Logaritması normal dağılan değişkenin dağılımıdır. Modelde $\ln S(t)$ normaldir, bu yüzden $S(t)$ lognormaldir (F11 m8).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $S(t)$ | $t$ anındaki fiyat |
| $m$ | bir birim zamandaki toplam logaritmik getirinin ortalaması (F10 m3) |
| $\sigma$ | oynaklık; $\sigma^{2}$ bir birim zamandaki varyans (F10 m3, F11 m8) |
| $W(t)$ | Wiener süreci |

## Çekirdek
- Fiyat $S(t)=S(0)\,e^{\,mt+\sigma W(t)}$ yazılır (F11 m8).
- Üstteki $mt+\sigma W(t)$ normaldir, çünkü $W(t)\sim N(0,t)$: ortalama $mt$, varyans $\sigma^{2}t$. Dolayısıyla $\ln S(t)\sim N\big(\ln S(0)+mt,\ \sigma^{2}t\big)$ (F11 m8). Bkz. [[wiener-sureci]].
- Üstel işlev yalnız pozitif değer verdiği için fiyat negatif olmaz; bu, filmin bölüm 1'deki "fiyatlar pozitif" varsayımıyla uyumludur [kaynak dışı, çıkarım].
- Yürüyüş düzeyinde aynı formül: $S(t)=S(0)\,e^{\,mt+\sigma w(t)}$ (F10 m7). Bkz. [[logaritmik-getiri]].

## Kanonik örnek
Kaynakta sayısal örnek yok. Formül düzeyi: $\ln S(t)$'nin varyansı $\sigma^{2}t$; $t=1$ için $\sigma^{2}$ (F11 m8).

## Tuzaklar
- Normal olan fiyat değil logaritmik fiyattır: $\ln S(t)$ normal, $S(t)$ lognormal (F11 m8).

## Bağlantılar
- Önkoşul: [[wiener-sureci]] · [[logaritmik-getiri]] · [[oynaklik]]
- Bunu kullanan: [[stokastik-diferansiyel-denklem]]
- Geçtiği bölümler: [[10-random-walk]] · [[11-central-limit-theorem-and-wiener-process]]

---
tip: kavram
terim_en: "inverse mapping"
kaynak_bolumler: [G06, G07]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Ters eşleme (inverse mapping)

## Tanım
Geometrik dönüşümde her hedef hücre için kaynağa geri bakılarak değer alınmasıdır; OpenCV bu yolu kullanır (G06 c8, G06 c9).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $(x, y)$ | kaynak koordinat |
| $(x', y')$ | hedef koordinat |
| $T$ | dönüşüm; ters eşleme $T^{-1}$ uygular (G06 e1) |

## Çekirdek
- İleri eşleme (forward mapping) her kaynak pikseli yeni yerine gönderir; büyütmede bazı hedef hücreler boş kalır (G06 c6, G06 c7).
- Ters eşlemede her hedef hücre bir değer alır (G06 c9).
- Ters eşleme hedef pikseli kaynakta iki hücre arasına düşürebilir; değer interpolasyonla bulunur (G07 c6). Bkz. [[interpolasyon]].

## Kanonik örnek
Öteleme $d_x = 30$, $d_y = -10$: hedef $(130, 90)$ → kaynak $(130 - 30,\ 90 + 10) = (100, 100)$; `sonuc[90, 130]` = `goruntu[100, 100]` (G06 e6, G06 c15). 2 kat büyütmede ileri eşleme yalnız çift indeksli hücreleri doldurur, ters eşleme $x = x'/2$ (aşağı yuvarlama) ile hepsini (G06 e3).

## Tuzaklar
- Ters eşlemede $d_y$ çıkarılır: $y = y' - d_y = 90 - (-10)$ (G06 e6).

## Bağlantılar
- Önkoşul: [[numpy-indeksleme]]
- Bunu kullanan: [[interpolasyon]] · [[affine-donusum]] · [[perspektif-donusum]]
- Geçtiği bölümler: [[06-geometric-transformations-and-translation]] · [[07-image-scaling-and-interpolation]]

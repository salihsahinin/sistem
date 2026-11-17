---
tip: kavram
terim_en: "basis"
kaynak_bolumler: [2, 3, 4]
guven: orta
son_teyit: 2026-11-17
---
# Baz (basis)

## Tanım
Geometrik olarak, koordinatların ölçeklediği vektörlerdir (xy sisteminde i-hat ve j-hat). Teknik tanım: bir uzayı geren lineer bağımsız vektörler kümesi (B02 1:34, B02 9:12).

## Sembol tablosu
| sembol | anlam |
|---|---|
| i-hat | x yönünde uzunluğu 1 birim vektör (B02 0:45) |
| j-hat | y yönünde uzunluğu 1 birim vektör (B02 0:45) |

## Çekirdek
Koordinatlar skaler olarak düşünülünce, baz vektörleri bu skalerlerin ölçeklediği şeylerdir (B02 1:34). Başka bir baz seçilebilir ve yine makul bir koordinat sistemi çıkar; ama sayı çiftleri ile vektörler arasındaki eşleşme standart bazdakinden farklıdır (B02 1:54, B02 2:32). Bu yüzden sayısal her tanım örtük bir baz seçimine dayanır (B02 2:46). Teknik tanım iki kavramı birleştirir: geren (span) ve bağımsız; tanımın neden mantıklı olduğunu düşünmek videoda soru olarak bırakılır (B02 9:12, B02 9:22). Dönüşümde baz vektörleri özel bir rol oynar: lineer dönüşümü tamamen belirleyen, i-hat ve j-hat'in indiği yerlerdir; çünkü her vektör bunların lineer kombinasyonudur (B03 3:48, B04 0:41, B04 0:51). Bu yerler matrisin sütunları olur (B04 1:33).

## Kanonik örnek
- Standart baz: i-hat (sağa, uzunluk 1), j-hat (yukarı, uzunluk 1); $\begin{bmatrix} 3 \\ -2 \end{bmatrix} = 3\hat{i} + (-2)\hat{j}$ (B02 0:45, B02 1:02).
- Başka baz: yukarı-sağa bakan ve aşağı-sağa bakan iki vektör; yine her 2B vektöre erişilir (B02 2:01, B02 2:24). Sayısal değer videoda yoktur [kaynak dışı: değer yok].

## Tuzaklar
- "Koordinat" tek anlamlı değildir; seçilen bazla anlam kazanır (B02 2:46).
- Teknik tanım iki koşul ister: geren ve bağımsız; tek başına span ya da tek başına bağımsızlık baz yapmaz (B02 9:12) [kaynak dışı: yorum].

## Bağlantılar
Önkoşul: [[vektor]] · [[lineer-kombinasyon]] · [[span]] · [[lineer-bagimlilik]]. Kullanan: [[lineer-donusum]] · [[matris]] · [[baz-degisimi]]. Geçtiği bölümler: [[02-linear-combinations-span-basis]] · [[03-linear-transformations-and-matrices]] · [[04-matrix-multiplication-as-composition]].

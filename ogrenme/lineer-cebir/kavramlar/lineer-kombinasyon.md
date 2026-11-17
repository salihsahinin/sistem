---
tip: kavram
terim_en: "linear combination"
kaynak_bolumler: [2, 3]
guven: orta
son_teyit: 2026-11-17
---
# Lineer Kombinasyon (linear combination)

## Tanım
Geometrik olarak, vektörleri ölçekleyip toplamaktır; bir skaler sabit tutulup öbürü değişirse uç düz bir çizgi çizer. Sayısal olarak iki vektör için iki skaler seçip her birini bir vektörle çarpıp sonuçları toplamaktır (B02 3:02, B02 3:14).

## Sembol tablosu
| sembol | anlam |
|---|---|
| skalerler | her vektörü ölçekleyen sayılar; 2 vektörde iki, 3 vektörde üç (B02 7:05) |
| i-hat, j-hat | x yönünde ve y yönünde uzunluğu 1 olan birim vektörler (B02 0:45) |

## Çekirdek
Koordinat çiftindeki her sayı bir skalerdir; vektör, i-hat ve j-hat'in iki ölçeklenmiş halinin toplamıdır (B02 0:32, B02 1:14). "Lineer" sözcüğü, bir skalerin sabit tutulup öbürünün serbest bırakılmasıyla uç ile çizgi çizilmesinden akılda kalır (etimoloji olmadığı videoda söylenir) (B02 3:12, B02 3:14). Üç vektörde aynı tanım geçerlidir: üç skaler seç, ölçekle, topla (B02 7:00). Lineer dönüşümde de vektör aynı lineer kombinasyon olarak iner: i-hat ve j-hat'in iniş yerlerinin aynı lineer kombinasyonu (B03 4:25). Bu yüzden dönüşümü bilmek için baz vektörlerinin inişi yeter (B03 4:35). Tüm lineer kombinasyonların kümesi span'dır (B02 4:02).

## Kanonik örnek
$\begin{bmatrix} 3 \\ -2 \end{bmatrix} = 3\,\hat{i} + (-2)\,\hat{j}$: x koordinatı i-hat'i 3 kat uzatır, y koordinatı j-hat'i çevirip 2 kat uzatır (B02 0:32, B02 1:02).

Dönüşüm altında (B03 3:57, B03 4:55, B03 5:07): $\vec{v} = -1\hat{i} + 2\hat{j}$; i-hat $(1,-2)$'ye, j-hat $(3,0)$'a iner; $\vec{v}$ iner: $-1(1,-2) + 2(3,0) = (-1+6, 2+0) = (5, 2)$.

## Tuzaklar
- İki vektör hizalıysa kombinasyonlar yalnız orijinden geçen bir çizgiyi doldurur (B02 3:43).
- Üçüncü vektör ilk ikinin span'ındaysa, ona skaler eklemek yeni vektör erişimi açmaz (B02 7:34).

## Bağlantılar
Önkoşul: [[vektor]] · [[vektor-toplama-ve-skalerle-carpma]]. Kullanan: [[span]] · [[lineer-bagimlilik]] · [[baz]] · [[lineer-donusum]] · [[matris-vektor-carpimi]]. Geçtiği bölümler: [[02-linear-combinations-span-basis]] · [[03-linear-transformations-and-matrices]].

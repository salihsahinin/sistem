---
tip: kavram
terim_en: "matrix"
kaynak_bolumler: [3, 4]
guven: orta
son_teyit: 2026-11-17
---
# Matris (matrix)

## Tanım
Geometrik olarak, bir lineer dönüşümü belirleyen sayıların paketidir; sütunları i-hat ve j-hat'in indiği vektörlerdir. Sayısal olarak 2 boyutta 2x2'lik bir sayı ızgarasıdır (B03 6:18, B03 7:01).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ | 2x2 matris (B03 6:54) |
| ilk sütun $(a, c)$ | birinci baz vektörünün (i-hat) indiği yer (B03 7:06) |
| ikinci sütun $(b, d)$ | ikinci baz vektörünün (j-hat) indiği yer (B03 7:06) |

## Çekirdek
Matris, lineer dönüşümü anlatmak için gereken bilgiyi paketlemenin yoludur (B03 7:01). Bir matris her zaman uzayın belli bir dönüşümü olarak yorumlanabilir; videoya göre bu yorumun yerleşmesi sonraki konuların (matris çarpımı, determinant, baz değişimi, özdeğer) anlaşılmasını kolaylaştırır (B03 10:15, B03 10:27). Konvansiyon: i-hat ve j-hat'in indiği yerler sütun olarak kaydedilir (B04 1:33). Matrisin vektöre çarpımı, dönüşümü vektöre uygulamanın hesaplama karşılığıdır (B04 1:46). Sütunlar bağımlıysa matris uzayı bir çizgiye ezer (B03 9:21). Matrisi okurken: önce sütunlara bak, i-hat nereye gidiyor, j-hat nereye (B03 7:06, B03 9:08).

## Kanonik örnek
- 90 derece saat yönünün tersine döndürme: i-hat $(0,1)$'e, j-hat $(-1,0)$'a gider; sütunlar $(0,1)$ ve $(-1,0)$ (B03 8:04, B03 8:17):
$$\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$
- Kayma (shear): i-hat sabit, sütun $(1, 0)$; j-hat $(1,1)$'e, sütun $(1,1)$ (B03 8:35, B03 8:39):
$$\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$$
Satır yazımı sütun tanımından türetilmiştir [kaynak dışı: yazım].
- Matristen dönüşüm: sütunları $(1,2)$ ve $(3,1)$; i-hat $(1,2)$'ye, j-hat $(3,1)$'e gider (B03 8:55, B03 9:08).

## Tuzaklar
- Matrisi sayı tablosu olarak ezberlemek; her matris bir dönüşümdür (B03 10:15).
- Sütunları satırlarla karıştırmamak: ilk sütun birinci baz vektörünün iniş yeridir (B03 7:06).

## Bağlantılar
Önkoşul: [[lineer-donusum]] · [[baz]] · [[vektor]]. Kullanan: [[matris-vektor-carpimi]] · [[matris-carpimi]] · [[kare-olmayan-matris]]. Geçtiği bölümler: [[03-linear-transformations-and-matrices]] · [[04-matrix-multiplication-as-composition]].

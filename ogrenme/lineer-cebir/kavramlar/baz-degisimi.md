---
tip: kavram
terim_en: "change of basis"
kaynak_bolumler: [13]
guven: orta
son_teyit: 2026-11-17
---
# Baz değişimi (change of basis)

## Tanım
Aynı vektörü farklı baz vektörleriyle tarif eden iki koordinat sistemi arasında çeviri. Baz vektörlerini sütun yapan matris onun dilinden bizim diline, ters matris tersine çevirir (B13 8:35, 8:46).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $b_1, b_2$ | Jennifer'ın baz vektörleri; bizim dilimizde $(2,1)$ ve $(-1,1)$ (B13 2:44) |
| $A$ | sütunları $b_1, b_2$ olan baz değişimi matrisi |
| $A^{-1}$ | tersi; bizden Jennifer'a çeviri (B13 7:32) |
| $M$ | bizim gördüğümüz dönüşüm matrisi |
| $A^{-1} M A$ | aynı dönüşümün Jennifer'ın dilindeki matrisi (B13 11:04) |

## Çekirdek
- Koordinatlar baz vektörlerini ölçekleyen sayılardır; ızgara bir inşadır, uzayın kendi ızgarası yoktur; orijin ortaktır (B13 0:27, 3:38, 3:53).
- Jennifer'ın dilinden bizimkine: koordinatlarla kendi baz vektörlerini ölçekleyip toplamak, yani $A$ ile çarpmak (B13 2:25, 5:18). Bkz. [[matris-vektor-carpimi]].
- Geometrik ve sayısal okuma ters görünür: $A$ ızgaramızı onun ızgarasına taşır, ama sayısal olarak onun dilini bizimkine çevirir (B13 6:44, 6:47).
- Tersi: bizim dilimizden onunkine $A^{-1}$ ile (B13 7:32). Bkz. [[ters-matris]].
- Dönüşüm matrisini çevirme: önce $A$, sonra $M$, sonra $A^{-1}$; hepsi soldan çarpılır (B13 10:27, 10:43, 10:53). Bkz. [[matris-carpimi]].
- $A^{-1}MA$ "empati"dir: ortadaki dönüşüm bizim görüşümüz, dıştakiler bakış açısı değişimidir (B13 11:58, 12:07).

## Kanonik örnek
$A=\begin{bmatrix}2&-1\\1&1\end{bmatrix}$. Jennifer'ın $(-1,2)$'si: $-1(2,1)+2(-1,1)=(-4,1)$ (B13 4:29 ile 4:57). Bizim $(3,2)$'miz: $A^{-1}$ sütunları $(1/3,-1/3)$, $(1/3,2/3)$ ile $(5/3,1/3)$ (B13 7:58, 8:11). 90 derece dönme, $M$ sütunları $(0,1)$ ve $(-1,0)$ (B13 9:25); $A^{-1}MA$ sütunları $(1/3,5/3)$ ve $(-2/3,-1/3)$ (B13 11:26).

## Tuzaklar
- Dönme matrisinin sütunlarını doğrudan Jennifer'ın diline çevirmek yeterli değildir (B13 10:07).
- Matrisin yönü: geometrik ve sayısal okuma ters görünür (B13 6:44).

## Bağlantılar
Önkoşul: [[baz]] · [[lineer-donusum]] · [[matris-carpimi]] · [[ters-matris]]. Geçtiği bölüm: [[13-change-of-basis]].

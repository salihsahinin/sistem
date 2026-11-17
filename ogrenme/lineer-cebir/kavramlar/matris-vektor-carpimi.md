---
tip: kavram
terim_en: "matrix-vector multiplication"
kaynak_bolumler: [3, 4]
guven: orta
son_teyit: 2026-11-17
---
# Matris-Vektör Çarpımı (matrix-vector multiplication)

## Tanım
Geometrik olarak, matrisin temsil ettiği dönüşümü vektöre uygulamaktır. Sayısal olarak, vektörün koordinatlarıyla matrisin ilgili sütunlarını ölçekleyip toplamaktır (B03 6:30, B04 1:46).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ | dönüşümü temsil eden matris; sütunlar baz vektörlerinin iniş yerleri (B03 7:06) |
| $\begin{bmatrix} x \\ y \end{bmatrix}$ | girdi vektörü (B03 7:17) |
| $\begin{bmatrix} ax+by \\ cx+dy \end{bmatrix}$ | çıktı vektörü (B03 7:28) |

## Çekirdek
Vektör $x\hat{i} + y\hat{j}$ idi; dönüşüm sonrası $x$ çarpı i-hat'in yeni konumu artı $y$ çarpı j-hat'in yeni konumu olur (B04 1:03, B04 1:10). Bu toplamın matrisle yazımı, matris-vektör çarpımı olarak tanımlanır; matris soldaki vektöre fonksiyon gibi uygulanır (B03 7:33, B04 1:33). Ezber formül yerine bu bakış önerilir: sütunlar dönüşmüş baz vektörleri, sonuç uygun lineer kombinasyondur (B03 7:41, B03 7:48). Aynı zamanda ardışık dönüşümlerde, sağdaki matris önce çarpılan vektördür, sol matris sonradan uygulanır (B04 3:05).

## Kanonik örnek
Genel (B03 7:22, B03 7:28):
$$\begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = x\begin{bmatrix} a \\ c \end{bmatrix} + y\begin{bmatrix} b \\ d \end{bmatrix} = \begin{bmatrix} ax+by \\ cx+dy \end{bmatrix}$$

Sayısal (B03 4:45, B03 5:51, B03 5:07): sütunları $(1,-2)$ ve $(3,0)$ olan matris, vektör $(-1, 2)$ için $-1\cdot(1,-2) + 2\cdot(3,0) = (-1+6,\; 2+0) = (5,2)$. Genel $(x,y)$ için $(1x+3y,\; -2x+0y)$.

Sayısal (B04 5:16, B04 5:25): $M_2$ sütunları $(0,1)$ ve $(2,0)$; vektör $(1,1)$ için $1\cdot(0,1)+1\cdot(2,0) = (2,1)$.

## Tuzaklar
- Formülü ezberlemek, "sütunlar dönüşmüş baz vektörleridir" fikrini atlatır (B03 7:41).
- Satır yazımı sütun tanımından türetilmiş bir biçimdir; kaynak ilk yorum olarak sütun toplamını verir (B03 6:30).

## Bağlantılar
Önkoşul: [[matris]] · [[lineer-kombinasyon]] · [[lineer-donusum]]. Kullanan: [[matris-carpimi]]. Geçtiği bölümler: [[03-linear-transformations-and-matrices]] · [[04-matrix-multiplication-as-composition]].

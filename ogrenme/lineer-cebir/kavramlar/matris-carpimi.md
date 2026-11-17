---
tip: kavram
terim_en: "matrix multiplication (composition)"
kaynak_bolumler: [4]
guven: orta
son_teyit: 2026-11-17
---
# Matris Çarpımı (matrix multiplication)

## Tanım
Geometrik olarak, bir dönüşümü uyguladıktan sonra ötekini uygulamaktır (bileşke, composition). Sayısal olarak, sol matrisin sağ matrisin her sütununa uygulanmasıdır; sonuç matrisinin sütunları bunlardır (B04 3:56, B04 6:31).

## Sembol tablosu
| sembol | anlam |
|---|---|
| sağ matris | önce uygulanan dönüşüm (B04 4:10) |
| sol matris | sonra uygulanan dönüşüm (B04 4:10) |
| bileşke matrisi | iki dönüşümün tek eylem olarak etkisi; matrislerin çarpımı (B04 2:52, B04 3:42) |

## Çekirdek
Bir dönüşümü öteki izleyince toplam etki yine lineer dönüşümdür ve i-hat ile j-hat izlenerek kendi matrisi çıkarılır (B04 2:15, B04 2:28). Uzun yol vektörü önce sağ matrisle, sonra çıkanı sol matrisle çarpmaktır; bileşke matrisi aynı sonucu tek adımda verir (B04 3:05, B04 3:26). Sıra sağdan sola okunur; çünkü işlevler değişkenin soluna yazılır (B04 4:05, B04 4:17). Hesap: i-hat başlangıçta sağ matrisin birinci sütununa iner; sol matrisle çarpılınca ikinci dönüşümden sonraki yeri bulunur; bu bileşkenin birinci sütunudur. İkinci sütun için aynısı (B04 6:14, B04 6:31, B04 6:48). Sıra önemlidir; çarpım değişmeli değildir (B04 8:06). Çarpım birleşmelidir: parantezin yeri önemsizdir, çünkü hepsi aynı üç dönüşümü aynı sırada uygular (B04 8:44, B04 9:04, B04 9:14). Bu, hem ispat hem açıklamadır (B04 9:21).

## Kanonik örnek
M1 sütunları $(1,1)$, $(-2,0)$; M2 sütunları $(0,1)$, $(2,0)$; sıra M1 sonra M2 (B04 4:31, B04 4:40, B04 4:49).
- İ-hat: M1 ile $(1,1)$ (ilk sütun) (B04 5:08). M2 ile: $1\cdot(0,1)+1\cdot(2,0) = (2,1)$ (B04 5:25). Birinci sütun (B04 5:30).
- J-hat: M1 ile $(-2,0)$ (B04 5:42). M2 ile: $-2\cdot(0,1)+0\cdot(2,0) = (0,-2)$ (B04 5:42). İkinci sütun.
- Sonuç sütunları $(2,1)$ ve $(0,-2)$:
$$M_2 M_1 = \begin{bmatrix} 2 & 0 \\ 1 & -2 \end{bmatrix}$$
Ara çarpımlar ve satır yazımı videoda sözle yer almaz [kaynak dışı: ara adımlar ve yazım].

İkinci örnek, döndürme sonra kayma (B04 2:36, B04 2:44): bileşke sütunları $(1,1)$ ve $(-1,0)$.

Sıra karşılaştırması (B04 7:43, B04 7:53): önce kayma sonra döndürme i-hat $(0,1)$, j-hat $(-1,1)$; önce döndürme sonra kayma i-hat $(1,1)$, j-hat $(-1,0)$.

## Tuzaklar
- Okuma yönü: sağdaki matris önce uygulanır (B04 4:10).
- Çarpım değişmeli değildir; sırayı değiştirmek farklı dönüşüm verir (B04 8:06).
- Formülü, "bir dönüşüm sonra öteki" anlamını düşünmeden ezberlemek (B04 7:09).
- Birleşmeyi sayılarla ispatlamaya çalışmak zordur; dönüşüm bakışı bunu önemsiz yapar (B04 8:48, B04 8:55).

## Bağlantılar
Önkoşul: [[matris]] · [[matris-vektor-carpimi]] · [[lineer-donusum]]. Kullanan: [[determinant]] · [[ters-matris]]. Geçtiği bölümler: [[04-matrix-multiplication-as-composition]].

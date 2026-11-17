---
tip: kavram
terim_en: "linear transformation"
kaynak_bolumler: [3, 4]
guven: orta
son_teyit: 2026-11-17
---
# Lineer Dönüşüm (linear transformation)

## Tanım
Geometrik olarak, uzayı ızgara çizgileri paralel ve eşit aralıklı kalacak, orijin yerinde kalacak biçimde hareket ettiren dönüşümdür. Sayısal olarak, vektör alıp vektör veren bir fonksiyondur ve baz vektörlerinin indiği yerle tamamen belirlenir (B03 2:43, B03 3:16, B04 0:41).

## Sembol tablosu
| sembol | anlam |
|---|---|
| dönüşüm (transformation) | fonksiyonun süslü adı; girdi alır, her biri için çıktı verir (B03 0:47) |
| i-hat, j-hat | baz vektörleri; iniş yerleri dönüşümü belirler (B03 3:48) |

## Çekirdek
Dönüşüm, girdi vektörünün çıktı vektörüne hareket ettiğini düşündüren bir sözcüktür; vektörler nokta olarak düşünülünce uzaydaki her nokta başka bir noktaya gider (B03 1:07, B03 1:48). Lineerlik iki görsel koşuldur: doğrular doğru kalır, orijin sabit kalır (B03 2:43). Yalnız yatay ve dikey ızgara çizgilerine bakmak yanıltabilir; çapraz çizgiler de düz kalmalıdır (B03 3:09). Her vektör baz vektörlerinin lineer kombinasyonu olduğundan, dönüşümden sonra inen yer aynı lineer kombinasyonun iniş yerleriyle yazılır (B03 4:19, B03 4:25). Bu yüzden 2B lineer dönüşüm yalnız dört sayıyla, i-hat ve j-hat'in iniş koordinatlarıyla tam tanımlanır (B03 6:04). Bu dört sayı matrise paketlenir (B03 6:18). Dönüşüm art arda uygulanırsa bileşke de lineer dönüşümdür ve kendi matrisi vardır (B04 2:15, B04 2:28). İniş vektörleri lineer bağımlıysa dönüşüm uzayı bir çizgiye ezer (B03 9:21).

## Kanonik örnek
Dönüşüm: i-hat $(1,-2)$'ye, j-hat $(3,0)$'a iner (B03 4:45). Vektör $\hat{i}$'nin $-1$ katı artı $\hat{j}$'nin 2 katı $(-1, 2)$: iner $-1\cdot(1,-2) + 2\cdot(3,0) = (5, 2)$ (B03 4:55, B03 5:07). Genel $(x,y)$: iner $(1x + 3y,\; -2x + 0y)$ (B03 5:51).

## Tuzaklar
- Doğruları düz tutan ama orijini kaydıran dönüşüm lineer değildir (B03 2:56).
- Orijini sabit tutan ama çapraz çizgiyi eğen dönüşüm lineer değildir (B03 3:09).
- Dönüşümü animasyonla izlemek gerekmez; baz vektörlerinin inişi yeter (B03 5:25).

## Bağlantılar
Önkoşul: [[vektor]] · [[lineer-kombinasyon]] · [[baz]]. Kullanan: [[matris]] · [[matris-vektor-carpimi]] · [[matris-carpimi]] · [[determinant]]. Geçtiği bölümler: [[03-linear-transformations-and-matrices]] · [[04-matrix-multiplication-as-composition]].

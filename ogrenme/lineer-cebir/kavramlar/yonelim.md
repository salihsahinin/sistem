---
tip: kavram
terim_en: "orientation"
kaynak_bolumler: [6]
guven: orta
son_teyit: 2026-11-17
---
# Yönelim (orientation)

## Tanım
Uzayın "hangi yüzünün" yukarıda olduğu; bir dönüşüm uzayı kâğıt gibi çevirirse yönelim ters döner ve determinant negatif olur (B06 4:03, B06 4:32).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\hat{i}, \hat{j}, \hat{k}$ | standart baz vektörleri |
| determinantın işareti | + yönelim korunmuş, - yönelim ters dönmüş (B06 4:32, B06 7:14, B06 7:21) |

## Çekirdek
- 2B uzay bir kâğıt sayfası gibi düşünülürse, bazı dönüşümler sayfayı öbür yüzüne çevirir; bu, yönelimin tersine çevrilmesidir (B06 4:03, B06 4:10).
- Baz vektörlerle ölçüt: başlangıçta $\hat{j}$, $\hat{i}$'nin soludur; dönüşümden sonra $\hat{j}$ $\hat{i}$'nin sağındaysa yönelim ters dönmüştür (B06 4:19, B06 4:23).
- Yönelim ters dönünce determinant negatiftir; mutlak değer yine alan çarpanıdır (B06 4:32, B06 4:37).
- Negatifin doğal oluşu: $\hat{i}$'yi yavaşça $\hat{j}$'ye yaklaştırırken determinant 0'a yaklaşır, çakışınca 0 olur, $\hat{i}$ aynı yönde devam ederse determinantın negatife düşmesi doğal gelir (B06 5:04, B06 5:10, B06 5:17, B06 5:22).
- 3B'de sağ el kuralı: sağ elin işaret parmağı $\hat{i}$, orta parmağı $\hat{j}$ yönünde, başparmak yukarıdayken $\hat{k}$ yönündedir; dönüşümden sonra bu hâlâ sağ elle yapılabiliyorsa yönelim korunmuştur, determinant pozitiftir; yalnız sol elle yapılabiliyorsa yönelim ters dönmüştür, determinant negatiftir (B06 6:58, B06 7:03, B06 7:14, B06 7:21).

## Kanonik örnek
Sütunları $(1, 1)$ ve $(2, -1)$ olan matris: determinantı $-3$ (B06 4:43). Uzay çevrilir ve alanlar 3 kat ölçeklenir (B06 4:51). Sütunlar: $\hat{i}$ $(1, 1)$'e, $\hat{j}$ $(2, -1)$'e gider. Burada $\hat{j}$'nin $\hat{i}$'nin sağında olması, çevirmenin göstergesidir (kural B06 4:23; bu örneğe uygulanışı videoda ayrıca söylenmez) [?].

## Tuzaklar
- Negatif determinant "negatif alan" demek değildir; alan çarpanı mutlak değerdir, işaret yönelim bilgisini taşır (B06 4:37).

## Bağlantılar
- Önkoşul: [[determinant]] · [[baz]] · [[lineer-donusum]]
- Bunu kullanan: [[capraz-carpim]]
- Geçtiği bölümler: [[06-the-determinant]]

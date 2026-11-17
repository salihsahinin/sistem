---
tip: kavram
terim_en: "linear dependence / linear independence"
kaynak_bolumler: [2, 3]
guven: orta
son_teyit: 2026-11-17
---
# Lineer Bağımlılık (linear dependence)

## Tanım
Geometrik olarak, vektörlerden biri çıkarılınca span küçülmüyorsa, o vektör fazlalıktır ve vektörler lineer bağımlıdır. Sayısal olarak, vektörlerden biri diğerlerinin lineer kombinasyonudur (B02 8:30, B02 8:40).

## Sembol tablosu
| sembol | anlam |
|---|---|
| bağımlı | çıkarılınca span azalmayan en az bir vektör var (B02 8:30) |
| bağımsız | her vektör span'a yeni bir boyut ekliyor (B02 8:52) |

## Çekirdek
İki vektör hizalıysa ya da üçüncü vektör ilk ikinin span'ındaysa, en az bir vektör gereksizdir (B02 8:16). Gereksiz vektör, zaten diğerlerinin span'ında olduğu için onların lineer kombinasyonu olarak yazılabilir (B02 8:40). Bağımsızlıkta her vektör yeni bir boyut açar; 3B'de üç bağımsız vektör üç serbest skalerin tam kullanımıyla bütün uzaya erişir (B02 8:05, B02 8:52). Rastgele seçilen üçüncü vektör neredeyse kesinlikle ilk ikinin span'ında değildir (B02 7:42). Dönüşümde, i-hat ve j-hat'in indiği vektörler bağımlıysa (biri diğerinin ölçeklenmiş hali), dönüşüm 2B uzayı bir çizgiye ezer (B03 9:21).

## Kanonik örnek
Videoda sayısal bağımlılık örneği yoktur [kaynak dışı: sayısal örnek yok]. Durumlar:
- İki vektör hizalı: span yalnız bir çizgi, vektörler bağımlı (B02 3:43, B02 8:16).
- Üçüncü vektör ilk ikinin span'ında: span aynı levhada kalır, bağımlı (B02 7:26).
- Üçüncü vektör rastgele: bağımsız, bütün 3B uzaya erişim (B02 7:48).

## Tuzaklar
- Bağımlılık, hizalı iki vektörle sınırlı değildir; üçüncü vektörün ilk ikinin span'ına düşmesi de bağımlılıktır (B02 7:26, B02 8:16).
- Bağımsızlık "yeni boyut ekleme" demektir; vektör sayısıyla değil, span'ı büyütüp büyütmemesiyle ölçülür (B02 8:52).

## Bağlantılar
Önkoşul: [[lineer-kombinasyon]] · [[span]]. Kullanan: [[baz]] · [[rank]]. Geçtiği bölümler: [[02-linear-combinations-span-basis]] · [[03-linear-transformations-and-matrices]].

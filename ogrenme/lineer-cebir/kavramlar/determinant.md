---
tip: kavram
terim_en: "determinant"
kaynak_bolumler: [6, 7]
guven: orta
son_teyit: 2026-11-17
---
# Determinant (determinant)

## Tanım
Lineer bir dönüşümün herhangi bir bölgenin alanını (3B'de hacmini) değiştirdiği ortak çarpandır (B06 2:28). Sayısal olarak 2x2 matris için $ad - bc$'dir (B06 7:37).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\det A$ | $A$ matrisinin determinantı (gösterim videoda söylenmez, ad kullanılır) [?] |
| $a, b, c, d$ | 2x2 matrisin girdileri (B06 7:37) |
| $\hat{i}, \hat{j}, \hat{k}$ | standart baz vektörleri |

## Çekirdek
- Bir birim kare, $\hat{i}$ ve $\hat{j}$'nin oluşturduğu karedir; ona olan, her kareye olur, çünkü ızgara çizgileri paralel ve eşit aralıklı kalır (B06 1:56, B06 2:04). Her şekil küçük ızgara karelerine yaklaşıklanır, dolayısıyla tüm bölgeler aynı çarpanla ölçeklenir (B06 2:08, B06 2:17).
- Değer 3 ise alan 3 katına, $\tfrac{1}{2}$ ise yarıya iner (B06 2:49, B06 2:58).
- Değer 0 ise uzay bir doğruya ya da tek noktaya çöker; her bölgenin alanı sıfır olur (B06 2:58, B06 3:14). Sıfır olup olmamak, dönüşümün uzayı küçük boyuta sıkıştırıp sıkıştırmadığını söyler (B06 3:20).
- Değer negatifse uzay yönelim değiştirmiştir; $|\det|$ yine alan çarpanıdır (B06 4:32, B06 4:37). Bkz. [[yonelim]].
- 3B'de determinant, birim küpün dönüştüğü paralel yüzlünün hacmidir (B06 6:18). Sıfırsa uzay düzleme, doğruya ya da noktaya çöker; bu, matris sütunlarının lineer bağımlı olması demektir (B06 6:32, B06 6:43).
- Denklem sisteminde determinant sıfırdan farklıysa tek çözüm vardır ve ters matris vardır; sıfırsa ters yoktur (B07 3:58, B07 6:43).
- İki matrisin çarpımının determinantı, determinantların çarpımına eşittir; videoda gerekçe verilmez, soru olarak bırakılır (B06 9:20, B06 9:31).
- 2x2 formülün sezgisi: $b = c = 0$ ise $ad$ dikdörtgenin alanıdır (B06 8:02); yalnız biri sıfırsa taban $a$, yükseklik $d$ (B06 8:15); ikisi de sıfır değilse $bc$ köşegen yönündeki germe/sıkışmadır (B06 8:25).

## Kanonik örnek
Sütunları $(3, 0)$ ve $(0, 2)$ olan matris (B06 0:47): $\hat{i}$ 3 kat, $\hat{j}$ 2 kat ölçeklenir (B06 0:51); birim kare 2x3 dikdörtgen olur (B06 0:56); alan 1'den 6'ya çıkar (B06 1:08). Formülle: $a = 3, b = 0, c = 0, d = 2$ için $ad - bc = 6 - 0 = 6$ (formül B06 7:37; bu uygulama videoda yapılmaz).

Kayma: sütunlar $(1, 0)$ ve $(1, 1)$ (B06 1:18). Paralelkenarın tabanı ve yüksekliği 1, alan 1 (B06 1:27). Formülle $1\cdot 1 - 1\cdot 0 = 1$ (formül B06 7:37).

Negatif: sütunlar $(1, 1)$ ve $(2, -1)$, determinant $-3$ (B06 4:43). Uzay çevrilir ve alanlar 3 kat olur (B06 4:51).

## Tuzaklar
- "Alanı negatif sayıyla ölçekleme" saçma görünür; video ilk tanımın eksik olduğunu söyler (B06 3:42, B06 3:49).
- Video, elle hesaplama pratiğinin lineer cebirin özü olmadığını, anlamanın özde olduğunu vurgular (B06 2:39, B06 9:07).

## Bağlantılar
- Önkoşul: [[lineer-donusum]] · [[matris]] · [[baz]] · [[lineer-bagimlilik]]
- Bunu kullanan: [[yonelim]] · [[ters-matris]] · [[rank]] · [[lineer-denklem-sistemi]]
- Geçtiği bölümler: [[06-the-determinant]] · [[07-inverse-matrices-column-space-null-space]]

---
tip: kavram
terim_en: "eigenvalue"
kaynak_bolumler: [14]
guven: orta
son_teyit: 2026-11-18
---
# Özdeğer (eigenvalue)

## Tanım
Bir özvektörün dönüşüm sırasında gerildiği ya da sıkıştırıldığı çarpandır (B14 3:22). Sayısal olarak $\det(A - \lambda I) = 0$ denkleminin köküdür (B14 7:58, B14 9:57).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\lambda$ | özdeğer (lambda), bir sayı (B14 5:31) |
| $A$ | dönüşüm matrisi |
| $I$ | birim matris (B14 6:36) |
| $\lambda I$ | köşegeninde $\lambda$, başka yerde 0 olan matris; her vektörü $\lambda$ kat ölçekler (B14 6:21, B14 6:36) |
| $A - \lambda I$ | köşegen girdilerinden $\lambda$ çıkarılmış matris (B14 6:54, B14 7:35) |

## Çekirdek
- Özdeğer pozitif, negatif ya da kesirli olabilir; $-\tfrac{1}{2}$ vektörü çevirir ve yarıya sıkıştırır, önemli olan vektörün doğrusundan çıkmamasıdır (B14 3:40, B14 3:46, B14 3:56).
- Dönmede özdeğer 1'dir, çünkü dönme uzunluk değiştirmez; bu, 3 boyutlu dönme ekseni özvektörü için geçerlidir (B14 4:37).
- Mantık zinciri: $A\vec{v} = \lambda\vec{v}$ → $(A - \lambda I)\vec{v} = \vec{0}$ → $A - \lambda I$ uzayı alt boyuta sıkıştırır → determinantı sıfırdır (B14 6:54, B14 7:14, B14 7:29). Bu bağ, determinantın lineer denklem sistemlerinin sıfır olmayan çözümüyle ilişkisini bilmeyi gerektirir (B14 9:16). Bkz. [[determinant]], [[lineer-denklem-sistemi]].
- Sezgi: $\lambda$'yı bir düğme gibi çevir; matris ve determinantı değişir; determinantı sıfır yapan "tatlı nokta" özdeğerdir (B14 7:46, B14 7:58, B14 8:08).
- Bulunan özdeğerin yerleştirildiği matrisin sıfıra gönderdiği vektörler, o özdeğerli özvektörlerdir (B14 10:09, B14 10:24). Bkz. [[ozvektor]].
- Köşegen matriste köşegen girdileri özdeğerlerdir; köşegenleştirilmiş matriste de özdeğerler köşegendedir (B14 13:23, B14 15:37). Bkz. [[ozbaz-ve-kosegenlestirme]].
- Gerçek çözüm yoksa özvektör yoktur; kökler sanal sayı olabilir (B14 11:22, B14 11:28).

## Kanonik örnek
Sütunları $(3, 0)$ ve $(1, 2)$ olan matris (B14 9:28):
1. Köşegenden $\lambda$ çıkarılıp determinant alınır: $(3 - \lambda)(2 - \lambda)$ (B14 9:35, B14 9:50).
2. Determinant sıfır olmalı; kökler $\lambda = 2$ ve $\lambda = 3$ (B14 9:57).
3. $\lambda = 3$: x eksenindeki vektörler 3 kat gerilir; $\lambda = 2$: $(-1, 1)$ doğrusundaki vektörler 2 kat gerilir (B14 2:26, B14 2:49, B14 10:24, B14 10:35).

Sütunları $(2, 1)$ ve $(2, 3)$ olan matris: determinantı sıfır yapan değer $\lambda = 1$; o zaman $A - \lambda I$ uzayı doğruya sıkıştırır ve özvektör yerinde sabit kalır (B14 7:35, B14 8:08, B14 8:22, B14 8:58). Hesap: $(2 - \lambda)(3 - \lambda) - 2$ ifadesi $\lambda = 1$ için $2 - 2 = 0$ [kaynak dışı].

Dönme (90 derece, sütunlar $(0, 1)$ ve $(-1, 0)$): polinom $\lambda^2 + 1$, kökler $i$ ve $-i$, gerçek özdeğer yok (B14 11:06 - B14 11:28). Kayma (sütunlar $(1, 0)$ ve $(1, 1)$): polinom $(1 - \lambda)^2$, tek kök 1 (B14 11:40 - B14 12:09).

## Tuzaklar
- Aynı matrisin özdeğeri başka matriste farklı olur; 1 yalnız o örneğe aittir (B14 8:12, B14 8:16).
- Özdeğerin bulunması özvektörün bulunması değildir; ikinci adım olarak $\lambda$ yerleştirilip sıfıra giden vektörler çözülür (B14 10:09).
- Tek bir özdeğer, bir doğru ya da tüm düzlem dolusu özvektör taşıyabilir (B14 12:21, B14 12:33).
- Determinant ve lineer sistem konuları sağlam değilse ifade "bir anda ortaya çıkmış" görünür (B14 9:16).

## Bağlantılar
- Önkoşul: [[determinant]] · [[lineer-denklem-sistemi]] · [[matris-vektor-carpimi]] · [[ozvektor]]
- Bunu kullanan: [[ozbaz-ve-kosegenlestirme]]
- Geçtiği bölümler: [[14-eigenvectors-and-eigenvalues]]

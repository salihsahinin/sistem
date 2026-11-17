---
tip: bolum
bolum: 6
baslik: "The determinant | Chapter 6, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=Ip3X9LOh2dk&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=6"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/The determinant _ Chapter 6, Essence of linear algebra.md"
yayin: 2016-08-11
izlendi: 2026-11-17
---
# B06 · Determinant (The determinant)

## Tek cümle
Determinant, bir lineer dönüşümün herhangi bir bölgenin alanını (3B'de hacmini) kaç kat değiştirdiğini ölçer; işareti uzayın yönelimin ters dönüp dönmediğini söyler (B06 0:39, B06 4:32).

## Ana fikirler
- Bir dönüşümün uzayı ne kadar gerdiğini ya da sıkıştırdığını ölçmek, onu anlamak için yararlıdır (B06 0:31). Bkz. [[determinant]].
- Bir birim karenin alan değişimini bilmek, her bölgenin alan değişimini söyler; çünkü ızgara çizgileri paralel ve eşit aralıklı kalır ve her şekil yeterince küçük ızgara karesiyle yaklaşıklanır (B06 1:46, B06 2:04, B06 2:08). Bkz. [[determinant]].
- Bu ortak ölçek çarpanı dönüşümün **determinantıdır** (B06 2:28). Bkz. [[determinant]].
- 2B'de determinant 0 ise uzay bir doğruya ya da tek noktaya çöker; determinantın sıfır olup olmadığına bakmak dönüşümün uzayı küçük boyuta sıkıştırıp sıkıştırmadığını gösterir (B06 2:58, B06 3:20). Bkz. [[determinant]], [[rank]].
- Determinant negatif olabilir; bu **yönelimin (orientation)** ters dönmesidir; mutlak değer yine alan çarpanıdır (B06 3:45, B06 4:32, B06 4:37). Bkz. [[yonelim]].
- 3B'de determinant hacim çarpanıdır; birim küpün dönüştüğü paralel yüzlünün (parallelepiped) hacmidir (B06 5:36, B06 6:18). Bkz. [[determinant]].
- 3B'de determinant 0 ise sütunlar lineer bağımlıdır (B06 6:43). Bkz. [[lineer-bagimlilik]].
- 3B'de yönelim sağ el kuralıyla tarif edilir (B06 6:58). Bkz. [[yonelim]].
- 2x2 matris için formül $ad - bc$'dir (B06 7:37). Bkz. [[determinant]].
- Video, hesabı elle çalışmanın "lineer cebirin özü" içinde olmadığını, determinantın neyi temsil ettiğini anlamanın ise içinde olduğunu söyler (B06 9:07).

## Akış
- **Understanding determinants:** Matrisin sütunları $(3, 0)$ ve $(0, 2)$ ise alan 6 katına çıkar; kayma matrisi alanı değiştirmez; tek birim karenin davranışı tüm alanlar için geçerlidir (B06 0:47 - B06 2:28).
- **Interpreting 2D determinants:** Determinant 3 ise alan 3 katına, $\tfrac{1}{2}$ ise yarıya iner; 0 ise uzay doğruya ya da noktaya çöker (B06 2:49 - B06 3:30).
- **Negative determinants:** Negatif determinant yönelimi tersine çevirir; $\hat{i}$, $\hat{j}$'ye yaklaştırılarak determinantın 0'dan negatife geçmesinin doğal olduğu gösterilir (B06 3:45 - B06 5:30).
- **Determinants in 3D:** Hacim çarpanı, sıfır determinant, sağ el kuralı (B06 5:33 - B06 7:21).
- **Computing determinants:** 2x2 formül ve sezgisi; 3B formülünün de pratikle öğrenileceği (B06 7:31 - B06 9:07).
- **Closing thoughts:** İki matrisin çarpımının determinantı, determinantların çarpımına eşittir; bunu tek cümleyle açıklama sorusu bırakılır (B06 9:20 - B06 9:42).

## Formüller ve örnekler
**Örnek 1: ölçekleme.** Sütunları $(3, 0)$ ve $(0, 2)$ olan matris (B06 0:47):
1. $\hat{i}$ 3 kat, $\hat{j}$ 2 kat ölçeklenir (B06 0:51).
2. Alt kenarı $\hat{i}$ üzerinde, sol kenarı $\hat{j}$ üzerinde olan 1x1 kare, 2x3 dikdörtgene dönüşür (B06 0:56).
3. Alan 1'den 6'ya çıkar; alan çarpanı 6 (B06 1:08).

**Örnek 2: kayma (shear).** Sütunları $(1, 0)$ ve $(1, 1)$ (B06 1:18):
1. $\hat{i}$ yerinde kalır, $\hat{j}$ $(1, 1)$'e gider (B06 1:18).
2. Birim kare paralelkenara dönüşür; tabanı ve yüksekliği yine 1 olduğundan alan 1 kalır (B06 1:27).
3. Alan çarpanı 1 (B06 1:39).

**Örnek 3: negatif determinant.** Sütunları $(1, 1)$ ve $(2, -1)$ olan matrisin determinantı $-3$'tür (B06 4:43). Uzay ters döner ve alanlar 3 kat ölçeklenir (B06 4:51). Kontrol: matris $\begin{bmatrix} 1 & 2 \\ 1 & -1 \end{bmatrix}$ için $ad - bc = (1)(-1) - (2)(1) = -3$ (formül B06 7:37; bu hesap formülün uygulamasıdır, videoda adım adım yapılmaz).

**2x2 formül:** $a, b, c, d$ girdileri için (B06 7:37)

$$\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc$$

Sezgi: $b = c = 0$ ise $a$, $\hat{i}$'nin x yönünde, $d$ ise $\hat{j}$'nin y yönünde gerilmesidir; $ad$ dikdörtgenin alanıdır (B06 7:48 - B06 8:15). Yalnız $b$ ya da $c$ sıfırsa taban $a$, yükseklik $d$ olan paralelkenar elde edilir, alan yine $ad$ (B06 8:15, B06 8:21). İkisi de sıfır değilse $bc$ terimi paralelkenarın köşegen yönünde gerilmesini ya da sıkışmasını söyler (B06 8:25, "gevşek anlatımla").

**Ortak yapı:** İki matrisin çarpımının determinantı, ilk iki determinantın çarpımına eşittir (B06 9:20).

## Videonun uyardığı yanılgılar
- "Alanı negatif bir sayıyla ölçeklemek" bir şey ifade etmiyor gibi görünür; video, ilk anlatımın tam doğru olmadığını söyler ve negatif değerin yönelim ters dönmesini ifade ettiğini belirtir (B06 3:42, B06 3:49).

## Açık sorular / sonraki bölüme köprü
- Soru: Çarpımın determinantının determinantların çarpımına eşit olması neden mantıklı, tek cümleyle? (B06 9:31)
- Video, bu bilgiyi lineer denklem sistemlerine bağlayacağını söyler (B06 9:42): [[07-inverse-matrices-column-space-null-space]].

## Kavramlar
[[determinant]] · [[yonelim]] · [[lineer-bagimlilik]] · [[rank]] · [[matris-carpimi]]

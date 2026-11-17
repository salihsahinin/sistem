---
tip: bolum
bolum: 4
baslik: "Matrix multiplication as composition | Chapter 4, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=XkY2DOUCWMU&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=4"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Matrix multiplication as composition _ Chapter 4, Essence of linear algebra.md"
yayin: 2016-08-09
izlendi: 2026-11-17
---
# B04 · Bileşke Olarak Matris Çarpımı (Matrix Multiplication as Composition)

## Tek cümle
İki matrisi çarpmak, bir dönüşümü uyguladıktan sonra ötekini uygulamak demektir; sonuç matrisinin sütunları, sol matrisin sağ matrisin sütunlarına uygulanmasıdır ve sıra önemlidir (B04 3:56, B04 6:31, B04 8:06).

## Ana fikirler
- Lineer dönüşüm tamamen baz vektörlerinin indiği yerle belirlenir; bu yerler matrisin sütunları olarak kaydedilir ve matris-vektör çarpımı bu dönüşümü vektöre uygulamaktır (B04 0:41, B04 1:33, B04 1:46). Bkz. [[lineer-donusum]], [[matris-vektor-carpimi]].
- Bir dönüşümü öteki izleyince toplam etki yine bir lineer dönüşümdür; buna bileşke (composition) denir ve kendi matrisi vardır (B04 2:15, B04 2:22, B04 2:28). Bkz. [[matris-carpimi]].
- Bileşke matrisine iki matrisin çarpımı denir; sayılarla uygulamak ile bileşke matrisi uygulamak aynı sonucu verir (B04 3:26, B04 3:42). Bkz. [[matris-carpimi]].
- Okuma sağdan sola: önce sağdaki matrisin dönüşümü, sonra soldaki uygulanır; bu işlev gösteriminden gelir (B04 4:05, B04 4:17). Bkz. [[matris-carpimi]].
- Bileşke matrisinin birinci sütunu, sol matrisin sağ matrisin birinci sütunuyla çarpımıdır; ikinci sütun için aynısı (B04 6:31, B04 6:48). Bkz. [[matris-carpimi]].
- Çarpım sırası önemlidir: önce kayma sonra döndürme ile önce döndürme sonra kayma farklı sonuç verir (B04 8:06). Bkz. [[matris-carpimi]].
- Çarpım birleşmelidir (associative): A, B, C için parantezin yeri önemsizdir; dönüşüm olarak düşünülünce bu apaçıktır (B04 8:29, B04 8:55). Bkz. [[matris-carpimi]].
- Formülü ezberlemeden önce matris çarpımının ne temsil ettiğini düşünmeye alışmak, özelliklerin anlaşılmasını kolaylaştırır (B04 7:09, B04 7:19). Bkz. [[matris-carpimi]].

## Akış
**Linear transformations recap.** Önceki bölümün özeti: lineer dönüşüm, vektör girdi ve çıktılı fonksiyondur; görsel olarak ızgara çizgileri paralel ve eşit aralıklı, orijin sabit (B04 0:25). Dönüşüm baz vektörlerinin indiği yerle tamamen belirlenir, çünkü her vektör baz vektörlerinin lineer kombinasyonudur (B04 0:41, B04 0:51). $(x, y)$ vektörü, i-hat'in yeni konumunun $x$ katı artı j-hat'in yeni konumunun $y$ katına iner (B04 1:10, B04 1:18). Konvansiyon: bu konumlar matrisin sütunları, ölçekleyip toplama da matris-vektör çarpımıdır (B04 1:33).

**Matrix composition concept.** Bir dönüşümü öteki izlediğinde etki, ikisinden de farklı yeni bir lineer dönüşümdür; örnek: 90 derece saat yönünün tersine döndürme, sonra kayma (B04 2:07, B04 2:15, B04 2:22). Bileşke de i-hat ve j-hat izlenerek tek bir matrisle tanımlanır (B04 2:28).

**Visualizing matrix product.** Uzun yol: vektörü önce sola döndürme matrisiyle, sonra çıkanı sola kayma matrisiyle çarpmak; bileşke matrisi ise aynı sonucu tek adımda verir (B04 3:05, B04 3:26). Bu matrise ilk ikisinin çarpımı demek makuldür (B04 3:42). Sayı ormanında kaybolmamak için geometrik anlamı hatırlamak gerekir (B04 3:50, B04 3:56). Okuma sağdan soldadır (B04 4:05).

**Computing composition.** Sayısal örnek: M1 ve M2 ile i-hat ve j-hat izlenir, animasyon izlemeden yalnız girdilerle bileşke matrisi bulunur (B04 4:56).

**General matrix multiplication.** Aynı akıl yürütme harfli girdilerle de çalışır (B04 5:56). İ-hat başlangıçta sağ matrisin birinci sütununa iner; sol matrisle çarpmak ikinci dönüşümden sonraki konumu verir (B04 6:14, B04 6:22). Formül ezberi yerine "bir dönüşüm sonra öteki" bakışı önerilir (B04 7:00, B04 7:09).

**Non-commutativity.** Matrislerin sırası önemli mi sorusu, kayma ve 90 derece döndürmeyle cevaplanır: sonuçlar farklıdır (B04 7:27, B04 8:06). Bu, matris çarpımı yapmadan zihinde görselleştirilebilir (B04 8:12).

**Associativity and conclusion.** Birleşme özelliğinin sayısal ispatı "korkunç ve aydınlatıcı olmayan"dır; dönüşüm olarak düşünülünce özellik önemsiz hale gelir: C, sonra B, sonra A her iki parantezlemede de aynı sırayla uygulanır (B04 8:48, B04 8:55, B04 9:04). Bu gerçek bir ispattır ve neden doğru olduğunun açıklamasıdır (B04 9:21).

## Formüller ve örnekler
**Örnek 1: döndürme sonra kayma** (B04 2:07, B04 2:36, B04 2:44):
- Döndürme: 90 derece saat yönünün tersine; kayma sonra uygulanır (B04 2:07).
- İ-hat iki dönüşümden sonra $(1, 1)$'e iner; bileşke matrisinin birinci sütunu $(1,1)$ (B04 2:36).
- J-hat sonunda $(-1, 0)$'a iner; ikinci sütun $(-1, 0)$ (B04 2:44).
- Bileşke matrisi:
$$\begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}$$
Satır yazımı sütun tanımından türetilmiştir [kaynak dışı: yazım].

**Örnek 2: M1 sonra M2** (B04 4:31, B04 4:40, B04 4:49):
- M1 sütunları $(1,1)$ ve $(-2,0)$ (B04 4:31); M2 sütunları $(0,1)$ ve $(2,0)$ (B04 4:40).
- İ-hat: M1 sonrası $(1,1)$ (M1'in ilk sütunu) (B04 5:08). Sonra M2'yi uygula: $1\cdot(0,1) + 1\cdot(2,0) = (2,1)$ (B04 5:16, B04 5:25). Bu, bileşkenin birinci sütunudur (B04 5:30).
- J-hat: M1 sonrası $(-2, 0)$ (B04 5:34). Sonra M2: $-2\cdot(0,1) + 0\cdot(2,0) = (0,-2)$ (B04 5:42). Bu, bileşkenin ikinci sütunudur (B04 5:42).
- Bileşke matrisi sütunları $(2,1)$ ve $(0,-2)$:
$$M_2 M_1 = \begin{bmatrix} 2 & 0 \\ 1 & -2 \end{bmatrix}$$
Ara çarpımlar videoda sözle geçmez, yalnız sonuç vektörleri söylenir [kaynak dışı: ara adımlar]. Sonuç matrisinin satır yazımı türetilmiştir [kaynak dışı: yazım].

**Genel kural** (B04 6:31, B04 6:48): sol matris $L$, sağ matris $R$ olsun; $R$'nin sütunları $r_1, r_2$ ise
$$L R = \begin{bmatrix} L r_1 & L r_2 \end{bmatrix}$$
Birinci sütun $L$ çarpı $R$'nin birinci sütunu; ikinci sütun $L$ çarpı $R$'nin ikinci sütunu (B04 6:31, B04 6:48). Harfli yazım sözlü kuralın gösterimidir [kaynak dışı].

**Sıra önemlidir** (B04 7:37, B04 7:43, B04 7:53):
- Kayma (i-hat sabit, j-hat sağa itilir) ve 90 derece döndürme seçilir (B04 7:37).
- Önce kayma sonra döndürme: i-hat $(0, 1)$, j-hat $(-1, 1)$; ikisi birbirine yakın bakar (B04 7:43, B04 7:51).
- Önce döndürme sonra kayma: i-hat $(1, 1)$, j-hat $(-1, 0)$; ikisi daha uzağa bakar (B04 7:53).
- Sonuçlar farklıdır, yani sıra önemlidir (B04 8:06).

**Birleşme** (B04 8:29): $(AB)C = A(BC)$; her iki durumda da önce C, sonra B, sonra A uygulanır (B04 9:04, B04 9:12).

## Videonun uyardığı yanılgılar
- Sayı ormanında kaybolmak: matris çarpımı geometrik olarak "bir dönüşüm sonra öteki"dir (B04 3:50, B04 3:56).
- Okuma yönü sezgiye ters: sağdan sola, önce sağdaki matris uygulanır (B04 4:05, B04 4:10).
- Formülü ezberlemek; önce ne temsil ettiğini düşünmek gerekir (B04 7:00, B04 7:09).
- Sıranın önemsiz olduğunu sanmak: iki farklı sıra farklı bileşke verir (B04 8:06).
- Birleşme özelliğini sayılarla ispat etmeye çalışmak zor ve aydınlatıcı değildir; dönüşüm bakışı bunu önemsiz kılar (B04 8:48, B04 8:55).

## Açık sorular / sonraki bölüme köprü
- Sonraki bölüm: bu fikirleri iki boyutun ötesine taşımak (B04 9:47). Bkz. [[05-three-dimensional-linear-transformations]].
- Videonun teşviki: iki dönüşüm hayal et, art arda uygula, sonra matris çarpımını sayısal çıkar (B04 9:31).

## Kavramlar
[[matris-carpimi]] · [[matris-vektor-carpimi]] · [[lineer-donusum]] · [[matris]] · [[baz]]

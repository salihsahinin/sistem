---
tip: bolum
bolum: 14
baslik: "Eigenvectors and eigenvalues | Chapter 14, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=PFDu9oVAE-g&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=14"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Eigenvectors and eigenvalues _ Chapter 14, Essence of linear algebra.md"
yayin: 2016-09-15
izlendi: 2026-11-18
---
# B14 · Özvektörler ve özdeğerler (Eigenvectors and eigenvalues)

## Tek cümle
Özvektör (eigenvector), bir dönüşümde kendi doğrultusundan (span) çıkmayan, yalnızca bir sayıyla gerilen ya da sıkışan vektördür; o sayı özdeğerdir (eigenvalue); özvektörlerden bir baz kurulabiliyorsa dönüşüm o bazda köşegen matristir (B14 3:22, B14 15:37).

## Ana fikirler
- Konunun zor görünmesinin nedeni özvektörlerin kendisi değil, öncesindeki konularda (matrisi dönüşüm olarak görme, determinant, lineer sistemler, baz değişimi) zayıf zemindir (B14 0:51, B14 1:10). Bkz. [[lineer-donusum]], [[determinant]], [[baz-degisimi]].
- Çoğu vektör dönüşümde kendi doğrultusundan sapar; bazı özel vektörler doğrultusunda kalır ve matrisin etkisi onlar için yalnızca bir skalerle germe ya da sıkıştırmadır (B14 1:44, B14 1:57). Bkz. [[ozvektor]].
- Özvektöre karşılık gelen gerilme çarpanı özdeğerdir; negatif de olabilir, örneğin $-\tfrac{1}{2}$ vektörü çevirir ve yarıya sıkıştırır (B14 3:22, B14 3:46). Bkz. [[ozdeger]].
- 3 boyutlu bir dönmenin özvektörü dönme eksenidir; özdeğeri 1'dir çünkü dönme uzunluğu değiştirmez (B14 4:11, B14 4:37). Bkz. [[ozvektor]].
- Özvektör ve özdeğer, koordinat sistemine daha az bağımlı biçimde dönüşümün özünü verir (B14 5:00). Bkz. [[ozvektor]].
- Simgesel koşul $A\vec{v} = \lambda\vec{v}$; bu, $(A - \lambda I)\vec{v} = \vec{0}$ biçimine getirilir (B14 5:40, B14 6:54). Bkz. [[ozdeger]], [[matris-vektor-carpimi]].
- Sıfır olmayan $\vec{v}$ için bu ancak $A - \lambda I$ uzayı alt boyuta sıkıştırıyorsa, yani determinantı sıfırsa mümkündür (B14 7:14, B14 7:29). Bkz. [[determinant]], [[null-uzayi]].
- Özdeğerler $\det(A - \lambda I) = 0$ denkleminin kökleridir; özvektörler, o $\lambda$ için $A - \lambda I$'nin sıfıra gönderdiği vektörlerdir (B14 7:58, B14 10:09). Bkz. [[ozdeger]].
- Bir 2 boyutlu dönüşümün gerçek özvektörü olmayabilir (90 derece dönme); kayma tek özdeğere ama yalnız bir doğru dolusu özvektöre sahiptir; her şeyi 2 ile ölçekleyen matriste ise tüm düzlem özvektördür (B14 10:46, B14 11:35, B14 12:21). Bkz. [[ozvektor]].
- Baz vektörleri özvektörse matris köşegendir, köşegen girdileri özdeğerlerdir; köşegen matrisin kuvvetini almak kolaydır (B14 13:11, B14 14:09). Bkz. [[ozbaz-ve-kosegenlestirme]].
- Özvektörler uzayı geriyorsa baz değişimi ile dönüşüm köşegenleştirilir; özvektörlerden oluşan baza özbaz (eigenbasis) denir (B14 14:42, B14 15:55). Bkz. [[ozbaz-ve-kosegenlestirme]], [[baz]], [[span]].

## Akış
- **Introduction to eigenvectors:** Konunun neden sezgisel gelmediği ve hangi önkoşulların gerektiği anlatılır (B14 0:00 - B14 1:19).
- **Geometric interpretation:** Sütunları $(3, 0)$ ve $(1, 2)$ olan dönüşümde $\hat{i}$ ve $(-1, 1)$ doğrultularında kalan vektörler gösterilir (B14 1:25 - B14 2:49).
- **Eigenvalues defined:** Bu özel vektörlerin adı özvektör, gerilme çarpanının adı özdeğerdir; 3 boyutlu dönme ekseni örneği verilir (B14 2:59 - B14 4:37).
- **Applications and context:** Matrisin sütunlarını okumak yerine özvektör ve özdeğerlere bakmak, koordinat sistemine daha az bağlı bir anlayış verir (B14 4:48 - B14 5:15).
- **Computing eigenvectors:** $A\vec{v} = \lambda\vec{v}$, $\lambda I$ ile yeniden yazım, $\det(A - \lambda I) = 0$ koşulu (B14 5:27 - B14 7:35).
- **Practical calculation example:** $\lambda$ düğmesini çevirme sezgisi; sütunları $(2, 1)$ ve $(2, 3)$ olan matriste $\lambda = 1$; sütunları $(3, 0)$ ve $(1, 2)$ olan matriste $\lambda = 2$ ve $\lambda = 3$ (B14 7:46 - B14 10:35).
- **Special cases:** 90 derece dönme (gerçek özdeğer yok), kayma (tek özdeğer 1) (B14 10:46 - B14 12:14).
- **Non-unique eigenvectors:** Her şeyi 2 ile ölçekleyen matris (B14 12:21 - B14 12:42).
- **Diagonal matrices:** Baz vektörleri özvektörse matris köşegendir; 100. kuvvet kolaylaşır (B14 13:11 - B14 14:36).
- **Eigenbasis and change of basis:** Baz değişimi sandviçi ile köşegen matris elde etmek; kaymada bu mümkün değildir (B14 14:42 - B14 16:23).

## Formüller ve örnekler
**Simgesel tanım** (B14 5:31, B14 5:40):

$$A\vec{v} = \lambda\vec{v}$$

$A$ dönüşümü temsil eden matris, $\vec{v}$ özvektör, $\lambda$ karşılık gelen özdeğer.

**Örnek 1: sütunları $(3, 0)$ ve $(1, 2)$ olan dönüşüm** (B14 1:25 - B14 1:31). Matris $\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ (sütunlardan okunur).
1. $\hat{i}$ birinci sütundan $3\hat{i}$'ye gider, x ekseninde kalır; x eksenindeki her vektör 3 kat gerilir (B14 2:14, B14 2:26).
2. $(-1, 1)$ vektörü 2 kat gerilir; köşegen doğru üzerindeki her vektör 2 kat gerilir (B14 2:38, B14 2:44, B14 2:49).
3. Bu iki doğru dışındaki her vektör döner ve doğrusundan çıkar; özel vektörlerin hepsi bunlardır (B14 2:59, B14 3:12).
4. Kontrol: $\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}\begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} -3 + 1 \\ 2 \end{bmatrix} = \begin{bmatrix} -2 \\ 2 \end{bmatrix} = 2\begin{bmatrix} -1 \\ 1 \end{bmatrix}$ [kaynak dışı] (videoda adım adım yapılmaz).

**Örnek 2: yeniden yazım adımları** (B14 6:11 - B14 6:54):
1. $\lambda\vec{v}$ skaler-vektör çarpımıdır; sol taraf matris-vektör çarpımı olduğundan sağı da matris-vektör biçimine getirmek gerekir (B14 6:01, B14 6:11).
2. Her baz vektörünü $\lambda$ ile çarpan matrisin köşegeninde $\lambda$, başka her yerde 0 vardır; bu $\lambda I$ olarak yazılır, $I$ birim matristir (B14 6:21, B14 6:36).
3. İki taraf da matris-vektör çarpımı olunca sağ taraf çıkarılır ve $\vec{v}$ parantezine alınır: $(A - \lambda I)\vec{v} = \vec{0}$ (B14 6:45, B14 6:54).
4. $\vec{v} = \vec{0}$ her zaman çözümdür ama ilgi çekici değildir; istenen sıfır olmayan özvektördür (B14 7:06, B14 7:11).
5. Sıfır olmayan vektörü sıfıra götürebilen matris uzayı alt boyuta sıkıştırır; bu determinantın sıfır olmasıdır (B14 7:14, B14 7:29).

**Örnek 3: sütunları $(2, 1)$ ve $(2, 3)$ olan matris** (B14 7:35). Köşegen girdilerinden değişken bir $\lambda$ çıkarılır; $\lambda$ değiştikçe determinant değişir (B14 7:46, B14 7:50). Determinantı sıfır yapan $\lambda$, bu matris için 1'dir (B14 8:08). $\lambda = 1$ iken $A - \lambda I$ uzayı bir doğruya sıkıştırır, dolayısıyla sıfır olmayan bir $\vec{v}$ için $(A - \lambda I)\vec{v} = \vec{0}$; yani $A\vec{v} = \lambda\vec{v}$ (B14 8:22, B14 8:30, B14 8:40). Özdeğer 1 olduğundan $\vec{v}$ yerinde sabit kalır (B14 8:58). Hesap: matris $\begin{bmatrix} 2 & 2 \\ 1 & 3 \end{bmatrix}$, $\det(A - \lambda I) = (2 - \lambda)(3 - \lambda) - 2$; $\lambda = 1$ için $1 \cdot 2 - 2 = 0$ [kaynak dışı] (videoda hesap gösterilmez, yalnız "tatlı nokta $\lambda = 1$" denir).

**Örnek 4: özdeğerlerin bulunması, sütunlar $(3, 0)$ ve $(1, 2)$** (B14 9:28 - B14 10:35):
1. Köşegenden $\lambda$ çıkarılır ve determinant alınır; sonuç $(3 - \lambda)(2 - \lambda)$ ikinci derece polinomudur (B14 9:35, B14 9:50).
2. Determinant sıfır olmalıdır; olası özdeğerler $\lambda = 2$ ve $\lambda = 3$ (B14 9:57).
3. $\lambda = 2$ için değer matrise yerleştirilir ve bu değiştirilmiş matrisin sıfıra gönderdiği vektörler lineer sistem gibi çözülür; çözüm, $(-1, 1)$ ile gerilen köşegen doğru üzerindeki tüm vektörlerdir (B14 10:09, B14 10:24).
4. Bu, değiştirilmemiş matrisin o vektörleri 2 kat germesine denk gelir (B14 10:35).
5. $\lambda = 2$ için matris $\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$ olur, $x + y = 0$ çözümü $(-1, 1)$ doğrusunu verir [kaynak dışı] (videoda matris yazılmaz).

**Örnek 5: 90 derece dönme** (B14 10:46 - B14 11:28):
1. Her vektör kendi doğrusundan çıkar, özvektör yoktur (B14 10:53).
2. Matrisin sütunları $(0, 1)$ ve $(-1, 0)$ (B14 11:06).
3. Köşegenden $\lambda$ çıkarılıp determinant sıfırlanır; polinom $\lambda^2 + 1$ (B14 11:11, B14 11:18).
4. Kökler yalnızca sanal sayılar $i$ ve $-i$; gerçek çözüm olmaması özvektör olmaması demektir (B14 11:22, B14 11:28).

**Örnek 6: kayma** (B14 11:35 - B14 12:14):
1. $\hat{i}$ sabit kalır, $\hat{j}$ 1 birim kayar; sütunlar $(1, 0)$ ve $(1, 1)$ (B14 11:40).
2. x eksenindeki tüm vektörler özdeğeri 1 olan özvektördür; başka özvektör yoktur (B14 11:48, B14 11:55).
3. Köşegenden $\lambda$ çıkarılınca determinant $(1 - \lambda)^2$; tek kök $\lambda = 1$ (B14 11:58, B14 12:09).
4. Bu, geometrik görünümle uyuşur (B14 12:14).

**Örnek 7: her şeyi 2 ile ölçekleyen matris** (B14 12:29): tek özdeğer 2'dir, ama düzlemdeki her vektör bu özdeğerli özvektördür (B14 12:33). Matris $\begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ [kaynak dışı] (videoda yazılmaz).

**Örnek 8: köşegen matris** (B14 13:11 - B14 14:25):
1. $\hat{i}$ $-1$ ile, $\hat{j}$ 2 ile ölçekleniyor olsun; yeni koordinatlar matrisin sütunları olunca $-1$ ve 2 köşegende, diğer girdiler 0 olur (B14 13:17, B14 13:23). Matris $\begin{bmatrix} -1 & 0 \\ 0 & 2 \end{bmatrix}$ [kaynak dışı] (videoda yazılmaz).
2. Köşegen dışı girdileri 0 olan matrise köşegen matris (diagonal matrix) denir; baz vektörleri özvektörlerdir, köşegen girdileri özdeğerlerdir (B14 13:38, B14 13:45).
3. 100 kez uygulamak, her baz vektörünü karşılık gelen özdeğerin 100. kuvvetiyle ölçeklemektir (B14 14:09). Bu örnek için: $\begin{bmatrix} (-1)^{100} & 0 \\ 0 & 2^{100} \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 2^{100} \end{bmatrix}$ [kaynak dışı].
4. Köşegen olmayan matrisin 100. kuvvetini almak video diliyle "kabus" olarak anılır (B14 14:25, B14 14:31).

**Örnek 9: özbazda köşegenleştirme** (B14 14:42 - B14 16:23):
1. Özvektörler uzayı geriyorsa koordinat sistemi değiştirilip bu özvektörler baz yapılabilir (B14 14:42).
2. Yeni baz vektörlerinin koordinatları sütun yapılır; bu, baz değişim matrisidir (B14 15:08).
3. Orijinal dönüşümün sağına baz değişim matrisi, soluna tersi konur (sandviç); sonuç aynı dönüşümü yeni bazın bakışından gösteren matristir (B14 15:20).
4. Bu matris özdeğerleri köşegende taşıyan köşegen matristir, çünkü yeni bazda baz vektörleri yalnızca ölçeklenir (B14 15:37, B14 15:46).
5. 100. kuvveti hesaplamak için özbaza geç, orada hesapla, standart sisteme dön (B14 16:02).
6. Sütunları $(3, 0)$ ve $(1, 2)$ olan matris için $P = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ (sütunlar özvektörler $(1, 0)$ ve $(-1, 1)$) alınırsa $P^{-1} A P = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$ çıkar [kaynak dışı] (videoda bu sayısal hesap yapılmaz).
7. Kayma için yeterince özvektör yoktur; özbaz kurulamaz (B14 16:18).

## Videonun uyardığı yanılgılar
- Özvektör kavramının ayrıntılı hesap yöntemlerini bu video kapsamaz; yalnız kavramsal anlayış için önemli hesap fikirleri verilir (B14 5:15).
- "Her dönüşümün özvektörü vardır" yanılgısı: 90 derece dönmede gerçek özvektör yoktur (B14 10:46, B14 11:28).
- "Her özdeğer bir doğru dolusu özvektör demektir" yanılgısı: ölçekleme matrisinde tek özdeğer tüm düzlemi özvektör yapar (B14 12:21, B14 12:33).
- "Her dönüşümde özbaz kurulur" yanılgısı: kayma uzayı geren yeterli özvektöre sahip değildir (B14 16:16, B14 16:18).
- Kaynak notu: video açıklamasına göre 12:27'deki altyazıda "more that a line full" yazımı hatalıdır, doğrusu "more than a line full"; transkriptte bu ifade 12:21'lik satırda geçer, zaman damgası yaklaşık.

## Açık sorular / sonraki bölüme köprü
- Video sonunda bir bulmaca bırakır; çözüm bağlantısı video açıklamasında verilir, bulmacanın metni transkriptte yoktur [?] (B14 16:29).
- Sonraki ve son video soyut vektör uzayları üzerinedir (B14 16:40). Bölüm sayfası `15-` adıyla bu bilgi tabanında henüz yoktur; bağlantı verilmez.

## Kavramlar
[[ozvektor]] · [[ozdeger]] · [[ozbaz-ve-kosegenlestirme]] · [[determinant]] · [[baz-degisimi]] · [[lineer-donusum]] · [[null-uzayi]] · [[span]]

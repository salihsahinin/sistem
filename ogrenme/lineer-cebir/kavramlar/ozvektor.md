---
tip: kavram
terim_en: "eigenvector"
kaynak_bolumler: [14]
guven: orta
son_teyit: 2026-11-18
---
# Özvektör (eigenvector)

## Tanım
Bir lineer dönüşümde kendi doğrultusundan (span) çıkmayan, yani etkisi yalnızca bir skalerle germe ya da sıkıştırma olan sıfır olmayan vektördür (B14 1:57, B14 3:22). Simgesel olarak $A\vec{v} = \lambda\vec{v}$ koşulunu sağlayan $\vec{v}$'dir (B14 5:40).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $A$ | dönüşümü temsil eden matris (B14 5:31) |
| $\vec{v}$ | özvektör (B14 5:31) |
| $\lambda$ | karşılık gelen özdeğer, bir sayı (B14 5:31) |
| $I$ | birim matris, köşegeninde 1'ler (B14 6:36) |

## Çekirdek
- Çoğu vektör dönüşümde kendi doğrusundan sapar; vektörün indiği yerin aynı doğru üzerinde olması "tesadüf" olurdu (B14 1:44, B14 1:48).
- Doğrusal olma sayesinde, bir vektör kendi doğrultusunda kalıyorsa, o doğru üzerindeki her vektör de aynı çarpanla gerilir (B14 2:26, B14 2:49).
- Bulma yolu: $A\vec{v} = \lambda\vec{v}$ ifadesi $(A - \lambda I)\vec{v} = \vec{0}$ olarak yazılır; sıfır olmayan çözüm için $\det(A - \lambda I) = 0$ olmalıdır; sonra bulunan $\lambda$ matrise yerleştirilip bu matrisin sıfıra gönderdiği vektörler çözülür (B14 6:54, B14 7:29, B14 10:09). Bkz. [[ozdeger]].
- 3 boyutlu dönmede özvektör dönme eksenidir; böylece dönme "eksen + açı" ile düşünülür, 3x3 matrisin tamamından kolaydır (B14 4:11, B14 4:22).
- Matrisin sütunlarını okumak yerine özvektör ve özdeğerlere bakmak dönüşümün özüne, koordinat sistemine daha az bağlı biçimde ulaştırır (B14 5:00).
- Özvektörler uzayı geriyorsa onlardan baz kurulabilir ([[ozbaz-ve-kosegenlestirme]]) (B14 14:42).
- Doğru dolusu özvektör ya da tüm düzlem özvektör olabilir; hiç gerçek özvektör olmaması da mümkündür (B14 10:46, B14 12:21).

## Kanonik örnek
Sütunları $(3, 0)$ ve $(1, 2)$ olan matris $A = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ (B14 1:25 - B14 1:31):
- $\hat{i}$ özvektör, özdeğer 3; x eksenindeki her vektör 3 kat gerilir (B14 2:14, B14 2:26).
- $(-1, 1)$ özvektör, özdeğer 2; köşegen doğru üzerindeki her vektör 2 kat gerilir (B14 2:38, B14 2:49).
- Başka özvektör yoktur (B14 2:59).
- Kontrol: $A\begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} -2 \\ 2 \end{bmatrix} = 2\begin{bmatrix} -1 \\ 1 \end{bmatrix}$ [kaynak dışı] (videoda adım adım yapılmaz).

Özvektörü olmayan örnek: 90 derece dönme, sütunlar $(0, 1)$ ve $(-1, 0)$; her vektör doğrusundan çıkar (B14 10:50, B14 11:06). Tek doğru dolusu: kayma, sütunlar $(1, 0)$ ve $(1, 1)$; yalnız x ekseni özvektör doğrusu, özdeğer 1 (B14 11:40, B14 11:55). Tüm düzlem: her şeyi 2 ile ölçekleyen matris (B14 12:29, B14 12:33).

## Tuzaklar
- Sıfır vektör $(A - \lambda I)\vec{v} = \vec{0}$ denklemini hep sağlar ama özvektör sayılmaz; "boring" (sıkıcı) denir ve sıfır olmayan vektör istenir (B14 7:06, B14 7:11).
- Her dönüşümde gerçek özvektör bulunmaz (B14 10:46, B14 11:28).
- Bir özdeğer, tek bir doğru yerine daha fazlasını gerektirebilir; özvektör sayısı her zaman bir doğru değildir (B14 12:21).
- Hesap yöntemlerinin tam ayrıntısı bu videoda yoktur (B14 5:15).

## Bağlantılar
- Önkoşul: [[lineer-donusum]] · [[matris-vektor-carpimi]] · [[span]] · [[determinant]] · [[lineer-denklem-sistemi]] · [[null-uzayi]]
- Bunu kullanan: [[ozdeger]] · [[ozbaz-ve-kosegenlestirme]]
- Geçtiği bölümler: [[14-eigenvectors-and-eigenvalues]]

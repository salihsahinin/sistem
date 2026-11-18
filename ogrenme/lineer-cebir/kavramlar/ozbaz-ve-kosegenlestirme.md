---
tip: kavram
terim_en: "eigenbasis and diagonalization"
kaynak_bolumler: [14]
guven: orta
son_teyit: 2026-11-18
---
# Özbaz ve köşegenleştirme (eigenbasis and diagonalization)

## Tanım
Özbaz (eigenbasis), baz vektörlerinin hepsinin aynı zamanda özvektör olduğu bazdır (B14 15:55). Dönüşümü bu bazda yazınca matris köşegen olur ve köşegende özdeğerler durur (B14 15:37). Köşegenleştirme terimi videoda geçmez [?]; burada bu işlemin adı olarak kullanılır [kaynak dışı].

## Sembol tablosu
| sembol | anlam |
|---|---|
| köşegen matris (diagonal matrix) | köşegen dışı girdileri 0 olan matris (B14 13:38) |
| baz değişim matrisi | sütunları yeni baz vektörlerinin koordinatları olan matris (B14 15:08) |
| $P$ | baz değişim matrisi için kullanılan harf; videoda harf verilmez [kaynak dışı] |
| $P^{-1} A P$ | sandviç: tersi solda, baz değişim matrisi sağda; yeni bazdaki matris (B14 15:20) |

## Çekirdek
- Baz vektörleri özvektörse her biri yalnızca ölçeklenir; yeni koordinatlar matrisin sütunlarıdır, ölçekler köşegene oturur, kalan girdiler 0 olur (B14 13:11, B14 13:23). Bkz. [[ozvektor]], [[ozdeger]].
- Köşegen matris, tüm baz vektörleri özvektör, köşegen girdileri özdeğer demektir (B14 13:45).
- Köşegen matrisin kuvveti kolaydır: 100 kez uygulamak, her baz vektörünü karşılık gelen özdeğerin 100. kuvvetiyle ölçeklemektir; köşegen olmayan matrisin 100. kuvveti "kabus"tur (B14 14:09, B14 14:25, B14 14:31).
- Çoğu zaman baz vektörleri zaten özvektör olmaz; ama dönüşümün uzayı geren yeterince özvektörü varsa koordinat sistemi değiştirilip özvektörler baz yapılabilir (B14 14:36, B14 14:42). Bkz. [[baz-degisimi]], [[span]], [[baz]].
- Yöntem: özvektörlerin koordinatlarını sütun yapan baz değişim matrisini kur; orijinal dönüşümün sağına bu matrisi, soluna tersini koy; sonuç aynı dönüşümü yeni bazın bakışından gösteren matristir ve garanti olarak köşegendir (B14 15:08, B14 15:20, B14 15:37).
- Kuvvet hesabı için: özbaza geç, kuvveti orada hesapla, standart sisteme dön (B14 16:02).
- Her dönüşümde yapılamaz: kayma uzayı geren yeterli özvektöre sahip değildir (B14 16:16, B14 16:18).

## Kanonik örnek
Köşegen matris (B14 13:17 - B14 13:38): $\hat{i}$ $-1$ ile, $\hat{j}$ 2 ile ölçeklenir; matris $\begin{bmatrix} -1 & 0 \\ 0 & 2 \end{bmatrix}$ [kaynak dışı] (videoda matris yazılmaz, sütunların ne olduğu sözle söylenir). 100. kuvvet: $\hat{i}$ $(-1)^{100} = 1$ ile, $\hat{j}$ $2^{100}$ ile ölçeklenir [kaynak dışı] (kural B14 14:09; bu sayılar videoda hesaplanmaz).

Özbazla köşegenleştirme: sütunları $(3, 0)$ ve $(1, 2)$ olan matris, özvektörleri $(1, 0)$ (özdeğer 3) ve $(-1, 1)$ (özdeğer 2) (B14 2:14, B14 2:44). Baz değişim matrisi $P = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$, tersi $P^{-1} = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ ve
$$P^{-1}\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}P = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$$
[kaynak dışı] (videoda yöntem anlatılır, bu sayılarla hesap yapılmaz). Sonuçta köşegende özdeğerler 3 ve 2 durur, tıpkı B14 15:37'de söylendiği gibi.

## Tuzaklar
- Yalnızca özvektörlerin var olması yetmez; uzayı geren yeterli özvektör gerekir, kayma bunun karşı örneğidir (B14 16:18).
- Özbaz değişimi aynı dönüşümü başka koordinat sistemiyle yazar; dönüşümün kendisini değiştirmez (B14 15:20).
- Baz değişim matrisinin sırası: sağda baz değişim matrisi, solda tersi (B14 15:20). Sıra karışırsa sonuç farklı bakışı gösterir [?].
- Köşegen matris güzelliği her matriste kendiliğinden bulunmaz; çoğu zaman baz vektörleri özvektör olacak kadar "şanslı" olunmaz (B14 14:36).

## Bağlantılar
- Önkoşul: [[ozvektor]] · [[ozdeger]] · [[baz-degisimi]] · [[baz]] · [[span]] · [[matris-carpimi]] · [[ters-matris]]
- Bunu kullanan: yok (son kavram, bu bilgi tabanında)
- Geçtiği bölümler: [[14-eigenvectors-and-eigenvalues]] · [[13-change-of-basis]]

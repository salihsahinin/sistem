---
tip: kavram
terim_en: "dot product"
kaynak_bolumler: [9, 11, 12]
guven: orta
son_teyit: 2026-11-17
---
# Nokta çarpımı (dot product)

## Tanım
Geometrik olarak: bir vektörü diğeri boyunca izdüşürüp izdüşümün uzunluğunu öbür vektörün uzunluğuyla çarpmak; izdüşüm ters yöne bakıyorsa sonuç negatiftir (B09 1:33, 1:38, 1:46). Sayısal olarak: aynı boyutlu iki vektörün karşılıklı koordinatlarını çarpıp toplamak (B09 0:51).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\vec v \cdot \vec w$ | $\vec v$ ile $\vec w$'nin nokta çarpımı |
| $\hat u$ | uzunluğu 1 olan 2 boyutlu birim vektör (B09 7:42) |
| $\begin{bmatrix}u_x & u_y\end{bmatrix}$ | $\hat u$ ile nokta çarpımını yapan 1x2 matris (B09 10:00) |

## Çekirdek
- İşaret: aynı yöne bakanlarda pozitif, dik vektörlerde sıfır, farklı yöne bakanlarda negatif (B09 1:53, 1:59, 2:05).
- Sıra önemsizdir. Aynı uzunluklu vektörlerde simetri bunu açıklar; bir vektör 2 ile ölçeklenirse sonuç iki yorumda da 2 katına çıkar (B09 2:38, 3:47).
- Çarp-topla hesabı izdüşümle şu zincirle bağlanır: 2 boyuttan sayı doğrusuna giden her doğrusal dönüşüm 1x2 matristir; matrisi yan yatırınca bir vektör çıkar; birim vektörün koordinatları izdüşüm dönüşümünün matrisidir; bu yüzden matris-vektör çarpımı nokta çarpımıyla aynı hesaptır (B09 6:25, 6:33, 10:00, 10:08). Bkz. [[dualite]].
- Birim vektörle nokta çarpımı, vektörü o birim vektörün span'ine izdüşürüp uzunluğunu almaktır (B09 10:21, 10:26).
- Birim olmayan vektörde izdüşüm uzunluğu vektörün uzunluğuyla ölçeklenir (B09 10:34, 11:05).
- Anlatıcıya göre en önemli pratik bilgi: nokta çarpımı izdüşümleri anlamak ve vektörlerin aynı yöne eğilimli olup olmadığını sınamak için geometrik bir araçtır (B09 12:56, 13:00).
- Derin okuma: iki vektörü nokta çarpmak, birini dönüşümler dünyasına çevirmektir (B09 13:01).
- Dönüşümlerle ilişki: nokta çarpımları çoğu doğrusal dönüşümde korunmaz; korunuyorsa dönüşüm "orthonormal transformation"dır (B12 3:54, 4:31).

## Kanonik örnek
$(1,2)\cdot(3,4) = 1\cdot 3 + 2\cdot 4$ (B09 1:06); sonuç 11 [kaynak dışı].
Dönüşüm olarak: $\hat\imath\mapsto 1$, $\hat\jmath\mapsto -2$ olan 1x2 dönüşüm $(4,3)$'ü $4\cdot 1 + 3\cdot(-2) = -2$'ye götürür (B09 5:46, 6:05, 6:15); bu hesap $(1,-2)$ ile $(4,3)$'ün nokta çarpımıyla aynıdır, çünkü 1x2 matris yan yatırılmış vektör gibidir (B09 6:25, 6:33).

## Tuzaklar
- Hesabın ve geometrinin ilgisiz iki tarif olduğunu sanmak: bağları dualitedir (B09 4:00, 13:11).
- Köşegen sayı doğrusuna izdüşüm kurulumunda çıktının 2 boyutlu vektör değil sayı olduğunu unutmak; $\hat u$ girdi uzayında yaşayan vektördür (B09 8:16, 8:25).
- Nokta çarpımının dönüşümden sonra da aynı kalacağını varsaymak (B12 3:54, 4:12).

## Bağlantılar
Önkoşul: [[vektor]] · [[lineer-donusum]] · [[matris]]. Bunu kullanan: [[dualite]] · [[capraz-carpim]] · [[cramer-kurali]]. Geçtiği bölümler: [[09-dot-products-and-duality]] · [[11-cross-products-as-linear-transformations]] · [[12-cramers-rule]].

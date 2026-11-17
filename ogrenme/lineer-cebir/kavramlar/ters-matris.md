---
tip: kavram
terim_en: "inverse matrix"
kaynak_bolumler: [7]
guven: orta
son_teyit: 2026-11-17
---
# Ters matris (inverse matrix)

## Tanım
$A$ dönüşümünü tersine oynatan dönüşümün matrisi; önce $A$ sonra $A^{-1}$ uygulanırsa başlangıca dönülür (B07 4:15, B07 4:44). Yalnız determinantı sıfırdan farklı olan matrislerin tersi vardır (B07 6:15).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $A^{-1}$ | $A$'nın tersi (B07 4:15) |
| $A^{-1}A$ | hiçbir şey yapmayan özdeşlik dönüşümü (B07 4:54) |
| özdeşlik | sütunları $(1, 0)$ ve $(0, 1)$ (B07 5:11) |

## Çekirdek
- Determinant sıfırdan farklıysa $\mathbf{v}$'ye inen bir ve yalnız bir vektör vardır; dönüşümü tersine oynatınca bulunur (B07 3:58, B07 4:06). Tersine oynatma ayrı bir lineer dönüşümdür (B07 4:15).
- $A^{-1}$, "önce $A$, sonra $A^{-1}$ başa döndürür" özelliğiyle tanımlanan tek dönüşümdür (B07 4:44). Cebirsel olarak $A^{-1}A$ hiçbir şey yapmayan matristir (B07 4:54).
- Hiçbir şey yapmayan dönüşüme özdeşlik (identity) denir; $\hat{i}$ ve $\hat{j}$ yerinde kalır (B07 5:08, B07 5:11).
- Çözüm: $A\mathbf{x} = \mathbf{v}$ için $\mathbf{x} = A^{-1}\mathbf{v}$; ters pratikte bilgisayarla bulunur (B07 5:19).
- Ters olmamasının nedeni: determinant sıfırsa uzay daha küçük boyuta sıkışmıştır; bir doğruyu düzleme açmak her vektörü bir doğruya göndermeyi gerektirir, oysa fonksiyon tek girdiyi tek çıktıya götürür (B07 6:43, B07 6:52, B07 6:58, B07 7:03). 3B'de düzleme, doğruya ya da noktaya sıkıştıran dönüşümlerin de tersi yoktur (B07 7:08).

## Kanonik örnek
- $A$ saat yönünün tersine 90 derece dönüşse, $A^{-1}$ saat yönünde 90 derece dönüştür (B07 4:25).
- $A$ $\hat{j}$'yi bir birim sağa iten sağa kaymaysa, $A^{-1}$ $\hat{j}$'yi bir birim sola iten sola kaymadır (B07 4:34).

## Tuzaklar
- Ters yok demek çözüm yok demek değildir; $\mathbf{v}$ sıkışan çıktının üzerindeyse çözüm olabilir (B07 7:26, B07 7:30).
- Hesap yöntemi videoda verilmez (B07 0:27, B07 0:34).

## Bağlantılar
- Önkoşul: [[determinant]] · [[matris-carpimi]] · [[lineer-donusum]]
- Bunu kullanan: [[lineer-denklem-sistemi]]
- Geçtiği bölümler: [[07-inverse-matrices-column-space-null-space]]

---
tip: bolum
bolum: 8
baslik: "Nonsquare matrices as transformations between dimensions | Chapter 8, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=v8VSDg_WQlA&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=8"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Nonsquare matrices as transformations between dimensions _ Chapter 8, Essence of linear algebra.md"
yayin: 2016-08-17
izlendi: 2026-11-17
---
# B08 · Kare olmayan matrisler, boyutlar arası dönüşümler (Nonsquare matrices as transformations between dimensions)

## Tek cümle
Kare olmayan bir matris, farklı boyutlu iki uzay arasındaki lineer dönüşümdür: sütun sayısı girdi uzayının, satır sayısı çıktı uzayının boyutudur (B08 2:17, B08 2:37).

## Ana fikirler
- Şimdiye kadar yalnız 2B'den 2B'ye (2x2) ve 3B'den 3B'ye (3x3) dönüşümler ele alınmıştı; kare olmayan matrislerin geometrik anlamı yorumlardaki talep üzerine anlatılır (B08 0:15, B08 0:28). Bkz. [[kare-olmayan-matris]].
- Boyutlar arası dönüşümde de lineerliği belirleyen ölçüt aynıdır: ızgara çizgileri paralel ve eşit aralıklı kalır, orijin orijine gider (B08 0:51). Bkz. [[lineer-donusum]].
- Girdi uzayı ve çıktı uzayı ayrı uzaylardır; video bu yüzden girdileri çıktılara hareket ettirmez, ikisini yan yana çizer (B08 1:00, B08 1:07). Bkz. [[kare-olmayan-matris]].
- Matris yine baz vektörlerinin iniş noktalarının koordinatları sütun yapılarak kurulur (B08 1:27). Bkz. [[matris]].
- 3x2 matris, 2B'den 3B'ye dönüşümdür; sütun uzayı 3B içinde orijinden geçen bir düzlemdir ve matris tam ranktır (B08 1:57, B08 2:07, B08 2:17). Bkz. [[rank]], [[sutun-uzayi]].
- 2x3 matris, 3B'den 2B'ye dönüşümdür; video bu dönüşümü canlandırmanın rahatsız edici hissettireceğini söyler, çünkü bütün uzay bir düzleme ezilir (B08 2:37, B08 3:00). Bkz. [[kare-olmayan-matris]].
- 1x2 matris, 2B vektörleri sayılara götürür; sayı doğrusu 1B uzaydır (B08 3:13, B08 3:17, B08 3:43). Bkz. [[kare-olmayan-matris]].
- 1x2 dönüşümler önemli bir türdür ve nokta çarpımıyla güçlü bağı vardır (B08 3:59). Bkz. [[nokta-carpimi]].

## Akış
- **Giriş:** Kare olmayan matrisler için kısa not; izleyiciden kendi başına düşünmesi beklenir (B08 0:28, B08 0:35).
- **Output in 3d:** 2B girdi uzayı solda, 3B çıktı sağda; örnek dönüşüm ve matrisin 3x2 olması (B08 1:00 - B08 1:47).
- **3 x 2 matrix:** Sütun uzayı ve tam rank; 3x2, 2x3 ve 1x2 matrislerin anlamı (B08 1:57 - B08 3:59).
- **Next video: Dot products and duality:** Sonraki bölüme köprü ve izleyiciye alıştırma önerisi (B08 4:06).

## Formüller ve örnekler
**Örnek: 3x2 matris** (B08 1:33):
1. $\hat{i}$ koordinatları $(2, -1, -2)$ olan noktaya gider.
2. $\hat{j}$ koordinatları $(0, 1, 1)$ olan noktaya gider.
3. Matris iki sütun, üç satır olur (B08 1:47):

$$\begin{bmatrix} 2 & 0 \\ -1 & 1 \\ -2 & 1 \end{bmatrix}$$

(Yerleşim "inişler sütun olur" kuralının sonucudur; altyazıda yalnız iki iniş noktası sözle verilir.)

4. Sütun uzayı 3B içinde orijini kesen 2B bir düzlemdir (B08 1:57).
5. Matris tam ranktır, çünkü sütun uzayının boyutu (2) girdi uzayının boyutuna (2) eşittir (B08 2:07).

**Şekil okuma kuralı** (B08 2:17, B08 2:37):
| Matris | Sütun | Satır | Anlamı |
|---|---|---|---|
| 3x2 | 2 baz vektörü | 3 koordinat | 2B'den 3B'ye |
| 2x3 | 3 baz vektörü | 2 koordinat | 3B'den 2B'ye |
| 1x2 | 2 baz vektörü | 1 sayı | 2B'den sayı doğrusuna |

## Videonun uyardığı yanılgılar
- 1B çıktıda ızgara çizgisi fikri karışabilir, çünkü çok şey ezilir; bu durumda lineerliğin görsel anlamı: eşit aralıklı noktalar sayı doğrusuna taşınınca eşit aralıklı kalır (B08 3:25).

## Açık sorular / sonraki bölüme köprü
- Video, matris çarpımı ve lineer denklem sistemlerini farklı boyutlar arası dönüşümler bağlamında düşünmeyi izleyiciye bırakır (B08 4:06).
- Sonraki bölüm: [[09-dot-products-and-duality]].

## Kaynak notu
Teyit: İngilizce altyazı (3b1b/captions deposu, `ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/ingilizce-altyazi/chapter-08-nonsquare-matrices.en.srt`), 2026-11-17. Klibin kendi transkripti Arapça altyazıyla kaydedilmişti; tüm iddialar ve zaman damgaları İngilizce metinle karşılaştırıldı, uyuşuyor.

## Kavramlar
[[kare-olmayan-matris]] · [[lineer-donusum]] · [[matris]] · [[rank]] · [[sutun-uzayi]] · [[nokta-carpimi]]

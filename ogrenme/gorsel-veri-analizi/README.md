# Görsel veri analizi bilgi tabanı (index)

`MTH 416` Görsel Veri Analizine Giriş dersinin hafta 2-7 konuları (kırmızı işaretli kısımlar hariç). Yazım kuralı [[sema]]; kütük `log.md`.

- Ders: `MTH 416` Görsel Veri Analizine Giriş; sınav 2026-11-27 (Salih beyanı, 2026-11-29: sınava girdi, "iyi geçti").
- Ham kaynak (atıf kaynağı): `jarvis/cc/film/gva-v1/senaryo-A.md` (bölüm 00-12) ve `senaryo-B.md` (bölüm 13-22); plan `jarvis/cc/film/gva-v1/plan.md`.
- Film: `C:\sistem\sistem\jarvis\raporlar\2026-11\2026-11-26-gva-film-v1.mp4` (plan hedefi 1800 sn, 22 bölüm + açılış; P §3).
- Ders `PDF`'leri ve metinleri depo dışında: `C:\sistem\ders-veri\mth416`. Bu tabana kopyalanmadı.

## Durum (Salih beyanı, 2026-11-29)

Beyan: sınav 2026-11-27'de yapıldı, "iyi geçti"; filmin yalnız ilk 10 dakikası izlendi.

Eşleme film zaman çizelgesinden yapıldı (plan süreleri, P §3): bölüm 00-08 toplam 575 sn; bölüm 09 575. saniyede başlar, 600. saniye (10. dakika) bölüm 09'un 25. saniyesine düşer.

| Kapsam | Sayfalar | durum |
|---|---|---|
| Bölüm 01-08 (0-575 sn) | bölüm 01-08 ve ana bölümü bunlar olan kavramlar | `filmden-izlendi` |
| Bölüm 09 (575-680 sn; ilk 25 sn izlendi) | bölüm 09, [[yogunluk-donusumu]], [[uint8-tasmasi]] | `kismen-izlendi` |
| Bölüm 10-22 (680-1800 sn) | bölüm 10-22 ve ana bölümü bunlar olan kavramlar | `izlenmedi` (film hazır) |

Bu durum ölçüm değil beyandır: soru sorulmadı, sınav sonucu bilinmiyor. Bölüm başlangıç saniyeleri plan hedef sürelerinden hesaplandı; işlenmiş filmin parça süreleri 921,8 sn (bölüm 00-12) ve 889 sn (bölüm 13-22) olduğu için gerçek zaman damgaları birkaç saniye kayabilir (kaynak: `git log` commit mesajları c724af6c, fbf13296) [?]. Yeni beyan gelince tablo ve sayfalardaki `durum` alanı güncellenir.

## Bölümler (film v1)

| No | Sayfa | Konu | Hafta | Film aralığı (sn, plan) | durum |
|---|---|---|---|---|---|
| 1 | [[01-digital-image-representation]] | Görüntü bir sayı tablosudur | 2 | 20-85 | filmden-izlendi |
| 2 | [[02-resolution-aspect-ratio-and-aliasing]] | Çözünürlük, en-boy oranı, aliasing | 2 | 85-125 | filmden-izlendi |
| 3 | [[03-color-spaces-and-image-memory]] | Renk: gri, `RGB`, `HSV`, kanal, bellek | 2 | 125-185 | filmden-izlendi |
| 4 | [[04-image-file-formats-and-basic-properties]] | Dosya formatları ve temel özellikler | 2 | 185-240 | filmden-izlendi |
| 5 | [[05-images-as-numpy-arrays]] | Python'da görüntü bir NumPy dizisidir | 3-4 | 240-335 | filmden-izlendi |
| 6 | [[06-geometric-transformations-and-translation]] | Geometrik dönüşüm: eşleme ve öteleme | 3-4 | 335-405 | filmden-izlendi |
| 7 | [[07-image-scaling-and-interpolation]] | Ölçekleme ve interpolasyon | 3-4 | 405-480 | filmden-izlendi |
| 8 | [[08-rotation-flip-affine-and-perspective]] | Döndürme, aynalama, affine, perspektif | 3-4 | 480-575 | filmden-izlendi |
| 9 | [[09-intensity-transformations]] | Yoğunluk dönüşümleri | 3-4 | 575-680 | kismen-izlendi |
| 10 | [[10-histogram-equalization-and-clahe]] | Histogram, eşitleme, `CLAHE` | 5-6 | 680-780 | izlenmedi |
| 11 | [[11-image-arithmetic-and-masking]] | Görüntü aritmetiği ve maske | 5-6 | 780-855 | izlenmedi |
| 12 | [[12-hsv-color-segmentation]] | Renkli görüntü ve `HSV` segmentasyonu | 5-6 | 855-915 | izlenmedi |
| 13 | [[13-filtering-and-convolution]] | Filtreleme ve konvolüsyon | 5-6 | 915-1030 | izlenmedi |
| 14 | [[14-edge-detection]] | Kenar algılama | 5-6 | 1030-1150 | izlenmedi |
| 15 | [[15-image-thresholding]] | Eşikleme | 5-6 | 1150-1240 | izlenmedi |
| 16 | [[16-contours-and-shape-descriptors]] | Kontur, şekil ölçüleri, `ROI`, işlem hattı | 5-6 | 1240-1330 | izlenmedi |
| 17 | [[17-feature-extraction]] | Öznitelik çıkarımı | 7 | 1330-1380 | izlenmedi |
| 18 | [[18-harris-corner-detection]] | Köşe tespiti: Harris | 7 | 1380-1495 | izlenmedi |
| 19 | [[19-shi-tomasi-corner-detection]] | Shi-Tomasi ve köşe karşılaştırması | 7 | 1495-1550 | izlenmedi |
| 20 | [[20-texture-analysis-and-glcm]] | Doku ve `GLCM` | 7 | 1550-1675 | izlenmedi |
| 21 | [[21-local-binary-patterns]] | Yerel ikili örüntü: `LBP` | 7 | 1675-1755 | izlenmedi |
| 22 | [[22-applications-and-exam-summary]] | Uygulamalar ve sınav özeti | 7 | 1755-1800 | izlenmedi |

Bölüm 00 (açılış kartı, 0-20 sn, dört haftanın haritası) sayfa almadı.

## Kavramlar (kavram başına bir sayfa)

| Grup | Sayfalar | durum |
|---|---|---|
| Görüntü temsili | [[piksel-ve-goruntu-matrisi]] · [[ornekleme-ve-nicemleme]] · [[aliasing]] · [[rgb-renk-uzayi]] · [[hsv]] · [[goruntu-bellegi]] · [[kayipli-kayipsiz-sikistirma]] · [[histogram]] | filmden-izlendi |
| Python ve veri tipi | [[bgr-rgb-sirasi]] · [[numpy-indeksleme]] | filmden-izlendi |
| | [[uint8-tasmasi]] | kismen-izlendi |
| Geometri | [[ters-esleme]] · [[affine-donusum]] · [[interpolasyon]] · [[perspektif-donusum]] | filmden-izlendi |
| Yoğunluk ve renk | [[yogunluk-donusumu]] | kismen-izlendi |
| | [[histogram-esitleme]] · [[clahe]] · [[goruntu-maskesi]] | izlenmedi |
| Filtre ve kenar | [[konvolusyon]] · [[gaussian-filtre]] · [[median-filtre]] · [[keskinlestirme]] · [[sobel]] · [[canny]] · [[laplacian-ve-log]] | izlenmedi |
| Bölütleme ve şekil | [[esikleme]] · [[otsu-esikleme]] · [[kontur]] | izlenmedi |
| Öznitelik | [[oznitelik-vektoru]] · [[harris-kose]] · [[shi-tomasi]] · [[glcm]] · [[lbp]] | izlenmedi |

## Kapsam dışı, sayfası yok

Hafta 5-6 `PDF`'inde kırmızı işaretli konular sınav kapsamı dışıydı; filme girmedi (P §1), bu tabanda sayfası yok:

- morfolojik işlemler (morphological operations)
- kontur yaklaştırma (contour approximation)
- çokgen bulma (polygon detection)
- görüntü momentleri (image moments; bölüm 16'da yalnız ağırlık merkezi formülü geçer)
- bağlı bileşen analizi (connected component analysis)
- maske iyileştirme (mask refinement)
- yüksek frekans bileşenleri (high-frequency components)

## Bilinen sınırlar

- Sayfalar Jarvis'in film senaryosundan özütlendi; ders `PDF`'iyle satır satır karşılaştırılmadı. Kavram sayfalarında `guven: orta`.
- Senaryo birçok kod bloğunun çıktısını yazmaz; o sayfalarda "Ne döndürür" satırı yalnız tür ve biçim verir.
- Plan ile senaryo arasında iki fark var: taşma örneği (plan "250 + 10", senaryo "250 + 20") ve Sobel derinliği (plan tuzak listesi `CV_64F`, senaryo kodu `CV_32F`); sayfalar senaryoyu izler.

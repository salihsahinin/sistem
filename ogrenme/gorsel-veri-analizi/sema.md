# Görsel veri analizi bilgi tabanı: şema (2026-11-29)

Bu dosya bilgi tabanının yazım kuralıdır. Model: Karpathy "`LLM` Wiki" (özet `jarvis/wiki/kokenler-karpathy-llm-wiki.md`). Finansal matematik tabanının kardeşidir (`ogrenme/finansal-matematik/sema.md`); farklar `durum` değerleri, atıf biçimi ve bölüm şablonundaki kod başlığıdır (aşağıda).

Üç katman:

1. **Ham kaynak** (değişmez, yalnız okunur):
   - Film v1 senaryoları: `jarvis/cc/film/gva-v1/senaryo-A.md` (bölüm 00-12) ve `jarvis/cc/film/gva-v1/senaryo-B.md` (bölüm 13-22). Atıf kaynağı budur.
   - Film planı: `jarvis/cc/film/gva-v1/plan.md` (bölüm tablosu, süreler, kırmızı sayfa listesi).
   - Atıf yapılmayan çalışma kaynağı: ders `PDF`'leri ve metinleri (depo dışı, `C:\sistem\ders-veri\mth416`). Bu tabana kopyalanmaz.
2. **Wiki** (bu dizin): `bolumler/` film bölümü başına bir sayfa (bölüm 00 açılış kartı hariç), `kavramlar/` kavram başına bir sayfa, `README.md` index, `log.md` yalnız-ekle kütük.
3. **Şema**: bu dosya.

## Genel kurallar

- Dil Türkçe. Her kavramın İngilizce sektör terimi ilk geçtiği yerde parantez içinde verilir: "ters eşleme (inverse mapping)".
- İçerik yalnız ham kaynaktan çıkar. Kaynakta olmayan bilgi eklenirse satır sonuna `[kaynak dışı]` yazılır. Emin olunmayan şey `[?]` taşır. Senaryonun verdiği girdiden elle türetilen ara sayı (ör. eşitleme tablosunun 3. ve 4. satırı) `(hesap)` etiketi taşır.
- Her iddia atıflıdır. Atıf biçimi:
  - `(G13 c5)` = film senaryosu, bölüm 13, anlatım cümlesi 5 (senaryodaki sıra numarası).
  - `(G13 e2)` = bölüm 13, ekran 2 (senaryo-A'da "Ekran 2", senaryo-B'de "Ekran 13.2"); görsel tarifi ve ön hesap satırları bu ekrana aittir.
  - `(K13a)` = senaryodaki adlı kod bloğu.
  - `(P §3)` = `plan.md` bölüm 3 tablosu; `(P §4)` = anlatım kombinasyonu ve sınav notu listesi.
- Kod blokları senaryodan **aynen** alınır (blok adı yorumu dahil). "Ne döndürür" satırındaki sayı yalnız senaryo bir çıktı ya da ön hesap yazmışsa verilir; yazmamışsa yalnız tür ve biçim söylenir.
- Formül LaTeX ile: satır içi `$...$`, blok `$$...$$` (Obsidian MathJax). Ondalık ayırıcı virgül: `$0{,}58$`. Kod içindeki sayılar kodda olduğu gibi noktalı kalır.
- Bağlantı Obsidian biçiminde, dosya adıyla: `[[konvolusyon]]`, `[[13-filtering-and-convolution]]`. Yalnız aşağıdaki ad listesindeki adlar kullanılır; yeni ad uydurulmaz.
- Vurgu kalın harfle. Tamamı büyük harfli sözcük (kısaltma ve kod sabiti hariç), em-dash ve övgü cümlesi kullanılmaz.
- Güvenlik ya da saldırı temalı örnek kullanılmaz.
- Kırmızı işaretli (sınav dışı) konular tabana girmez; liste `README.md` "Kapsam dışı" başlığında.

## `durum` alanı (Salih beyanı, 2026-11-29)

Değer yalnız Salih'in beyanından ve film zaman çizelgesinden gelir; ölçüm değildir. Üç değer:

| değer | anlam |
|---|---|
| `filmden-izlendi` | Salih filmin bu bölümü kapsayan kısmını izledi (ilk 10 dakika) |
| `kismen-izlendi` | bölümün yalnız başı izlenen 10 dakikaya düştü |
| `izlenmedi` | film bölümü hazır, izlenmedi |

Kavram sayfasının `durum` değeri, kavramın **ana bölümünün** (kavram sayfasındaki `kaynak_bolumler` listesinin ilk elemanı) durumudur. Atama `README.md` "Durum" tablosundadır.

## Bölüm sayfası şablonu (`bolumler/<ad>.md`)

```
---
tip: bolum
bolum: N
baslik: "<filmdeki Türkçe bölüm başlığı>"
hafta: "<hafta 2 | hafta 3-4 | hafta 5-6 | hafta 7>"
ham: "<senaryo dosyası ve bölüm başlığı>"
durum: <filmden-izlendi | kismen-izlendi | izlenmedi>
son_teyit: 2026-11-29
---
# GNN · <Türkçe başlık> (<English title>)

## Tek cümle
## Tanımlar              (madde başına bir tanım; atıflı; ilgili [[kavram]] sayfasına bağlı)
## Formüller             (kaynaktaki her formül)
## Elle hesap            (senaryoda varsa girdi sayılarıyla adım adım; yoksa "senaryoda elle hesap yok")
## Kod kalıpları ve ne döndürür (kod aynen + "Ne döndürür" satırı)
## Sınav tuzakları       (senaryodaki sinav_notu ve uyarı cümleleri)
## Sonraki bölüme köprü
## Kavramlar             ([[...]] listesi)
```

Finansal matematik şablonundan fark: "Ana fikirler" yerine "Tanımlar", "Akış" yok (film akışı senaryoda), "Kod kalıpları" başlığı eklendi (plan: sınavda kod sorulabilir, `P` giriş).

## Kavram sayfası şablonu (`kavramlar/<ad>.md`)

```
---
tip: kavram
terim_en: "<English term>"
kaynak_bolumler: [G.., G..]   (ilk eleman ana bölüm)
guven: orta            (kaynak Jarvis'in film senaryosu olduğu için en çok "orta")
durum: <filmden-izlendi | kismen-izlendi | izlenmedi>
son_teyit: 2026-11-29
---
# <Türkçe ad> (<English term>)

## Tanım
## Sembol tablosu      (| sembol | anlam |; sembol yoksa parametre tablosu)
## Çekirdek            (sade dil; mekanizma: neden böyle)
## Kanonik örnek       (en küçük elle işletilmiş örnek; kaynaktaki sayılarla, atıflı)
## Tuzaklar
## Bağlantılar         ([[...]]: önkoşul · bunu kullanan · geçtiği bölümler)
```

## Ad listesi (bağlantı hedefleri; başka ad kullanılmaz)

Bölümler (film v1, bölüm 01-22):
`01-digital-image-representation` · `02-resolution-aspect-ratio-and-aliasing` · `03-color-spaces-and-image-memory` · `04-image-file-formats-and-basic-properties` · `05-images-as-numpy-arrays` · `06-geometric-transformations-and-translation` · `07-image-scaling-and-interpolation` · `08-rotation-flip-affine-and-perspective` · `09-intensity-transformations` · `10-histogram-equalization-and-clahe` · `11-image-arithmetic-and-masking` · `12-hsv-color-segmentation` · `13-filtering-and-convolution` · `14-edge-detection` · `15-image-thresholding` · `16-contours-and-shape-descriptors` · `17-feature-extraction` · `18-harris-corner-detection` · `19-shi-tomasi-corner-detection` · `20-texture-analysis-and-glcm` · `21-local-binary-patterns` · `22-applications-and-exam-summary`

Kavramlar:
- Görüntü temsili: `piksel-ve-goruntu-matrisi` · `ornekleme-ve-nicemleme` · `aliasing` · `rgb-renk-uzayi` · `hsv` · `goruntu-bellegi` · `kayipli-kayipsiz-sikistirma` · `histogram`
- Python ve veri tipi: `bgr-rgb-sirasi` · `numpy-indeksleme` · `uint8-tasmasi`
- Geometri: `ters-esleme` · `affine-donusum` · `interpolasyon` · `perspektif-donusum`
- Yoğunluk ve renk: `yogunluk-donusumu` · `histogram-esitleme` · `clahe` · `goruntu-maskesi`
- Filtre ve kenar: `konvolusyon` · `gaussian-filtre` · `median-filtre` · `keskinlestirme` · `sobel` · `canny` · `laplacian-ve-log`
- Bölütleme ve şekil: `esikleme` · `otsu-esikleme` · `kontur`
- Öznitelik: `oznitelik-vektoru` · `harris-kose` · `shi-tomasi` · `glcm` · `lbp`

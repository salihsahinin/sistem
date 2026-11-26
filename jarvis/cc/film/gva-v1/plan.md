# Görsel veri analizi filmi v1: plan (Jarvis, 2026-11-26)

Salih beyanı (2026-11-26): MTH 416 Görsel Veri Analizine Giriş sınavı 2026-11-27. Hiç çalışılmadı. Film sıfırdan anlatır, 30 dakika, 720p. Ayrıntı film ilerledikçe karesel artar. Hafta 5-6 PDF'inde kırmızı kısımlar sınavda yok. Sınavda kod sorulabilir; kod ve kodun çıktısı birlikte gösterilir. Anlatım tekniği kararı Jarvis'te.

## 1. Kaynak

- PDF: `C:\sistem\ders-veri\mth416\pdf\` (depo dışı). Metin: `C:\sistem\ders-veri\mth416\metin\hafta-*.txt`.
- Sayfa aralığı okuma: `PYTHONIOENCODING=utf-8 python hazirlik/sayfa.py hafta-5-6 28 36`. Aşağıdaki "s." değerleri PDF sayfa numarasıdır. Kaynağın tamamını tek seferde okuma; bölüm bölüm oku.
- Kırmızı (filme girmez), hafta 5-6: s.27, s.37, s.60-70 (morfoloji), s.80-82 (kontur yaklaştırma, çokgen bulma, momentler), s.84 (bağlı bileşen), s.85'in üst yarısı (slayt 149). Metinde `[K]` ile işaretli satırlar.
- Slaytta görsel yok denecek kadar az; filmdeki her görüntü `veri/` altındaki örneklerden üretilir (`hazirlik/veri_uret.py`; liste dosyanın içinde).

## 2. Ayrıntı yasası

Bölümün orta anı t dakika ise düzey = 1 + 4·(t/30)². Düzey aşağı yuvarlanır; her bölümün tablodaki **tepe** kavramı bir üst düzeyden anlatılır.

| Düzey | Bir kavram için ekrana gelen |
|---|---|
| 1 | tek cümlelik tanım + tek görsel ya da 1-3 satırlık kod kalıbı ve çıktısı |
| 2 | tanım + görsel + kod ve çıktı (3-8 satır), fonksiyonun parametreleri adıyla |
| 3 | düzey 2 + formül + piksel ızgarasında bir pikselin elle hesabı |
| 4 | düzey 3 + parametre şeridi (2-3 değer yan yana) + sınav notu |
| 5 | düzey 4 + formülün nereden geldiği (`Turetme`) + ızgaranın tamamında elle hesap + kodun satır satır okunması |

Anlatım cümlesi sayısı kılavuzu: bölüm süresi (sn) / 4,2, ± %15. Cümleler kısa, sadeden ayrıntıya; bir görselde 2-4 cümle (Salih 11-26 geri bildirimi).

## 3. Bölümler (toplam 1800 sn)

| No | Başlık | Kaynak | Süre | Düzey | Tepe kavram | Ana teknik |
|---|---|---|---|---|---|---|
| 00 | Açılış: dört haftanın haritası | - | 20 | - | - | akış şeridi: görüntü → dizi → dönüşüm → filtre → kenar → eşik → kontur → öznitelik |
| 01 | Görüntü bir sayı tablosudur | h2 s.4-11, 17-18 | 65 | 1 | örnekleme ile nicemleme farkı | fotoğraftan piksel ızgarasına yakınlaşma; bit derinliği 2^b |
| 02 | Çözünürlük, en-boy oranı, aliasing | h2 s.12-16 | 40 | 1 | çözünürlük ≠ kalite | aynı görüntü 512, 64, 16 piksel; 256 ve 4 ton yan yana |
| 03 | Renk: gri, RGB, HSV, kanal, bellek | h2 s.19-30 | 60 | 1 | bellek = M·N·C·bit/8 | kanal ayrışımı; HSV üç eksen; bellek hesabı |
| 04 | Dosya formatları ve temel özellikler | h2 s.31-44 | 55 | 1 | kayıplı ile kayıpsız | tablo (JPEG, PNG, TIFF, BMP); kontrast, histogram okuma, gürültü |
| 05 | Python'da görüntü bir NumPy dizisidir | h34 s.1-25 | 95 | 2 | BGR-RGB sırası tuzağı | kod ve çıktı: imread, shape, dtype, img[y, x], cvtColor, imwrite, copy |
| 06 | Geometrik dönüşüm: eşleme ve öteleme | h34 s.27-32 | 70 | 2 | ters eşleme neden gerekir | piksel okları; M = [[1,0,tx],[0,1,ty]]; warpAffine |
| 07 | Ölçekleme ve interpolasyon | h34 s.33-38 | 75 | 2 | bilineer interpolasyonda tek piksel | 4x4 ızgara büyütme; nearest, linear, cubic, area şeridi |
| 08 | Döndürme, aynalama, affine, perspektif | h34 s.39-52 | 95 | 2 | affine 3 nokta 2x3, perspektif 4 nokta 3x3 | getRotationMatrix2D, flip kodları, getAffineTransform, getPerspectiveTransform |
| 09 | Yoğunluk dönüşümleri | h34 s.54-68 | 105 | 2 | uint8 taşması: 250 + 10 | g = αf + β eğrisi; negatif, log, gamma eğrileri ve çıktıları; min-max |
| 10 | Histogram, eşitleme, CLAHE | h56 s.1-11 | 100 | 1 | eşitleme: 8 tonlu elle örnek | calcHist; kümülatif; equalizeHist; CLAHE global ile yerel |
| 11 | Görüntü aritmetiği ve maske | h56 s.12-20 | 75 | 1 | NumPy toplaması ile cv2.add farkı | add, subtract, addWeighted, bitwise, dairesel maske |
| 12 | Renkli görüntü ve HSV segmentasyonu | h56 s.21-26 | 60 | 2 | inRange ile maske | split; BGR2HSV (H 0-179); inRange → bitwise_and |
| 13 | Filtreleme ve konvolüsyon | h56 s.28-36 | 115 | 2 | çekirdeğin ızgarada kayması, elle hesap | blur, GaussianBlur, medianBlur, bilateralFilter; keskinleştirme, unsharp |
| 14 | Kenar algılama | h56 s.38-49 | 120 | 2 | Sobel ile bir pikselin gradyanı | gradyan; Sobel (CV_64F), Scharr, Laplacian, LoG; Canny adımları |
| 15 | Eşikleme | h56 s.50-59 | 90 | 2 | beş eşik türü tek piksel satırında | threshold türleri; adaptiveThreshold; Otsu ve iki tepeli histogram |
| 16 | Kontur, şekil ölçüleri, ROI, işlem hattı | h56 s.71-79, 83, 85-89 | 90 | 3 | alan, çevre, dairesellik | findContours, contourArea, arcLength, boundingRect, minAreaRect, ağırlık merkezi, ROI dilimi |
| 17 | Öznitelik çıkarımı | h7 s.2-10 | 50 | 3 | öznitelik vektörü | görüntü → sayı vektörü; ortalama, standart sapma; yerel ile küresel |
| 18 | Köşe tespiti: Harris | h7 s.11-17 | 115 | 3 | yapı tensörü M ve R = det − k·iz² | düz, kenar, köşe penceresi; E(u,v) türetmesi; özdeğer yorumu; cornerHarris |
| 19 | Shi-Tomasi ve köşe karşılaştırması | h7 s.18-25 | 55 | 3 | R = min(λ1, λ2) | goodFeaturesToTrack parametre şeridi; Harris ile tablo |
| 20 | Doku ve GLCM | h7 s.26-35 | 125 | 4 | 4x4 görüntüden elle GLCM | GLCM kurma; kontrast, homojenlik, enerji, korelasyon; graycomatrix; tuğla ile çim |
| 21 | LBP | h7 s.36-39 | 80 | 4 | 3x3 komşulukta elle LBP kodu | eşikle → 8 bit → ondalık; P ve R; local_binary_pattern; histogram |
| 22 | Uygulamalar ve sınav özeti | h7 s.40-45 | 45 | özet | - | birleşik öznitelik vektörü, ölçeklendirme; tek ekran: fonksiyon → ne döner |

Düzey sütunu yasadan hesaplanmış tabandır (bölüm 01 t = 0,9 dk → 1,0; bölüm 13 t = 16,2 dk → 2,2; bölüm 20 t = 26,9 dk → 4,2). **Salih kararı (2026-11-26):** bölüm 05-09 yasadan bağımsız düzey 2'dir (tanım + görsel + 3-8 satır kod ve çıktı, parametreler adıyla); süreleri değişmez, tepe kavramları düzey 3'ten anlatılır. Kod içeren kaynak slaytı olan her bölümde, düzey 1'de bile, en az bir kod ve çıktı ikilisi bulunur: sınavda kod sorulabilir.

## 4. Anlatım kombinasyonu (Jarvis kararı)

1. **Mekanizma animasyonu** (Manim): işlem hareketle görünür. Konvolüsyon, eşleme, histogram eşitleme, Harris penceresi, GLCM sayımı, LBP bitleri.
2. **Elle hesap** (`PikselIzgara`): sınavda kâğıtta yapılacak hesap aynı biçimde ekranda yapılır.
3. **Kod ve çıktı** (`kod` + `kos` + `cikti` + `goruntu`): slayttaki kod kısaltılarak ekrana gelir, gerçekten koşar, çıktısı yanında belirir. Slayttaki dosya adları `veri/` altında hazır.
4. **Parametre şeridi**: parametre değişince çıktı nasıl değişir.
5. **Karşılaştırma tablosu**: hangi yöntem ne zaman (slaytlardaki karşılaştırma sayfaları).
6. **Sınav notu** (`sinav_notu`): tuzaklar. Bilinenler: BGR-RGB sırası; img[y, x] sırası; (w, h) ile shape (h, w) farkı; uint8 taşması; cv2.add doyurur; çekirdek boyutu tek sayı; Sobel'de CV_64F; OpenCV'de H 0-179; threshold iki değer döner; findContours ikili görüntü ister; cornerHarris float32 ister.
7. **Türetme** (`Turetme`): yalnız düzey 5 ve tepe kavramlarda.

Slaytlardaki kurulum sayfaları (VS Code, Python kurulumu) bölüm 05'te tek cümleye iner.

## 5. İş bölümü: iki terminal, aynı klasör

| Terminal | Bölümler | Süre | Senaryo dosyası | Parça çıktısı |
|---|---|---|---|---|
| A | 00-12 | 915 sn | `senaryo-A.md` | `bash birlestir.sh 0 12 parca-A.mp4` |
| B | 13-22 | 885 sn | `senaryo-B.md` | `bash birlestir.sh 13 22 parca-B.mp4` |

Worktree `KAPALI`: iki terminal ayrık dosya kümelerine yazar (A yalnız `bolum_00..12.py` ve `senaryo-A.md`; B yalnız `bolum_13..22.py` ve `senaryo-B.md`), birleştirme iki terminalin `media_bNN` dizinlerini aynı diskte ister. Ortak dosyalar (`stil.py`, `plan.md`, `isci-ortak.md`, betikler) salt okunur. `stil.py` içinde hata çıkarsa lider yalnız o hatayı düzeltir, imza değiştirmez, raporuna yazar. Yeni yardımcı gerekirse bölüm dosyasının içinde tanımlanır.

Her terminalin akışı (lider = terminaldeki model):

1. Oku: bu dosya, `isci-ortak.md`, `stil.py`, `bolum_99.py`.
2. Kendi bölümlerinin kaynak sayfalarını `hazirlik/sayfa.py` ile bölüm bölüm oku; senaryo dosyasını yaz. Bölüm başına: başlık, hafta etiketi, hedef süre, düzey; ekran ekran görsel tarif, kullanılacak teknik, anlatım cümleleri (tırnak içinde, sırayla), kod metni (kod bloğunda, `kos()` ile koşacak biçimde), elle hesabın girdi sayıları. Kaynakta olmayan kavram eklenmez; kaynaktaki kod kısaltılabilir ama fonksiyon çağrıları ve parametre adları değişmez.
3. Senaryodaki her kod bloğunu sahne yazılmadan önce bir kez koş (`/c/tools/manim-venv/Scripts/python`, çalışma dizini `veri/`); koşmayan kod senaryoya girmez.
4. Bölüm başına bir işçi aç (Agent aracı; aynı anda en çok 3). İşçi emri: `isci-ortak.md` yolu + senaryo dosyası yolu + bölüm numarası + "yalnız `bolum_NN.py` yaz". Düzey 3 ve üstü bölümlerde işçi modeli opus, altında sonnet.
5. Her işçi raporundan sonra o bölümün ilk levhasına bir kez bak (`levha/bNN-1.png`); kusur varsa aynı işçiye düzeltme gönder. Bölüm başına en çok 2 geri gönderme.
6. Kendi parçanı birleştir. Diğer parça da hazırsa (`parca-A.mp4` ve `parca-B.mp4` ikisi de var) tam filmi üret: `bash birlestir.sh` → `C:\sistem\sistem\jarvis\raporlar\2026-11\2026-11-26-gva-film-v1.mp4`. Parçayı ve varsa tam filmi `SendUserFile` ile Salih'e gönder.
7. Commit yalnız kendi dosyaların: `git add cc/film/gva-v1/bolum_NN.py cc/film/gva-v1/senaryo-X.md`; push yok.

## 6. Kabul

- Toplam süre 1800 ± 60 sn; bölüm süresi hedef ± 8 sn.
- Kırmızı sayfalardan içerik yok.
- Ekrandaki her kod `kos()` ile koşmuş, her sayı hesaplanmış.
- Levha denetiminde `isci-ortak.md` kusur listesinden kalan yok ya da raporda adıyla yazılı.
- Salih'e rapor: bölüm başına süre tablosu, bilinen kusurlar, açık sorular; övgü yok.

## 7. Altyapı durumu (2026-11-26, doğrulandı)

- Manim 0.20.1, `C:\tools\manim-venv`; bu oturumda eklendi: opencv-python-headless 4.14.0, matplotlib 3.11.2, scikit-image 0.26.0 (NumPy 2.4.6 değişmedi).
- Manim 0.20.1 ile Pillow 13 arasında görüntü çizme uyumsuzluğu var; `stil.py` başındaki yama giderir.
- `bolum_99.py` 720p işlendi (27,2 sn), levhası `levha/b99-1.png`: kod paneli, gerçek çıktı görüntüsü, piksel ızgarası, kayan pencere, histogram, sınav notu, türetme bloğu çalışıyor.
- Deneme levhasından ders: 52 karakterlik kod satırı 6,3 genişlikte küçük kalıyor. Senaryoda kod satırı en çok 44 karakter; uzun çağrı parametre başına satıra bölünür.

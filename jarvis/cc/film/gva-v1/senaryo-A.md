# Görsel veri analizi filmi v1: senaryo A (bölüm 00-12, 915 sn)

Lider: terminal A (2026-11-26). Kaynak: `hazirlik/sayfa.py` ile okunan hafta 2, hafta 3-4 s.1-68, hafta 5-6 s.1-26. Kırmızı s.27 (maske kalitesi, morfoloji) dışarıda.

Genel notlar (her bölüm için geçerli):

- Kod bloklarındaki dosya adları `veri/` altındaki dosyalardır; slayttaki `images/` ve `outputs/` önekleri kısaltma için atıldı. Slaytta adı geçen ama `veri/` altında olmayan dosyaların yerine şunlar kullanıldı: `goruntu1.jpg` → `goruntu.jpg`, `goruntu2.jpg` → `tugla.png`, `once.jpg` → `gri.png`, `sonra.jpg` → `gurultulu.png`.
- Slayttaki `if ... is None: raise ...` satırları kısaltma için atıldı.
- "girdi:" yazan kod bloğu tek başına koşmaz; adı geçen değişkenler önceki bloktan `kos(metin, ad=deger)` ile verilir.
- Kod bloğu adı (`K05a` gibi) yalnız senaryo içi göndermedir; ekrana yazılmaz.
- Cümle sayısı kılavuzu süre/4,2. Cümleler `self.anlat()` ile sırayla verilir.

---

## Bölüm 00: Açılış: dört haftanın haritası

- Sınıf `Bolum0`, dosya `bolum_00.py`, hafta etiketi `hafta 2-7`, başlık "Açılış: dört haftanın haritası".
- Hedef süre: **20 sn**. Düzey: yok (harita).

Ekran 1 (akış şeridi, mekanizma): sekiz kutu soldan sağa iki satırda (4 + 4) belirir, aralarında oklar. Her kutunun içinde küçük gerçek görüntü (yükseklik en az 1.1), altında etiket:

1. görüntü: `veri/kamera.png`
2. dizi: aynı görüntünün sol üst 5x5 köşesi `PikselIzgara` olarak (sayılarla)
3. dönüşüm: `kamera.png` 25 derece döndürülmüş (`cv2.getRotationMatrix2D` + `cv2.warpAffine`)
4. filtre: `cv2.GaussianBlur(img, (15, 15), 0)`
5. kenar: `cv2.Canny(img, 100, 200)`
6. eşik: `cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)`
7. kontur: `veri/sekiller.png` üstüne `cv2.findContours` + `cv2.drawContours` (yeşil çizgi)
8. öznitelik: `PikselIzgara` olarak 1x4 vektör `[ortalama, std, alan, kenar oranı]`, sayılar `kamera.png`'den hesaplanır: ortalama, standart sapma (bir basamak), `sekiller.png` maskesindeki beyaz piksel oranı yerine "alan" için `cv2.contourArea` en büyük kontur, kenar oranı = Canny'de beyaz piksel oranı (iki basamak).

Bir ışık noktası (SARI küçük daire) kutudan kutuya oklar boyunca gezer. Kutuların üstünde ince hafta etiketi: 1-2 "hafta 2", 2-3 "hafta 3-4", 4-6 "hafta 5-6", 7-8 "hafta 5-7".

Anlatım cümleleri:

1. "Bu film dört haftalık konuyu sıfırdan, sınav sırasıyla anlatır."
2. "Görüntü önce bir sayı tablosu olur; sonra o tablo üzerinde işlem yaparız."
3. "Dönüşüm, filtre, kenar ve eşik görüntüyü adım adım sadeleştirir."
4. "Kontur nesneyi bulur; öznitelik onu bir sayı vektörüne çevirir."
5. "Film ilerledikçe ayrıntı artar: başta tanım, sonda elle hesap."

---

## Bölüm 01: Görüntü bir sayı tablosudur

- Sınıf `Bolum1`, hafta etiketi `hafta 2`. Hedef süre: **65 sn**. Düzey 1; tepe kavram (örnekleme ile nicemleme farkı) düzey 2'den.
- Kaynak: hafta 2 s.4-11, s.17-18.

Ekran 1 (yakınlaşma, mekanizma): `kamera.png` tam görünür (yükseklik 4). Sarı kare küçük bir bölgeyi (satır 120-127, sütun 250-257) işaretler; o bölge büyüyerek 8x8 `PikselIzgara` olur (sayılar `kamera.png[120:128, 250:258]`'den). Bir hücre (satır 0, sütun 0) sarı çerçeve alır; yanında `I(r, c)` etiketi ve `formul(r"I[m,n]")`.

Ekran 2 (analog ve dijital): solda `formul(r"f(x,y)")` altında "sürekli" (MAVI); sağda `formul(r"I[m,n]")` altında "ayrık" (YESIL); ortada ok.

Ekran 3 (örnekleme ve nicemleme, mekanizma, tepe): tek boyutlu yumuşak bir eğri (ör. `f(x) = 0.5 + 0.35 sin(1.3x) + 0.1 sin(3.1x)`, x 0-10) eksen üzerinde çizilir. Adım a: eşit aralıklı 12 dikey çizgi iner, eğriyle kesiştiği noktalar MAVI nokta olur; etiket "örnekleme (sampling)". Adım b: yatay 8 seviye çizgisi (MOR) gelir, her nokta en yakın seviyeye kayar (nokta hareketi görünür); etiket "nicemleme (quantization)". Kayan noktalardan birinde eski ile yeni konum arasında KIRMIZI kısa çizgi: `formul(r"e(x,y)=f(x,y)-Q(f(x,y))")`.

Ekran 4 (bit derinliği): `formul(r"L=2^b")` (boy 44). Altında dört satırlık tablo, satırlar tek tek: `b = 1 → 2`, `8 → 256`, `12 → 4096`, `16 → 65536` (değerler `2**b` ile hesaplanır, binlik ayırıcı nokta: 4.096, 65.536). Yanında 0, 128, 255 değerli üç gri kare ve etiketleri "siyah", "orta gri", "beyaz". Altında küçük not: gri `I(x, y) = 128`, RGB `I(x, y) = [128, 65, 210]` (renkli kare de çizilir; RGB sırası).

Anlatım cümleleri:

1. "Bir fotoğrafa yeterince yaklaşırsan küçük karelerden oluştuğunu görürsün."
2. "Her kare bir pikseldir (picture element): adreslenebilen en küçük örnek."
3. "Gri görüntüde her pikselin tek bir sayısı vardır."
4. "Konum satır ve sütunla yazılır: I(120, 250), 120. satır, 250. sütun."
5. "Gerçek dünyadaki görüntü süreklidir; f(x, y) ile gösterilir."
6. "Dijital görüntü ayrıktır; I[m, n] bir matristir."
7. "Süreklinden ayrığa iki adımda geçilir."
8. "Örnekleme konumu ayrıklaştırır: eğriden eşit aralıkla nokta alınır."
9. "Nicemleme değeri ayrıklaştırır: her nokta en yakın seviyeye yuvarlanır."
10. "Aradaki fark nicemleme hatasıdır: e = f eksi Q(f)."
11. "Örnekleme uzaysal ayrıntıyı, nicemleme ton ayrıntısını belirler."
12. "Seviye sayısını bit derinliği belirler: L eşittir 2 üzeri b."
13. "8 bit 256 seviye verir; değerler 0 ile 255 arasındadır."
14. "0 siyah, 128 orta gri, 255 beyazdır; renkli pikselde üç sayı vardır."
15. "Daha fazla bit tek başına daha iyi görüntü garantisi değildir."

---

## Bölüm 02: Çözünürlük, en-boy oranı, aliasing

- Sınıf `Bolum2`, hafta etiketi `hafta 2`. Hedef süre: **40 sn**. Düzey 1; tepe (çözünürlük ≠ kalite) düzey 2'den.
- Kaynak: hafta 2 s.12-16.

Ekran 1 (örnekleme şeridi): `kamera.png` üç kopya yan yana: 512, 64, 16 piksel (`cv2.resize(img, (n, n), interpolation=cv2.INTER_AREA)`, ekranda aynı boyda gösterilir; `goruntu()` küçük diziyi blok blok çizer). Altlarında "512 x 512", "64 x 64", "16 x 16". Üstte `formul(r"N_{pixel}=W \times H")` ve 1280 x 720 için sonucu (921600, `1280*720` ile; ekranda 921.600).

Ekran 2 (nicemleme şeridi): aynı görüntü 256 ton ve 4 ton yan yana (4 ton: `(img // 64) * 85`). Etiketler "256 ton (8 bit)", "4 ton (2 bit)". 4 tonlu olanda gökyüzü bandında bantlaşma (banding) MOR okla gösterilir.

Ekran 3 (tepe: çözünürlük ≠ kalite): iki görüntü yan yana, ikisi de 512 x 512: solda keskin `kamera.png`, sağda `cv2.GaussianBlur(img, (21, 21), 0)`. İkisinin altında aynı etiket "512 x 512"; sağdakinin altında KIRMIZI "aynı piksel, az ayrıntı". Altında en-boy oranı: `formul(r"\frac{W}{H}=\frac{1920}{1080}=\frac{16}{9}")`.

Ekran 4 (aliasing, mekanizma): ince çapraz çizgili desen (ör. 512 x 512, `128 + 127 * sin(0.9 * (x + 0.6 y))`) solda; sağda aynı desenin `INTER_NEAREST` ile 64 x 64'e küçültülmüş hali, yanlış ve geniş çizgiler (moiré) görünür. Altında `formul(r"f_s \ge 2 f_{max}")` ve etiket "Nyquist–Shannon".

Anlatım cümleleri:

1. "Çözünürlük, genişlik çarpı yükseklik kadar örnek demektir."
2. "Aynı görüntü 512, 64 ve 16 piksele indikçe ayrıntı kaybolur."
3. "Ton sayısı azalınca da bantlaşma (banding) başlar."
4. "Ama yüksek çözünürlük otomatik olarak yüksek kalite değildir."
5. "Bulanık bir görüntü de 512 x 512 olabilir; piksel aynı, ayrıntı az."
6. "Kaliteyi optik, odak, gürültü, sıkıştırma ve bit derinliği de belirler."
7. "En-boy oranı W bölü H'dir; 1920 x 1080 için 16:9."
8. "Yetersiz örnekleme, ince desenleri yanlış desenlere çevirir: aliasing."
9. "Belirtileri basamaklı kenarlar ve moiré desenleridir."
10. "Örnekleme frekansı en yüksek frekansın en az iki katı olmalıdır."

---

## Bölüm 03: Renk: gri, RGB, HSV, kanal, bellek

- Sınıf `Bolum3`, hafta etiketi `hafta 2`. Hedef süre: **60 sn**. Düzey 1; tepe (bellek) düzey 2'den.
- Kaynak: hafta 2 s.19-30.

Ekran 1 (kanal ayrışımı, mekanizma): `veri/goruntu.jpg` (astronot, renkli) solda. Üç kopyası sağa kayarak ayrışır: R, G, B kanalları gri görüntü olarak, çerçeveleri sırayla KIRMIZI, YESIL, MAVI. Üstte `formul(r"I(x,y)=[R,G,B]")` ve `formul(r"256^3=16\,777\,216")` (değer `256**3` ile; ekranda 16.777.216).

Ekran 2 (RGB küpü): küp kenarı köşe etiketleriyle (2B izdüşüm yeter): (0,0,0) siyah, (255,255,255) beyaz, (255,0,0) kırmızı, (0,255,0) yeşil, (0,0,255) mavi. Köşelerde o renkte küçük daireler.

Ekran 3 (HSV üç eksen): solda renk çemberi (hue dairesi, 0°-360°), 1° ile 359° işaretli ve birbirine yakın gösterilir; ortada doygunluk şeridi (aynı tonda griden canlıya), sağda değer şeridi (koyudan parlağa). Etiketler "ton (hue)", "doygunluk (saturation)", "değer (value)". Altta `formul(r"H \in [0^\circ, 360^\circ)")`.

Ekran 4 (tensör ve bellek, tepe): `formul(r"H \times W \times C")`; altında iki örnek: "RGB: 1920 x 1080 x 3", "gri: 1920 x 1080 (2B dizi)". Elle hesap: `formul(r"1920 \times 1080 \times 3 = 6\,220\,800 \ \text{bayt}")` ve `formul(r"6\,220\,800 / 1024^2 \approx 5{,}93 \ \text{MiB}")`; sonuç TURUNCU kutu. Değerler Python ile hesaplanır.

Ekran 5 (kod ve çıktı): `K03` solda, çıktı sağda; `goruntu.nbytes` satırı vurgulanınca çıktı satırı gelir. Sağ altta küçük not: 512 x 512 x 3 = 786432 (çıktıyla aynı sayı, Python hesaplar).

```python
# K03
import cv2
goruntu = cv2.imread("ornek.jpg")
print("Veri tipi:", goruntu.dtype)
print("Dizi boyutu:", goruntu.shape)
print("Bellek (bayt):", goruntu.nbytes)
print("Bellek (MiB):",
      goruntu.nbytes / (1024 ** 2))
```

Anlatım cümleleri:

1. "Gri görüntü tek kanaldır: her pikselde tek parlaklık değeri."
2. "Renkli görüntüde her piksel üç sayı taşır: kırmızı, yeşil, mavi."
3. "Her kanal 0-255 arasındadır; toplam 16,7 milyon renk yapar."
4. "Üç kanal ayrılınca her biri kendi başına gri bir görüntüdür."
5. "RGB bir küp gibi düşünülür: köşelerde siyah, beyaz ve ana renkler."
6. "RGB'de renk ile parlaklık ayrışmaz; bu, renk analizini zorlaştırır."
7. "HSV rengi üç sezgisel parçaya ayırır: ton, doygunluk, değer."
8. "Ton rengin türüdür ve dairesel bir açıdır: 1° ile 359° komşudur."
9. "Doygunluk canlılıktır; çok düşükse ton anlamsızlaşır."
10. "Değer parlaklık göstergesidir; ışıktan tam bağımsız değildir."
11. "Bir görüntü H x W x C boyutlu bir tensördür."
12. "8 bitlik RGB görüntünün belleği W çarpı H çarpı 3 bayttır."
13. "1920 x 1080 x 3, 6.220.800 bayt eder: yaklaşık 5,93 MiB."
14. "Kodda bu sayıyı nbytes verir; 512 x 512 görüntü 786.432 bayttır."

---

## Bölüm 04: Dosya formatları ve temel özellikler

- Sınıf `Bolum4`, hafta etiketi `hafta 2`. Hedef süre: **55 sn**. Düzey 1; tepe (kayıplı ile kayıpsız) düzey 2'den.
- Kaynak: hafta 2 s.31-44 (s.37 dinamik aralık, s.41 gürültü dahil).

Ekran 1 (karşılaştırma tablosu): 4 satır, 3 sütun ("format", "sıkıştırma", "tipik kullanım"); satırlar tek tek:
- JPEG · çoğunlukla kayıplı · fotoğraf
- PNG · kayıpsız, alfa kanalı · grafik, ekran görüntüsü, metin
- TIFF · seçenekli, metadata · tıbbi ve bilimsel
- BMP · sıkıştırmasız ya da az · basit yapı

Ekran 2 (tepe: kayıplı ile kayıpsız, parametre şeridi): `goruntu.jpg`'nin yüz bölgesinden 96 x 96 kırpım, ekranda büyük (blok blok). Üç sütun: PNG (kayıpsız, özgünle aynı), JPEG kalite 30, JPEG kalite 5. JPEG kopyaları `cv2.imencode(".jpg", parca, [cv2.IMWRITE_JPEG_QUALITY, q])` + `cv2.imdecode` ile üretilir (bu kod ekrana gelmez; görsel üretimi). Her sütunun altında ortalama mutlak fark `np.abs(a - b).mean()` (bir basamak; PNG için 0). Kalite 5'te bloklaşma KIRMIZI okla.

Ekran 3 (kontrast ve dinamik aralık, kod ve çıktı): `K04` solda; sağda `veri/dusuk_kontrast.png` ve altında histogramı (`histogram()`). Çıktıdan sonra `formul(r"C=I_{max}-I_{min}")` ve sayılarla sonuç (`159 - 70 = 89`; değerler çıktıdan). Not: dinamik aralık da aynı basit farkla ölçülür, bit derinliğiyle aynı kavram değildir.

```python
# K04
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
print(img.min(), img.max())
```

Ekran 4 (histogram okuma): üç görüntü ve altlarında histogramları: koyu (`(kamera * 0.4).astype(np.uint8)`), parlak (`255 - ((255 - kamera) * 0.4).astype(np.uint8)`), düşük kontrast (`dusuk_kontrast.png`). Etiketler "sola yığılma: koyu", "sağa yığılma: parlak", "dar dağılım: düşük kontrast". Üstte `formul(r"h(k)=n_k")`.

Ekran 5 (gürültü): `gauss_gurultu.png` ve `gurultulu.png` yan yana, etiketler "Gaussian", "tuz-biber (salt-and-pepper)". Altında kısa etiket: "kaynak: sensör, düşük ışık, iletim, sıkıştırma".

Anlatım cümleleri:

1. "Dosya formatı sıkıştırmayı, bit derinliğini ve şeffaflığı belirler."
2. "JPEG çoğunlukla kayıplıdır; PNG kayıpsızdır ve alfa kanalı taşıyabilir."
3. "TIFF bilimsel işlerde sık görülür; BMP basit ve çoğunlukla sıkıştırmasızdır."
4. "Kayıpsızda açılan pikseller aynen geri gelir."
5. "Kayıplıda değerler değişir; sıkıştırma arttıkça bloklaşma görünür."
6. "Aradaki fark sayıyla ölçülür: PNG'de sıfır, kalite düştükçe büyür."
7. "Kontrastın basit ölçüsü en büyük eksi en küçük değerdir."
8. "Bu görüntüde değerler 70 ile 159 arasında; kontrast 89."
9. "Histogram h(k), değeri k olan piksel sayısıdır."
10. "Sola yığılma koyu, sağa yığılma parlak görüntüye işaret eder."
11. "Dar dağılım düşük kontrast demektir."
12. "Histogram piksellerin nerede olduğunu göstermez; yalnız dağılımı gösterir."
13. "Gürültü istenmeyen değişimdir: Gaussian ve tuz-biber en bilinenleridir."

---

## Bölüm 05: Python'da görüntü bir NumPy dizisidir

- Sınıf `Bolum5`, hafta etiketi `hafta 3-4`. Hedef süre: **95 sn**. Düzey 2 (Salih kararı); tepe (BGR-RGB sırası tuzağı) düzey 3'ten.
- Kaynak: hafta 3-4 s.1-25 (kurulum sayfaları tek cümle).

Ekran 1 (kurulum, tek satır): `cikti()` panelinde tek komut `python -m pip install opencv-python numpy matplotlib` (iki satıra bölünebilir). Görsel küçük kalmasın, panel genişliği en az 9.

Ekran 2 (kod ve çıktı): `K05a`. Çıktı panelinde 4x5 sıfır dizisi ve iki satır. Sağda aynı dizi `PikselIzgara` (hepsi 0, siyah).

```python
# K05a
import numpy as np
gri = np.zeros((4, 5), dtype=np.uint8)
print(gri)
print("Boyut:", gri.shape)
print("Veri tipi:", gri.dtype)
```

Ekran 3 (kod ve çıktı + ızgara): `K05b`. Sağda 5x5 `PikselIzgara`; `goruntu[2, 3] = 200` satırı vurgulanınca satır 2, sütun 3 hücresi 200'e döner (ton açılır). Hücrenin yanında satır ve sütun numaraları 0'dan başlayarak; SARI oklar "satır 2", "sütun 3".

```python
# K05b
import numpy as np
goruntu = np.zeros((5, 5), dtype=np.uint8)
goruntu[2, 3] = 200
print("Piksel değeri:", goruntu[2, 3])
```

Ekran 4 (kod ve çıktı): `K05c`; sağda `ornek.jpg` görüntüsü, kenarlarında ok ve etiketler "yükseklik shape[0]", "genişlik shape[1]".

```python
# K05c
import cv2
goruntu = cv2.imread("ornek.jpg")
print("Dizi boyutu:", goruntu.shape)
print("Yükseklik:", goruntu.shape[0])
print("Genişlik:", goruntu.shape[1])
print("Kanal sayısı:", goruntu.shape[2])
```

Ekran 5 (tepe: BGR-RGB, düzey 3): `K05d` solda. Sağda iki görüntü: `goruntu(bgr, bgr=False)` (KIRMIZI çerçeve, etiket "BGR dizisi RGB gibi") ve `goruntu(rgb, bgr=False)` (YESIL çerçeve, "cvtColor sonrası"). Altında elle gösterim: piksel (100, 100) için çıktıdaki iki üçlü yan yana, sıranın ters döndüğü oklarla (ilk ve üçüncü sayı yer değiştirir). `sinav_notu("OpenCV BGR okur, Matplotlib RGB bekler")` en az 3 sn.

```python
# K05d
import cv2
bgr = cv2.imread("ornek.jpg")
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
print(bgr[100, 100], rgb[100, 100])
```

Ekran 6 (gri okuma): `K05e`; sağda gri görüntü. Çıktıda iki shape (iki boyutlu).

```python
# K05e
import cv2
gri = cv2.imread(
    "ornek.jpg",
    cv2.IMREAD_GRAYSCALE
)
renkli = cv2.imread("ornek.jpg")
gri2 = cv2.cvtColor(renkli,
                    cv2.COLOR_BGR2GRAY)
print(gri.shape, gri2.shape)
```

Ekran 7 (kaydetme): `K05f` ve çıktısı.

```python
# K05f
import cv2
gri = cv2.imread("ornek.jpg",
                 cv2.IMREAD_GRAYSCALE)
basarili = cv2.imwrite("ornek_gri.png", gri)
print("Kaydetme başarılı mı?", basarili)
```

Ekran 8 (kopya, mekanizma): `K05g` solda. Sağda üç kutu: `orijinal` ve `referans` adları aynı 4x4 `PikselIzgara`'ya iki okla bağlanır; `kopya` ayrı ızgaraya bağlanır. `referans[0, 0] = 255` satırında ortak ızgaranın sol üst hücresi beyaza döner, kopyanınki 0 kalır. `sinav_notu("img[y, x]: önce satır, sonra sütun")` ekranın sonunda.

```python
# K05g
import numpy as np
orijinal = np.zeros((4, 4), dtype=np.uint8)
referans = orijinal
kopya = orijinal.copy()
referans[0, 0] = 255
print("Orijinal:", orijinal[0, 0])
print("Kopya:", kopya[0, 0])
```

Anlatım cümleleri:

1. "Kurulum tek satırdır: opencv-python, numpy ve matplotlib paketleri."
2. "OpenCV'de bir görüntü NumPy dizisidir."
3. "np.zeros 4 satır, 5 sütunluk siyah bir görüntü üretir."
4. "shape boyutu, dtype veri tipini verir: uint8, yani 0-255."
5. "Bir pikseli köşeli parantezle okur ve yazarız."
6. "goruntu[2, 3]: ilk indeks satır, ikinci indeks sütun."
7. "İndeksler sıfırdan başlar; bu, üçüncü satır ve dördüncü sütundur."
8. "Atanan 200 değeri ızgarada açık bir kare olarak görünür."
9. "Dosyadan okumak için cv2.imread kullanılır."
10. "Renkli görüntünün shape'i üç sayıdır: yükseklik, genişlik, kanal."
11. "Dikkat: shape önce yüksekliği verir, sonra genişliği."
12. "Dosya yolu yanlışsa imread hata vermez, None döner."
13. "Şimdi en sık yapılan hata: renk sırası."
14. "OpenCV renkli görüntüyü BGR sırasıyla okur."
15. "Matplotlib ise RGB bekler; dönüştürmeden gösterirsen renkler karışır."
16. "Aynı pikselin iki üçlüsüne bak: ilk ve son sayı yer değiştirmiş."
17. "Çözüm tek satır: cv2.cvtColor ile COLOR_BGR2RGB."
18. "Gri okumak için imread'e IMREAD_GRAYSCALE verilir."
19. "Ya da renkli okuyup COLOR_BGR2GRAY ile dönüştürürsün."
20. "Gri görüntünün shape'i iki sayıdır; kanal boyutu yoktur."
21. "cv2.imwrite görüntüyü kaydeder ve başarıyı True ile bildirir."
22. "Eşittir işareti kopya üretmez; iki ad aynı diziyi gösterir."
23. "Bağımsız kopya için copy() kullanılır; orijinal korunur."

---

## Bölüm 06: Geometrik dönüşüm: eşleme ve öteleme

- Sınıf `Bolum6`, hafta etiketi `hafta 3-4`. Hedef süre: **70 sn**. Düzey 2; tepe (ters eşleme neden gerekir) düzey 3'ten.
- Kaynak: hafta 3-4 s.27-32.

Ekran 1 (tanım): `formul(r"\begin{bmatrix}x'\\y'\end{bmatrix}=T\left(\begin{bmatrix}x\\y\end{bmatrix}\right)")` (boy 44). Altında yedi kısa etiket tek satırda: öteleme, ölçekleme, döndürme, aynalama, kaydırma (shear), affine, perspektif.

Ekran 2 (koordinat sistemi): `goruntu.jpg` küçük kopyası; sol üst köşede orijin, sağa x oku, aşağı y oku (SARI). Bir piksel noktası (x = 100, y = 50) işaretli; yanında iki yazım: "çizim: (x, y) = (100, 50)" ve "dizi: goruntu[50, 100]".

Ekran 3 (ileri ve ters eşleme, mekanizma, tepe): solda kaynak 4x4 `PikselIzgara` (değerler `kamera.png[200:204, 200:204]`), sağda hedef 8x8 boş ızgara (2 kat büyütme). Adım a, ileri eşleme: kaynaktaki her hücreden hedefe ok gider (x' = 2x, y' = 2y); hedefte yalnız çift indeksli hücreler dolar, kalanları KIRMIZI çapraz "boş". Adım b, ters eşleme: hedefteki her hücreden kaynağa geri ok (x = x'/2, y = y'/2, aşağı yuvarlama); bütün hedef hücreler dolar (YESIL). Etiketler "ileri eşleme (forward mapping)", "ters eşleme (inverse mapping)".

Ekran 4 (öteleme formülü): `formul(r"x'=x+d_x,\quad y'=y+d_y")`; altında homojen biçim `formul(r"\begin{bmatrix}x'\\y'\\1\end{bmatrix}=\begin{bmatrix}1&0&d_x\\0&1&d_y\\0&0&1\end{bmatrix}\begin{bmatrix}x\\y\\1\end{bmatrix}")`. Sonra yalnız ilk iki satır SARI çerçeve: OpenCV'nin 2x3 matrisi M.

Ekran 5 (kod ve çıktı): `K06a` solda; sağda `goruntu` ve `sonuc` alt alta ya da yan yana. `M` satırları vurgulanınca SARI, `warpAffine` satırında `sonuc` belirir; sol ve alttaki siyah şerit ok ile "sıfırla doldu".

```python
# K06a
import cv2
import numpy as np
goruntu = cv2.imread("ornek.jpg")
h, w = goruntu.shape[:2]
dx = 30
dy = -10
M = np.float32([
    [1, 0, dx],
    [0, 1, dy]
])
sonuc = cv2.warpAffine(goruntu, M, (w, h))
```

Ekran 6 (elle hesap, düzey 3): hedef piksel (x' = 130, y' = 90). Ters eşleme: `x = x' - d_x = 130 - 30 = 100`, `y = y' - d_y = 90 - (-10) = 100`. Sağda `sonuc[90, 130]` ve `goruntu[100, 100]` değerleri (`print` gerekmez; Python ile okunur) yan yana, eşit oldukları YESIL kutu ile. Sayılar `K06a`'nın koşum sonucundan alınır.

Ekran 7 (sınırlar, parametre şeridi): `K06b` solda. Sağda üç sonuç yan yana: `BORDER_CONSTANT`, `BORDER_REPLICATE`, `BORDER_REFLECT`; görünür olsun diye bu şeritte `dx = 120`, `dy = -60` kullanılır (girdi olarak verilen `M` bu değerlerle kurulur). Etiketler parametre adlarıyla (SARI).

```python
# K06b  girdi: goruntu, M, w, h
sonuc = cv2.warpAffine(
    goruntu,
    M,
    (w, h),
    borderMode=cv2.BORDER_REPLICATE
)
```

`sinav_notu("dy = -10: görüntü yukarı gider, y aşağı artar")` sonda en az 3 sn.

Anlatım cümleleri:

1. "Geometrik dönüşüm piksellerin değerini değil, yerini değiştirir."
2. "Genel biçim: yeni koordinat, eski koordinatın bir T fonksiyonudur."
3. "Orijin sol üst köşededir; x sağa, y aşağı doğru artar."
4. "Çizimde nokta (x, y) yazılır; dizide ise goruntu[y, x]."
5. "Dönüşümü uygulamanın iki yolu vardır."
6. "İleri eşlemede her kaynak piksel yeni yerine gönderilir."
7. "Büyütmede bazı hedef hücreler hiç piksel almaz: boşluk kalır."
8. "Ters eşlemede her hedef hücre için kaynağa geri bakılır."
9. "Böylece her hedef hücre bir değer alır; OpenCV bu yolu kullanır."
10. "Öteleme en basit dönüşümdür: x'e dx, y'ye dy eklenir."
11. "Homojen koordinatla bu bir matris çarpımı olur."
12. "OpenCV matrisin ilk iki satırını ister: 2 x 3'lük M."
13. "warpAffine M'yi görüntüye uygular; (w, h) çıktı boyutudur."
14. "Dışarı taşan kısım kesilir, boş kalan yer sıfırla dolar."
15. "Hedefte (130, 90) pikseli, kaynakta (100, 100) pikselinden gelir."
16. "borderMode boş kalan kenarın nasıl doldurulacağını seçer."
17. "Sabit, tekrar ve yansıma üç farklı kenar üretir."

---

## Bölüm 07: Ölçekleme ve interpolasyon

- Sınıf `Bolum7`, hafta etiketi `hafta 3-4`. Hedef süre: **75 sn**. Düzey 2; tepe (bilineer interpolasyonda tek piksel) düzey 3'ten.
- Kaynak: hafta 3-4 s.33-38.

Ekran 1 (formül): `formul(r"x'=s_x x,\quad y'=s_y y")`; altında iki küçük örnek: `goruntu.jpg` sx = sy = 0.6 (oran korunur, YESIL etiket) ve sx = 1, sy = 0.5 (basık, KIRMIZI etiket "biçim bozulur").

Ekran 2 (kod ve çıktı): `K07a`; çıktı iki shape satırı. Sağda iki görüntü, büyüklük oranı ekranda da 1:1,5 olacak biçimde.

```python
# K07a
import cv2
goruntu = cv2.imread("ornek.jpg")
buyutulmus = cv2.resize(
    goruntu,
    None,
    fx=1.5,
    fy=1.5,
    interpolation=cv2.INTER_CUBIC
)
print("Özgün:", goruntu.shape)
print("Yeni:", buyutulmus.shape)
```

Ekran 3 (tepe: bilineer, düzey 3, mekanizma + elle hesap): `K07b` kısa süre solda görünür, sonra ekran ızgaraya geçer. 4x4 kaynak `PikselIzgara` (`a` dizisi). Hedef 8x8 ızgarada (y = 1, x = 3) hücresi SARI. Ters eşleme okuyla kaynağa düşen nokta: `x = (3 + 0,5)/2 - 0,5 = 1,25`, `y = (1 + 0,5)/2 - 0,5 = 0,25` (formül küçük, `formul(r"x=\frac{x'+0{,}5}{s}-0{,}5")`). Nokta kaynak ızgarada (0,1), (0,2), (1,1), (1,2) hücrelerinin arasında küçük TURUNCU daire; bu dört hücre SARI çerçeve. Formül: `formul(r"I(x,y)=\sum_{i=0}^{1}\sum_{j=0}^{1} w_{ij}\, I(x_i,y_j)")`. Elle hesap iki adım: önce yatayda üst ve alt satır (`20 + 0,25·(30 - 20) = 22,5`, `60 + 0,25·(70 - 60) = 62,5`), sonra dikeyde (`22,5 + 0,25·(62,5 - 22,5) = 32,5`). Sayılar hücrelerden `TransformFromCopy` ile formüle taşınır. Sonuç `print(b[1, 3])` çıktısı ile karşılaştırılır; OpenCV'nin sabit noktalı hesabı tam sayı verir (koşumda 32); sonuç YESIL kutu. Hesap değerleri Python ile üretilir.

```python
# K07b
import cv2
import numpy as np
a = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]], np.uint8)
b = cv2.resize(a, (8, 8),
    interpolation=cv2.INTER_LINEAR)
print(b[1, 3])
```

Ekran 4 (parametre şeridi): `K07c` solda; sağda üç sonuç yan yana (her biri yükseklik en az 2.6): `INTER_NEAREST`, `INTER_LINEAR`, `INTER_CUBIC`. Etiketler "en yakın komşu: basamaklı", "bilineer: 4 komşu", "bikübik: 4x4 komşu".

```python
# K07c
import cv2
goruntu = cv2.imread("ornek.jpg")
parca = goruntu[90:154, 180:244]
yakin = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_NEAREST)
cift = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_LINEAR)
kubik = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_CUBIC)
```

Ekran 5 (küçültme): `K07d` solda; sağda iki sonuç (ekranda aynı boyda): `INTER_NEAREST` ile `INTER_AREA`. Etiketler "tek piksel seçer: desen bozulur", "alanın ortalaması: düzgün".

```python
# K07d
import cv2
goruntu = cv2.imread("tugla.png")
yakin = cv2.resize(goruntu, (64, 64),
    interpolation=cv2.INTER_NEAREST)
kucuk = cv2.resize(
    goruntu,
    (64, 64),
    interpolation=cv2.INTER_AREA
)
```

`sinav_notu("cv2.resize boyutu (genişlik, yükseklik) ister; shape (h, w) döner")` ve ikinci not `sinav_notu("etiket görüntüsünde INTER_NEAREST: ara değer üretmez")`, her biri en az 3 sn.

Anlatım cümleleri:

1. "Ölçekleme koordinatları bir katsayıyla çarpar: sx yatay, sy dikey."
2. "sx ile sy eşitse en-boy oranı korunur; değilse biçim bozulur."
3. "cv2.resize ile fx ve fy katsayı olarak verilir."
4. "Özgün 512 piksel, 1,5 katla 768 piksel olur."
5. "Büyütünce yeni piksellerin değeri nereden gelir?"
6. "Ters eşleme hedef pikseli kaynakta iki hücre arasına düşürür."
7. "Bilineer interpolasyon en yakın dört pikselin ağırlıklı ortalamasıdır."
8. "Ağırlık uzaklıkla belirlenir: yakın komşu daha çok katkı verir."
9. "Önce yatayda iki ara değer, sonra dikeyde tek sonuç hesaplanır."
10. "20 ile 30 arası 22,5; 60 ile 70 arası 62,5 olur."
11. "Bu ikisinin arası 32,5; OpenCV tam sayı tutar ve 32 yazar."
12. "En yakın komşu tek pikseli kopyalar: hızlı ama basamaklı."
13. "Bilineer yumuşaktır; bikübik 4 x 4 komşu ile daha keskindir."
14. "Bikübik gerçekte olmayan ayrıntıyı geri getirmez."
15. "Küçültürken INTER_AREA bir alanın ortalamasını alır."
16. "En yakın komşu küçültmede ince deseni bozar."
17. "Hedef boyut (genişlik, yükseklik) sırasıyla verilir."
18. "Etiket görüntülerinde en yakın komşu kullanılır; ara değer üretmez."

---

## Bölüm 08: Döndürme, aynalama, affine, perspektif

- Sınıf `Bolum8`, hafta etiketi `hafta 3-4`. Hedef süre: **95 sn**. Düzey 2; tepe (affine 3 nokta 2x3, perspektif 4 nokta 3x3) düzey 3'ten.
- Kaynak: hafta 3-4 s.39-52.

Ekran 1 (döndürme formülü, mekanizma): `formul(r"\begin{bmatrix}x'\\y'\end{bmatrix}=\begin{bmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}")`. Yanında bir nokta orijin etrafında θ kadar döner (yay ve açı etiketi).

Ekran 2 (kod ve çıktı): `K08a` solda; çıktıda `M` (2x3, iki basamak). Sağda `goruntu` ile `sonuc`; sonuçta kesilen köşeler KIRMIZI okla.

```python
# K08a
import cv2
goruntu = cv2.imread("ornek.jpg")
h, w = goruntu.shape[:2]
merkez = (w / 2, h / 2)
M = cv2.getRotationMatrix2D(merkez, 25, 1.0)
sonuc = cv2.warpAffine(goruntu, M, (w, h))
print(M.round(2))
```

Elle hesap (düzey 3): `M[0,0]` ve `M[0,1]` çıktıdan alınır; `formul(r"\cos 25^\circ \approx 0{,}91,\quad \sin 25^\circ \approx 0{,}42")` (değerler `np.cos`, `np.sin` ile). Parametre etiketleri SARI: "merkez", "açı 25", "ölçek 1,0".

Ekran 3 (aynalama, parametre şeridi): `K08b` solda; sağda üç sonuç `flipCode` 1, 0, -1 etiketleriyle; her birinin üstünde ok yönü (sağ-sol, üst-alt, ikisi).

```python
# K08b
import cv2
goruntu = cv2.imread("ornek.jpg")
yatay = cv2.flip(goruntu, 1)
dikey = cv2.flip(goruntu, 0)
iki_eksen = cv2.flip(goruntu, -1)
```

Ekran 4 (affine genel biçim): `formul(r"\begin{bmatrix}x'\\y'\end{bmatrix}=\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}+\begin{bmatrix}t_x\\t_y\end{bmatrix}")`. Altında bir kare ızgara affine ile paralelkenara dönüşür (paralel çizgiler paralel kalır; animasyon). Kaydırma örneği küçük: `formul(r"x'=x+ky,\quad y'=y")`.

Ekran 5 (tepe: affine 3 nokta, düzey 3): `K08c` solda. Sağda `goruntu` üstünde üç kaynak nokta (MAVI) ve `sonuc` üstünde üç hedef nokta (YESIL); her kaynak noktadan hedefe ok. Çıktıdaki 2x3 `M` matrisi `PikselIzgara(..., ton=False, bicim="%.2f")` olarak; altında "3 nokta → 6 denklem → 6 bilinmeyen".

```python
# K08c
import cv2
import numpy as np
goruntu = cv2.imread("ornek.jpg")
kaynak = np.float32([[50, 50], [200, 50],
                     [50, 200]])
hedef = np.float32([[70, 80], [220, 60],
                    [90, 230]])
M = cv2.getAffineTransform(kaynak, hedef)
h, w = goruntu.shape[:2]
sonuc = cv2.warpAffine(goruntu, M, (w, h))
print(M.round(2))
```

Ekran 6 (tepe: perspektif 4 nokta, düzey 3): `K08d` solda. Sağda `belge.jpg` üstünde dört köşe (MAVI noktalar, 1-4 numaralı, sıra sol-üst, sağ-üst, sağ-alt, sol-alt) ve `sonuc` (400 x 300, düzeltilmiş belge). Köşelerden düzeltilmiş dikdörtgenin köşelerine ok. Formül: `formul(r"\lambda\begin{bmatrix}x'\\y'\\1\end{bmatrix}=H\begin{bmatrix}x\\y\\1\end{bmatrix}")`; etiket "9 eleman, ölçek ortak: 8 serbestlik → 4 nokta". Çıktı `(3, 3)`.

```python
# K08d
import cv2
import numpy as np
goruntu = cv2.imread("belge.jpg")
kaynak = np.float32([[120, 40], [400, 80],
                     [430, 320], [70, 290]])
hedef = np.float32([[0, 0], [400, 0],
                    [400, 300], [0, 300]])
H = cv2.getPerspectiveTransform(
    kaynak, hedef)
sonuc = cv2.warpPerspective(goruntu, H,
                            (400, 300))
print(H.shape)
```

Ekran 7 (karşılaştırma tablosu): 4 satır, 3 sütun ("özellik", "affine", "perspektif"): paralel doğrular · paralel kalır · korunmayabilir; nokta · 3 · 4; matris · 2x3 · 3x3; fonksiyon · warpAffine · warpPerspective. `sinav_notu("perspektifte nokta sırası yanlışsa sonuç bozulur")` en az 3 sn.

Anlatım cümleleri:

1. "Döndürme bir noktayı orijin etrafında θ açısı kadar çevirir."
2. "Matris kosinüs ve sinüslerden oluşur."
3. "Görüntüyü merkezinden döndürmek için getRotationMatrix2D kullanılır."
4. "Üç parametre alır: merkez, açı ve ölçek."
5. "Ürettiği M yine 2 x 3'tür; warpAffine ile uygulanır."
6. "M'nin ilk sayıları cos 25° ve sin 25° değerleridir."
7. "Çıktı boyutu aynı kalırsa dönen görüntünün köşeleri kesilir."
8. "Aynalamayı cv2.flip yapar; ikinci parametre yönü seçer."
9. "1 sağ ile solu, 0 üst ile altı değiştirir."
10. "-1 iki ekseni birden çevirir; 180° döndürmeyle aynı eşlemedir."
11. "Affine dönüşüm öteleme, döndürme, ölçekleme ve kaydırmayı birleştirir."
12. "Kaydırmada (shear) x, y ile orantılı kayar: x' = x + ky."
13. "Affine'de paralel doğrular paralel kalır; açılar korunmayabilir."
14. "Affine'i belirlemek için üç nokta eşleşmesi yeter."
15. "Üç nokta altı denklem verir; 2 x 3 matrisin altı bilinmeyeni çözülür."
16. "getAffineTransform bu matrisi hesaplar."
17. "Kaynak noktalar aynı doğru üzerinde olmamalıdır."
18. "Perspektif dönüşümü eğik çekilmiş bir düzlemi karşıdan görünür yapar."
19. "Perspektifte paralellik korunmak zorunda değildir."
20. "3 x 3 homografinin dokuz elemanı var ama ölçek ortak: sekiz serbestlik."
21. "Bu yüzden dört nokta eşleşmesi gerekir."
22. "getPerspectiveTransform H'yi bulur, warpPerspective uygular."
23. "Özet: affine 3 nokta ve 2 x 3; perspektif 4 nokta ve 3 x 3."

---

## Bölüm 09: Yoğunluk dönüşümleri

- Sınıf `Bolum9`, hafta etiketi `hafta 3-4`. Hedef süre: **105 sn**. Düzey 2; tepe (uint8 taşması) düzey 3'ten.
- Kaynak: hafta 3-4 s.54-68. Not: plan tablosu "250 + 10" yazar; kaynak slayt 55 "250 + 20 = 270" örneğini verir; senaryo kaynağı izler.

Ekran 1 (tanım): `formul(r"g(x,y)=T\big(f(x,y)\big)")`; solda girdi değeri f ekseni (MAVI), sağda çıktı g ekseni (YESIL), T kutusu ortada; bir değer (100) T'den geçip 130 olur (β = 30 örneği).

Ekran 2 (kod ve çıktı): `K09a` solda; sağda `gri` ve `sonuc` yan yana, altlarında histogramlar; sonuç histogramı 30 birim sağa kayar (animasyonla).

```python
# K09a
import cv2
import numpy as np
gri = cv2.imread("ornek.jpg",
                 cv2.IMREAD_GRAYSCALE)
beta = 30
sonuc = np.clip(
    gri.astype(np.int16) + beta,
    0,
    255
).astype(np.uint8)
```

Ekran 3 (tepe: uint8 taşması, düzey 3): `K09b` solda. Sağda sayı doğrusu 0-255 çember gibi kıvrılır (mekanizma): 250'den 20 adım ilerleyen nokta 255'i geçip 0'dan devam eder ve 14'te durur (KIRMIZI). Altında `formul(r"250+20=270 \to 270-256=14")`. Sonra ikinci satır: `np.clip` ile 255'te durur (YESIL). Sayılar çıktıdan. `sinav_notu("uint8: 250 + 20 = 14; önce int16, sonra clip")` en az 3 sn.

```python
# K09b
import numpy as np
a = np.array([250], dtype=np.uint8)
print(a + 20)
genis = a.astype(np.int16)
sonuc = np.clip(genis + 20, 0, 255)
print(sonuc.astype(np.uint8))
```

Ekran 4 (doğrusal dönüşüm eğrisi): sol yarıda eksen (0-255 f, 0-255 g) ve `g = αf + β` doğrusu; α ve β değiştikçe doğru animasyonla döner ve kayar: (α, β) = (1, 0) → (1, 30) → (1.5, 0) → (1.2, 25). Doğru 255'i aştığı yerde yatay olur (doyma, KIRMIZI). Sağ yarıda `K09c` kodu; altında `cv2.convertScaleAbs(gri, alpha=1.2, beta=25)` tek satır, etiket "aynı işlem, mutlak değer + uint8".

```python
# K09c  girdi: gri
alpha = 1.2
beta = 25
sonuc = np.clip(
    alpha * gri.astype(np.float32) + beta,
    0,
    255
).astype(np.uint8)
```

Ekran 5 (negatif ve log, kod ve çıktı): `K09d` solda; sağda üç görüntü: `img`, `negative`, `log_img`. Üstte `formul(r"I'=255-I")` ve `formul(r"s=c\log(1+r)")`. Elle örnek: 40 → 215, 200 → 55 (Python hesaplar).

```python
# K09d
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
negative = 255 - img
img_float = img.astype(np.float32)
log_img = np.log1p(img_float)
log_img = cv2.normalize(
    log_img, None, 0, 255, cv2.NORM_MINMAX
)
log_img = log_img.astype(np.uint8)
```

Ekran 6 (gamma, kod ve çıktı + eğriler): solda eksen üstünde dört eğri birlikte: doğru (γ = 1), negatif, log, gamma 0,7 (eğriler `np` ile çizilir; renk ve etiketle). Sağda `K09e`, altında `img` ile `corrected`. Formül `formul(r"I'=I^{\gamma}")`; etiketler "γ < 1: aydınlatır", "γ > 1: karartır".

```python
# K09e
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg")
gamma = 0.7
table = np.array([
    ((i / 255.0) ** gamma) * 255
    for i in range(256)
]).astype(np.uint8)
corrected = cv2.LUT(img, table)
```

Ekran 7 (min-max, kod ve çıktı): `K09f` solda; sağda `img` ve `normalized`, altlarında histogramlar (dar → geniş, çubuklar yayılır). Formül `formul(r"I'=a+\frac{I-I_{min}}{I_{max}-I_{min}}(b-a)")`. Çıktı `70 159` ve `0 255`.

```python
# K09f
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
normalized = cv2.normalize(
    img,
    None,
    alpha=0,
    beta=255,
    norm_type=cv2.NORM_MINMAX
)
print(img.min(), img.max())
print(normalized.min(), normalized.max())
```

Anlatım cümleleri:

1. "Yoğunluk dönüşümü her pikselin değerini bir T kuralıyla değiştirir."
2. "Geometri değişmez; yalnız parlaklık ve kontrast değişir."
3. "Parlaklık için her piksele sabit β eklenir."
4. "Kodda önce int16'ya çevrilir, β eklenir, sonra np.clip ile sınırlanır."
5. "Histogram bütünüyle 30 birim sağa kayar."
6. "Neden önce int16? Çünkü uint8 255'ten büyük sayı tutamaz."
7. "250'ye 20 eklersen 270 olmaz; sayı başa sarar ve 14 olur."
8. "Bu taşmadır (overflow); parlak piksel birden koyulaşır."
9. "Geniş tipte topla, clip ile 255'te durdur, sonra uint8'e dön."
10. "Kontrast için çarpım kullanılır: g = αf + β."
11. "α büyükse farklar açılır; α küçükse farklar daralır."
12. "Çok yüksek kontrastta açık bölgeler 255'te doyar ve ayrıntı kaybolur."
13. "convertScaleAbs aynı işi yapar, ama mutlak değer alıp uint8'e çevirir."
14. "Negatif açığı koyu, koyuyu açık yapar: 255 eksi I."
15. "40 olan piksel 215, 200 olan piksel 55 olur."
16. "Log dönüşümü koyu tonları açar, parlak tonları sıkıştırır."
17. "np.log1p, sıfırda logaritma sorununu önler."
18. "Sonra normalize ile değerler yeniden 0-255'e taşınır."
19. "Gamma doğrusal olmayan dönüşümdür: I üzeri γ."
20. "γ 1'den küçükse orta tonlar aydınlanır, büyükse kararır."
21. "cv2.LUT 256 değerlik hazır tabloyu her piksele uygular."
22. "Min-max normalizasyon en küçüğü a'ya, en büyüğü b'ye taşır."
23. "Bu görüntüde 70-159 aralığı 0-255'e yayılır."
24. "Tek bir aşırı piksel min ve maksı bozabilir."
25. "Normalizasyon olmayan ayrıntıyı ortaya çıkarmaz."

---

## Bölüm 10: Histogram, eşitleme, CLAHE

- Sınıf `Bolum10`, hafta etiketi `hafta 5-6`. Hedef süre: **100 sn**. Düzey 1; tepe (eşitleme: 8 tonlu elle örnek) düzey 2'den. Kod içeren kaynak olduğu için kod ve çıktı ikilileri var.
- Kaynak: hafta 5-6 s.1-11.

Ekran 1 (tanım, mekanizma): `dusuk_kontrast.png` solda; sağda boş eksen. Görüntüden pikseller (küçük MOR kareler) akarak değerlerine göre kutulara dolar ve histogram çubukları yükselir (animasyon, sonra gerçek `histogram()` ile değiştirilir). `formul(r"h(k)=\#\{(x,y)\mid I(x,y)=k\}")`.

Ekran 2 (kod ve çıktı): `K10a` solda; parametre yorumları kodun içinde. Sağda histogram ve altında kümülatif eğri (`cdf`, MOR çizgi, yükselen). Çıktı `262144.0`. Formül `formul(r"H(k)=\sum_{i=0}^{k} h(i)")`.

```python
# K10a
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
hist = cv2.calcHist(
    [img],    # görüntü listesi
    [0],      # kanal
    None,     # maske yok
    [256],    # bölme sayısı
    [0, 256]  # değer aralığı
)
cdf = hist.ravel().cumsum()
print(cdf[-1])
```

Ekran 3 (tepe: 8 tonlu elle eşitleme, düzey 2): tablo `PikselIzgara(ton=False)` biçiminde, 4 satır x 8 sütun, sütun başlıkları k = 0..7:
- satır 1, h(k): `[8, 16, 12, 10, 6, 6, 4, 2]` (toplam 64 piksel, 8x8 görüntü)
- satır 2, H(k) kümülatif: Python `np.cumsum` ile
- satır 3, (L-1)·H(k)/MN = 7·H(k)/64: iki basamak
- satır 4, s = yuvarla: YESIL
Satırlar tek tek gelir; her satırın hesabı bir sütunda (k = 2) sayılar `TransformFromCopy` ile taşınarak gösterilir. Formül `formul(r"s_k=(L-1)\sum_{i=0}^{k}\frac{h(i)}{MN}")` (sürekli biçimin ayrık karşılığı; sürekli biçim `formul(r"s=(L-1)\int_0^r p_r(w)\,dw")` küçük üstte). Sonra iki küçük histogram yan yana: önce (k'ye göre) ve sonra (s'ye göre çubuklar birleşir, sağa yayılır; animasyonla çubuklar yeni yerlerine kayar).

Ekran 4 (kod ve çıktı): `K10b` solda; sağda `img` ve `equalized`, altlarında histogramlar. Çıktı `70 159` ve `0 255`. Etiket "dağılım tam düz olmaz".

```python
# K10b
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
equalized = cv2.equalizeHist(img)
print(img.min(), img.max())
print(equalized.min(), equalized.max())
```

Ekran 5 (CLAHE, kod ve çıktı): `K10c` solda; sağda görüntü üstüne 8x8 karo ızgarası (SARI ince çizgiler) çizilir, sonra `result` belirir. Etiketler "clipLimit: kontrast sınırı", "tileGridSize: karo ızgarası".

```python
# K10c  girdi: img
clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(8, 8)
)
result = clahe.apply(img)
```

Ekran 6 (global ile yerel): `veri/sayfa.png` (eşit olmayan aydınlatma) üç sütun: özgün, `cv2.equalizeHist`, CLAHE (`clipLimit=2.0, tileGridSize=(8, 8)`). Altında karşılaştırma tablosu 3 satır ("işleme alanı: tüm görüntü · yerel bölgeler", "aydınlatma değişimi: sınırlı · daha iyi uyum", "parametre: yok · clipLimit, tileGridSize").

Anlatım cümleleri:

1. "Histogram, her yoğunluk değerinin kaç kez geçtiğini sayar."
2. "8 bitlik gri görüntüde 256 olası değer, yani 256 kutu vardır."
3. "Histogram değerlerin dağılımını verir, piksellerin yerini vermez."
4. "cv2.calcHist beş parametre alır: görüntü, kanal, maske, kutu, aralık."
5. "Aralık [0, 256] yazılır: 256 dahil değildir."
6. "Kümülatif histogram, k'ye kadar olan bütün sayıları toplar."
7. "Son değeri toplam piksel sayısıdır: 512 x 512 = 262.144."
8. "Histogram eşitleme bu kümülatif toplamı dönüşüm olarak kullanır."
9. "Elle bir örnek yapalım: 64 piksellik, 8 tonlu bir görüntü."
10. "İlk satır her tonun piksel sayısıdır."
11. "İkinci satır kümülatif toplamdır: 8, 24, 36 diye birikir."
12. "Üçüncü satırda toplam 64'e bölünür ve L eksi 1, yani 7 ile çarpılır."
13. "Son satırda en yakın tam sayıya yuvarlarız: yeni ton budur."
14. "Sık tonlar birbirinden uzaklaşır; histogram aralığa yayılır."
15. "OpenCV'de bu işin tamamı tek fonksiyon: cv2.equalizeHist."
16. "70-159 aralığı 0-255'e açılır."
17. "Sonuç histogramı tam düz olmaz; değerler ayrıktır."
18. "Eşitleme gürültüyü de belirginleştirebilir."
19. "CLAHE görüntüyü karolara böler ve her karoyu ayrı eşitler."
20. "clipLimit kontrast artışını sınırlar; tileGridSize karo sayısını seçer."
21. "clipLimit yükselirse yerel kontrast da gürültü de artar."
22. "Aydınlatma bölgeden bölgeye değişiyorsa CLAHE daha uygundur."
23. "Global eşitleme bütün görüntüye tek kural uygular."
24. "Her iki durumda orijinal korunur, sonuç amaca göre değerlendirilir."

---

## Bölüm 11: Görüntü aritmetiği ve maske

- Sınıf `Bolum11`, hafta etiketi `hafta 5-6`. Hedef süre: **75 sn**. Düzey 1; tepe (NumPy toplaması ile cv2.add farkı) düzey 2'den.
- Kaynak: hafta 5-6 s.12-20.

Ekran 1 (tanım): iki 3x3 `PikselIzgara` A ve B (değerler: A = `kamera.png[300:303, 300:303]`, B = sabit 100), aralarında artı; sonuç C ızgarası hücre hücre dolar (aynı konum toplanır; mekanizma). Sonuçta 255'i geçen hücre varsa KIRMIZI. `formul(r"C(x,y)=A(x,y)+B(x,y)")`. Etiket "boyut ve kanal aynı olmalı".

Ekran 2 (tepe: NumPy ile cv2.add, düzey 2): `K11a` solda. Sağda iki satır: `200 + 100` → NumPy `44` (KIRMIZI, çember sayı doğrusunda başa sarma, bölüm 09'daki mekanizmanın kısa tekrarı) ve OpenCV `255` (YESIL, doyma: 255'te duvar). Sayılar çıktıdan. `sinav_notu("a + b taşar (44), cv2.add doyurur (255)")` en az 3 sn.

```python
# K11a
import cv2
import numpy as np
a = np.array([[200]], dtype=np.uint8)
b = np.array([[100]], dtype=np.uint8)
print("NumPy:", a + b)
print("OpenCV:", cv2.add(a, b))
```

Ekran 3 (toplama ve ağırlıklı toplama): `K11b` solda; sağda dört küçük görüntü 2x2: `a`, `b`, `result`, `blend`. Formül `formul(r"C=\alpha A+\beta B+\gamma")`; SARI parametre etiketleri 0,7 · 0,3 · 0.

```python
# K11b
import cv2
a = cv2.imread("goruntu.jpg")
b = cv2.imread("tugla.png")
result = cv2.add(a, b)
blend = cv2.addWeighted(
    a, 0.7,
    b, 0.3,
    0
)
```

Ekran 4 (mutlak fark): `K11c` solda; sağda `a`, `b`, `difference`; farkta yalnız gürültü noktaları parlar. Formül `formul(r"D=|A-B|")`.

```python
# K11c
import cv2
a = cv2.imread("gri.png",
               cv2.IMREAD_GRAYSCALE)
b = cv2.imread("gurultulu.png",
               cv2.IMREAD_GRAYSCALE)
difference = cv2.absdiff(a, b)
```

Ekran 5 (bit düzeyinde işlemler): dört satırlık tablo, satırlar tek tek: `cv2.bitwise_and`, `cv2.bitwise_or`, `cv2.bitwise_xor`, `cv2.bitwise_not`; her satırda iki küçük ikili kare (daire ve kare maskeleri, 64x64, NumPy ile) ve sonucu. Formül `formul(r"R(x,y)=\begin{cases} I(x,y) & M(x,y)\neq 0\\ 0 & M(x,y)=0\end{cases}")`.

Ekran 6 (dairesel maske, kod ve çıktı): `K11d` solda; sağda `img`, `mask`, `result` yan yana (her biri yükseklik en az 2.6 ya da alt alta 2 + 1 düzeni). `cv2.circle` satırı vurgulanınca maske dairesi büyüyerek çizilir (mekanizma: yarıçap 0'dan `radius`'a).

```python
# K11d
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg")
h, w = img.shape[:2]
mask = np.zeros((h, w), dtype=np.uint8)
center = (w // 2, h // 2)
radius = min(h, w) // 4
cv2.circle(mask, center, radius, 255,
           thickness=-1)
result = cv2.bitwise_and(img, img,
                         mask=mask)
```

Anlatım cümleleri:

1. "Görüntüler dizi olduğu için toplanır, çıkarılır ve çarpılır."
2. "İşlem aynı konumdaki pikseller arasında yapılır."
3. "İki görüntünün boyutu ve kanal sayısı aynı olmalıdır."
4. "Şimdi sınavın klasik sorusu: 200 artı 100."
5. "NumPy'de uint8 taşar: 300 eksi 256, sonuç 44."
6. "cv2.add ise doyurur: 255'i geçen değer 255'te kalır."
7. "Veri tipi, sonucun kendisi kadar önemlidir."
8. "cv2.add iki görüntüyü piksel piksel toplar."
9. "addWeighted ağırlıklı toplar: burada yüzde 70 ve yüzde 30."
10. "Son parametre γ, sabit parlaklık katkısıdır."
11. "absdiff iki görüntünün mutlak farkını verir."
12. "Fark görüntüsünde yalnız değişen pikseller parlar."
13. "Bit düzeyinde işlemler and, or, xor ve not'tur."
14. "Maske, hangi piksellerin işleme gireceğini söyler."
15. "Beyaz maske pikseli seçer; siyah dışarıda bırakır."
16. "cv2.circle thickness=-1 ile içi dolu bir daire çizer."
17. "bitwise_and ile mask=mask yalnız dairenin içini korur."
18. "Maske nesne bulmaz; yalnız seçim yapar."

---

## Bölüm 12: Renkli görüntü ve HSV segmentasyonu

- Sınıf `Bolum12`, hafta etiketi `hafta 5-6`. Hedef süre: **60 sn**. Düzey 2; tepe (inRange ile maske) düzey 3'ten.
- Kaynak: hafta 5-6 s.21-26.

Ekran 1 (kanallara ayırma, kod ve çıktı): `K12a` solda; sağda `sekiller.png` ve altında `r`, `g`, `b` üç gri görüntü (çerçeve KIRMIZI, YESIL, MAVI). Kırmızı dairenin R kanalında parlak, B'de koyu olduğu okla.

```python
# K12a
import cv2
img = cv2.imread("sekiller.png")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
r, g, b = cv2.split(rgb)
```

Ekran 2 (BGR'den HSV'ye, kod ve çıktı): `K12b` solda; çıktı tek satır (kırmızı dairenin merkez pikseli). Sağda H ekseni 0-179 şeridi (renkli şerit), iki ucu kırmızı; altında derece karşılığı 0°-360° (şeridin altına ölçek: OpenCV H = derece / 2). Çıktıdaki H değeri şeritte işaretlenir.

```python
# K12b
import cv2
img = cv2.imread("sekiller.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
print(hsv[110, 320])
```

`sinav_notu("OpenCV'de H 0-179; S ve V 0-255")` en az 3 sn.

Ekran 3 (tepe: inRange, düzey 3): iki panel kod (`K12c-1` ve `K12c-2`, ikisi aynı anda solda alt alta ya da sırayla). Sağda H şeridinde iki aralık SARI çerçeve: [0, 10] ve [170, 179]. Elle hesap (tek piksel): kırmızı daire merkez pikselinin HSV değeri (çıktıdan) alt ve üst sınırlarla karşılaştırılır: `0 ≤ H ≤ 10`, `100 ≤ S ≤ 255`, `80 ≤ V ≤ 255` her biri ✓ ile (YESIL), sonuç 255. Sarı elips merkez pikseli (x = 350, y = 265) için H değeri (Python ile, ~26) aralık dışı ✗ (KIRMIZI), sonuç 0. Sonra `mask1`, `mask2`, `mask`, `result` dört küçük görüntü.

```python
# K12c-1
import cv2
import numpy as np
img = cv2.imread("sekiller.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower_red_1 = np.array([0, 100, 80])
upper_red_1 = np.array([10, 255, 255])
lower_red_2 = np.array([170, 100, 80])
upper_red_2 = np.array([179, 255, 255])
```

```python
# K12c-2  girdi: img, hsv, lower_red_1, upper_red_1, lower_red_2, upper_red_2
mask1 = cv2.inRange(hsv, lower_red_1,
                    upper_red_1)
mask2 = cv2.inRange(hsv, lower_red_2,
                    upper_red_2)
mask = cv2.bitwise_or(mask1, mask2)
result = cv2.bitwise_and(img, img,
                         mask=mask)
```

Anlatım cümleleri:

1. "Renkli görüntü her piksel için üç kanal tutar."
2. "cv2.split görüntüyü üç ayrı kanala böler."
3. "Kırmızı daire R kanalında parlak, B kanalında koyudur."
4. "Ama tek kanal rengi kesin söylemez; ışık da etkiler."
5. "HSV ton, doygunluk ve değeri ayırır; renk seçmek kolaylaşır."
6. "Dönüşüm cvtColor ile yapılır: COLOR_BGR2HSV."
7. "OpenCV'de H 0-179 arasıdır: derecenin yarısı."
8. "S ve V ise 0-255 arasındadır."
9. "inRange alt ve üst sınır arasındaki pikselleri beyaz yapar."
10. "Kırmızı H şeridinin iki ucundadır; bu yüzden iki aralık gerekir."
11. "Kırmızı piksel üç koşulu da sağlar; maskede 255 olur."
12. "Sarı pikselin tonu aralık dışındadır; maskede 0 kalır."
13. "İki maske bitwise_or ile birleşir; bitwise_and nesneyi keser."
14. "Eşikler evrensel değildir; kamera ve ışığa göre ayarlanır."

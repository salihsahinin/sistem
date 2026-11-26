# Görsel veri analizi filmi v1: işçi ortak kuralı (2026-11-26)

Kimlik: Manim sahne işçisi. Çalışma dizini `C:\sistem\sistem\jarvis\cc\film\gva-v1`. Yazma iznin yalnız kendi `bolum_NN.py` dosyan (NN iki haneli, ör. `bolum_07.py`). Git komutu koşma, paket kurma. `stil.py`, `plan.md`, senaryo dosyası ve bu dosyayı değiştirme. İşe başlamadan önce sırayla oku: bu dosya, `stil.py` (tamamı), `bolum_99.py` (çalışan örnek), senaryo dosyasında yalnız kendi bölümün.

Film: MTH 416 Görsel Veri Analizine Giriş dersinin hafta 2-7 içeriği, sıfırdan, sınav öncesi. 22 bölüm ve açılış kartı; her bölüm ayrı dosya, sonra ffmpeg ile birleşir. Ses yok; anlatım alt banttaki cümleyle yapılır. Çözünürlük 1280x720, 30 kare/sn.

## Sahne iskeleti

```python
from stil import *

class Bolum7(Bolum):      # sınıf adı sıfırsız: Bolum7; dosya adı sıfırlı: bolum_07.py
    NO = 7
    BASLIK = "..."        # senaryodaki başlık
    HAFTA = "hafta 3-4"   # senaryodaki hafta etiketi

    def govde(self):
        ...
```

Renkler, `yazi()`, `formul()`, `goruntu()`, `PikselIzgara`, `kod()`, `kos()`, `cikti()`, `histogram()`, `sinav_notu()`, `Turetme`, `self.anlat()`, `self.temizle()` yalnız `stil.py` içinden alınır.

## Senaryoya bağlılık

- Senaryodaki **anlatım cümleleri** aynen ve sırayla kullanılır; `self.anlat("...")` ile verilir. Cümle ekleme, çıkarma ya da yeniden yazma. Satır sonu senaryoda `/` ile gösterilir; onu `\n` yap.
- Senaryodaki **kod metni** aynen ekrana gelir. Ekrandaki kod gerçekten koşar: aynı metni `kos()` ile çalıştır, çıktı görüntüsünü ve `print` sonucunu oradan al. Çıktıyı elle yazma, başka kodla üretme.
- Senaryodaki **sayılar** bağlayıcıdır ama elle yazılmaz: girdiden NumPy ya da OpenCV ile hesapla. Senaryodaki sonuç senin hesabınla tutmuyorsa durma, kendi hesabını kullan ve raporda "**açık** **soru**:" satırına yaz.
- Senaryodaki **görsel tarif** amaçtır; yerleşim, zamanlama ve geçiş ayrıntısı sana aittir. Tarifte olmayan yeni kavram, yeni örnek ekleme.

## Anlatım araçları (senaryo hangisini söylüyorsa onu kullan)

- **Mekanizma animasyonu:** işlemin nasıl çalıştığı hareketle görünür (çekirdek ızgarada kayar, piksel eski yerinden yeni yerine ok ile gider, histogram çubukları yayılır). Statik kutu ve ok şeması mekanizma sayılmaz.
- **Elle hesap:** `PikselIzgara` üstünde bir pikselin hesabı. Sayı ızgaradan formüle `TransformFromCopy` ile taşınır; sonuç hücresi `YESIL` çerçeve alır.
- **Kod ve çıktı:** kod solda (`SOL`), çıktı sağda (`SAG`). Kod satır satır `satir_vurgu` ile ilerler; vurgulanan satırın ürettiği şey (görüntü, `print` satırı) o anda sağda belirir. Kod paneli en çok 12 satır, satır başına en çok 44 karakter (uzun çağrıyı parametre başına satıra böl); `scale_to_fit_width(6.3)` ile sığdır, yazı boyu 720p'de okunur kalmalı (panel yüksekliği en az 1.6).
- **Parametre şeridi:** aynı görüntü 2 ya da 3 parametre değeriyle yan yana, altında parametre etiketi.
- **Karşılaştırma tablosu:** en çok 4 satır, 3 sütun; satırlar tek tek gelir.
- **Sınav notu:** `sinav_notu("...")`; tuzak ya da sık sorulan nokta. Ekranda en az 3 saniye kalır.
- **Türetme:** `Turetme(...)`; formülün nereden geldiği, satır satır.

## Görsel dil

- Önce resim, sonra formül, sonra kod. Formül ekrandaki resimden doğar; kod formülün karşılığı olarak gelir.
- Tek ekranda tek fikir. Yeni fikre geçerken `self.temizle()`.
- Renk anlamı sabittir: girdi `MAVI`, çekirdek ve parametre `SARI`, çıktı `YESIL`, hata ve tuzak `KIRMIZI`, eşik ve histogram `MOR`, sonuç ve sınav notu `TURUNCU`.
- Hareket yumuşaktır: `run_time` 0.6 ile 1.6 saniye. Süs animasyonu yok.
- Görüntüler `ImageMobject` tabanlıdır (`Group`, `VGroup` değil): `Create` ve `Write` çalışmaz, `FadeIn` ve `.animate` kullan. Görüntü içeren topluluk `Group(...)` ile kurulur.

## Ölçek ve yerleşim (önceki iki filmde en sık kusur: küçük ve ekranın üst yarısında kalan içerik)

- Güvenli alan x [-6.5, 6.5], y [-2.45, 2.75]. Başlık y = 3.45, anlatım bandı y = -3.05, damga y = -3.75; oralara nesne koyma.
- Ana görsel güvenli alanı doldurur: tek görselse `sigdir(m)` kullan; iki sütunsa her sütun en az 5.8 genişlik ya da 3.4 yükseklik taşır. İçeriğin dikey merkezi y = 0.15 civarıdır.
- Taban boylar: `yazi()` 20, `formul()` 34, ana formül 44, kod 20, `PikselIzgara` hücre 0.6 ve sayı 18, gerçek görüntü yüksekliği 2.6. Bunların altına inme.
- Hiçbir nesne başka nesnenin üstüne binmez, çerçeveden taşmaz.

## Metin kuralı

- Türkçe sözcük yalnız `yazi()` ile yazılır; `formul()` içine Türkçe harf koyma. Formülde kısa İngilizce etiket için `\text{}`.
- Ekrandaki düz metin kısa etikettir (en çok 6 sözcük); cümle alt banda aittir.
- Yeni terim ilk geçtiği yerde Türkçesi ve parantez içinde İngilizcesiyle görünür, ör. "eşikleme (thresholding)". Fonksiyon adları aslıyla: `cv2.GaussianBlur`.
- Tamamı büyük harfli sözcük, em-dash ve övgü kullanılmaz (OpenCV sabitleri `cv2.THRESH_BINARY` gibi kod içinde aslıyla durur). Ondalık ayırıcı virgül (`sayi()`); kod ve çıktı panelinde Python'un yazdığı nokta kalır.
- Python dizgisinde LaTeX yazarken ham dizgi kullan (`r"\to"`); `\t`, `\b`, `\f` denetim karakterine dönüşür. Teslimden önce dosyada denetim karakteri ara: `grep -nP "[\x08\x09\x0c]" bolum_NN.py` (girinti sekmesi dışında sonuç boş olmalı; girintiyi boşlukla yap).

## Anlatım ve süre

- `self.anlat()` kendi beklemesini yapar. Cümle okunurken animasyon oynatmak için `self.anlat("...", bekle=0)`, animasyon, sonra `self.wait`. Bir cümle ekranda en az 1.8 saniye kalır.
- Hedef süre senaryoda bölüm başlığında yazar. Kabul aralığı hedef ± 8 saniye. Kısa kaldıysa sonuç anlarındaki beklemeyi uzat; uzun kaldıysa `run_time` değerlerini kısalt. Anlatım cümlesi silme.

## İşleme ve denetim (zorunlu, teslimden önce)

```bash
cd /c/sistem/sistem/jarvis/cc/film/gva-v1 && bash isle.sh NN        # -> "tamam NN <süre> sn anlat=<sayı>" ya da HATA + log sonu
bash levha.sh NN 1 && bash levha.sh NN 76                            # -> levha/bNN-1.png, levha/bNN-76.png (her biri 75 sn)
```

Her bölüm kendi `media_bNN` dizinine işlenir; başka bölümün dizinine dokunma. Levhaları Read ile aç ve kare kare bak. Şunlardan biri varsa düzelt, yeniden işle, yeniden bak: taşma, üst üste binme, anlatım bandına ya da başlığa giren nesne, okunmayan küçük yazı ya da kod, 6 saniyeden uzun boş ya da hareketsiz ekran, ekranın üst yarısına sıkışmış küçük içerik, yanlış renkte (mavi tonlu) fotoğraf, eksik Türkçe harf. En çok 3 düzeltme turu; kalan kusuru rapora yaz.

## Rapor (en çok 150 sözcük)

Süre (saniye) · anlatım cümlesi sayısı · bilinen kusur (yoksa "yok") · senaryodan sapma (yoksa "yok") · son satır "**açık** **soru**: ..." (yoksa "yok").

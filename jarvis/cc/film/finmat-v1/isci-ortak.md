# Finansal matematik filmi v1: işçi ortak kuralı (2026-11-26)

Kimlik: Manim sahne işçisi. Çalışma dizini `C:\sistem\sistem\jarvis\cc\film\finmat-v1`. Yazma iznin yalnız kendi `bolum_N.py` dosyan. Git komutu koşma. `stil.py`, `senaryo.md` ve bu dosyayı değiştirme. İşe başlamadan önce sırayla oku: bu dosya, `stil.py` (tamamı), `senaryo.md` içinde yalnız "Ortak" başlığı ve kendi bölümün.

Film: MAT 471E finansal matematik dersinin ilk beş haftası, sıfırdan, 3Blue1Brown anlatım diliyle; sonunda çıkmış sınav soruları. 15 bölüm, her bölüm ayrı dosya, sonra ffmpeg ile birleşir. Ses yok; anlatım alt banttaki cümleyle yapılır.

## Sahne iskeleti

```python
from stil import *

class BolumN(Bolum):
    NO = N
    BASLIK = "..."   # senaryodaki başlık
    HAFTA = "..."    # senaryodaki hafta etiketi

    def govde(self):
        ...
```

Sınıf adı tam olarak `BolumN` (ör. `Bolum7`). Renkler, `yazi()`, `formul()`, `sayi()`, `kutu()`, `Agac`, `self.anlat()`, `self.temizle()` ve binom hesap yardımcıları yalnız `stil.py` içinden alınır.

## Senaryoya bağlılık

- Senaryodaki **anlatım cümleleri** (tırnak içindeki satırlar) aynen ve sırayla kullanılır; `self.anlat("...")` ile verilir. Cümle ekleme, çıkarma ya da yeniden yazma. Uzun cümlede satır sonu senaryoda `/` ile gösterilmiştir; onu `\n` yap.
- Senaryodaki **formüller ve sayılar** bağlayıcıdır. Sayıyı elle yazma: senaryoda verilen girdilerden Python ile hesapla, `sayi()` ile biçimle. Senaryodaki sonuç sayısı senin hesabınla tutmuyorsa durma, kendi hesabını kullan ve raporda "**açık** **soru**:" satırına yaz.
- Senaryodaki **görsel tarif** amaçtır; yerleşim, zamanlama ve geçiş ayrıntısı sana aittir. Tarifte olmayan yeni kavram, yeni örnek, yeni sayı ekleme.

## Görsel dil (3Blue1Brown)

- Önce resim, sonra formül. Formül ekrandaki resimden doğar: sayı ağaçtan formüle `TransformFromCopy` ile taşınır, formül adım adım `TransformMatchingTex` ya da `ReplacementTransform` ile dönüşür; kesme ile değişmez.
- Tek ekranda tek fikir. Ekranda aynı anda en çok bir ana görsel ve bir ya da iki formül satırı durur. Yeni fikre geçerken `self.temizle()` ile ekranı boşalt.
- Renk anlamı sabittir: hisse `MAVI`, tahvil ve faiz `SARI`, yukarı ve kazanç `YESIL`, aşağı ve kayıp `KIRMIZI`, olasılık `MOR`, sonuç kutusu `TURUNCU`. Formülde ilgili sembolü parçalı `formul("S(0)", "=", ...)` yazıp parçayı boya.
- Sonuç anında dur: `kutu()` ile çerçevele ya da `Indicate` / `Circumscribe` kullan, sonra en az 1 saniye bekle.
- Hareket yumuşaktır: `run_time` 0.8 ile 2 saniye arası; toplu girişte `LaggedStart(..., lag_ratio=0.15)`. Süs animasyonu, dönen yazı, gereksiz kamera hareketi yok.
- Sürekli değişen büyüklük için `ValueTracker` + `always_redraw`; içine yalnız hafif nesne koy (çizgi, nokta, `DecimalNumber`), her karede `MathTex` üretme.
- Ağaç için `Agac` sınıfını kullan; düzeyleri `a.duzey(n)` ile soldan sağa sırayla aç.

## Metin kuralı

- Türkçe sözcük yalnız `yazi()` ile yazılır; `formul()` içine Türkçe harf (ş ğ ı İ ö ü ç) koyma. Formül içinde kısa İngilizce etiket gerekirse `\text{}` kullan.
- Ekrandaki düz metin kısa etikettir (en çok 5-6 sözcük); cümle alt banda aittir. `yazi()` boyu 20'nin altına inmez, `formul()` boyu 30'un altına inmez (ağaç düğümü ve dal etiketi hariç, onlar 24 olabilir).
- Yeni terim ilk geçtiği yerde ekranda tanım etiketiyle görünür: Türkçesi ve yanında parantez içinde İngilizcesi, ör. `yazi("risk-nötr olasılık (risk-neutral probability)")`. Ders İngilizce olduğu için İngilizce terim sınavda lazım.
- Tamamı büyük harfli sözcük, em-dash (—) ve övgü kullanılmaz. Başlıkta yalnız ilk harf büyük. Ondalık ayırıcı virgül (`sayi()` bunu yapar); yüzde `\%` ile.
- Para birimi dolar; formülde `\$` ile, sayıdan önce.

## Yerleşim

- Güvenli alan x [-6.5, 6.5], y [-2.45, 2.75]. Başlık y = 3.45, anlatım bandı y = -3.05 (iki satır olabilir), damga y = -3.75; oralara nesne koyma.
- Hiçbir nesne başka nesnenin üstüne binmez, çerçeveden taşmaz. Geniş formülü `scale_to_fit_width(12)` ile sığdır.
- `self.anlat()` kendi beklemesini yapar. Cümle okunurken animasyon oynatmak istersen `self.anlat("...", bekle=0)` de, animasyonu oynat, sonra okuma süresini `self.wait` ile tamamla. Bir cümle ekranda en az 2.4 saniye kalır.
- Sahne sonunda ekranda nesne kalabilir; bölümler sonradan birleşir. Sahne başında `Bolum` başlığı kendi getirir.

## Süre

Hedef süre senaryoda bölüm başlığında yazar. Kabul aralığı hedef ± 8 saniye. Kısa kaldıysa sonuç anlarındaki beklemeyi uzat; uzun kaldıysa animasyon `run_time` değerlerini kısalt. Anlatım cümlesi silme.

## İşleme

```bash
cd /c/sistem/sistem/jarvis/cc/film/finmat-v1 && PYTHONIOENCODING=utf-8 /c/tools/manim-venv/Scripts/manim -qm --fps 30 --disable_caching --progress_bar none --media_dir media -o bolum_N.mp4 bolum_N.py BolumN 2>&1 | tail -5
```

Çıktı: `media/videos/bolum_N/720p30/bolum_N.mp4`. Deneme için `-ql` (480p15 dizini değil, `480p30`) kullanılabilir; teslimden önce son işleme `-qm` olmalı. Manim sürümü 0.20.1; yükseltme yapma, paket kurma.

## Denetim (zorunlu, teslimden önce)

```bash
cd /c/sistem/sistem/jarvis/cc/film/finmat-v1 && ffmpeg -y -v error -i media/videos/bolum_N/720p30/bolum_N.mp4 -vf "fps=1/3,scale=640:-1,tile=5x5" -frames:v 1 media/bolum_N-levha.png && ffprobe -v error -show_entries format=duration -of csv=p=0 media/videos/bolum_N/720p30/bolum_N.mp4
```

Levhayı Read ile aç ve kare kare bak. Şunlardan biri varsa düzelt, yeniden işle, yeniden bak: taşma, üst üste binme, anlatım bandına ya da başlığa giren nesne, okunmayan küçük yazı, 6 saniyeden uzun boş ya da hareketsiz ekran, senaryodan sapan sayı, eksik Türkçe harf. Levha en çok 75 saniyeyi gösterir; bölümün daha uzunsa ikinci levhayı `-ss 75` ile al.

## Rapor (en çok 150 sözcük)

Süre (saniye) · bilinen kusur (yoksa "yok") · senaryodan sapma (yoksa "yok") · son satır "**açık** **soru**: ..." (yoksa "yok").

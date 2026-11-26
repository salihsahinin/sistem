# Finansal matematik filmi: anlatım v2 işçi kuralı (2026-11-26)

Kimlik: Manim sahne işçisi. Çalışma dizini `C:\sistem\sistem\jarvis\cc\film\finmat-v1`. Yazma iznin yalnız kendi `bolum_N.py` dosyan. Git komutu koşma. `stil.py`, `senaryo.md`, `anlatim-v2.md` ve bu dosyayı değiştirme.

Durum: `bolum_N.py` çalışıyor ve görsel olarak onaylı. Kullanıcı eleştirisi: animasyon başına düşen yazılı açıklama fazla sıkışık; daha hızlı metin akışı ve sade fikirden ayrıntıya ilerleyen anlatım istiyor, toplam süre aynı kalacak. Görev yalnız anlatım cümlelerini `anlatim-v2.md` içindeki yeni satırlarla değiştirmek ve zamanlamayı oturtmaktır.

## Ne değişir

- Eski her `self.anlat("...")` cümlesi, `anlatim-v2.md` içinde kendi bölümünde aynı sıra numarasıyla verilen satır grubuyla değişir. Gruptaki her satır ayrı bir `self.anlat(...)` çağrısıdır; satırlar aynen ve sırayla kullanılır, ekleme ya da çıkarma yapılmaz.
- Grubun ilk satırı, eski cümlenin durduğu yerde verilir. Sonraki satırlar, anlattıkları şey ekrana gelirken verilir: satır bir sayıdan, formülden ya da nesneden söz ediyorsa, o nesneyi getiren animasyondan hemen önce `self.anlat(satir, bekle=0)` çağır, sonra animasyonu oynat. Bir grupta animasyondan çok satır varsa eldeki beklemeyi (`self.wait`) satırlar arasında böl.
- Bir satır ekranda en az 1.8 saniye kalır; uzun satır (50 karakterden uzun) en az 2.6 saniye. Bir satır 6 saniyeden uzun da kalmaz: kalıyorsa beklemeyi kısalt ya da sonraki satırı öne çek. `self.anlat(satir)` beklemesiz çağrılırsa süreyi kendisi hesaplar.
- 70 karakterden uzun satırı anlamlı yerden `\n` ile iki satıra böl.

## Türetme bloğu (yalnız bölümünde `T.` maddesi varsa)

Kullanıcının ikinci isteği: formüllerin nereden ve nasıl geldiğini gösteren ayrı bir ayrıntı türü. `anlatim-v2.md` içinde `T.` ile başlayan her madde yeni bir görseldir ve `stil.Turetme` ile kurulur (`stil.py` sonundaki sınıfı oku).

- Blok ekranın ortasında ve büyük olur: formül satırları boy 40-46; genişlik 12.4 birimi aşarsa `scale_to_fit_width(12.4)`. Güvenli alan x [-6.5, 6.5], y [-2.45, 2.75].
- Bloğa yer aç: madde parantezindeki tarife uy. Ekrandaki diğer nesneler ya geçici söner ya da `animate.set_opacity(0.15)` ile soluklaşır; blokla hiçbir nesne üst üste binmez. Blok bitince söner ve önceki nesneler eski görünümüne döner, ya da tarifte yazıyorsa son satır asıl formüle dönüşür (`ReplacementTransform` / `TransformFromCopy`).
- Önce çubuk ve etiket belirir (0.5 sn), sonra satırlar anlatımla eşleşerek tek tek gelir: `self.anlat(satir, bekle=0)`, ardından `Write` ya da bir önceki satırdan `TransformMatchingTex` / `TransformFromCopy` (run_time 1.0-1.4), ardından okuma beklemesi. Bir satırdan ötekine taşınan terimi renkle ya da `Indicate` ile izlet.
- Türkçe sözcük `formul` içine yazılmaz; `yazi` ile yazılıp formülün yanına ya da altına konur.
- Ekrandaki her sayı Python ile hesaplanır ve `sayi()` ile biçimlenir.

## Ne değişmez

- Mevcut görseller, yerleşim, yazı boyları, renkler, sayılar, formüller, animasyon sırası (türetme bloğunun yer açması dışında). Yalnız bekleme süreleri ve `run_time` değerleri ayarlanabilir.
- Bölüm süresi: `anlatim-v2.md` içinde bölüm başlığında yazan süre ± 5 saniye (türetme bloğu olan bölümlerde süre buna göre zaten uzatılmıştır). Yeni satırlar süreyi uzatıyorsa beklemeleri ve `run_time` değerlerini kısalt (animasyon `run_time` en az 0.6). Satır silme.

## İşleme ve denetim

```bash
cd /c/sistem/sistem/jarvis/cc/film/finmat-v1 && PYTHONIOENCODING=utf-8 /c/tools/manim-venv/Scripts/manim -qm --fps 30 --disable_caching --progress_bar none --media_dir media_bN -o bolum_N.mp4 bolum_N.py BolumN 2>&1 | tail -4
mkdir -p media/videos/bolum_N/720p30 && cp media_bN/videos/bolum_N/720p30/bolum_N.mp4 media/videos/bolum_N/720p30/bolum_N.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 media_bN/videos/bolum_N/720p30/bolum_N.mp4
ffmpeg -y -v error -i media_bN/videos/bolum_N/720p30/bolum_N.mp4 -vf "fps=1/2.5,scale=512:-1,tile=6x5" -frames:v 1 media_bN/levha-v2.png
```

Levhayı Read ile aç. Bak: her karede alt bantta bir cümle var mı; cümle ekrandaki görselle aynı şeyi mi anlatıyor (cümle sayıdan söz ederken sayı ekranda mı); iki satırlı cümle damgaya ya da görsele biniyor mu; görselde bozulma var mı. Kusur varsa düzelt, yeniden işle, yeniden bak.

## Rapor (en çok 120 sözcük)

Süre · satır sayısı (kaç `self.anlat` çağrısı) · eşleşmeyen satır varsa hangisi · bilinen kusur · son satır "**açık** **soru**: ..." (yoksa "yok").

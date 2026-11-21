# Sistem tanıtım filmi v1 (İK sunumu): işçi ortak kuralı (2026-11-21)

Kimlik: Manim sahne işçisi. Çalışma dizini `C:\sistem\sistem\jarvis\cc\film\sistem-ik-v1`. Yazma iznin yalnız kendi `bolum_N.py` dosyan. Git komutu koşma. `stil.py` dosyasını değiştirme; işe başlamadan önce oku.

## Sahne iskeleti

```python
from stil import *

class BolumN(Bolum):
    NO = N
    BASLIK = "..."

    def govde(self):
        ...
```

Renkler, `yazi()`, `self.altyazi()`, `tablo()`, `kutu()`, `olgular()` yalnız `stil.py` içinden alınır. `MathTex` ve `formul()` kullanılmaz (LaTeX yok; yalnız `yazi()`). Ekrandaki her sayı `olgular()` sözlüğünden okunur; orada olmayan sayı yazılmaz.

## Anlatım kuralı

- İzleyici insan kaynakları (İK) çalışanı: teknik değil. Yazılım terimi kullanma; kullanmak zorundaysan aynı ekranda gündelik karşılığını yaz (ör. "depo: tüm dosyaların durduğu ortak klasör"). İK'nın bildiği kavramlara bağla: rol tanımı, yetki, onay, iş takibi, kalite kontrol, kayıt.
- İzleyici konuyu hiç bilmiyor. Her yeni sözcük ve her sembol ekranda bir kez tanımlanır.
- Tek ekranda tek fikir. Kısa, etken cümle. Dil Türkçe, aksanlar doğru.
- Tamamı büyük harfli sözcük, em-dash ve övgü kullanılmaz. Başlıklar yalnız ilk harf büyük.
- Anlatım cümlesi için `self.altyazi(...)` kullan; her altyazıdan sonra okuma için en az 1.8 saniye bekle.
- Metinler üst üste binmez ve çerçeveden taşmaz. Güvenli alan x [-6.5, 6.5], y [-3.3, 3.2]. y = -3.0 satırı altyazıya, y = -3.7 satırı damgaya ayrılmıştır.
- Sahne sonunda ekrandaki her şey görünür kalabilir; bölümler sonradan ffmpeg ile birleştirilir.
- Süre hedefi 55 ile 65 saniye.
- Ekrandaki her sayı ya denklemden hesaplanır ya da kaynak dosyadan okunur; elle uydurma sayı yazılmaz.

## İşleme

```bash
cd /c/sistem/sistem/jarvis/cc/film/sistem-ik-v1 && PYTHONIOENCODING=utf-8 /c/tools/manim-venv/Scripts/manim -qm --fps 30 --disable_caching --progress_bar none --media_dir media -o bolum_N.mp4 bolum_N.py BolumN
```

Çıktı: `media/videos/bolum_N/720p30/bolum_N.mp4`. Deneme için `-ql` kullanılabilir; son işleme `-qm` olmalı.

## Denetim (zorunlu)

```bash
ffmpeg -y -v error -i media/videos/bolum_N/720p30/bolum_N.mp4 -vf "fps=1/4,scale=640:-1,tile=4x3" -frames:v 1 media/bolum_N-levha.png
```

Levhayı Read ile aç ve bak. Taşma, üst üste binme, okunmayan küçük yazı ya da boş kare varsa düzelt, yeniden işle, yeniden bak.

## Rapor

Süre (`ffprobe -v error -show_entries format=duration -of csv=p=0 <mp4>`), bölümün ekranda verdiği tanımların listesi, bilinen kusur, son satırda "**açık** **soru**:" (yoksa "yok").

---
name: feedback-kisa-film-lavish-ders
description: "Ders biçimi (Salih 11-29, akış güncellemesi 12-02) — klip (tek başına yeter, görsel tasvir, gerekirse 3B) → metin → klibin altında adım adım çizim → kontrol sorusu; her 4 sayfada defter özeti"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f111bda5-7ea0-44a6-bd4e-bde5796cd7e6
  modified: 2026-12-01T23:21:32.623Z
---

Öğretimde uzun tek film yerine **parça başına kısa klip** (20-45 sn) + yazılı anlatım. Yüzey: **Lavish oturumu**; solda klip, sağda anlatım, sohbet Lavish panelinde.

**Akış (Salih 2026-12-02):** klip → anlatım metni → metnin gönderdiği yerde soldaki adım adım çizim → metinde kaldığı yerden devam → kontrol sorusu → sohbet. "Klibi bir kez daha izle" adımı **yok**; klibe dönüş isteğe bağlı.

- **Klip tek başına yeter** ve **görsel tasvirdir**: mantıksal, görsel, geometrik anlamı ilk kavratan şey. İşlem, tablo, denklem açma klibe konmaz ("okuyarak öğrenilebilecek şey videoda vurgulanmaz"). Gerekirse **üç boyut**. Manim yetmediği yerde başka araç (matplotlib 3B, sayfa içi etkileşimli three.js/SVG, fizik motoru); araç seçimi Jarvis'in kararı; daha iyi çıktı için gereken program **sorulmadan kurulur**, "hangisiyle daha iyi anlarım" testi yapılmaz. Ölçüt "okuyarak öğrenilemez" değil: görsel/geometrik tasviri metinle izah etmektense göstermek daha iyi. Mevcut klipler beğenildi; revizyon Sayfa 7'den itibaren, 1-6 yeniden üretilmez.
- **Adım adım çizim** (Geri/İleri düğmeli SVG, örnek "Tek karede süpürme, adım adım") Salih'in beğendiği araç: klibin altındaki boşluğa dizilir, metinle bağlıdır, sol altta yer varsa ikinci çizim de konur.
- **Defter özeti:** her 4 sayfada bir, Salih'in **olduğu gibi kalemle deftere yazacağı** özet (akılda kalıcılık için). Biçim: kitaptaki bölüm sonu özeti gibi dört sayfanın **tek, bütün** özeti; sayfa sayfa başlıklı biçim reddedildi (12-02).
- **Sokratik tutor paneli** (sayfa içi ikinci sohbet, isteğe bağlı, parça bazlı, kontrol sorusu ayrı): **ayrı oturum, ayrı bağlam**; Jarvis ne cevaplar ne yönlendirir (Salih 12-02: "tek context window'dan her şeyi idare etmen istemediğim şey"). Kanal `cc/film/rl-kisa/sokrates-kural.md`.

**Why:** Salih 2026-11-29: yalnız metin yetmiyor, uzun film takvime uymuyor. Salih 2026-12-02: okuma + izleme verimli ama akılda kalıcılık eksik; klipler işlem ağırlıklı kalmış, asıl işleri görsel kavratma.

**How to apply:** Tam kural seti `jarvis/cc/film/rl-kisa/isci-ortak.md` (v2); işçi ajana o dosya verilir. Altyapı aynı dizinde (`stil.py`, `sim.py`, `isle.sh`; Manim `C:\tools\manim-venv`, 720p). Sayfalar `jarvis/.lavish/rl-ders*.html`. İlgili: [[feedback-film-anlatim-katmanli-turetme]], [[feedback-lineer-cebir-geometrik-yorum]], [[feedback-ders-metni-kompakt-olmasin]], [[user-bitirme-tezi-matematik-muhendisligi]].

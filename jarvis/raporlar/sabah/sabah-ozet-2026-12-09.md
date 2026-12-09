# Sabah özeti 2026-12-09

**Tek satır:** 3 kalem eylem ister; en önemlisi arama aracı son 7 günde MCP üzerinden 1 kez çağrıldı (eşik 5).

## Eylem gereken

- **Arama aracı kullanılmıyor** · son 7 günde MCP çağrısı 1 (eşik 5) · bağlantı ya da talimat yeniden tartılmalı. Not: kütükteki ilk kayıt 2026-12-09 03:42; araç aynı gece kuruldu (commit `86e4a206`), 7 günlük pencere henüz dolmadı.
- **Arşiv adayı skill** · 30 günde çağrısı 0 olan 15 skill: celiski-kapisi, damitma, emekli-anahtar-cascade, gorev-emri-derleme, halusinasyon-engelleyici, karar-hatti, karar-kaydet, karar-modeli, lojik-ceviri, pipeline-kosum, sinav-grill, skill-kapisi, sokrates, wiki-sayfa-yaz, yol-planla · her biri için önce doğuran karar okunur, sonra Salih arşiv hükmü verir.
- **İş listesi uzadı** · açık iş 51 (eşik 40) · bayat işler `durum bayatla` ile ayıklanır ya da hedef altında toplanır; seçim Salih'in.

## Hafıza adayları

1. Ders sayfalarında çizim için ayrılan alanlara Salih'in kendi eliyle değiştirdiği etkileşimli deney konur (Salih 2026-12-08). Kaynak: `raporlar/seans/seans-teslim-2026-12-09-rl-ste-deney.json`. Neden kalıcı: sonraki her ders sayfası üretiminin biçimini belirler.
2. Antigravity harness eşlemesi denemedir: "en güçlü model" o harness'te seçili en güçlü modele okunur, kanon metni değişmedi; kanon kararını deneme sonunda Salih verir (Salih 2026-12-06). Kaynak: `raporlar/seans/seans-teslim-2026-12-08-rl-8b-antigravity.json`. Neden kalıcı: Antigravity oturumlarında yetki okumasını değiştirir.
3. Ders kuralları (geri atıf yok, ASD-STE100) işçi emrine yazılmadıkça işçi ajan eski biçimi yeniden üretir; ortak kural `cc/film/rl-kisa/isci-ortak.md`. Kaynak: iki rl seans kaydı. Neden kalıcı: her işçiye verilen ders metni işinde tekrar eder.
4. Ders sayfası HTML dosyaları CRLF'dir; Python metin kipi `newline=''` ile yazınca LF'ye çevirir, düzenleme Edit aracıyla ya da ikili kipte yapılır. Kaynak: `seans-teslim-2026-12-08-rl-8b-antigravity.json` özütler. Neden kalıcı: aynı dosyalar her ders turunda düzenleniyor.
5. Oturumlar arası mesaj yalnız oturum kimliğiyle gider; adla gönderim başarısız olur. Kaynak: `seans-teslim-2026-12-09-rl-ste-deney.json` özütler. Neden kalıcı: yan oturuma her mesajda geçerli.

## Sayılar

- recall@5 kendi set: 0,975 (n=40, mrr 0,825; kaçan H38). Bağımsız set: 0,467 (n=30, mrr 0,378). Önceki gece değeri yok (ilk sabah özeti), gerileme karşılaştırması yapılamadı.
- Arama çağrısı (MCP, 7 gün): 1.
- Açık iş: 51 (`durum listele` satır sayısı). Açık seans: 1 (`2026-12-09-jarvis`).
- En çok çağrılan 5 skill (30 gün): seans-acilis 22 · seans-kapanis 15 · lavish 4 · karar-masasi 2 · ogren 2.
- En çok çağrılan 5 ikili (30 gün): durum 413 · acilis-kapilari 82 · katman-hatti 80 · hafiza 27 · jarvis-hook 25.
- Sıfır ikili (30 gün): paralel-kapi · tetik-denetim · yol-tasi.
- 7 günlük komut kümesi: eşiği (≥20 çağrı ve ≥4 oturum, hariç tutulanlar dışında) aşan yok. En yakını `lavish-axi poll` 27 çağrı, 3 oturum.
- katman-hatti çıkış kodu: 0 (3 uyarı sınıfı: gelecek tarihli blok 4, açık bağ ucu 23, araç çağrısı > 54 olan ajan 48).

## Hatalar

- Adım hatası yok.
- Doğrulanmadı: `seans-teslim-2026-12-08-rl-8b-antigravity.json` "2026-11-26-jarvis-2 kütükte açık görünüyor" diyor; `durum oturum-basi` yalnız bir açık seans gösterdi. Kütük ayrıca taranmadı.
- Bağımsız sette 0,467 mutlak eşik tanımlı olmadığı için "Eylem gereken"e girmedi; 16 soru kaçtı (son 8'i: B17, B18, B21, B23, B24, B26, B29, B30).

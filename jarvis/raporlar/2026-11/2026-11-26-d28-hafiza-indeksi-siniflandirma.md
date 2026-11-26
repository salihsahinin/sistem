# D28: hafıza indeksi sınıflandırma tablosu (Karar 130, iş #128)

AS-OF 2026-11-26. Durum: **öneri**, uygulanmadı. Salih tabloyu onaylar ya da satır değiştirir; sonra budama yapılır.

## Kaynak ve sınır

- Hüküm: Karar 130 D28 (a). Tavan 4 KB kalır (`Kanon/Butce.lean`, `hafizaIndeksi` 4096 bayt). İndeks üç yolla budanır. Çıkan maddenin dosyası silinmez, arşive iner. Ham metin: `kuyruk/masa-19-hukum-ham-tur2-2026-11-11.txt` satır 7.
- Ölçülen dosya: `veri/hafiza-ayna/-Users-HasanSalihSahin-sistem/MEMORY.md`, 6919 bayt, 33 satır (ayna üretimi 2026-11-16, `MANIFEST.json`).
- `[sapma]` Hüküm metni 37 madde diyor; aynada 33 satır var. Canlı indeks Salih'in makinesinde (`~/.claude/projects/C--sistem-sistem/memory`); bu tablo aynadan yazıldı. Canlı indeks 11-16'dan sonra değiştiyse fark satırları uygulamadan önce eklenir.
- Tahmin olan her hücre `[?]` taşır. Sınıf ataması bu oturumun okumasıdır; madde dosyalarının tamamı okundu, zorlayan kod `grep` ile arandı.

## Sınıflar

| Sınıf | Anlamı | İndekse etkisi |
|---|---|---|
| S1 | Hook, Lean ya da her oturumda yüklenen kanon maddeyi zaten zorluyor | Satır indeksten çıkar, dosya arşive iner |
| S2 | Madde koda çevrilebilir | Önce hook ya da denetim yazılır, sonra satır çıkar |
| S3 | Kapanmış proje ya da aynı konunun tekrarı | Birleşir ya da arşive iner |
| K | Yargı gerektirir, koda çevrilemez | Satır kalır |

## Tablo

| # | Madde (dosya) | Bayt | Sınıf | Gerekçe ve kanıt | Eylem |
|---|---|---|---|---|---|
| 1 | Windows 11 birincil (`user-mac-primary.md`) | 209 | K | Kullanıcı olgusu; FIFO muaf (`kod/rituel/src/fifo.rs` satır 38) | Kalır. Dosya adı bayat (mac); 5 numara bu satıra birleşir |
| 2 | İcra listesi onaysız devam (`feedback-icra-listesi-onaysiz-devam.md`) | 211 | K | "Liste bitene dek durma" yargıdır; paralel kapı kısmı kodda (`kod/kural/src/paralel.rs`) | Kalır; paralel kapı cümlesi satırdan çıkar |
| 3 | Görselde mekanizma, metin kutusu değil | 258 | S3 | Görsel anlatım konusu dört satırda tekrar ediyor (3, 4, 7, 18) | Tek "görsel anlatım" maddesine birleşir |
| 4 | Görsel anlatım atıflı | 190 | S3 | 3 ile aynı konu | 3'e birleşir |
| 5 | VS Code md ve d2 görüntüleyici (`user-vscode-md-d2-viewer.md`) | 151 | S3 | Ortam olgusu; d2 kullanımı 3 numarada kalktı `[?]` | 1'e birleşir (tek ortam satırı) |
| 6 | Açılış tetiği "seans başı", günaydın değil | 237 | S1 `[?]` | Tetik `Kanon/SeansAcilis.lean` ve `kod/hook/src/session_start.rs` içinde "seans başı". `[?]`: "öğrenme yüzeyini Salih adlandırır" yarısı yargıdır | Çıkar; ikinci yarı ders maddesine (11) taşınır |
| 7 | Görselde kutu içi açıklama | 209 | S3 | 3 ile aynı konu | 3'e birleşir |
| 8 | Ajan adı Jarvis, Carvis emekli | 179 | S1 | Kök `AGENTS.md` md.1; ad eşitliği denetimi `kod/kural/src/ad_esitligi.rs` | Çıkar |
| 9 | Friday monorepo içinde | 187 | S1 | Kök `AGENTS.md` md.1; okuma kilidi `kod/hook/src/okuma_izin.rs`; Friday uykuda (Karar 130 B13) | Çıkar |
| 10 | Vurgusuz anlatım, caps lock yok | 157 | S1 | Stop hook `kod/hook/src/buyuk_harf.rs`; kök `AGENTS.md` md.11 | Çıkar (hükmün kendi örneği) |
| 11 | Öğretim iskeleti `ogren` ve sektör başlığı | 231 | S3 | Ders anlatımı dört satırda (11, 12, 32, 33); 33 numara kutu akışını değiştirdi | Tek "ders anlatımı" maddesine birleşir |
| 12 | Pratik Salih'in eli | 179 | S3 | Ders konusu; `DONE` yalnız Salih beyanıyla | 11'e birleşir, cümlesi korunur |
| 13 | Oturum açma talimatında worktree beyanı | 263 | K | Talimat metni yargıdır; kural tabanı `Kanon/ParalelOturum.lean` | Kalır, kısalır |
| 14 | Bitirme tezi (`user-bitirme-tezi-matematik-muhendisligi.md`) | 245 | K | Kullanıcı olgusu; FIFO muaf | Kalır |
| 15 | İngilizce konuşma pratiği | 214 | K `[?]` | Üslup, yargı. `[?]`: Salih son seanslarda Türkçe yazıyor; madde hâlâ geçerli mi bilinmiyor | Kalır; Salih "bitti" derse arşive iner |
| 16 | Rust icra kodu, test kodu değil | 154 | K | Yargı | Kalır |
| 17 | PR özeti ASD-STE100 Türkçe | 163 | K | Üslup, yargı. Yalnız PR sunarken işe yarar; kök kanon başlığına göre koşullu bilgi skill'e gider | Kalır; ayrı kararla skill'e taşınabilir |
| 18 | Görsel örnek üzerinde oklarla | 197 | S3 | 3 ile aynı konu | 3'e birleşir |
| 19 | Plan değil icra, önce ölçüm yok | 208 | S1 | Kök `AGENTS.md` md.13 (Karar 123); her oturumda yüklenir | Çıkar |
| 20 | Portal Parkur oyunu kapandı | 265 | S3 | Kapanmış proje (2026-10-26) | Arşive iner |
| 21 | Bash heredoc tek tırnakla çöker | 144 | S2 | PreToolUse Bash denetimi yazılabilir: heredoc gövdesinde `'` varsa çıkış 2 ve "Write kullan" iletisi. Gövde ayrıştırıcı hazır (`heredoc_dene`, `kod/hook/src/altajan_okuma.rs`) | Hook yazılır, sonra çıkar (hükmün kendi örneği) |
| 22 | Oturum hedefini Salih koyar | 171 | S2 `[?]` | `durum seans-ac --hedef` Salih'li oturumda beyan bayrağı isteyebilir (`kod/durum/src/main.rs`). `[?]`: "Salih'li oturum" makineyle tam ayrılamaz | Denetim yazılır, sonra çıkar; ayrım kurulamazsa K'ye döner |
| 23 | Ürün ayrı klasör ve ayrı açık kaynak repo | 206 | K | Yargı | Kalır |
| 24 | Graf içinde graf, Karar 125 | 203 | S3 `[?]` | Tasarım karar defterinde (Karar 125) ve `durum` aracında; indeks satırı tekrar | Arşive iner |
| 25 | Graf HTML açıklama yüzeyi değil | 212 | K | Yargı | Kalır |
| 26 | Siber güvenlik yok, odak otomasyon | 262 | K | Konu seçimi yargıdır; üçüncü cümle (plan yerine icra) 19 ile tekrar | Kalır; üçüncü cümle çıkar |
| 27 | Claude modları: jarvis-oda ve jarvis-graf | 249 | S3 `[?]` | Satır 10-27 durumunu anlatıyor, bayat; güncel bilgi `jarvis/mods/README.md`. `[?]`: proje açık (iş #129), kapanmış sayılmaz | Arşive iner, yerine tek pointer kalmaz (repo zaten yüklüyor) |
| 28 | lobi-cli reposuna işlem yok | 215 | S2 | PreToolUse Bash denetimi yazılabilir: komutta ya da çalışma dizininde `lobi-cli` varken git yazma işlemi çıkış 2. Bugün zorlayan kod yok (`grep lobi kod/` boş) | Hook yazılır, sonra çıkar |
| 29 | Sokrates ajanı ürünü | 268 | K `[?]` | Tek kaynak `jarvis/core/sokrates-ajani.md`; proje açık (iş #130) | Kalır; iş #130 kapanınca arşive iner |
| 30 | Paralel oturum varsayılan açık | 218 | S2 | K1 sorusu açılış kodunda (`kod/rituel/src/acilis.rs`); kod K1'i "şüphe" yerine "paralel var say" yapabilir | Kod değişir, sonra çıkar |
| 31 | Repoda gösterme kaygısı yok | 205 | K | Yargı | Kalır |
| 32 | Ders tempo: cevap başına tek fikir | 221 | S3 | Ders konusu | 11'e birleşir |
| 33 | Ders kitabı formatı | 189 | S3 | Ders konusu; en yeni hüküm, birleşik maddede öne geçer | 11'e birleşir |

## Sayım

| Sınıf | Satır sayısı | Bayt | Numaralar |
|---|---|---|---|
| S1 | 5 | 968 | 6, 8, 9, 10, 19 |
| S2 | 4 | 748 | 21, 22, 28, 30 |
| S3 arşiv | 3 | 717 | 20, 24, 27 |
| S3 birleşme | 9 | 1825 | görsel 3, 4, 7, 18 · ders 11, 12, 32, 33 · ortam 5 |
| K | 12 | 2612 | 1, 2, 13, 14, 15, 16, 17, 23, 25, 26, 29, 31 |

Bayt sütunu indeks satırının boyudur (Python ile ölçüldü, aynı ayna dosyası). Satırlar toplam 6870 bayt (LF sayımı); dosya CRLF satır sonu ve başlıkla 6919 bayt.

## Beklenen boyut

| Adım | İndeks boyu | Tavana göre |
|---|---|---|
| Bugün | 6919 bayt | 2823 bayt aşım |
| Adım 1: S1 çıkar, S3 arşive iner ve birleşir | 3959 bayt `[?]` | 137 bayt altında |
| Adım 2: S2 kodu yazılır, satırlar çıkar | 3211 bayt `[?]` | 885 bayt altında |

`[?]`: iki birleşik satır 250 ve 260 bayt, ortam eki 40 bayt varsayıldı. K satırlarındaki kısaltmalar hesaba girmedi; onlar boyutu biraz daha düşürür.

## İndeks dışı kalem

Hüküm em-dash'i S2 örneği sayıyor. Em-dash kuralı indekste satır değil, kök `AGENTS.md` md.6 ve `Kanon/Commit.lean` içinde. Commit teli süzgeci var; Salih'e yazılan düz yazı için Stop hook denetimi yok. Bu denetim S2 işleriyle birlikte yazılabilir; indeks boyunu değiştirmez.

## Uygulama sırası (onaydan sonra)

1. S1 ve S3 arşiv satırları indeksten çıkar; `arsiv-index.md` dosyasına tarihli satır düşer. Madde dosyaları yerinde kalır.
2. Görsel ve ders maddeleri birleşir. Araç: hazır `consolidate-memory` skill'i (hükmün kendi seçimi). Eski dosyalar arşive iner.
3. S2 için dört denetim yazılır (21, 22, 28, 30); her biri ayrı commit. Denetim çalışınca satır çıkar.
4. `hafiza-ayna` yeniden koşar; ayna ve `MANIFEST.json` güncellenir.

Adım 1, 2 ve 4 Salih'in makinesindeki canlı hafıza dizininde yapılır; bu depoda yalnız ayna durur.

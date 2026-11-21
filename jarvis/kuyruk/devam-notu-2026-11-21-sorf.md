# Devam notu: sorf + filmler (2026-11-21, oturum 4c7939a1; Salih "not alarak dur" dedi, bağlam şişti)

## Yarım kalan, ilk bakılacak
1. **Sistem tanıtım filmi (İK, 10 bölüm):** 10 işçi bitti (işler #150-#159 kapandı), bölümler birleştirildi → `raporlar/2026-11/2026-11-21-sistem-ik-film-v1.mp4`. Kalan: ana-sıra kare denetimi yapılmadı (her bölümden levha çıkarıp bak), makbuz yok, `cc/film/sistem-ik-v1/` ve mp4 commit'lenmedi, hedef #149 açık. İşçilerin bildirdiği kusurlar: altyazı ve yardımcı yazılar küçük (bölüm 3, 9, 10); bölüm 4 kapanış cümlesi son karede soluk; bölüm 5 ve 6 kare aralarında denetlenmedi; bölüm 4'te karar numarası yerine "___" var.
2. **SHAP + hiperparametre (sorf):** `C:\sistem\sorf\egitim\shap_ayar.py` yazıldı ve gerçek veriyle koştu, commit'lenmedi (dal `kampus-modu`). Sonuç (61 temiz satır, 8 düşme): SHAP sırası uzunluk 0,494 · taraf 0,182 · giris_hiz 0,149 · donus_mutlak 0,051; en iyi ayar depth 1, lr 0,03, 100 ağaç, l2 1 → AUC 0,874 ± 0,107 (3x5 kat). Grafik `egitim/model/shap.svg` (git dışı). 8 pozitif örnek az; sonuç kararsız.
3. **Salih'in son isteği (yapılmadı):** SHAP grafiğini staj sürecinde üretilen HTML şemasına uyarlamak. Staj arşivi `~/staj başlangıç` altında; md.49 gereği staj verisi depoya taşınmaz, yalnız genel HTML şeması örnek alınabilir. Önce Salih'e hangi dosya olduğunu sor ya da staj klasöründe ara.
4. **Hiperparametre asıl iş:** Salih "benim için fark yaratacak kısım" dedi. Sonraki adım: daha çok oynanış verisi + tarama eksenlerini genişlet (Optuna ya da CatBoost `grid_search`), sonucu `parkur_ayarla.py`ye bağla.

## sorf durumu (C:\sistem\sorf, GitHub salihsahinin/sorf)
- PR #4 `kampus-modu` (son push `cf7fe50`): kampüs alçak sörf (Vadi → MED, 68 rampa, tepe 5 m), sokak modu, görsel yükseltme, oynanış kaydı, `parkur_ayarla.py`, `gorsel_kumele.py` + `gorsel_niyetler.json`, AGENTS.md. PR #2 `mapillary-veri` (`e1995d6`): indirme + k-means blok betiği. İkisi de onay bekliyor; `main` korumalı (1 onay, yönetici dahil). Yağız daveti kabul etmedi; Salih Yağız'sız çalışıyor.
- Eğitim ortamı `C:\tools\sorf-venv`: torch 2.11.0+cu128 (cuda True), catboost 1.2.10, sklearn, sb3. torchvision sürümü torch ile uyumsuz olabilir.
- Görsel veri yok: Mapillary anahtarı Salih'te (`$env:MAPILLARY_TOKEN`). Anahtar gelince: `mapillary_indir.py` → `gorsel_kumele.py` → blok eğitimi (splatfacto 6 GB sınırda; nerfstudio ve COLMAP kurulu değil).
- Oynanış kaydı `kayit/oynanis.jsonl` (git dışı). Yeniden doğuş döngüsü hatası düzeltildi (`3ce407c`); eski döngü satırlarını betikler ayıklıyor.
- Açık kusurlar: gölgedeki rampa yüzleri çok koyu; kampüste başlangıç hızı sıfır; yol kenarında gölge titremesi; bordür yok.

## jarvis deposu
- Yerel commit `d7eadd78` (CatBoost filmi + masa 20), push yok; `main` origin'in 9 commit önünde.
- Karar masası 20 açık kaldı (M2 RL ölçümü, M3 portal-parkur `9b608e3` push); M1 fiilen yapıldı (PR #4). Lavish poll arka planda.
- Hafızaya iki kural yazıldı: demo çıktısını her iterasyonda göster · ürün önce, öğretim istekle.
- Seans kapanış ritüeli (`seans-kapanis`) koşulmadı.

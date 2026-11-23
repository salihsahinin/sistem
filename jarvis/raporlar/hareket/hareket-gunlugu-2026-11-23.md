# Hareket günlüğü — 2026-11-23 (Jarvis'in araç çağrıları; kaynak transkript → `tools/hareket-tablo.py`; HEAD `8952b426`)

*Okunabilirlik ilkesi (Salih 08-17): Jarvis'in o gün YAPTIĞI her şey — dosya yazma/düzenleme, komut, okuma, arama, ajan/skill/workflow çağrısı — burada düz satır. Hedef gösterilir, içerik gösterilmez (içerik dosyanın kendisinde ya da git log'da). Makine-yüzü: silver `hareket` (`veri/baglam.sqlite`), gold `veri/gorunum/v_hareket_gunluk.csv` · `v_son_hareketler.csv`; bronz `veri/bronz/hareket-olay.jsonl`. Toplam bugün: 4 çağrı, 1 oturum.*

## Oturum `fc3d677e` — 03:05:47→03:06:11 · 4 çağrı · model fable-5-2 · hata 0
**Özet:** koştu 2 · skill çağırdı 1 · yazdı 1
**Yazılan/düzenlenen dosyalar (1):** `raporlar/seans/girdi/seans-teslim-girdi-2026-11-23.json`

| # | saat | fiil | hedef | sonuç |
|---|---|---|---|---|
| 65 | 03:05:47 | skill çağırdı | seans-kapanis seans 2026-11-21-jarvis (sorf blok evren); bugün 2026-11-23 | tamam |
| 66 | 03:05:51 | koştu | İki deponun durumunu ve önceki teslim girdilerini yoklar ⟨git status --short ¦ head -30; echo ---; ls raporlar/seans/girdi ¦ tail -3; echo ---; cd /c/sistem/sorf && git status --short ¦ head; git branch --sho…⟩ | tamam |
| 67 | 03:06:08 | yazdı | raporlar\seans\girdi\seans-teslim-girdi-2026-11-23.json | tamam |
| 68 | 03:06:11 | koştu | Kapanış araçlarını koşar: hareket kütüğü, silver sağlık, skill eşik, kural sayacı, bayat çekim listesi, hafıza aynası ⟨R=../target/release; $R/hareket-tablo 2>&1 ¦ tail -3; echo "--- saglik"; $R/silver-saglik --kapi 2>&1 ¦ tail -3; echo "cikis=$?"; echo "--- esik"; $R/…⟩ | yok |


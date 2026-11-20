# Hareket günlüğü — 2026-11-17 (Jarvis'in araç çağrıları; kaynak transkript → `tools/hareket-tablo.py`; HEAD `e8e4b0f2`)

*Okunabilirlik ilkesi (Salih 08-17): Jarvis'in o gün YAPTIĞI her şey — dosya yazma/düzenleme, komut, okuma, arama, ajan/skill/workflow çağrısı — burada düz satır. Hedef gösterilir, içerik gösterilmez (içerik dosyanın kendisinde ya da git log'da). Makine-yüzü: silver `hareket` (`veri/baglam.sqlite`), gold `veri/gorunum/v_hareket_gunluk.csv` · `v_son_hareketler.csv`; bronz `veri/bronz/hareket-olay.jsonl`. Toplam bugün: 7 çağrı, 1 oturum.*

## Oturum `4c7939a1` — 16:28:21→16:28:51 · 7 çağrı · model fable-5-2 · hata 0
**Özet:** koştu 6 · skill çağırdı 1

| # | saat | fiil | hedef | sonuç |
|---|---|---|---|---|
| 1 | 16:28:21 | skill çağırdı | seans-acilis | tamam |
| 2 | 16:28:25 | koştu | Açılış kapılarını ve durum kütüğünü oku, son seans kaydını bul ⟨../target/release/acilis-kapilari 2>&1 ¦ head -40; echo ---; ../target/release/durum.exe oturum-basi --alan jarvis 2>&1 ¦ head -60; echo ---; ls -t ra…⟩ | tamam |
| 3 | 16:28:27 | koştu | Bayat silver katmanını tazele ⟨../target/release/katman-hatti > "$TEMP/katman-hatti.log" 2>&1; tail -3 "$TEMP/katman-hatti.log"⟩ | tamam |
| 4 | 16:28:28 | koştu | Obsidian kasalarını ve Clippings klasörünü bul ⟨for d in "$APPDATA/obsidian/obsidian.json" "$APPDATA/Obsidian/obsidian.json"; do [ -f "$d" ] && cat "$d"; done; echo; find /c/Users/sasah /c/sistem -m…⟩ | tamam |
| 5 | 16:28:29 | koştu | Açık PR listesini al ⟨gh-axi pr list 2>&1 ¦ head -20⟩ | tamam |
| 6 | 16:28:49 | koştu | Clippings içeriğini ve 3Blue1Brown kliplerini ara ⟨ls -la "/c/Users/sasah/OneDrive/Masaüstü/Demirtas-Finans/Clippings" ¦ head -30; echo ---; grep -rIl -i -E "3blue1brown¦Essence of linear algebra" /c/s…⟩ | yok |
| 7 | 16:28:51 | koştu | Son seans kaydını ve Obsidian kasa ayarını oku ⟨cat raporlar/seans/seans-teslim-2026-11-16-karar-130-icra.json ¦ head -c 3500; echo; echo ---; cat /c/sistem/sistem/.obsidian/plugins/*/data.json 2>/d…⟩ | tamam |


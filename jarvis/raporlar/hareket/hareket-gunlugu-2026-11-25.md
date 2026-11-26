# Hareket günlüğü — 2026-11-25 (Jarvis'in araç çağrıları; kaynak transkript → `tools/hareket-tablo.py`; HEAD `0d648905`)

*Okunabilirlik ilkesi (Salih 08-17): Jarvis'in o gün YAPTIĞI her şey — dosya yazma/düzenleme, komut, okuma, arama, ajan/skill/workflow çağrısı — burada düz satır. Hedef gösterilir, içerik gösterilmez (içerik dosyanın kendisinde ya da git log'da). Makine-yüzü: silver `hareket` (`veri/baglam.sqlite`), gold `veri/gorunum/v_hareket_gunluk.csv` · `v_son_hareketler.csv`; bronz `veri/bronz/hareket-olay.jsonl`. Toplam bugün: 6 çağrı, 2 oturum.*

## Oturum `fc3d677e` — 22:54:39→22:54:39 · 1 çağrı · model fable-5-2 · hata 0
**Özet:** koştu 1

| # | saat | fiil | hedef | sonuç |
|---|---|---|---|---|
| 72 | 22:54:39 | koştu | Hareket kütüğünü tazeler, sağlık kapısını koşar ve kütük değişikliklerini commit'ler ⟨R=../target/release; $R/hareket-tablo 2>&1 ¦ grep -c PASS; $R/hareket-tablo 2>&1 ¦ grep -c FAIL; $R/silver-saglik --kapi >/dev/null 2>&1; echo "saglik…⟩ | yok |

## Oturum `1b9d13f7` — 22:55:43→22:55:53 · 5 çağrı · model fable-5-2 · hata 0
**Özet:** koştu 3 · skill çağırdı 1 · okudu 1

| # | saat | fiil | hedef | sonuç |
|---|---|---|---|---|
| 1 | 22:55:43 | skill çağırdı | seans-acilis | tamam |
| 2 | 22:55:45 | koştu | Açılış kapılarını, durum kütüğünü, son seans kayıtlarını ve açık PR listesini oku ⟨../target/release/acilis-kapilari 2>&1 ¦ head -40; echo ---; ../target/release/durum.exe oturum-basi --alan jarvis 2>&1 ¦ head -80; echo ---; ls -t ra…⟩ | tamam |
| 3 | 22:55:47 | koştu | Bayat silver katmanını tazele (katman hattı) ⟨../target/release/katman-hatti 2>&1 ¦ tail -5⟩ | tamam |
| 4 | 22:55:50 | okudu | raporlar\seans\seans-teslim-2026-11-23-sorf-blok-evren.json [bütün] | tamam |
| 5 | 22:55:53 | koştu | Seans düğümünü hedefsiz aç ⟨../target/release/durum.exe seans-ac --alan jarvis 2>&1 ¦ head -10⟩ | tamam |


# Devam notu: sorf blok evren (2026-11-21, oturum 2026-11-21-jarvis; Salih "her şeyi durdur, kapatıyorum" dedi)

## Yön (Salih beyanları, bu oturum)
1. Gerçekçi evren yerine blok/sandbox evren; seçim: Godot blok evren (hedef #160).
2. Demo: Arı Kapı'dan Merkezi Derslik'e bayır aşağı bunnyhop; fotoğraf verisi kullanılsın.
3. Dinamik güncellenen haritada yüksek doğruluk olmuyor; sınırlı evrende detay artırılsın.
4. Çalışma biçimi: Jarvis durak seçer, oynanabilir demo verir, Salih geri bildirimle döngüye girer.

## Durum
- sorf deposu `C:\sistem\sorf`, dal `blok-evren` (kampus-modu üstünde), 3 yerel commit: `9c1d78c` blok kampüs, `ccdb080` bayır modu, `5242be1` sınırlı evren. Push yok, PR yok.
- Çalıştırma: `bayir.bat` (sınırlı evren), `blok.bat` (blok kampüs). Testler: `--test`, `--test --kampus`, `--test --sokak`, `--test --kampus --blok`, `--test --sokak --blok`, `--test --bayir`; altısı geçti.
- Fotoğraflar depo dışında: `C:\sistem\sorf-veri\itu-fotograflar` (10 kare, konum etiketi yok).
- Graf: #160 hedef; #161, #165 tamam; #166 sınırlı evren (Salih geri bildirimi bekliyor); #162, #163, #164 açık.

## Açık noktalar
- Salih sınırlı evren demosunu açtı ve kapattı; geri bildirim gelmedi. Sonraki tur onun fark listesiyle başlar.
- Arı Kapı konumu çıkarım (OSM'de ad yok; batıdaki çift lift_gate, (-769, -156)). 40 m kot farkı seçilmiş sayı.
- Heykel ve meydan gerçek yerinde değil; fotoğraf görüntüsü dokuya basılmadı, yalnız renk ve desen alındı.
- Bayır testinde bot yalnız 19 m yürüyor; parkurun baştan sona bitirilebildiği sınanmadı.

## jarvis deposu
- Seans kapanış ritüeli koşulmadı (Salih durdurdu). Seans `2026-11-21-jarvis` kütükte açık.
- Commit'lenmemiş: durum kütüğü/graf değişiklikleri, bu not. `main` origin'in 10 commit önünde; push Salih beyanı bekliyor.
- Önceki devir borçları duruyor: `kuyruk/devam-notu-2026-11-21-sorf.md`.

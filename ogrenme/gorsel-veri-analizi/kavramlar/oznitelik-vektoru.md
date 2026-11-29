---
tip: kavram
terim_en: "feature vector"
kaynak_bolumler: [G17, G22]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Öznitelik vektörü (feature vector)

## Tanım
Görüntüyü temsil eden anlamlı sayıların toplandığı vektördür; sınıflandırıcı kararı bu vektörden verir (G17 c1, G17 c2).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $x = [\mu, \sigma]$ | en basit vektör: ortalama ve standart sapma (G17 e1) |
| $z = (x - \mu)/\sigma$ | standartlaştırılmış öznitelik (G22 e1) |

## Çekirdek
- $\mu = \frac{1}{N}\sum I_i$, $\sigma = \sqrt{\frac{1}{N}\sum (I_i - \mu)^2}$ (G17 e2).
- Küresel öznitelik bütün görüntüyü özetler; yerel öznitelik küçük bölgeyi anlatır (köşe, `LBP`) (G17 c8, G17 c9).
- Türler: yoğunluk, geometri, kenar, köşe, doku, yerel tanımlayıcılar (G17 c11).
- Köşe, `GLCM` ve `LBP` öznitelikleri birleştirilince aralıklar farklı olur; standartlaştırma aynı ölçeğe getirir (G22 c1, G22 c2, G22 c3).

## Kanonik örnek
`[[100, 120, 110], [90, 130, 140], [100, 110, 90]]` için $\mu = 110$, $\sigma \approx 16{,}33$ (G17 e2).

## Tuzaklar
- Ortalama ve $\sigma$ şekli ya da konumu anlatmaz (G17 e3 sınav notu).
- $\mu$ ve $\sigma$ yalnız eğitim verisinden; yoksa veri sızıntısı (G22 e1 sınav notu).
- Çok öznitelik her zaman daha iyi değildir (G17 c12).

## Bağlantılar
- Önkoşul: [[histogram]] · [[kontur]]
- Bunu oluşturan: [[harris-kose]] · [[shi-tomasi]] · [[glcm]] · [[lbp]]
- Geçtiği bölümler: [[17-feature-extraction]] · [[22-applications-and-exam-summary]]

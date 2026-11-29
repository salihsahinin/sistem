---
tip: bolum
bolum: 17
baslik: "Öznitelik çıkarımı"
hafta: "hafta 7"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 17 · Öznitelik çıkarımı"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G17 · Öznitelik çıkarımı (Feature extraction)

## Tek cümle
Öznitelik çıkarımı görüntüyü anlamlı sayılardan oluşan bir vektöre çevirir; sınıflandırıcı kararı bu vektörden verir (G17 c1, G17 c2).

## Tanımlar
- Öznitelik çıkarımı (feature extraction): görüntüyü anlamlı sayılarla temsil etmek; sayılar bir vektörde toplanır (G17 c1, G17 c2). Bkz. [[oznitelik-vektoru]].
- Ortalama $\mu$ genel parlaklığı, standart sapma $\sigma$ yayılımı ölçer (G17 c4).
- Küresel öznitelik (global feature) bütün görüntüyü özetler (ortalama yoğunluk gibi); yerel öznitelik (local feature) küçük bölgeyi anlatır (köşe noktaları, `LBP` gibi) (G17 c8, G17 c9).
- Yerel öznitelikler nesnenin bir kısmı görünse bile işe yarar (G17 c10).
- Öznitelik türleri: yoğunluk, geometri, kenar, köşe, doku, yerel tanımlayıcılar (G17 c11).

## Formüller
- $x = [\mu,\ \sigma]$ (G17 e1).
- $\mu = \frac{1}{N}\sum I_i$, $\sigma = \sqrt{\frac{1}{N}\sum (I_i - \mu)^2}$ (G17 e2).

## Elle hesap
Girdi `[[100, 120, 110], [90, 130, 140], [100, 110, 90]]` (G17 e2):
1. Toplam 990, $N = 9$, $\mu = 110$.
2. Sapmaların kareleri toplamı 2400; $2400 / 9 \approx 266{,}7$; $\sigma \approx 16{,}33$.
Sonuç $\mu = 110$, $\sigma \approx 16{,}3$ (G17 e2, G17 c5). Ara toplamlar (hesap).

## Kod kalıpları ve ne döndürür
Kod K17a:
```python
for ad in ["tugla.png", "cim.png"]:
    gri = cv2.imread(ad,
                     cv2.IMREAD_GRAYSCALE)
    x = [gri.mean(), gri.std()]
    print(ad, np.round(x, 1))
```
Ne döndürür: her görüntü için `[ortalama, std]` iki sayılık vektör (G17 e3, G17 c6); sayılar senaryoda yazılı değil.

## Sınav tuzakları
- Ortalama ve $\sigma$ şekli ya da konumu anlatmaz (G17 e3 sınav notu, G17 c7).
- Öznitelik çıkarmak doğru sınıflandırmayı tek başına garanti etmez (G17 c3).
- Çok öznitelik her zaman daha iyi değildir (G17 c12).

## Sonraki bölüme köprü
İlk yerel öznitelik: köşe noktaları ve Harris yanıtı: [[18-harris-corner-detection]].

## Kavramlar
[[oznitelik-vektoru]] · [[histogram]] · [[harris-kose]] · [[lbp]]

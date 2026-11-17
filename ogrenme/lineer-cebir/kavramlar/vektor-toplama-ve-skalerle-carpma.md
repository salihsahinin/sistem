---
tip: kavram
terim_en: "vector addition and scalar multiplication"
kaynak_bolumler: [1, 2]
guven: orta
son_teyit: 2026-11-17
---
# Vektör Toplama ve Skalerle Çarpma (vector addition and scalar multiplication)

## Tanım
Toplama, ikinci vektörü birincinin ucuna taşıyıp birincinin kuyruğundan ikincinin ucuna yeni vektör çizmektir; skalerle çarpma, vektörü bir sayıyla uzatmak, kısaltmak ya da ters çevirmektir. Sayısal olarak toplama karşılıklı bileşenleri toplar, çarpma her bileşeni skalerle çarpar (B01 4:53, B01 7:01, B01 6:45, B01 8:00).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\vec{v} + \vec{w}$ | iki vektörün toplamı [kaynak dışı: gösterim] |
| $c\,\vec{v}$ | $\vec{v}$'nin $c$ skaleriyle çarpımı [kaynak dışı: gösterim] |
| skaler | vektörü ölçekleyen sayı; "skaler" ve "sayı" lineer cebirde neredeyse eş anlamlı (B01 7:41) |

## Çekirdek
Her lineer cebir konusu bu iki işlem etrafında döner (B01 4:40, B01 8:10). Toplamın gerekçesi: her vektör bir adımdır (uzaklık ve yön); iki adımı art arda atmak, toplam vektör boyunca tek adım atmakla aynıdır (B01 5:25, B01 5:33). Sayı doğrusunda 2 artı 5, iki adım sağa sonra beş adım sağa, yani yedi adım sağa ile aynıdır (B01 5:50, B01 5:57). Toplama tanımı, vektörlerin orijinden ayrılmasına izin verilen neredeyse tek yerdir (B01 5:12). Skalerle çarpma ölçekleme (scaling) olarak adlandırılır (B01 7:27). Bu iki işlem lineer kombinasyonun ve span'ın yapı taşıdır; span, yalnız bu iki işlemle ulaşılabilen her vektörü sormanın yoludur (B02 4:31). Matematikçi bakışı yalnız bu iki işleme dayanır (B01 8:19).

## Kanonik örnek
**Toplama** (B01 6:06, B01 6:26, B01 6:40): $\begin{bmatrix} 1 \\ 2 \end{bmatrix} + \begin{bmatrix} 3 \\ -1 \end{bmatrix}$. Uç uca yol: 1 sağa, 2 yukarı, 3 sağa, 1 aşağı. Yatay hareketler (1 + 3), dikey hareketler (2 - 1) bir araya getirilir. Sonuç bileşenleri $1+3$ ve $2+(-1)$, yani $\begin{bmatrix} 4 \\ 1 \end{bmatrix}$ [kaynak dışı: toplam değerlerin yazımı].

**Skalerle çarpma** (B01 7:01, B01 7:10, B01 7:17): çarpan 2 vektörü iki kat uzatır, 1/3 üçte bire sıkıştırır, -1,8 önce çevirip 1,8 katına uzatır. Videoda bir koordinat verilmez; bileşenlerin çarpılması kuralı sözle verilir (B01 8:00).

## Tuzaklar
- Toplama tanımı vektörü orijinden ayırır; bu bir istisnadır, diğer yerlerde vektör orijinde kalır (B01 5:12).
- Negatif skaler yalnız kısaltmaz; önce ters çevirir (B01 7:17).

## Bağlantılar
Önkoşul: [[vektor]]. Kullanan: [[lineer-kombinasyon]] · [[span]] · [[lineer-donusum]]. Geçtiği bölümler: [[01-vectors]] · [[02-linear-combinations-span-basis]].

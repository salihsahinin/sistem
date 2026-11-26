---
tip: bolum
bolum: 6
baslik: "Getiri ve logaritmik getiri"
hafta: "hafta 2-3"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 6 (anlatım: anlatim-v2.md, Bölüm 6)"
durum: video
son_teyit: 2026-11-26
---
# F06 · Getiri ve logaritmik getiri (Return and logarithmic return)

## Tek cümle
Çok adımlı dünyada fiyat her adımda $(1+K)$ ile çarpılır; getiriler toplanmaz, çarpılır, çarpımı toplamaya çeviren araç logaritmik getiridir (F06 m4, F06 m6).

## Ana fikirler
- $n$ anından $m$ anına getiri, fiyat farkının başlangıç fiyatına oranıdır: $K(n,m)$ (F06 m1). Bkz. [[getiri]].
- Tek adımlık getiri $K(n)$ ile yazılır; fiyat her adımda $(1+K(n))$ ile çarpılır (F06 m2). Bkz. [[getiri]].
- Yüzde 10 artış ve ardından yüzde 10 düşüş toplam sıfır getiri vermez; sonuç eksi yüzde 1'dir (F06 m3).
- Çok adımlı getiri çarpanların çarpımıdır: $1+K(n,m)=(1+K(n+1))\cdots(1+K(m))$ (F06 m4). Bkz. [[getiri]].
- İspat tek satırdır: her kesrin paydası bir öncekinin payını götürür (F06 m5).
- Logaritmik getiri $k(n,m)=\ln\frac{S(m)}{S(n)}$ çarpımı toplama çevirir; köprü $1+K(n,m)=e^{k(n,m)}$ (F06 m6). Bkz. [[logaritmik-getiri]].
- Temettü yoksa logaritmik getiriler düz toplanır (F06 m7, F06 T). Bkz. [[logaritmik-getiri]].
- Temettü ödenirse paya eklenir (F06 m8).
- Tek adımlık getiriler bağımsızsa $1+E(K(n,m))$ çarpanlara ayrılır; $E(k(n,m))$ ise toplanır (F06 m9).

## Akış
1. Hissenin $n$ anından $m$ anına getirisi $K(n,m)$ tanımlanır; örnek fiyat dizisi 100, 110, 99 (F06 m1).
2. Tek adımlık getiri $K(n)$; fiyat her adımda $1+K$ ile çarpılır (F06 m2).
3. Sayısal örnek: $1{,}10\cdot0{,}90=0{,}99$, toplam getiri $-0{,}01$ (F06 m3).
4. Önerme: getiriler çarpılır (F06 m4).
5. İspat: ardışık fiyat oranları sadeleşir (F06 m5).
6. Logaritmik getiri tanımlanır, $1+K=e^{k}$ köprüsü verilir (F06 m6).
7. Logaritmik getiriler toplanır; türetme bloğu ve sayısal örnek (F06 m7, F06 T).
8. Temettü varsa $k(n)$ formülü değişir (F06 m8).
9. Bağımsızlık altında beklenen değerler (F06 m9).

## Formüller ve örnekler
Girdi: $S(0)=100$, $S(1)=110$, $S(2)=99$ (F06 m1).

**Getiri tanımı** (F06 m1):
$$K(n,m)=\frac{S(m)-S(n)}{S(n)}$$

**Tek adım** (F06 m2):
$$S(n)=S(n-1)\,(1+K(n))$$
İki adımın üstünde çarpanlar $\times1{,}10$ (yeşil) ve $\times0{,}90$ (kırmızı).

**Sayısal örnek** (F06 m3): $1{,}10\cdot0{,}90=0{,}99$, yani $K(0,2)=-0{,}01$. Fiyat 100'den 99'a iner; başlangıç noktasına dönülmez.

**Çarpım önermesi** (F06 m4):
$$1+K(n,m)=(1+K(n+1))(1+K(n+2))\cdots(1+K(m))$$

**İspat** (F06 m5):
$$\frac{S(n+1)}{S(n)}\cdot\frac{S(n+2)}{S(n+1)}\cdots\frac{S(m)}{S(m-1)}=\frac{S(m)}{S(n)}$$

**Logaritmik getiri** (F06 m6):
$$k(n,m)=\ln\frac{S(m)}{S(n)},\qquad 1+K(n,m)=e^{k(n,m)}$$

**Toplanabilirlik** (F06 m7), temettü yoksa:
$$k(n,m)=k(n+1)+k(n+2)+\cdots+k(m)$$
Sayısal: $\ln1{,}10+\ln0{,}90=\ln0{,}99$, yani $0{,}0953-0{,}1054=-0{,}0101$ (F06 m7).

**Temettü** (F06 m8):
$$k(n)=\ln\frac{S(n)+\mathrm{div}(n)}{S(n-1)}$$

**Beklenen değerler** (F06 m9), tek adımlık getiriler bağımsızsa:
$$1+E(K(n,m))=(1+E(K(n+1)))\cdots(1+E(K(m)))$$
$$E(k(n,m))=E(k(n+1))+\cdots+E(k(m))$$

### Nereden geliyor
Toplam oran, tek adımlık oranların çarpımıdır (F06 T):
$$k(n,m)=\ln\frac{S(m)}{S(n)}=\ln\Big(\frac{S(n+1)}{S(n)}\cdots\frac{S(m)}{S(m-1)}\Big)$$
Logaritma çarpımı toplamaya çevirir: $\ln(ab)=\ln a+\ln b$. Her terim bir adımın logaritmik getirisidir (F06 T):
$$=\ln\frac{S(n+1)}{S(n)}+\cdots+\ln\frac{S(m)}{S(m-1)}=k(n+1)+\cdots+k(m)$$

Denetim sayıları: 0,99; -0,01; 0,0953; -0,1054; -0,0101 (F06 m3, F06 m7).

## Tuzaklar
- Getiriler toplanmaz, çarpılır: $+10\%$ ve $-10\%$ toplamı sıfır göstermez, gerçek sonuç $-1\%$ (F06 m3, F06 m4).
- Düz toplama yalnız logaritmik getiride geçerlidir, ve temettü yoksa (F06 m7).
- Temettü ödenirse logaritmik getirinin payına eklenir (F06 m8).
- Getirinin beklenen değeri çarpanlara ayrılır, logaritmik getirinin beklenen değeri toplanır; ikisini karıştırma (F06 m9).

## Sonraki bölüme köprü
Adımlar art arda dizilince getiriler iki değerli olursa binom ağacı çıkar; bir sonraki bölümde bu yapı tanımlanır: [[07-binomial-tree-model]] (F07 m1).

## Kavramlar
[[getiri]] · [[logaritmik-getiri]] · [[beklenen-getiri-ve-risk]] · [[binom-agaci]]

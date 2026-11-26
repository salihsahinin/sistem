---
tip: kavram
terim_en: "martingale"
kaynak_bolumler: [F09, S1]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Martingale (martingale)

## Tanım
Ortalamada yerinde sayan, adil oyun gibi davranan süreçtir. Burada iskontolu fiyat $\tilde S(n)=\frac{S(n)}{(1+r)^n}$ risk-nötr olasılıkla bir martingale'dir: yarının ortalaması bugünün kendisidir (F09 m8, F09 m9).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $S(n)$ | hissenin $n$ anındaki fiyatı |
| $r$ | bir adımlık risksiz getiri |
| $\tilde S(n)$ | iskontolu fiyat: fiyatı $(1+r)^n$'ye bölerek paranın zaman değerini temizler (F09 m7) |
| $E_*(\cdot\mid S(n))$ | $S(n)$ bilindiğinde risk-nötr ortalama |
| $p_*$ | risk-nötr olasılık, diğer adı martingale olasılığı (F09 m9) |

## Çekirdek
Adım adım:
1. Önce ham fiyatın ortalaması: $E_*(S(n+1)\mid S(n))=S(n)(1+r)$. Ham fiyat ortalamada her adımda $(1+r)$ kat büyür (F09 m2). Bkz. [[kosullu-beklenen-deger]].
2. Büyümeyi temizlemek için $(1+r)^{n+1}$'e böl. Payda sabit sayıdır, beklentinin dışına çıkar (F09 T).
3. $\dfrac{S(n)(1+r)}{(1+r)^{n+1}}$ ifadesinde bir $(1+r)$ sadeleşir; geriye $\dfrac{S(n)}{(1+r)^n}=\tilde S(n)$ kalır (F09 T).
4. Sonuç: $E_*(\tilde S(n+1)\mid S(n))=\tilde S(n)$. İskontolu fiyat ortalamada ne kazanır ne kaybeder (F09 m8, F09 m9).
5. Bu, $p_*$'ın tanımından gelir: $p_*u+(1-p_*)d=r$ (F09 T).

## Kanonik örnek
$S(0)=100$, $u=0{,}4$, $d=-0{,}1$, $r=0{,}1$; ağaç 100; 140, 90; 196, 126, 81 (F09 m4). Düğüm 140'ın bir adım sonraki ortalaması 154 (F09 m5). İskontolu: $\frac{154}{1{,}1^2}=\frac{140}{1{,}1}=127{,}27$ (F09 m8).

## Tuzaklar
- Ham fiyat martingale değildir, iskontolu fiyat martingale'dir (F09 m2, F09 m8).
- Özellik risk-nötr $p_*$ ile geçerlidir, gerçek $p$ ile değil (F09 m1).

## Bağlantılar
- Önkoşul: [[kosullu-beklenen-deger]] · [[risk-notr-olasilik]] · [[risksiz-varlik]]
- Bunu kullanan: [[replikasyon]] [kaynak dışı: bağlantı önerisi]
- Geçtiği bölümler: [[09-martingale-property]] · [[s1-three-step-binomial-tree]]

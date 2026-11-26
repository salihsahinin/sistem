# Finansal matematik bilgi tabanı (index)

`MAT 471E` (finansal matematik) dersinin hafta 1-5 konuları ve dört çıkmış soru. Yazım kuralı [[sema]]; kütük `log.md`.

- Ders: `MAT 471E` Financial Mathematics; vize sınavı 2026-11-26 (Salih sınava girdi, aynı gün beyan).
- Salih'in çalıştığı kitap: Marek Capiński ve Tomasz Zastawniak, "Mathematics for Finance: An Introduction to Financial Engineering" (metni depoda yok; sayfalar kitaptan değil film senaryosundan özütlendi).
- Ham kaynak (atıf kaynağı): `jarvis/cc/film/finmat-v1/senaryo.md` ve `anlatim-v2.md` (film v2, 12 konu bölümü) · `jarvis/cc/film/finmat-cikmis/bolum_1.py` ... `bolum_4.py` (çıkmış soru filmi).
- Filmler: `jarvis/raporlar/2026-11/2026-11-26-finmat-film-v2.mp4` (18 dk, hafta 1-5 sıfırdan) · `jarvis/raporlar/2026-11/2026-11-26-finmat-cikmis-4-soru.mp4` (14 dk 17 sn, dört soru).
- Ders notları ve çıkmış sorular depo dışında: `C:\sistem\ders-veri\mat471e`.

## Durum (Salih beyanı, 2026-11-26)

Beyan: "bu kitaptan call opsiyonlara kadar çalıştım, kalanını yapılan videoları izleyerek çalıştım ... videolarda da martingale ve sonrasını anlamadım say."

| Kapsam | Sayfalar | durum |
|---|---|---|
| Kitaptan çalışılan kısım (call opsiyonlara kadar) | bölüm 01-04 ve kavramları | `kitap+video` |
| Call opsiyonu ve replikasyon | bölüm 05 ve kavramları | `video` (beyandaki "kadar" sözü bu bölümü içeriyor mu, açık değil `[?]`) |
| Getiri, binom ağacı, risk-nötr olasılık | bölüm 06-08, soru S1-S3 ve kavramları | `video` |
| Martingale ve sonrası | bölüm 09-12, soru S4, S1'in c şıkkı ve kavramları | `anlasilmadi-sayilir` |

**Sonraki öğretimin başlangıç noktası:** [[09-martingale-property]], önkoşulu [[kosullu-beklenen-deger]] ve [[risk-notr-olasilik]]. Sıra: 09 → 10 → 11 → 12.

Bu durum yalnız Salih'in beyanını kaydeder; ölçüm (soru, sınav sonucu) yapılmadı. Sınav sonucu ya da yeni beyan gelince tablo ve sayfalardaki `durum` alanı güncellenir.

## Bölümler (film v2, hafta 1-5)

| No | Sayfa | Konu | Hafta | durum |
|---|---|---|---|---|
| 1 | [[01-market-and-model-assumptions]] | Piyasa ve model varsayımları | 1 | kitap+video |
| 2 | [[02-one-step-binomial-model]] | Tek adımlı binom modeli | 1 | kitap+video |
| 3 | [[03-portfolio-return-and-risk]] | Portföy, getiri ve risk | 1 | kitap+video |
| 4 | [[04-forward-contracts]] | Forward sözleşmesi | 2 | kitap+video |
| 5 | [[05-call-option-and-replication]] | Alım opsiyonu ve replikasyon | 2 | video |
| 6 | [[06-return-and-log-return]] | Getiri ve logaritmik getiri | 2-3 | video |
| 7 | [[07-binomial-tree-model]] | Binom ağacı modeli | 3 | video |
| 8 | [[08-expected-price-and-risk-neutral-probability]] | Beklenen fiyat ve risk-nötr olasılık | 3 | video |
| 9 | [[09-martingale-property]] | Martingale özelliği | 4 | anlasilmadi-sayilir |
| 10 | [[10-random-walk]] | Sürekli zamana doğru: rastgele yürüyüş | 4 | anlasilmadi-sayilir |
| 11 | [[11-central-limit-theorem-and-wiener-process]] | Merkezi limit teoremi ve Wiener süreci | 5 | anlasilmadi-sayilir |
| 12 | [[12-stochastic-differential-equation]] | Stokastik diferansiyel denklem | 5 | anlasilmadi-sayilir |

## Çıkmış sorular (çıkmış soru filmi)

| No | Sayfa | Kaynak | durum |
|---|---|---|---|
| S1 | [[s1-three-step-binomial-tree]] | vize 2021 soru 4 + final 2021 varyantı | video (c şıkkı anlasilmadi-sayilir) |
| S2 | [[s2-no-arbitrage-d-r-u]] | sınıfın sınav tahmini; çıkmışlarda doğrudan yok | video |
| S3 | [[s3-scenario-tree-risk-neutral-and-arbitrage]] | vize 2021 soru 1 | video |
| S4 | [[s4-wiener-process-vs-random-walk]] | vize 2021 soru 2b + fark sorusu tahmini | anlasilmadi-sayilir |

Filme girmeyen çıkmış sorular: vize 2021 soru 2a (açığa satışla $\sigma_V = 0$ portföyü) ve soru 3 (baskın ve etkin portföy); final 2021 soruları; ödev 1-2.

## Kavramlar (kavram başına bir sayfa)

- Piyasa ve portföy: [[arbitraj]] · [[risksiz-varlik]] · [[riskli-varlik]] · [[portfoy]] · [[aciga-satis]] · [[beklenen-getiri-ve-risk]]
- Türevler: [[forward-sozlesmesi]] · [[alim-opsiyonu]] · [[replikasyon]]
- Getiri ve ağaç: [[getiri]] · [[logaritmik-getiri]] · [[binom-agaci]] · [[binom-dagilimi]]
- Risk-nötr dünya: [[risk-notr-olasilik]] · [[d-r-u-kosulu]] · [[kosullu-beklenen-deger]] · [[martingale]]
- Sürekli zaman: [[rastgele-yuruyus]] · [[merkezi-limit-teoremi]] · [[wiener-sureci]] · [[lognormal-dagilim]] · [[oynaklik]] · [[stokastik-diferansiyel-denklem]]

## Bilinen sınırlar

- Çözümler Jarvis'in çözümüdür; resmi cevap anahtarı yok. Ders notları el yazısı taramadan okundu.
- Ders notundaki bir sayı filmde düzeltildi: hafta 1 portföy riski notta 0,05, aynı girdilerle hesap 0,095 (bkz. [[03-portfolio-return-and-risk]]).
- Kitabın bölüm numaraları bu tabanda eşlenmedi; kitap metni eklenirse sayfalara kitap atıfı ikinci kaynak olarak girer.

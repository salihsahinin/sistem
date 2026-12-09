---
name: feedback-oneri-oncesi-karar-koku
description: "Bir işi/altyapıyı rafa kaldır, kapat ya da \"kullanılmıyor\" demeden önce onu doğuran Karar'ın gövdesi ve Salih'in o günkü gerekçesi okunur; ölçüm tam dökümden yapılır"
metadata:
  node_type: memory
  type: feedback
  originSessionId: fd31e159-2e4b-403e-ab25-74a1c79ed27b
  modified: 2026-12-09T00:28:08.155Z
---

Salih 2026-12-09: Jarvis 12 sistem-bakım işini "rafa kaldır" diye önerdi ve silver veritabanına "kullanılmıyor" dedi; ikisini de kararların kök sebebine bakmadan ve kesik bir kütükten (hareket-olay `girdi_ozet` alanı komutu kısaltır) saydığı rakamla yaptı. Salih: "neye göre ... bu kararı zamanında alırken ne diye konuşmuşuz bakıldı mı".

**Why:** Açık işlerin çoğu bir Karar'dan doğar; Karar gövdesinde Salih'in kendi cümlesi ve çoğu zaman daraltıcı bir ilke vardır (ör. Karar 118: "kullanılmayacak kodlara bakım maliyeti oluşturmaya gerek yok"). Kök sebep okunmadan yapılan öneri Salih'in kararını bağlamsız tersine çevirir. Kesik kütükten sayım yanlış rakam verir (ilk sayım 1 sorgu, tam dökümden 156).

**How to apply:** (1) Kapat/rafa kaldır/emekli et/kullanılmıyor önerisinden önce `grep -n "^\*\*Karar N (" kuyruk/senaryo-defteri*.md` ile bloğu oku, Salih'in gerekçe cümlesini öneride alıntıla. Alt-ajanlar defteri okuyamaz (İB-83 okuma kilidi); bu okumayı ana oturum yapar. (2) Kullanım sayımı `~/.claude/projects/**/*.jsonl` tam dökümlerinden yapılır, `veri/bronz/hareket-olay` özetinden değil; dökümler yalnız bu makinedeki oturumları kapsar (2026-08 ve 2026-09'un çoğu Mac'te, burada yok). (3) "Koştu" ile "kullanıldı" ayrı sayılır: ritüelin otomatik koşturduğu araç, çıktısı okunmadıkça kullanılmış sayılmaz. İlgili: [[feedback-plan-degil-icra-olcum-yok]]

---
name: project-is-basvuru-kaydi
description: "İş/staj başvuru kaydı CSV'si; aynı firmaya ikinci kez başvuru hazırlanmaz, her tur önce kayıt okunur"
metadata:
  node_type: memory
  type: project
  originSessionId: 7ef6c62b-2acf-46d2-a88e-bf13d3e90dee
  modified: 2026-12-08T23:47:49.355Z
---

Başvuru kaydı: `C:\sistem\sistem\jarvis\veri\is-basvuru\basvurular.csv` (sütunlar: basvuru_tarihi, firma, alan_adi, alici, rol, teknokent, kanal, durum). İlk tur 2026-12-09: 48 firma (İTÜ Arı Teknokent + 1773 İTÜ Teknopark), Gmail'de 08:00 planlı gönderim.

Salih beyanı 2026-12-09 (Teknokent oturumu üzerinden aktarıldı, doğrudan bu oturumda söylenmedi): "bundan sonra her gün iş başvuruları yapacağım, database'de dursun, bir kez başvurduğum yere bir kere daha başvurmayacağım".

**Why:** Aynı firmaya mükerrer başvuru gitmesin; başvurular günlük sürecek.

**How to apply:** Her yeni başvuru turundan önce CSV okunur; `alan_adi` sütununda bulunan firmaya yeni başvuru hazırlanmaz. Her yeni başvuru aynı dosyaya satır eklenir. Gönderim her zaman Salih'in açık onayıyla. Ayrıntı raporu: `jarvis/raporlar/2026-12/teknokent-firma-listesi-2026-12-08.md`. CSV kişisel veri içerir; depoya commit edilip edilmeyeceği Salih kararı (2026-12-09 itibarıyla commit edilmedi, .gitignore'da değil). İlgili: [[user-bitirme-tezi-matematik-muhendisligi]].

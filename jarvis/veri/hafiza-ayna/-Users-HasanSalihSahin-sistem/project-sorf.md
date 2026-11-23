---
name: project-sorf
description: "sorf ürünü (C:\\sistem\\sorf, GitHub salihsahinin/sorf): ana hedef gerçekçi world model demosu; modeller araç, hedef değil"
metadata:
  node_type: memory
  type: project
  originSessionId: 4c7939a1-478a-419d-abd0-8e8e989b52a5
  modified: 2026-11-21T02:38:28.593Z
---

sorf = Godot 4.7 sörf oyunu, İTÜ Ayazağa'da Vadi Yurtları → MED rotası, yerden 0-5 m. Depo `C:\sistem\sorf`, GitHub `salihsahinin/sorf` (açık; `main` korumalı, 1 onay). Eğitim ortamı `C:\tools\sorf-venv`.

**Ana hedef (Salih 2026-11-21):** modellerin bilgisini kullanarak daha iyi oyun demosu çıktısı. Ölçüt demonun kendisi; özellikle yeterince gerçekçi world model (kampüsün gerçek görüntüsü). Salih 11-21 itibarıyla bunu göremedi: binalar OpenStreetMap kutuları + yordamsal pencere.

**Yön değişikliği (Salih 2026-11-21, sonraki oturum):** evrenin gerçekçiliğini hedeflemek yerine evreni Minecraft'ta / sandbox oyunda / buna izin veren oyun motorunda "yaptırmak" denenecek ("bi de öyle bakalım"). Gerçek görsel veri (Mapillary, splatting) darboğazı bu yolda aranmaz. Hangi evren seçildiği grafta sorf demo hedef düğümünde; gerçekçi yol iptal edilmedi, beklemede.

**Why:** 11-21 oturumunda emek düşme modeli, SHAP, kümeleme betiklerine kaydı; bunlar görüntüyü gerçekçi yapmıyor. Salih: "önemli olan betiğin çalışması değil kalitesi", "asıl olay ... daha iyi oyun demosu çıktısı".

**How to apply:** her işte önce sor: bu, demonun görüntüsünü ya da oynanışını görünür biçimde iyileştiriyor mu. Gerçekçilik darboğazı gerçek görsel veri (Mapillary anahtarı Salih'te, ya da telefonla rota çekimi) → Gaussian Splatting sahne modeli → Godot'ta gösterim. Google Earth görüntüsü kullanılmaz. Uydurma veriyle sınama sonuç sayılmaz. Devam: `jarvis/kuyruk/devam-notu-2026-11-21-sorf.md`. İlgili: [[feedback-demo-ciktisini-her-iterasyonda-goster]], [[feedback-urun-once-ogretim-istekle]], [[feedback-urun-ayri-repo]].

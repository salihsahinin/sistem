---
name: feedback-demo-ciktisini-her-iterasyonda-goster
description: "Salih 11-21 (sorf): demo geliştirmede her iterasyonun çıktısı Salih'e gösterilir; arka planda sessiz iterasyon yok, hedef Salih'in demo hedefi"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4c7939a1-478a-419d-abd0-8e8e989b52a5
  modified: 2026-11-21T01:28:17.948Z
---

Demo/oyun geliştirirken her iterasyonun sonucu Salih'e gösterilir: oyun güncel sürümle önde açılır ve galeri/ekran görüntüsü SendUserFile ile gönderilir. Arka planda koşan, Salih'in görmediği iterasyon kabul değil. Geliştirme yönü Salih'in demo hedefine göre seçilir (sorf için: İTÜ'de zemin seviyesinde fotoğraf kalitesinde gezmek + sörf).

**Why:** Salih 2026-11-21: "benim demo hedefime göre geliştirmemiz lazım sürekli yani çıktıları devamlı bana göster demoları hani arkada açık değil". Altyapı işleri (RL kurulumu, PyTorch) görünür demo ilerlemesinin önüne geçmemeli.

**How to apply:** Her tur: değişiklik → test → galeri levhası SendUserFile (render) → oyunu yeniden başlat (eski pencereyi kapat) → tek cümle "bu turda ne değişti, sırada ne". Görünmeyen işi (eğitim, kurulum) demo turunun arasına sıkıştır, onun yerine koyma. İlgili: [[project-portal-parkur]].

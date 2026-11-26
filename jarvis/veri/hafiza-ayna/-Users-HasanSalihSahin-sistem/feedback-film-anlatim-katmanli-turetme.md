---
name: feedback-film-anlatim-katmanli-turetme
description: "Manim anlatım filmlerinde animasyon başına tek yoğun cümle reddedildi; hızlı akan, sadeden ayrıntıya giden kısa cümleler ve \"formül nereden geliyor\" türetme blokları istenir"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1b9d13f7-7838-46fe-825e-ca66e275a6f8
  modified: 2026-11-26T13:12:07.584Z
---

Salih 2026-11-26 (MAT 471E finansal matematik filmi v1 eleştirisi): "her bir animasyona düşen yazılı metin açıklaması çok compact olmuş; daha hızlı metin akışıyla, basitten gelerek detayla zenginleştirilmiş bir anlatım yapılabilir, aynı süre içerisinde". Ardından: "formüllerin nerden nasıl geldiğini anlattığın bir detay çeşidi ekle".

**Why:** v1'de her animasyona tek, yoğun bir alt-bant cümlesi düşüyordu (15 bölümde 123 cümle); izleyici sade fikri görmeden terim ve sayıyla karşılaşıyordu ve formüller ara adımsız geliyordu.

**How to apply:** Anlatım filmi (Manim, alt-bant cümleli) yazarken:
- Her animasyon için 2-4 kısa cümle: önce sade fikir, sonra terim (İngilizcesi parantezde), sonra ayrıntı ya da sayı. Cümle, sözünü ettiği nesne ekrana gelirken verilir.
- Her ana formül için ayrı bir "nereden geliyor?" türetme bloğu: ara adımlar satır satır (uygulama: `jarvis/cc/film/finmat-v1/stil.py` içindeki `Turetme` sınıfı, kural `isci-v2.md`, metin `anlatim-v2.md`).
- Türetme blokları süreyi uzatır (v2: 15,5 dk → 18 dk); süre şartı varsa bunu teslimde açıkça söyle ve seçenek sun. "Aynı süre" şartının türetme bloklarıyla nasıl dengeleneceğine Salih henüz karar vermedi (kütük iş #208).

İlgili: [[feedback-demo-ciktisini-her-iterasyonda-goster]], [[feedback-ders-tempo-tek-fikir]].

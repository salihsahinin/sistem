---
name: feedback-kisa-film-lavish-ders
description: "Ders biçimi (Salih 11-29) — parça başına ~20-40 sn Manim kısa klibi + Lavish sayfasında solda klip, sağda ek anlatım; sohbet Lavish panelinde, klipten klibe ilerlenir"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 31b8560c-e1a7-4804-b9e5-a8aebc55a9fc
  modified: 2026-11-29T20:48:25.654Z
---

Öğretimde uzun tek film yerine **parça başına kısa klip** (örnek ölçü: 20 saniye; ilk iki klip 28 ve 36 sn kabul gördü mü henüz bilinmiyor) + yazılı ek anlatım. Klip ekranında anlatım cümlesi bulunur (önceki konu anlatımı filmleri gibi, alt bant). Yüzey: **Lavish oturumu**; solda video, sağda klibin anlatmadığı ek açıklama, sohbet Lavish'in konuşma panelinde; her parça için aynı oturumda klipten klibe ilerlenir.

**Why:** Salih 2026-11-29, pekiştirmeli öğrenme dersinde: David Silver videolarında düzgün altyazı yok; yalnız metin anlatım yetmiyor, görsel anlatım da önemli; tek seferde uzun film üretimi takvime (bitirme tezi sunumu ~2027-01 ortası) uymuyor. Üç ardışık mesajla biçimi kendisi kurdu: metin + film harmanı → kısa klip + buradan ek anlatım → Lavish'te yan yana.

**How to apply:** Altyapı `jarvis/cc/film/rl-kisa/` (`stil.py` taban sınıf Kisa + alt bant, `sim.py` kol benzetimi, `isle.sh <no> <parça>`; Manim `C:\tools\manim-venv`, 720p). Sayfa `jarvis/.lavish/rl-ders.html`, klipler `jarvis/.lavish/rl-ders/`; yeni parça = yeni `<section class="parca">`. Klipte her sayı benzetimden gelir; elle yazılmış ajan "öğrenmiyor" diye açıkça söylenir. Animasyonda `always_redraw` nesnelerine `FadeIn` verme (boş grup zip hatası), `self.add` kullan. İlgili: [[feedback-film-anlatim-katmanli-turetme]], [[feedback-lineer-cebir-geometrik-yorum]], [[user-bitirme-tezi-matematik-muhendisligi]].

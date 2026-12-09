"""Lavish Editor'ün sohbet panelini (sağdaki "Conversation") sürüklenerek genişletilip daraltılabilir yapar.

Kurulu lavish-axi paketinin iki dosyasının sonuna işaretli bir blok ekler; tekrar koşmak güvenlidir
(eski blok silinip yenisi yazılır). Paket güncellenince yama kaybolur; bu betik yeniden koşulur.

  python lavish-yama.py            yamayı uygula
  python lavish-yama.py --geri     yamayı kaldır

Kullanım (tarayıcıda): panelin sol kenarındaki ince çubuğu sürükle; çift tıklama paneli daraltır / geri açar.
Genişlik tarayıcıda saklanır. Dar ekranda (860 px altı) Lavish'in kendi alt-sayfa düzeni geçerlidir, yama devre dışıdır.
"""
import pathlib
import re
import sys

DIZIN = pathlib.Path.home() / "AppData/Roaming/npm/node_modules/lavish-axi/dist"
BAS, SON = "/* rl-yama-bas */", "/* rl-yama-son */"

CSS = """
@media (min-width: 861px) {
  .panel { position: relative; }
  .rl-tutamac { position: absolute; left: -5px; top: 0; bottom: 0; width: 10px; cursor: col-resize; z-index: 30; }
  .rl-tutamac::after { content: ""; position: absolute; left: 4px; top: 0; bottom: 0; width: 2px; background: transparent; transition: background 120ms; }
  .rl-tutamac:hover::after, body.rl-surukle .rl-tutamac::after { background: var(--brass-500, #f4c95d); }
  body.rl-surukle { cursor: col-resize; user-select: none; }
  body.rl-surukle iframe { pointer-events: none; }
  body.rl-dar .panel > *:not(.rl-tutamac) { visibility: hidden; }
  body.rl-dar .rl-tutamac { left: 0; width: 100%; cursor: pointer; }
  body.rl-dar .rl-tutamac::after { left: 50%; background: var(--brass-500, #f4c95d); opacity: .6; }
}
"""

JS = """
(function () {
  var panel = document.getElementById("panel");
  if (!panel || panel.querySelector(".rl-tutamac")) return;
  var kok = document.documentElement, ANAHTAR = "rl-panel-w", DAR = 22, EN_AZ = 240;
  var tutamac = document.createElement("div");
  tutamac.className = "rl-tutamac";
  tutamac.title = "Sürükle: genişlet / daralt · çift tıkla: kapat / aç";
  panel.appendChild(tutamac);
  var sonEn = 360;
  function uygula(en) {
    var dar = en <= DAR;
    document.body.classList.toggle("rl-dar", dar);
    kok.style.setProperty("--panel-w", (dar ? DAR : en) + "px");
    if (!dar) sonEn = en;
    try { localStorage.setItem(ANAHTAR, String(dar ? 0 : en)); } catch (e) {}
  }
  function sinirla(en) {
    var ust = Math.max(EN_AZ, window.innerWidth - 320);
    if (en < 120) return 0;
    return Math.min(ust, Math.max(EN_AZ, Math.round(en)));
  }
  try {
    var kayit = localStorage.getItem(ANAHTAR);
    if (kayit !== null && window.innerWidth > 860) uygula(sinirla(Number(kayit)));
  } catch (e) {}
  var suruklendi = false;
  tutamac.addEventListener("pointerdown", function (e) {
    if (window.innerWidth <= 860) return;
    e.preventDefault();
    suruklendi = false;
    tutamac.setPointerCapture(e.pointerId);
    document.body.classList.add("rl-surukle");
    function hareket(ev) { suruklendi = true; uygula(sinirla(window.innerWidth - ev.clientX)); }
    function bitir(ev) {
      tutamac.releasePointerCapture(ev.pointerId);
      tutamac.removeEventListener("pointermove", hareket);
      tutamac.removeEventListener("pointerup", bitir);
      document.body.classList.remove("rl-surukle");
      if (!suruklendi && document.body.classList.contains("rl-dar")) uygula(sonEn);
    }
    tutamac.addEventListener("pointermove", hareket);
    tutamac.addEventListener("pointerup", bitir);
  });
  tutamac.addEventListener("dblclick", function () {
    uygula(document.body.classList.contains("rl-dar") ? sonEn : 0);
  });
})();
"""


def yaz(ad, blok, geri):
    yol = DIZIN / ad
    s = yol.read_text(encoding="utf-8")
    s = re.sub(r"\n?" + re.escape(BAS) + r".*?" + re.escape(SON) + r"\n?", "", s, flags=re.S)
    if not geri:
        s = s.rstrip("\n") + "\n" + BAS + blok + SON + "\n"
    yol.write_text(s, encoding="utf-8", newline="")
    print(ad, "yama kaldırıldı" if geri else "yamalandı")


if __name__ == "__main__":
    geri = "--geri" in sys.argv
    yaz("chrome.css", CSS, geri)
    yaz("chrome-client.js", JS, geri)

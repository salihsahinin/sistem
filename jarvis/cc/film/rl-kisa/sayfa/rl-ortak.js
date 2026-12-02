/* rl-ortak.js: pekiştirmeli öğrenme ders sayfalarının ortak eklentisi (2026-12-02).
   1) Klip büyütme: "Büyüt" (sayfa alanını kaplar) + "Yeni sekmede aç" (tarayıcının kendi tam ekranı).
   2) Sokratik tutor paneli: sağda açılır-kapanır, daralır-genişler ikinci sohbet.
      Kanal: yerel aktarıcı http://127.0.0.1:4391 (cc/film/rl-kisa/sokrates_sunucu.py).
      Ayrı bir tutor oturumu dinler ve cevaplar; Lavish kuyruğuna ve ana oturuma uğramaz.
   Kaynak kural: jarvis/cc/film/rl-kisa/sokrates-kural.md */
(function () {
  "use strict";

  var stil = document.createElement("style");
  stil.textContent = [
    ".rl-buyuk{position:fixed!important;inset:0;z-index:60;background:#000;display:flex;align-items:center;justify-content:center;padding:0}",
    ".rl-buyuk video{width:100%;height:100%;object-fit:contain;border-radius:0}",
    ".rl-kapat{position:fixed;top:.75rem;right:.75rem;z-index:61}",
    ".rl-vdugme{display:flex;gap:.5rem;flex-wrap:wrap}",
    "#sok-dil{position:fixed;right:0;top:40%;z-index:50;writing-mode:vertical-rl;border-radius:.5rem 0 0 .5rem;padding:.75rem .35rem;cursor:pointer}",
    "#sok-panel{position:fixed;top:0;right:0;bottom:0;z-index:50;display:none;flex-direction:column;background:var(--color-base-100);border-left:1px solid color-mix(in oklab,currentColor 20%,transparent);box-shadow:-6px 0 18px rgba(0,0,0,.25)}",
    "body.sok-acik #sok-panel{display:flex}",
    "body.sok-acik #sok-dil{display:none}",
    "body.sok-acik{padding-right:var(--sok-en)}",
    "#sok-liste{flex:1;overflow-y:auto;padding:.75rem;display:flex;flex-direction:column;gap:.6rem;min-height:0}",
    ".sok-m{padding:.5rem .7rem;border-radius:.6rem;line-height:1.55;font-size:.92rem;max-width:94%;overflow-wrap:anywhere}",
    ".sok-ben{align-self:flex-end;background:color-mix(in oklab,var(--color-primary) 22%,transparent)}",
    ".sok-tutor{align-self:flex-start;background:var(--color-base-200)}",
    ".sok-bekle{align-self:flex-start;opacity:.6;font-size:.85rem}",
    ".sok-m pre{font-size:.72rem;line-height:1.35;overflow-x:auto;margin:.35rem 0;white-space:pre}",
    ".sok-et{font-size:.68rem;opacity:.55;margin-bottom:.15rem}",
    "#sok-panel textarea{width:100%;min-height:4.5rem}"
  ].join("\n");
  document.head.appendChild(stil);

  /* ---------- 1) klip büyütme ---------- */
  var acikKutu = null, kapatDugme = null;
  function kucult() {
    if (!acikKutu) return;
    acikKutu.classList.remove("rl-buyuk");
    acikKutu = null;
    if (kapatDugme) { kapatDugme.remove(); kapatDugme = null; }
  }
  function buyut(kutu) {
    kucult();
    acikKutu = kutu;
    kutu.classList.add("rl-buyuk");
    kapatDugme = document.createElement("button");
    kapatDugme.className = "btn btn-sm rl-kapat";
    kapatDugme.textContent = "Küçült (Esc)";
    kapatDugme.onclick = kucult;
    document.body.appendChild(kapatDugme);
  }
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") kucult(); });

  Array.prototype.forEach.call(document.querySelectorAll("video"), function (v) {
    if (v.dataset.rlHazir) return;
    v.dataset.rlHazir = "1";
    var kutu = document.createElement("div");
    v.parentNode.insertBefore(kutu, v);
    kutu.appendChild(v);
    var satir = document.createElement("div");
    satir.className = "rl-vdugme";
    var b1 = document.createElement("button");
    b1.className = "btn btn-xs";
    b1.textContent = "Büyüt";
    b1.onclick = function () { buyut(kutu); };
    var b2 = document.createElement("button");
    b2.className = "btn btn-xs btn-ghost";
    b2.textContent = "Yeni sekmede aç (tam ekran)";
    b2.onclick = function () { window.open(v.currentSrc || v.src, "_blank"); };
    satir.appendChild(b1);
    satir.appendChild(b2);
    kutu.parentNode.insertBefore(satir, kutu.nextSibling);
  });

  /* ---------- 2) Sokratik tutor paneli ---------- */
  var enler = ["340px", "520px"], enSira = 0;
  var bekleyen = [];      // gönderildi, veri dosyasında henüz görünmedi
  var veri = { mesajlar: [] };
  var bekliyor = false, zamanlayici = null;

  var dil = document.createElement("button");
  dil.id = "sok-dil";
  dil.className = "btn btn-primary btn-sm";
  dil.textContent = "Sokratik tutor";
  document.body.appendChild(dil);

  var panel = document.createElement("aside");
  panel.id = "sok-panel";
  panel.innerHTML =
    '<div style="display:flex;align-items:center;gap:.4rem;padding:.6rem .75rem;border-bottom:1px solid color-mix(in oklab,currentColor 15%,transparent)">' +
      '<strong style="flex:1">Sokratik tutor</strong>' +
      '<button class="btn btn-xs" id="sok-en">Genişlet</button>' +
      '<button class="btn btn-xs" id="sok-kapat">Kapat</button>' +
    '</div>' +
    '<div style="padding:.5rem .75rem;font-size:.75rem;opacity:.7">Bu panel anlatmaz, sorar. İsteğe bağlıdır; kontrol sorusu ve asıl sohbet Lavish panelinde kalır. Parça: <span id="sok-parca"></span></div>' +
    '<div id="sok-liste"></div>' +
    '<div style="padding:.6rem .75rem;border-top:1px solid color-mix(in oklab,currentColor 15%,transparent);display:flex;flex-direction:column;gap:.45rem">' +
      '<div style="display:flex;gap:.3rem;flex-wrap:wrap">' +
        '<button class="btn btn-xs btn-outline" data-hazir="Bu parçayı sorgula.">Bu parçayı sorgula</button>' +
        '<button class="btn btn-xs btn-outline" data-hazir="ilerleme">İlerleme</button>' +
        '<button class="btn btn-xs btn-outline" data-hazir="söyle geç">Söyle geç</button>' +
        '<button class="btn btn-xs btn-outline" data-hazir="daha zor">Daha zor</button>' +
        '<button class="btn btn-xs btn-outline" data-hazir="daha kolay">Daha kolay</button>' +
      '</div>' +
      '<textarea class="textarea textarea-bordered" id="sok-yaz" placeholder="Cevabını yaz. Enter gönderir, Shift+Enter alt satıra geçer."></textarea>' +
      '<button class="btn btn-primary btn-sm" id="sok-gonder">Gönder</button>' +
    '</div>';
  document.body.appendChild(panel);

  function g(id) { return document.getElementById(id); }
  function parcaAdi() {
    var p = document.querySelector("section.parca.acik");
    return p ? (p.getAttribute("data-ad") || "") : "";
  }
  function kacis(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function bicim(s) {
    var parcalar = String(s).split("```"), cikti = "";
    for (var i = 0; i < parcalar.length; i++) {
      if (i % 2 === 1) { cikti += "<pre>" + kacis(parcalar[i].replace(/^\n/, "")) + "</pre>"; }
      else {
        cikti += kacis(parcalar[i]).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/\n/g, "<br>");
      }
    }
    return cikti;
  }
  function ciz() {
    var liste = g("sok-liste"), html = "";
    var hepsi = (veri.mesajlar || []).concat(bekleyen);
    if (!hepsi.length) {
      html = '<div class="sok-bekle">Henüz konuşma yok. "Bu parçayı sorgula" ile başla.</div>';
    }
    hepsi.forEach(function (m) {
      var ben = m.rol === "salih";
      html += '<div class="sok-m ' + (ben ? "sok-ben" : "sok-tutor") + '">' +
        '<div class="sok-et">' + (ben ? "sen" : "tutor") + (m.parca ? " · " + kacis(m.parca) : "") + "</div>" +
        bicim(m.metin) + "</div>";
    });
    if (bekliyor) html += '<div class="sok-bekle">tutor yazıyor…</div>';
    if (durumNotu) html += '<div class="sok-bekle">' + kacis(durumNotu) + '</div>';
    liste.innerHTML = html;
    liste.scrollTop = liste.scrollHeight;
    g("sok-parca").textContent = parcaAdi();
  }

  /* Kanal: yerel aktarıcı (sokrates_sunucu.py, 127.0.0.1:4391). Lavish kuyruğuna ve ana oturuma uğramaz. */
  var SUNUCU = "http://127.0.0.1:4391";
  var durumNotu = "";
  function al(v) {
    veri = v || { mesajlar: [] };
    var kimlikler = {};
    (veri.mesajlar || []).forEach(function (m) { if (m.kimlik) kimlikler[m.kimlik] = 1; });
    bekleyen = bekleyen.filter(function (m) { return !kimlikler[m.kimlik]; });
    var son = (veri.mesajlar || [])[(veri.mesajlar || []).length - 1];
    var eski = bekliyor;
    bekliyor = !!(bekleyen.length || (son && son.rol === "salih"));
    durumNotu = veri.tutor_bagli ? "" : "Tutor oturumu şu an dinlemiyor; mesajın kayıtta bekler.";
    ciz();
    if (eski !== bekliyor) nabiz();
  }
  function yukle() {
    fetch(SUNUCU + "/konusma", { cache: "no-store" })
      .then(function (r) { return r.json(); })
      .then(al)
      .catch(function () { durumNotu = "Tutor aktarıcısı kapalı (sokrates_sunucu.py)."; ciz(); });
  }
  function nabiz() {
    if (zamanlayici) clearInterval(zamanlayici);
    zamanlayici = setInterval(function () {
      if (document.body.classList.contains("sok-acik")) yukle();
    }, bekliyor ? 2000 : 10000);
  }

  function gonder(metin) {
    metin = String(metin || "").trim();
    if (!metin) return;
    var m = { rol: "salih", metin: metin, parca: parcaAdi(), kimlik: "s" + Date.now() };
    bekleyen.push(m);
    bekliyor = true;
    ciz();
    nabiz();
    fetch(SUNUCU + "/gonder", {
      method: "POST",
      headers: { "Content-Type": "text/plain" },
      body: JSON.stringify({ metin: m.metin, parca: m.parca, kimlik: m.kimlik })
    }).then(yukle).catch(function () {
      bekliyor = false;
      durumNotu = "Mesaj gönderilemedi: tutor aktarıcısı kapalı.";
      ciz();
    });
  }

  function ac(durum) {
    document.body.classList.toggle("sok-acik", durum);
    if (durum) { yukle(); ciz(); nabiz(); }
  }
  function enUygula() {
    document.body.style.setProperty("--sok-en", enler[enSira]);
    panel.style.width = enler[enSira];
    g("sok-en").textContent = enSira === 0 ? "Genişlet" : "Daralt";
  }
  enUygula();
  dil.onclick = function () { ac(true); };
  g("sok-kapat").onclick = function () { ac(false); };
  g("sok-en").onclick = function () { enSira = 1 - enSira; enUygula(); };
  g("sok-gonder").onclick = function () { var t = g("sok-yaz"); gonder(t.value); t.value = ""; };
  g("sok-yaz").addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); g("sok-gonder").click(); }
  });
  Array.prototype.forEach.call(panel.querySelectorAll("[data-hazir]"), function (b) {
    b.onclick = function () { gonder(b.getAttribute("data-hazir")); };
  });
  document.addEventListener("click", function () { setTimeout(function () { g("sok-parca").textContent = parcaAdi(); }, 50); });
})();

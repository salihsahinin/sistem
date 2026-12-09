/* rl-etkilesim-8.js: Sayfa 8 (eylem değeri Q, Q-öğrenme) için etkileşimli deneyler (2026-12-08).
   Benzetim sim.py ile aynı denklemleri kullanır (tek_adim, tek_odul, iz_kare, iz_ara, iz_degerlendir,
   iz_acgozlu, q_ogren). Rastgele sayı üreteci tarayıcıya özgüdür; bu yüzden öğrenme sayıları
   sim.py koşumundaki sayılarla birebir aynı çıkmaz, yakın çıkar. Sade benzetim, deneysel.
   Kartlar: d8a-kutu (8a), d8b-kutu (8b), d8c-kutu (8b devam). */
(function () {
  'use strict';
  var SUT = 16, SAT = 12, IE = 0.4, IW = 2.0, GAMA = 0.9, GURULTU = 1.5;
  var TORK = [-8, -4, 0, 4, 8];
  var SIRA = [2, 1, 3, 0, 4];                       // eşitlikte küçük mutlak tork önce (sim.py ile aynı sıra)
  var RENK = ['#dc2626', '#f9a8a8', '#9ca3af', '#86efac', '#16a34a'];
  var AD = ['−8', '−4', '0', '+4', '+8'];

  function tekAdim(e, w, m) {
    var h = 0.12 / 10;
    for (var k = 0; k < 10; k++) { w += (m - w) * h; e -= w * h; }
    return [e, w];
  }
  function odul(e) { return -Math.abs(e); }
  function kirp(v) { return Math.max(-8, Math.min(8, v)); }
  function dengeli(e, w) { return kirp(14 * e - 7 * w); }
  function merkez(i, j) { return [-IE + (i + 0.5) * 2 * IE / SUT, -IW + (j + 0.5) * 2 * IW / SAT]; }
  function kare(e, w) {
    var i = Math.floor((e + IE) / (2 * IE) * SUT), j = Math.floor((w + IW) / (2 * IW) * SAT);
    return [Math.max(0, Math.min(SUT - 1, i)), Math.max(0, Math.min(SAT - 1, j))];
  }
  function ara(v, e, w) {
    var x = (e + IE) / (2 * IE) * SUT - 0.5, y = (w + IW) / (2 * IW) * SAT - 0.5;
    x = Math.max(0, Math.min(SUT - 1, x)); y = Math.max(0, Math.min(SAT - 1, y));
    var i = Math.min(Math.floor(x), SUT - 2), j = Math.min(Math.floor(y), SAT - 2);
    var fx = x - i, fy = y - j;
    return (1 - fx) * (1 - fy) * v[i][j] + fx * (1 - fy) * v[i + 1][j] + (1 - fx) * fy * v[i][j + 1] + fx * fy * v[i + 1][j + 1];
  }
  function bosIzgara(d) {
    var v = [];
    for (var i = 0; i < SUT; i++) { v.push([]); for (var j = 0; j < SAT; j++) v[i].push(d); }
    return v;
  }
  /* Dengeli politikanın değer haritası: 40 süpürme (bolum_08.py ile aynı). */
  var V = (function () {
    var v = bosIzgara(0), g = bosIzgara(null), i, j, s;
    for (i = 0; i < SUT; i++) for (j = 0; j < SAT; j++) {
      var m = merkez(i, j), y = tekAdim(m[0], m[1], dengeli(m[0], m[1]));
      g[i][j] = [odul(y[0]), y[0], y[1]];
    }
    for (s = 0; s < 40; s++) {
      var yeni = bosIzgara(0);
      for (i = 0; i < SUT; i++) for (j = 0; j < SAT; j++) yeni[i][j] = g[i][j][0] + GAMA * ara(v, g[i][j][1], g[i][j][2]);
      v = yeni;
    }
    return v;
  })();
  /* Bir durumun modelle hesaplanan Q satırı: ilk tork, sonra dengeli politika. */
  function modelSatir(e, w) {
    return TORK.map(function (m) {
      var y = tekAdim(e, w, m), R = odul(y[0]), v2 = ara(V, y[0], y[1]);
      return { e2: y[0], w2: y[1], R: R, v2: v2, q: R + GAMA * v2 };
    });
  }
  function enIyi(satir) {
    var en = SIRA[0];
    for (var k = 0; k < 5; k++) { var a = SIRA[k]; if (satir[a] > satir[en] + 1e-12) en = a; }
    return en;
  }
  /* Modelle bulunan en iyi politika: her kare merkezinde modelSatir'in en büyüğü (sim.iz_acgozlu). */
  var MODEL_POL = (function () {
    var p = bosIzgara(0);
    for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) {
      var m = merkez(i, j);
      p[i][j] = enIyi(modelSatir(m[0], m[1]).map(function (x) { return x.q; }));
    }
    return p;
  })();

  function uretec(tohum) {                           // mulberry32
    var a = tohum >>> 0;
    function u() {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    }
    u.gauss = function () {
      var x = 0; while (x === 0) x = u();
      return Math.sqrt(-2 * Math.log(x)) * Math.cos(2 * Math.PI * u());
    };
    return u;
  }

  /* Tablolu Q-öğrenme (sim.q_ogren ile aynı adım sırası). */
  function Ogrenen(basQ, tohum) {
    var o = { q: [], n: [], r: uretec(tohum || 11), bolum: 0, adim: 0, kalan: 0, e: 0, w: 0 };
    for (var i = 0; i < SUT; i++) {
      o.q.push([]); o.n.push([]);
      for (var j = 0; j < SAT; j++) { o.q[i].push([basQ, basQ, basQ, basQ, basQ]); o.n[i].push([0, 0, 0, 0, 0]); }
    }
    o.yeniBolum = function () {
      o.e = -IE + 2 * IE * o.r(); o.w = -IW + 2 * IW * o.r(); o.kalan = 30; o.bolum++;
    };
    /* secim: null ise ε-açgözlü; sayı ise o tork (kullanıcının seçimi). Dönen: adımın dökümü. */
    o.at = function (alfa, eps, secim) {
      if (o.kalan <= 0) o.yeniBolum();
      var k = kare(o.e, o.w), satir = o.q[k[0]][k[1]], kesif = false, a;
      if (secim === null || secim === undefined) {
        kesif = o.r() < eps;
        a = kesif ? Math.floor(o.r() * 5) : enIyi(satir);
      } else { a = secim; }
      var y = tekAdim(o.e, o.w, TORK[a] + GURULTU * o.r.gauss());
      var R = odul(y[0]), k2 = kare(y[0], y[1]), satir2 = o.q[k2[0]][k2[1]];
      var maks = Math.max.apply(null, satir2), hedef = R + GAMA * maks, eski = satir[a], fark = hedef - eski;
      var d = { e: o.e, w: o.w, k: k, a: a, kesif: kesif, elle: !(secim === null || secim === undefined),
                e2: y[0], w2: y[1], k2: k2, R: R, once: satir.slice(), sonra2: satir2.slice(), maks: maks,
                hedef: hedef, eski: eski, fark: fark, yeni: eski + alfa * fark, alfa: alfa };
      satir[a] = d.yeni; o.n[k[0]][k[1]][a]++;
      o.e = y[0]; o.w = y[1]; o.kalan--; o.adim++;
      return d;
    };
    o.kos = function (alfa, eps, bolumSayisi) {
      for (var b = 0; b < bolumSayisi; b++) { o.yeniBolum(); for (var t = 0; t < 30; t++) o.at(alfa, eps, null); }
    };
    o.say = function () {
      var hucre = 0, tek = 0, ayni = 0;
      for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) {
        var c = 0; for (var a = 0; a < 5; a++) if (o.n[i][j][a] > 0) c++;
        hucre += c; if (c === 1) tek++;
        if (enIyi(o.q[i][j]) === MODEL_POL[i][j]) ayni++;
      }
      return { hucre: hucre, tek: tek, ayni: ayni };
    };
    o.getiri = function () {                         // başlangıç (0,30; 0), gürültüsüz 200 adım
      var e = 0.30, w = 0, g = 0, c = 1;
      for (var t = 0; t < 200; t++) {
        var k = kare(e, w), y = tekAdim(e, w, TORK[enIyi(o.q[k[0]][k[1]])]);
        e = y[0]; w = y[1]; g += c * odul(e); c *= GAMA;
      }
      return g;
    };
    return o;
  }
  function politikaGetiri(pol) {
    var e = 0.30, w = 0, g = 0, c = 1;
    for (var t = 0; t < 200; t++) { var y = tekAdim(e, w, pol(e, w)); e = y[0]; w = y[1]; g += c * odul(e); c *= GAMA; }
    return g;
  }
  var GETIRI_DENGELI = politikaGetiri(dengeli);
  var GETIRI_MODEL = politikaGetiri(function (e, w) { var k = kare(e, w); return TORK[MODEL_POL[k[0]][k[1]]]; });

  /* ---------- çizim yardımcıları ---------- */
  function tr(x, n) { return (x < 0 ? '−' : '') + Math.abs(x).toFixed(n === undefined ? 3 : n).replace('.', ','); }
  function el(id) { return document.getElementById(id); }
  function Duzlem(tuval, kenar) {
    var c = tuval.getContext('2d'), W = tuval.width, H = tuval.height, k = kenar || { s: 44, u: 10, a: 30, g: 10 };
    var gw = W - k.s - k.g, gh = H - k.u - k.a;
    var d = { c: c, W: W, H: H };
    d.x = function (e) { return k.s + (e + IE) / (2 * IE) * gw; };
    d.y = function (w) { return k.u + (IW - w) / (2 * IW) * gh; };
    d.ters = function (px, py) {
      return [Math.max(-IE, Math.min(IE, (px - k.s) / gw * 2 * IE - IE)), Math.max(-IW, Math.min(IW, IW - (py - k.u) / gh * 2 * IW))];
    };
    d.kareKutu = function (i, j) { return [k.s + i * gw / SUT, k.u + (SAT - 1 - j) * gh / SAT, gw / SUT, gh / SAT]; };
    d.zemin = function (renk) {
      c.clearRect(0, 0, W, H);
      c.strokeStyle = renk; c.fillStyle = renk; c.lineWidth = 1; c.globalAlpha = 0.18;
      for (var i = 0; i <= SUT; i++) { c.beginPath(); c.moveTo(k.s + i * gw / SUT, k.u); c.lineTo(k.s + i * gw / SUT, k.u + gh); c.stroke(); }
      for (var j = 0; j <= SAT; j++) { c.beginPath(); c.moveTo(k.s, k.u + j * gh / SAT); c.lineTo(k.s + gw, k.u + j * gh / SAT); c.stroke(); }
      c.globalAlpha = 0.75; c.font = '12px sans-serif'; c.textAlign = 'center';
      c.fillText('hata −0,4', k.s + 26, H - 10); c.fillText('hata 0 (hedef)', d.x(0), H - 10); c.fillText('hata +0,4', k.s + gw - 26, H - 10);
      c.textAlign = 'left'; c.fillText('hız +2', 2, k.u + 12); c.fillText('hız 0', 2, d.y(0) + 4); c.fillText('hız −2', 2, k.u + gh - 2);
      c.globalAlpha = 0.5; c.setLineDash([4, 4]);
      c.beginPath(); c.moveTo(d.x(0), k.u); c.lineTo(d.x(0), k.u + gh); c.stroke();
      c.beginPath(); c.moveTo(k.s, d.y(0)); c.lineTo(k.s + gw, d.y(0)); c.stroke();
      c.setLineDash([]); c.globalAlpha = 1;
    };
    d.nokta = function (e, w, renk, r) { c.fillStyle = renk; c.beginPath(); c.arc(d.x(e), d.y(w), r || 6, 0, 7); c.fill(); };
    d.ok = function (e, w, e2, w2, renk, kalin) {
      var x1 = d.x(e), y1 = d.y(w), x2 = d.x(Math.max(-IE, Math.min(IE, e2))), y2 = d.y(Math.max(-IW, Math.min(IW, w2)));
      var aci = Math.atan2(y2 - y1, x2 - x1);
      c.strokeStyle = renk; c.fillStyle = renk; c.lineWidth = kalin || 2.5;
      c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke();
      c.beginPath(); c.moveTo(x2, y2); c.lineTo(x2 - 9 * Math.cos(aci - 0.4), y2 - 9 * Math.sin(aci - 0.4));
      c.lineTo(x2 - 9 * Math.cos(aci + 0.4), y2 - 9 * Math.sin(aci + 0.4)); c.closePath(); c.fill();
    };
    d.cerceve = function (i, j, renk, kalin) { var b = d.kareKutu(i, j); c.strokeStyle = renk; c.lineWidth = kalin || 3; c.strokeRect(b[0], b[1], b[2], b[3]); };
    d.doldur = function (i, j, renk, alfa) { var b = d.kareKutu(i, j); c.globalAlpha = alfa === undefined ? 1 : alfa; c.fillStyle = renk; c.fillRect(b[0] + 0.5, b[1] + 0.5, b[2] - 1, b[3] - 1); c.globalAlpha = 1; };
    return d;
  }
  function tiklama(tuval, d, geri) {
    function ol(ev) {
      var r = tuval.getBoundingClientRect(), p = ev.touches ? ev.touches[0] : ev;
      var s = d.ters((p.clientX - r.left) * tuval.width / r.width, (p.clientY - r.top) * tuval.height / r.height);
      geri(s[0], s[1]);
    }
    var bas = false;
    tuval.addEventListener('mousedown', function (ev) { bas = true; ol(ev); });
    tuval.addEventListener('mousemove', function (ev) { if (bas) ol(ev); });
    window.addEventListener('mouseup', function () { bas = false; });
    tuval.addEventListener('touchstart', function (ev) { ol(ev); ev.preventDefault(); }, { passive: false });
    tuval.addEventListener('touchmove', function (ev) { ol(ev); ev.preventDefault(); }, { passive: false });
  }
  function yaziRengi(kutu) { return getComputedStyle(kutu).color || '#888'; }
  /* Beş hücrelik satır (HTML). ozel: {yesil: a, mavi: a, turuncu: a} çerçeveleri; tikla: hücre tıklaması. */
  function satirHtml(sayilar, ozel, tiklanir, onek, alt) {
    var h = '<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px">';
    for (var a = 0; a < 5; a++) {
      var cer = 'border:2px solid color-mix(in oklab, currentColor 25%, transparent)';
      if (ozel && ozel.mavi === a) cer = 'border:3px solid #0ea5e9';
      if (ozel && ozel.yesil === a) cer = 'border:3px solid #16a34a';
      if (ozel && ozel.turuncu === a) cer = 'border:3px solid #f97316';
      h += '<div ' + (tiklanir ? 'data-tork="' + a + '" id="' + onek + '-h' + a + '" role="button" tabindex="0" ' : '') +
        'style="' + cer + ';border-radius:.4rem;padding:.25rem;text-align:center;' + (tiklanir ? 'cursor:pointer;' : '') + '">' +
        '<div style="font-size:.7rem;color:' + RENK[a] + ';font-weight:700">tork ' + AD[a] + '</div>' +
        '<div style="font-weight:700;font-variant-numeric:tabular-nums">' + tr(sayilar[a]) + '</div>' +
        (alt ? '<div style="font-size:.65rem;opacity:.65">' + alt[a] + '</div>' : '') + '</div>';
    }
    return h + '</div>';
  }

  /* ================= Deney 8a: durumu seç, Q satırını oku ================= */
  (function () {
    var kutu = el('d8a-kutu'); if (!kutu) return;
    var tuval = el('d8a-tuval'), d = Duzlem(tuval), e = 0.275, w = 0.17;
    function ciz() {
      var renk = yaziRengi(kutu), st = modelSatir(e, w), q = st.map(function (x) { return x.q; }), en = enIyi(q), k = kare(e, w);
      var goster = el('d8a-model').checked;
      d.zemin(renk); d.cerceve(k[0], k[1], '#f97316', 2);
      if (goster) for (var a = 0; a < 5; a++) { d.ok(e, w, st[a].e2, st[a].w2, RENK[a], a === en ? 4 : 2); }
      d.nokta(e, w, '#f97316', 7);
      el('d8a-durum').innerHTML = 'Seçilen durum s: hata <b>' + tr(e) + '</b>, hız <b>' + tr(w, 2) + '</b>. Kare (' + k[0] + ', ' + k[1] + ').';
      var c = el('d8a-cubuk').getContext('2d'), W = 560, H = 150;
      c.clearRect(0, 0, W, H); c.font = '12px sans-serif'; c.textAlign = 'center';
      var taban = Math.min(-2, Math.min.apply(null, q) - 0.2);
      for (a = 0; a < 5; a++) {
        var boy = (q[a] - taban) / (0 - taban) * 105, x = 30 + a * 106;
        c.fillStyle = RENK[a]; c.globalAlpha = a === en ? 1 : 0.55; c.fillRect(x, 125 - boy, 76, boy); c.globalAlpha = 1;
        if (a === en) { c.strokeStyle = '#f97316'; c.lineWidth = 3; c.strokeRect(x - 2, 125 - boy - 2, 80, boy + 4); }
        c.fillStyle = renk; c.fillText('Q = ' + tr(q[a], 2), x + 38, 125 - boy - 6); c.fillText('tork ' + AD[a], x + 38, 142);
      }
      var h = '<table class="table table-xs"><thead><tr><th>Tork</th>' + (goster ? '<th>Yeni durum s′ (hata; hız)</th><th>Ödül R</th><th>V(s′)</th>' : '') + '<th>Q(s, a)</th></tr></thead><tbody>';
      for (a = 0; a < 5; a++) {
        h += '<tr' + (a === en ? ' style="font-weight:700;color:#f97316"' : '') + '><td>' + AD[a] + '</td>' +
          (goster ? '<td>(' + tr(st[a].e2) + '; ' + tr(st[a].w2, 2) + ')</td><td>' + tr(st[a].R) + '</td><td>' + tr(st[a].v2) + '</td>' : '') +
          '<td>' + tr(q[a], 2) + '</td></tr>';
      }
      el('d8a-tablo').innerHTML = h + '</tbody></table>';
      el('d8a-sonuc').innerHTML = 'En büyük Q sayısı <b>' + tr(q[en], 2) + '</b>. Bu sayı <b>' + AD[en] + '</b> torkuna aittir. Kol bu durumda ' + AD[en] + ' torkunu seçer.' +
        (goster ? '' : ' Model okları kapalıdır. Kol kararı yine verebildi, çünkü karar için yalnız Q satırı gerekir.');
    }
    tiklama(tuval, d, function (x, y) { e = x; w = y; ciz(); });
    el('d8a-model').addEventListener('change', ciz);
    el('d8a-ornek').addEventListener('click', function () { e = 0.275; w = 0.17; ciz(); });
    ciz();
  })();

  /* ================= Deney 8b: güncellemeyi adım adım kendin yap ================= */
  (function () {
    var kutu = el('d8b-kutu'); if (!kutu) return;
    var tuval = el('d8b-tuval'), d = Duzlem(tuval), o, son = null;
    function alfa() { return +el('d8b-alfa').value; }
    function eps() { return +el('d8b-eps').value; }
    function sifirla() { o = Ogrenen(0, 11); o.yeniBolum(); son = null; ciz(); }
    function ciz() {
      var renk = yaziRengi(kutu), k = kare(o.e, o.w);
      el('d8b-alfa-yazi').textContent = tr(alfa(), 2); el('d8b-eps-yazi').textContent = tr(eps(), 2);
      d.zemin(renk);
      if (son) {
        d.cerceve(son.k[0], son.k[1], '#f97316', 2); d.cerceve(son.k2[0], son.k2[1], '#0ea5e9', 2);
        d.ok(son.e, son.w, son.e2, son.w2, RENK[son.a], 3); d.nokta(son.e, son.w, '#f97316', 5);
      } else { d.cerceve(k[0], k[1], '#f97316', 2); }
      d.nokta(o.e, o.w, son ? '#0ea5e9' : '#f97316', 7);
      var s = o.say();
      el('d8b-sayac').innerHTML = 'Bölüm <b>' + o.bolum + '</b> · bu bölümde kalan adım <b>' + o.kalan + '</b> · toplam adım <b>' + o.adim + '</b> · denenen hücre <b>' + s.hucre + ' / 960</b> · modelle bulunan en iyi politikayla aynı torku seçen kare <b>' + s.ayni + ' / 192</b>';
      var h = '';
      if (son) {
        var en2 = son.sonra2.indexOf(son.maks);
        h += '<p><b>Son adımın dökümü</b></p>';
        h += '<p>1. Kol (' + son.k[0] + ', ' + son.k[1] + ') karesindeydi. Güncellemeden önceki satır:</p>' + satirHtml(son.once, { yesil: son.a });
        h += '<p>2. ' + (son.elle ? 'Torku sen seçtin: <b>' + AD[son.a] + '</b>.' : (son.kesif ? 'Zar <b>keşif</b> sonucunu verdi. Kol rastgele bir tork seçti: <b>' + AD[son.a] + '</b>.' : 'Zar <b>sömürü</b> sonucunu verdi. Kol satırdaki en büyük sayının torkunu seçti: <b>' + AD[son.a] + '</b>.')) + '</p>';
        h += '<p>3. Kol (' + son.k2[0] + ', ' + son.k2[1] + ') karesine vardı. Ödül <b>R = ' + tr(son.R) + '</b>. Yeni karenin satırı:</p>' + satirHtml(son.sonra2, { mavi: en2 });
        h += '<p>4. Hedef = R + γ × yeni satırın en büyüğü = ' + tr(son.R) + ' + 0,9 × (' + tr(son.maks) + ') = <b>' + tr(son.hedef) + '</b></p>';
        h += '<p>5. Fark = hedef − eski tahmin = ' + tr(son.hedef) + ' − (' + tr(son.eski) + ') = <b>' + tr(son.fark) + '</b></p>';
        h += '<p>6. Yeni Q = eski tahmin + α × fark = ' + tr(son.eski) + ' + ' + tr(son.alfa, 2) + ' × (' + tr(son.fark) + ') = <b style="color:#f97316">' + tr(son.yeni) + '</b></p>';
        h += '<p style="opacity:.75">Tablo yalnız ' + AD[son.a] + ' torkunun hücresini değiştirdi.</p><hr style="opacity:.2">';
      }
      h += '<p><b>Kolun şimdi bulunduğu kare: (' + k[0] + ', ' + k[1] + ').</b> Satırın altındaki sayı, kolun o torku bu karede kaç kez denediğini gösterir. Bir hücreye tıklarsan kol o torku uygular.</p>' +
        satirHtml(o.q[k[0]][k[1]], { turuncu: enIyi(o.q[k[0]][k[1]]) }, true, 'd8b', o.n[k[0]][k[1]].map(function (n) { return n + ' kez'; }));
      el('d8b-dokum').innerHTML = h;
      for (var a = 0; a < 5; a++) (function (a) {
        var hc = el('d8b-h' + a); if (hc) hc.addEventListener('click', function () { son = o.at(alfa(), eps(), a); ciz(); });
      })(a);
    }
    el('d8b-bir').addEventListener('click', function () { son = o.at(alfa(), eps(), null); ciz(); });
    el('d8b-bolum').addEventListener('click', function () { for (var t = 0; t < 30; t++) son = o.at(alfa(), eps(), null); ciz(); });
    el('d8b-bin').addEventListener('click', function () { o.kos(alfa(), eps(), 1000); o.yeniBolum(); son = null; ciz(); });
    el('d8b-sifir').addEventListener('click', sifirla);
    el('d8b-alfa').addEventListener('input', ciz); el('d8b-eps').addEventListener('input', ciz);
    sifirla();
  })();

  /* ================= Deney 8c: keşif ve başlangıç değeri ================= */
  (function () {
    var kutu = el('d8c-kutu'); if (!kutu) return;
    var tDen = el('d8c-denenen'), tPol = el('d8c-politika'), kn = { s: 6, u: 6, a: 6, g: 6 };
    var dD = Duzlem(tDen, kn), dP = Duzlem(tPol, kn), o = null, kosuyor = false, secili = [13, 6], HEDEF = 20000;
    function eps() { return +el('d8c-eps').value; }
    function bas() { return +el('d8c-bas').value; }
    function ciz() {
      var renk = yaziRengi(kutu), i, j, a;
      el('d8c-eps-yazi').textContent = tr(eps(), 2); el('d8c-bas-yazi').textContent = tr(bas(), 1);
      dD.c.clearRect(0, 0, dD.W, dD.H); dP.c.clearRect(0, 0, dP.W, dP.H);
      for (i = 0; i < SUT; i++) for (j = 0; j < SAT; j++) {
        var c = 0; for (a = 0; a < 5; a++) if (o.n[i][j][a] > 0) c++;
        dD.doldur(i, j, c === 0 ? '#6b7280' : '#eab308', c === 0 ? 0.15 : 0.15 + 0.17 * c);
        var b = dD.kareKutu(i, j); dD.c.fillStyle = renk; dD.c.font = '11px sans-serif'; dD.c.textAlign = 'center';
        dD.c.fillText(String(c), b[0] + b[2] / 2, b[1] + b[3] / 2 + 4);
        var p = enIyi(o.q[i][j]);
        dP.doldur(i, j, RENK[p], 0.85);
        if (p !== MODEL_POL[i][j]) { var b2 = dP.kareKutu(i, j); dP.c.fillStyle = '#111'; dP.c.beginPath(); dP.c.arc(b2[0] + b2[2] / 2, b2[1] + b2[3] / 2, 3.2, 0, 7); dP.c.fill(); }
      }
      dD.cerceve(secili[0], secili[1], '#f97316', 3); dP.cerceve(secili[0], secili[1], '#f97316', 3);
      var s = o.say(), g = o.getiri();
      el('d8c-sonuc').innerHTML =
        '<tr><td>Tamamlanan bölüm</td><td><b>' + o.bolum + ' / ' + HEDEF + '</b></td></tr>' +
        '<tr><td>Kolun en az bir kez denediği hücre</td><td><b>' + s.hucre + ' / 960</b></td></tr>' +
        '<tr><td>Kolun yalnız tek bir tork denediği kare</td><td><b>' + s.tek + ' / 192</b></td></tr>' +
        '<tr><td>Modelle bulunan en iyi politikayla aynı torku seçen kare</td><td><b>' + s.ayni + ' / 192</b></td></tr>' +
        '<tr><td>Öğrenilen politikanın getirisi (başlangıç: hata 0,30 ve hız 0)</td><td><b>' + tr(g, 2) + '</b></td></tr>' +
        '<tr style="opacity:.7"><td>Karşılaştırma: dengeli politikanın getirisi</td><td>' + tr(GETIRI_DENGELI, 2) + '</td></tr>' +
        '<tr style="opacity:.7"><td>Karşılaştırma: modelle bulunan en iyi politikanın getirisi</td><td>' + tr(GETIRI_MODEL, 2) + '</td></tr>';
      el('d8c-satir').innerHTML = '<p><b>Seçili kare (' + secili[0] + ', ' + secili[1] + ') satırı.</b> Turuncu çerçeve, öğrenilen en büyük sayıyı gösterir. Modelle bulunan en iyi politika bu karede <b>' + AD[MODEL_POL[secili[0]][secili[1]]] + '</b> torkunu seçer.</p>' +
        satirHtml(o.q[secili[0]][secili[1]], { turuncu: enIyi(o.q[secili[0]][secili[1]]) }, false, '', o.n[secili[0]][secili[1]].map(function (n) { return n + ' kez'; }));
      el('d8c-basla').textContent = kosuyor ? 'Durdur' : (o.bolum >= HEDEF ? 'Bitti' : (o.bolum > 0 ? 'Sürdür' : 'Öğrenmeyi başlat'));
      el('d8c-basla').disabled = !kosuyor && o.bolum >= HEDEF;
    }
    function sifirla() { kosuyor = false; o = Ogrenen(bas(), 11); ciz(); }
    function tur() {
      if (!kosuyor) return;
      var hiz = Math.max(5, Math.min(400, Math.floor(o.bolum / 8) + 5));
      o.kos(0.1, eps(), Math.min(hiz, HEDEF - o.bolum));
      if (o.bolum >= HEDEF) kosuyor = false;
      ciz();
      if (kosuyor) requestAnimationFrame(tur);
    }
    el('d8c-basla').addEventListener('click', function () { kosuyor = !kosuyor; ciz(); if (kosuyor) requestAnimationFrame(tur); });
    el('d8c-sifir').addEventListener('click', sifirla);
    el('d8c-bas').addEventListener('input', sifirla);
    el('d8c-eps').addEventListener('input', function () { ciz(); });
    [['d8c-o1', 0, 0], ['d8c-o2', -5, 0], ['d8c-o3', -5, 0.1], ['d8c-o4', 0, 0.1]].forEach(function (x) {
      el(x[0]).addEventListener('click', function () { el('d8c-bas').value = x[1]; el('d8c-eps').value = x[2]; sifirla(); kosuyor = true; ciz(); requestAnimationFrame(tur); });
    });
    function sec(tuval, d) {
      tuval.addEventListener('click', function (ev) {
        var r = tuval.getBoundingClientRect(), s = d.ters((ev.clientX - r.left) * tuval.width / r.width, (ev.clientY - r.top) * tuval.height / r.height);
        secili = kare(s[0], s[1]); ciz();
      });
    }
    sec(tDen, dD); sec(tPol, dP);
    sifirla();
  })();

  window.rlDeney8 = { V: V, MODEL_POL: MODEL_POL, modelSatir: modelSatir, Ogrenen: Ogrenen, GETIRI_DENGELI: GETIRI_DENGELI, GETIRI_MODEL: GETIRI_MODEL };
})();

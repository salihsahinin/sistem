/* rl-etkilesim-9.js: Sayfa 9 (fonksiyon yaklaşımı, doğrusal yaklaşım, yarı gradyan zamansal fark) için
   etkileşimli deneyler (2026-12-08).
   Benzetim sim.py ile aynı denklemleri kullanır (tek_adim, tek_odul, iz_kare, iz_ara, iz_degerlendir,
   tumsek_merkez, tumsek_ozellik, lin_td, td_degerlendir, lin_izgara, ort_mutlak_fark). Rastgele sayı
   üreteci tarayıcıya özgüdür; bu yüzden öğrenme sayıları sim.py koşumundaki sayılarla birebir aynı
   çıkmaz, yakın çıkar. Sade benzetim, deneysel.
   Kartlar: d9a-kutu (9a), d9b-kutu (9b), d9c-kutu (9b devam). */
(function () {
  'use strict';
  var SUT = 16, SAT = 12, IE = 0.4, IW = 2.0, GAMA = 0.9, GURULTU = 1.5, ALFA = 0.1, ESIK = 0.1;
  var KOK = typeof window !== 'undefined' ? window : globalThis;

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
  /* Doğru değer yüzeyi: dengeli politikanın modelden hesaplanan değeri, 40 süpürme (bolum_09.py ile aynı). */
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
  var VMIN = (function () { var m = 0; for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) m = Math.min(m, V[i][j]); return m; })();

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

  /* Tümsek özellikleri (sim.tumsek_merkez + sim.tumsek_ozellik). kat: genişlik = kat × komşu merkez aralığı.
     Tek merkezli eksende tümsek o eksen boyunca sabittir. Numara k = nW × (açı sırası) + (hız sırası). */
  function ozellik(nE, nW, kat) {
    var es = [], ws = [], i, j, mer = [];
    if (nE > 1) for (i = 0; i < nE; i++) es.push(-IE + i * 2 * IE / (nE - 1)); else es = [0];
    if (nW > 1) for (j = 0; j < nW; j++) ws.push(-IW + j * 2 * IW / (nW - 1)); else ws = [0];
    var se = nE > 1 ? 2 * IE / (nE - 1) * kat : null, sw = nW > 1 ? 2 * IW / (nW - 1) * kat : null;
    for (i = 0; i < es.length; i++) for (j = 0; j < ws.length; j++) mer.push([es[i], ws[j]]);
    var K = mer.length;
    function phi(e, w) {
      var f = new Array(K);
      for (var k = 0; k < K; k++) {
        var u = se === null ? 0 : (e - mer[k][0]) * (e - mer[k][0]) / (2 * se * se);
        var v = sw === null ? 0 : (w - mer[k][1]) * (w - mer[k][1]) / (2 * sw * sw);
        f[k] = Math.exp(-(u + v));
      }
      return f;
    }
    var hucre = [];
    for (i = 0; i < SUT; i++) for (j = 0; j < SAT; j++) { var m = merkez(i, j); hucre.push(phi(m[0], m[1])); }
    return { mer: mer, se: se, sw: sw, K: K, phi: phi, hucre: hucre, nE: nE, nW: nW, kat: kat };
  }
  function ic(a, f) { var s = 0; for (var k = 0; k < a.length; k++) s += a[k] * f[k]; return s; }
  /* Fonksiyonun kare merkezlerindeki değerleri (sim.lin_izgara). */
  function linIzgara(oz, a) {
    var v = bosIzgara(0);
    for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) v[i][j] = ic(a, oz.hucre[i * SAT + j]);
    return v;
  }
  function ortFark(v) {
    var s = 0;
    for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) s += Math.abs(v[i][j] - V[i][j]);
    return s / (SUT * SAT);
  }
  /* En küçük kareler uyumu: bu özelliklerle doğru değer yüzeyine en yakın ağırlıklar (normal denklemler). */
  function enKucukKare(oz) {
    var K = oz.K, A = [], b = [], i, j, k, n;
    for (i = 0; i < K; i++) { A.push(new Array(K).fill(0)); b.push(0); }
    for (n = 0; n < SUT * SAT; n++) {
      var f = oz.hucre[n], y = V[Math.floor(n / SAT)][n % SAT];
      for (i = 0; i < K; i++) { b[i] += f[i] * y; for (j = 0; j < K; j++) A[i][j] += f[i] * f[j]; }
    }
    for (i = 0; i < K; i++) A[i][i] += 1e-8;
    for (i = 0; i < K; i++) {
      var p = i;
      for (k = i + 1; k < K; k++) if (Math.abs(A[k][i]) > Math.abs(A[p][i])) p = k;
      var t = A[i]; A[i] = A[p]; A[p] = t; var tb = b[i]; b[i] = b[p]; b[p] = tb;
      for (k = i + 1; k < K; k++) {
        var c = A[k][i] / A[i][i];
        if (c === 0) continue;
        for (j = i; j < K; j++) A[k][j] -= c * A[i][j];
        b[k] -= c * b[i];
      }
    }
    var a = new Array(K).fill(0);
    for (i = K - 1; i >= 0; i--) { var s = b[i]; for (j = i + 1; j < K; j++) s -= A[i][j] * a[j]; a[i] = s / A[i][i]; }
    return { a: a, fark: ortFark(linIzgara(oz, a)) };
  }
  /* Tek güncellemenin izi: s durumundaki bir güncelleme kare c'nin değerini φ(s)·φ(c) / φ(s)·φ(s) oranında değiştirir. */
  function ayakIzi(oz, e, w) {
    var f = oz.phi(e, w), kss = ic(f, f), oran = bosIzgara(0), say = 0;
    for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) {
      oran[i][j] = ic(f, oz.hucre[i * SAT + j]) / kss;
      if (Math.abs(oran[i][j]) >= ESIK) say++;
    }
    return { oran: oran, say: say };
  }

  /* İki öğrenici aynı adımları yaşar: tablo (sim.td_degerlendir) ve doğrusal fonksiyon (sim.lin_td). */
  function Ogrenci(oz, tohum) {
    var o = { oz: oz, a: new Array(oz.K).fill(0), v: bosIzgara(0), n: bosIzgara(0), r: uretec(tohum || 7),
              bolum: 0, adim: 0, kalan: 0, e: 0, w: 0 };
    o.yeniBolum = function () { o.e = -IE + 2 * IE * o.r(); o.w = -IW + 2 * IW * o.r(); o.kalan = 30; o.bolum++; };
    o.at = function (dokum) {
      if (o.kalan <= 0) o.yeniBolum();
      var e = o.e, w = o.w, m = dengeli(e, w), y = tekAdim(e, w, m + GURULTU * o.r.gauss()), R = odul(y[0]);
      var k = kare(e, w), k2 = kare(y[0], y[1]);
      var tFark = R + GAMA * o.v[k2[0]][k2[1]] - o.v[k[0]][k[1]], tEski = o.v[k[0]][k[1]];
      o.v[k[0]][k[1]] += ALFA * tFark; o.n[k[0]][k[1]]++;
      var f = oz.phi(e, w), f2 = oz.phi(y[0], y[1]), v = ic(o.a, f), v2 = ic(o.a, f2), delta = R + GAMA * v2 - v;
      var eskiA = dokum ? o.a.slice() : null;
      for (var q = 0; q < oz.K; q++) o.a[q] += ALFA * delta * f[q];
      o.e = y[0]; o.w = y[1]; o.kalan--; o.adim++;
      if (!dokum) return null;
      return { e: e, w: w, m: m, e2: y[0], w2: y[1], R: R, k: k, k2: k2, f: f, v: v, v2: v2, hedef: R + GAMA * v2,
               delta: delta, eskiA: eskiA, yeniA: o.a.slice(), yeniV: ic(o.a, f), kss: ic(f, f),
               tEski: tEski, tHedef: R + GAMA * (tFark + tEski - R) / GAMA, tYeni: o.v[k[0]][k[1]] };
    };
    o.kos = function (bolumSayisi) {
      for (var b = 0; b < bolumSayisi; b++) { o.yeniBolum(); for (var t = 0; t < 30; t++) o.at(false); }
    };
    o.hic = function () { var c = 0; for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) if (o.n[i][j] === 0) c++; return c; };
    o.tabloFark = function () { return ortFark(o.v); };
    o.linFark = function () { return ortFark(linIzgara(oz, o.a)); };
    return o;
  }

  KOK.rlDeney9 = { V: V, ozellik: ozellik, ayakIzi: ayakIzi, enKucukKare: enKucukKare, Ogrenci: Ogrenci, linIzgara: linIzgara, ortFark: ortFark };
  if (typeof document === 'undefined') return;

  /* ---------- çizim yardımcıları ---------- */
  function tr(x, n) { return (x < 0 ? '−' : '') + Math.abs(x).toFixed(n === undefined ? 3 : n).replace('.', ','); }
  function el(id) { return document.getElementById(id); }
  function yaziRengi(kutu) { return getComputedStyle(kutu).color || '#888'; }
  function isiRenk(v) {                               // düşük değer koyu mor, 0 açık sarı
    var t = Math.max(0, Math.min(1, (v - VMIN) / (0 - VMIN)));
    return 'hsl(' + Math.round(265 - 215 * t) + ',' + Math.round(55 + 30 * t) + '%,' + Math.round(22 + 50 * t) + '%)';
  }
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
    d.sil = function () { c.clearRect(0, 0, W, H); };
    d.eksen = function (renk) {
      if (k.a < 20) return;
      c.fillStyle = renk; c.globalAlpha = 0.75; c.font = '12px sans-serif'; c.textAlign = 'center';
      c.fillText('hata −0,4', k.s + 26, H - 10); c.fillText('hata 0 (hedef)', d.x(0), H - 10); c.fillText('hata +0,4', k.s + gw - 26, H - 10);
      c.textAlign = 'left'; c.fillText('hız +2', 2, k.u + 12); c.fillText('hız 0', 2, d.y(0) + 4); c.fillText('hız −2', 2, k.u + gh - 2);
      c.globalAlpha = 1;
    };
    d.cizgi = function (renk) {
      c.strokeStyle = renk; c.lineWidth = 1; c.globalAlpha = 0.18;
      for (var i = 0; i <= SUT; i++) { c.beginPath(); c.moveTo(k.s + i * gw / SUT, k.u); c.lineTo(k.s + i * gw / SUT, k.u + gh); c.stroke(); }
      for (var j = 0; j <= SAT; j++) { c.beginPath(); c.moveTo(k.s, k.u + j * gh / SAT); c.lineTo(k.s + gw, k.u + j * gh / SAT); c.stroke(); }
      c.globalAlpha = 1;
    };
    d.doldur = function (i, j, renk, alfa) { var b = d.kareKutu(i, j); c.globalAlpha = alfa === undefined ? 1 : alfa; c.fillStyle = renk; c.fillRect(b[0], b[1], b[2] + 0.5, b[3] + 0.5); c.globalAlpha = 1; };
    d.cerceve = function (i, j, renk, kalin) { var b = d.kareKutu(i, j); c.strokeStyle = renk; c.lineWidth = kalin || 3; c.strokeRect(b[0], b[1], b[2], b[3]); };
    d.nokta = function (e, w, renk, r) { c.fillStyle = renk; c.beginPath(); c.arc(d.x(e), d.y(w), r || 6, 0, 7); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 1.5; c.stroke(); };
    d.ok = function (e, w, e2, w2, renk) {
      var x1 = d.x(e), y1 = d.y(w), x2 = d.x(Math.max(-IE, Math.min(IE, e2))), y2 = d.y(Math.max(-IW, Math.min(IW, w2)));
      var aci = Math.atan2(y2 - y1, x2 - x1);
      c.strokeStyle = renk; c.fillStyle = renk; c.lineWidth = 3;
      c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke();
      c.beginPath(); c.moveTo(x2, y2); c.lineTo(x2 - 9 * Math.cos(aci - 0.4), y2 - 9 * Math.sin(aci - 0.4));
      c.lineTo(x2 - 9 * Math.cos(aci + 0.4), y2 - 9 * Math.sin(aci + 0.4)); c.closePath(); c.fill();
    };
    d.isi = function (v, bos) {                        // bos(i, j) doğruysa kare gri çizilir (hiç güncellenmemiş)
      for (var i = 0; i < SUT; i++) for (var j = 0; j < SAT; j++) {
        if (bos && bos(i, j)) d.doldur(i, j, '#9ca3af', 0.35); else d.doldur(i, j, isiRenk(v[i][j]));
      }
    };
    d.elips = function (e, w, se, sw, renk) {
      var rx = se === null ? gw : se / (2 * IE) * gw, ry = sw === null ? gh : sw / (2 * IW) * gh;
      c.save(); c.beginPath(); c.rect(k.s, k.u, gw, gh); c.clip();
      c.strokeStyle = renk; c.lineWidth = 2; c.setLineDash([5, 4]);
      c.beginPath(); c.ellipse(d.x(e), d.y(w), rx, ry, 0, 0, 7); c.stroke(); c.setLineDash([]); c.restore();
    };
    return d;
  }
  function tiklama(tuval, d, geri, surukle) {
    function ol(ev) {
      var r = tuval.getBoundingClientRect(), p = ev.touches ? ev.touches[0] : ev;
      var s = d.ters((p.clientX - r.left) * tuval.width / r.width, (p.clientY - r.top) * tuval.height / r.height);
      geri(s[0], s[1]);
    }
    var bas = false;
    tuval.addEventListener('mousedown', function (ev) { bas = true; ol(ev); });
    if (surukle) tuval.addEventListener('mousemove', function (ev) { if (bas) ol(ev); });
    window.addEventListener('mouseup', function () { bas = false; });
    tuval.addEventListener('touchstart', function (ev) { ol(ev); ev.preventDefault(); }, { passive: false });
    if (surukle) tuval.addEventListener('touchmove', function (ev) { ol(ev); ev.preventDefault(); }, { passive: false });
  }
  function renkCubugu() {
    return '<div style="display:flex;align-items:center;gap:.4rem;font-size:.75rem"><span>değer ' + tr(VMIN, 1) + ' (kötü)</span>' +
      '<span style="flex:1;height:.6rem;border-radius:.3rem;background:linear-gradient(90deg,' + isiRenk(VMIN) + ',' + isiRenk(VMIN * 0.66) + ',' + isiRenk(VMIN * 0.33) + ',' + isiRenk(0) + ')"></span><span>değer 0 (iyi)</span></div>';
  }
  var DERS = ozellik(5, 4, 0.5);

  /* ================= Deney 9a: bir güncelleme kaç kareyi oynatır ================= */
  (function () {
    var kutu = el('d9a-kutu'); if (!kutu) return;
    var kn = { s: 6, u: 6, a: 6, g: 6 }, tT = el('d9a-tablo'), tF = el('d9a-fonk'), dT = Duzlem(tT, kn), dF = Duzlem(tF, kn);
    var e = 0.337, w = 0.716;
    function ciz() {
      var renk = yaziRengi(kutu), k = kare(e, w), iz = ayakIzi(DERS, e, w), i, j;
      dT.sil(); dF.sil();
      for (i = 0; i < SUT; i++) for (j = 0; j < SAT; j++) {
        dT.doldur(i, j, '#9ca3af', 0.12);
        dF.doldur(i, j, '#9ca3af', 0.12);
        var o = Math.abs(iz.oran[i][j]);
        if (o > 0.005) dF.doldur(i, j, '#f97316', Math.min(1, o));
      }
      dT.doldur(k[0], k[1], '#f97316', 1);
      dT.cizgi(renk); dF.cizgi(renk);
      for (i = 0; i < SUT; i++) for (j = 0; j < SAT; j++) if (Math.abs(iz.oran[i][j]) >= ESIK) dF.cerceve(i, j, '#c2410c', 1.2);
      dT.nokta(e, w, '#0ea5e9', 5); dF.nokta(e, w, '#0ea5e9', 5);
      el('d9a-durum').innerHTML = 'Güncellenen durum s: hata <b>' + tr(e) + '</b>, hız <b>' + tr(w, 2) + '</b>. Kare (' + k[0] + ', ' + k[1] + ').';
      el('d9a-sonuc').innerHTML =
        '<tr><td>Tabloda değişen kare</td><td><b>1 / 192</b></td></tr>' +
        '<tr><td>20 ağırlıklı fonksiyonda değişen kare (çerçeveli kareler)</td><td><b>' + iz.say + ' / 192</b></td></tr>';
    }
    tiklama(tT, dT, function (x, y) { e = x; w = y; ciz(); }, true);
    tiklama(tF, dF, function (x, y) { e = x; w = y; ciz(); }, true);
    el('d9a-ornek').addEventListener('click', function () { e = 0.337; w = 0.716; ciz(); });
    ciz();
  })();

  /* ================= Deney 9b: ağırlıkları elle değiştir, güncellemeyi adım adım yap ================= */
  (function () {
    var kutu = el('d9b-kutu'); if (!kutu) return;
    var tuval = el('d9b-tuval'), d = Duzlem(tuval), cubuk = el('d9b-cubuk'), o, son = null, secili = 18;
    function sifirla() { o = Ogrenci(DERS, 7); o.yeniBolum(); son = null; ciz(); }
    function cubukCiz(renk) {
      var c = cubuk.getContext('2d'), W = cubuk.width, H = cubuk.height, K = DERS.K, ust = 0.4, k;
      var alt = Math.min(-1.2, Math.min.apply(null, o.a) - 0.1);
      ust = Math.max(ust, Math.max.apply(null, o.a) + 0.1);
      function y(v) { return 8 + (ust - v) / (ust - alt) * (H - 30); }
      c.clearRect(0, 0, W, H); c.font = '11px sans-serif'; c.textAlign = 'center';
      var gen = (W - 20) / K;
      for (k = 0; k < K; k++) {
        var x = 10 + k * gen, v = o.a[k];
        c.fillStyle = k === secili ? '#f97316' : '#0ea5e9'; c.globalAlpha = 0.85;
        c.fillRect(x + 3, Math.min(y(0), y(v)), gen - 6, Math.abs(y(v) - y(0)) || 1); c.globalAlpha = 1;
        if (son && Math.abs(son.eskiA[k] - son.yeniA[k]) > 1e-9) {
          c.strokeStyle = renk; c.lineWidth = 2; c.beginPath(); c.moveTo(x + 1, y(son.eskiA[k])); c.lineTo(x + gen - 1, y(son.eskiA[k])); c.stroke();
        }
        c.fillStyle = renk; c.fillText(String(k), x + gen / 2, H - 6);
      }
      c.strokeStyle = renk; c.globalAlpha = 0.5; c.lineWidth = 1; c.beginPath(); c.moveTo(10, y(0)); c.lineTo(W - 10, y(0)); c.stroke(); c.globalAlpha = 1;
    }
    function ciz() {
      var renk = yaziRengi(kutu), k, dogru = el('d9b-dogru').checked;
      d.sil(); d.isi(dogru ? V : linIzgara(DERS, o.a)); d.cizgi('#000'); d.eksen(renk);
      for (k = 0; k < DERS.K; k++) {
        var m = DERS.mer[k], x = d.x(m[0]), yy = d.y(m[1]);
        x = Math.max(d.x(-IE) + 9, Math.min(d.x(IE) - 9, x)); yy = Math.max(d.y(IW) + 9, Math.min(d.y(-IW) - 9, yy));
        d.c.fillStyle = k === secili ? '#f97316' : 'rgba(255,255,255,.85)'; d.c.beginPath(); d.c.arc(x, yy, 9, 0, 7); d.c.fill();
        d.c.fillStyle = '#111'; d.c.font = '10px sans-serif'; d.c.textAlign = 'center'; d.c.fillText(String(k), x, yy + 3.5);
      }
      d.elips(DERS.mer[secili][0], DERS.mer[secili][1], DERS.se, DERS.sw, '#f97316');
      if (son) { d.ok(son.e, son.w, son.e2, son.w2, '#0ea5e9'); d.nokta(son.e, son.w, '#0ea5e9', 4); }
      d.nokta(o.e, o.w, '#0ea5e9', 6);
      cubukCiz(renk);
      el('d9b-agirlik').value = Math.max(-2, Math.min(0.5, o.a[secili]));
      el('d9b-secili').innerHTML = 'Seçili tümsek: <b>' + secili + '</b>. Merkezi: hata <b>' + tr(DERS.mer[secili][0], 2) + '</b>, hız <b>' + tr(DERS.mer[secili][1], 2) + '</b>. Ağırlığı: <b>' + tr(o.a[secili]) + '</b>.';
      el('d9b-sayac').innerHTML = 'Bölüm <b>' + o.bolum + '</b> · bu bölümde kalan adım <b>' + o.kalan + '</b> · toplam adım <b>' + o.adim + '</b> · doğru değer yüzeyinden kare başına ortalama fark <b>' + tr(o.linFark()) + '</b>' +
        (dogru ? ' · <b>Düzlem şimdi doğru değer yüzeyini gösteriyor.</b>' : '');
      var h = '';
      if (son) {
        var sira = son.f.map(function (v, i) { return i; }).sort(function (a, b) { return son.f[b] - son.f[a]; }).slice(0, 4);
        h += '<p><b>Son adımın dökümü</b></p>';
        h += '<p>1. Kol s durumundaydı: hata ' + tr(son.e) + ', hız ' + tr(son.w, 2) + '. Fonksiyon bu durum için V̂(s) = <b>' + tr(son.v) + '</b> verdi.</p>';
        h += '<p>2. En büyük dört özellik: ' + sira.map(function (i) { return 'tümsek ' + i + ' için φ = ' + tr(son.f[i]); }).join('; ') + '.</p>';
        h += '<p>3. Dengeli politika ' + tr(son.m, 2) + ' tork istedi. Kol s′ durumuna vardı: hata ' + tr(son.e2) + ', hız ' + tr(son.w2, 2) + '. Ödül <b>R = ' + tr(son.R) + '</b>.</p>';
        h += '<p>4. Fonksiyon s′ için V̂(s′) = ' + tr(son.v2) + ' verdi. Hedef = R + γ × V̂(s′) = ' + tr(son.R) + ' + 0,9 × (' + tr(son.v2) + ') = <b>' + tr(son.hedef) + '</b></p>';
        h += '<p>5. Zamansal fark hatası δ = hedef − V̂(s) = ' + tr(son.hedef) + ' − (' + tr(son.v) + ') = <b>' + tr(son.delta) + '</b></p>';
        h += '<p>6. Her ağırlık α × δ × φ kadar değişti (α = 0,1):</p><table class="table table-xs"><thead><tr><th>Tümsek</th><th>φ</th><th>α × δ × φ</th><th>Eski ağırlık</th><th>Yeni ağırlık</th></tr></thead><tbody>' +
          sira.map(function (i) { return '<tr><td>' + i + '</td><td>' + tr(son.f[i]) + '</td><td>' + tr(ALFA * son.delta * son.f[i], 4) + '</td><td>' + tr(son.eskiA[i]) + '</td><td><b>' + tr(son.yeniA[i]) + '</b></td></tr>'; }).join('') + '</tbody></table>';
        h += '<p>7. Fonksiyon s için yeni değeri hesapladı: V̂(s) = <b style="color:#f97316">' + tr(son.yeniV) + '</b>. Değişim = α × δ × Σ φ² = 0,1 × (' + tr(son.delta) + ') × ' + tr(son.kss) + ' = ' + tr(ALFA * son.delta * son.kss, 4) + '.</p>';
        h += '<p style="opacity:.75">Çubuk grafikteki yatay çizgiler, ağırlıkların bu adımdan önceki değerlerini gösterir.</p>';
      } else {
        h = '<p style="opacity:.75">Henüz adım atılmadı. Bütün ağırlıklar 0\'dır. Bu yüzden yüzey her yerde 0 değerini gösterir.</p>';
      }
      el('d9b-dokum').innerHTML = h;
    }
    tiklama(tuval, d, function (x, y) {
      var en = 0, uz = 1e9;
      for (var k = 0; k < DERS.K; k++) {
        var a = (x - DERS.mer[k][0]) / IE, b = (y - DERS.mer[k][1]) / IW, u = a * a + b * b;
        if (u < uz) { uz = u; en = k; }
      }
      secili = en; ciz();
    }, false);
    el('d9b-agirlik').addEventListener('input', function () { o.a[secili] = +el('d9b-agirlik').value; son = null; ciz(); });
    el('d9b-bir').addEventListener('click', function () { son = o.at(true); ciz(); });
    el('d9b-bolum').addEventListener('click', function () { for (var t = 0; t < 30; t++) son = o.at(true); ciz(); });
    el('d9b-uc').addEventListener('click', function () { o.kos(300); o.yeniBolum(); son = null; ciz(); });
    el('d9b-sifir').addEventListener('click', sifirla);
    el('d9b-dogru').addEventListener('change', ciz);
    el('d9b-renk').innerHTML = renkCubugu();
    sifirla();
  })();

  /* ================= Deney 9c: tabloyla yarış, tümsekleri sen seç ================= */
  (function () {
    var kutu = el('d9c-kutu'); if (!kutu) return;
    var kn = { s: 4, u: 4, a: 4, g: 4 }, HEDEF = 5000;
    var dD = Duzlem(el('d9c-dogru'), kn), dT = Duzlem(el('d9c-tablo'), kn), dF = Duzlem(el('d9c-fonk'), kn);
    var oz, o, uyum, kosuyor = false, iz = [];
    function nE() { return +el('d9c-ne').value; }
    function nW() { return +el('d9c-nw').value; }
    function kat() { return +el('d9c-kat').value; }
    function egri(renk) {
      var t = el('d9c-egri'), c = t.getContext('2d'), W = t.width, H = t.height, sol = 44, alt = 26, ust = 8, sag = 10;
      var yMax = Math.max(0.9, iz.length ? iz[0][1] : 0.9);
      function x(b) { return sol + Math.log10(Math.max(1, b)) / Math.log10(HEDEF) * (W - sol - sag); }
      function y(v) { return ust + (1 - Math.min(v, yMax) / yMax) * (H - ust - alt); }
      c.clearRect(0, 0, W, H); c.font = '11px sans-serif'; c.fillStyle = renk; c.strokeStyle = renk; c.lineWidth = 1;
      c.globalAlpha = 0.35; c.textAlign = 'center';
      [1, 10, 100, 1000, 5000].forEach(function (b) { c.beginPath(); c.moveTo(x(b), ust); c.lineTo(x(b), H - alt); c.stroke(); });
      c.globalAlpha = 0.8;
      [1, 10, 100, 1000, 5000].forEach(function (b) { c.fillText(String(b), x(b), H - 10); });
      c.textAlign = 'right';
      [0, 0.2, 0.4, 0.6, 0.8].forEach(function (v) { c.fillText(tr(v, 1), sol - 6, y(v) + 4); });
      c.globalAlpha = 1;
      c.strokeStyle = '#16a34a'; c.setLineDash([6, 4]); c.lineWidth = 1.5;
      c.beginPath(); c.moveTo(sol, y(uyum.fark)); c.lineTo(W - sag, y(uyum.fark)); c.stroke(); c.setLineDash([]);
      [[1, '#f97316'], [2, '#0ea5e9']].forEach(function (s) {
        c.strokeStyle = s[1]; c.lineWidth = 2.5; c.beginPath();
        iz.forEach(function (p, n) { if (n === 0) c.moveTo(x(p[0]), y(p[s[0]])); else c.lineTo(x(p[0]), y(p[s[0]])); });
        c.stroke();
      });
    }
    function ciz() {
      var renk = yaziRengi(kutu), k;
      el('d9c-ne-yazi').textContent = nE(); el('d9c-nw-yazi').textContent = nW(); el('d9c-kat-yazi').textContent = tr(kat(), 2);
      dD.sil(); dT.sil(); dF.sil();
      dD.isi(V); dT.isi(o.v, function (i, j) { return o.n[i][j] === 0; }); dF.isi(linIzgara(oz, o.a));
      for (k = 0; k < oz.K; k++) {
        dF.c.fillStyle = 'rgba(255,255,255,.9)'; dF.c.beginPath();
        dF.c.arc(Math.max(4, Math.min(dF.W - 4, dF.x(oz.mer[k][0]))), Math.max(4, Math.min(dF.H - 4, dF.y(oz.mer[k][1]))), 2.5, 0, 7); dF.c.fill();
      }
      egri(renk);
      var tf = o.tabloFark(), lf = o.linFark();
      el('d9c-sonuc').innerHTML =
        '<tr><td>Tamamlanan bölüm</td><td><b>' + o.bolum + ' / ' + HEDEF + '</b></td></tr>' +
        '<tr><td>Fonksiyonun ağırlık sayısı (tümsek sayısı)</td><td><b>' + oz.K + '</b> (' + oz.nE + ' × ' + oz.nW + ')</td></tr>' +
        '<tr><td><span style="color:#f97316">■</span> Tablo öğrenicisinin farkı</td><td><b>' + tr(tf) + '</b></td></tr>' +
        '<tr><td><span style="color:#0ea5e9">■</span> Fonksiyonun farkı</td><td><b>' + tr(lf) + '</b></td></tr>' +
        '<tr><td><span style="color:#16a34a">┅</span> Bu tümseklerle ulaşılabilen en küçük fark (en küçük kareler uyumu)</td><td><b>' + tr(uyum.fark) + '</b></td></tr>' +
        '<tr><td>Tabloda hiç güncellenmemiş kare (gri kareler)</td><td><b>' + o.hic() + ' / 192</b></td></tr>' +
        '<tr><td>Şu an önde olan</td><td><b>' + (o.bolum === 0 ? 'yarış başlamadı' : (lf < tf ? 'fonksiyon' : 'tablo')) + '</b></td></tr>';
      el('d9c-basla').textContent = kosuyor ? 'Durdur' : (o.bolum >= HEDEF ? 'Bitti' : (o.bolum > 0 ? 'Sürdür' : 'Yarışı başlat'));
      el('d9c-basla').disabled = !kosuyor && o.bolum >= HEDEF;
    }
    function sifirla() {
      kosuyor = false; oz = ozellik(nE(), nW(), kat()); uyum = enKucukKare(oz); o = Ogrenci(oz, 7);
      iz = [[1, o.tabloFark(), o.linFark()]]; ciz();
    }
    function tur() {
      if (!kosuyor) return;
      var hiz = Math.max(1, Math.min(150, Math.floor(o.bolum / 12) + 1));
      o.kos(Math.min(hiz, HEDEF - o.bolum));
      iz.push([o.bolum, o.tabloFark(), o.linFark()]);
      if (o.bolum >= HEDEF) kosuyor = false;
      ciz();
      if (kosuyor) requestAnimationFrame(tur);
    }
    el('d9c-basla').addEventListener('click', function () { kosuyor = !kosuyor; ciz(); if (kosuyor) requestAnimationFrame(tur); });
    el('d9c-sifir').addEventListener('click', sifirla);
    ['d9c-ne', 'd9c-nw', 'd9c-kat'].forEach(function (id) { el(id).addEventListener('input', sifirla); });
    [['d9c-o1', 5, 4, 0.5], ['d9c-o2', 5, 1, 0.5], ['d9c-o3', 3, 2, 0.5], ['d9c-o4', 9, 7, 0.5]].forEach(function (x) {
      el(x[0]).addEventListener('click', function () {
        el('d9c-ne').value = x[1]; el('d9c-nw').value = x[2]; el('d9c-kat').value = x[3];
        sifirla(); kosuyor = true; ciz(); requestAnimationFrame(tur);
      });
    });
    el('d9c-renk').innerHTML = renkCubugu();
    sifirla();
  })();
})();

//! hafiza: Jarvis'in geçmişini tek çağrıyla arar (tüzük m.20-21: özet + adres; karar anında pointer izlenir).
//!
//! Tasarım (2026-12-09 denetimi): eski arama betiği ajanın araç listesinde değildi ve 86 bin kayıtlık bayatlayan
//! dizine bakıyordu. Bu araç küçük ve seçilmiş korpusu (karar · seans · hafıza · kural · iş · konuşma) her sorguda
//! dosyadan okuyup bellekte dizinler; bayatlama olmaz. Rapor arşivi (silver `kayit_fts`) yalnız dolgu olarak kullanılır.
//!
//! Kullanım: hafiza ara "<sorgu>" [--k N] [--tur a,b] [--json] · hafiza karar <N> · hafiza eval [--sorular <yol>] · hafiza kullanim [--gun 30] · hafiza mcp
//! Ortak: [--repo <jarvis dizini>] (varsayılan: bulunduğun dizin ya da `jarvis/` alt dizini).
mod kullanim;
use regex::Regex;
use rusqlite::Connection;
use serde_json::{Value, json};
use std::io::{BufRead, Write};
use std::path::{Path, PathBuf};

#[derive(Clone)]
struct Belge {
    tur: &'static str,
    tarih: String,
    yol: String,
    satir: usize,
    baslik: String,
    metin: String,
}

struct Isabet {
    b: Belge,
    skor: f64,
    ozet: String,
}

fn kat(s: &str) -> String {
    s.chars()
        .map(|c| match c {
            'ı' | 'İ' | 'I' => 'i',
            'ş' | 'Ş' => 's',
            'ğ' | 'Ğ' => 'g',
            'ü' | 'Ü' => 'u',
            'ö' | 'Ö' => 'o',
            'ç' | 'Ç' => 'c',
            'â' | 'Â' => 'a',
            c => c.to_ascii_lowercase(),
        })
        .collect()
}

fn oku(p: &Path) -> Option<String> {
    let b = std::fs::read(p).ok()?;
    Some(String::from_utf8_lossy(&b).replace("\r\n", "\n"))
}

fn dosyalar(dizin: &Path, uzanti: &str) -> Vec<PathBuf> {
    let mut v: Vec<PathBuf> = std::fs::read_dir(dizin)
        .map(|rd| rd.flatten().map(|e| e.path()).filter(|p| p.is_file() && p.extension().is_some_and(|x| x == uzanti)).collect())
        .unwrap_or_default();
    v.sort();
    v
}

fn goreli(repo: &Path, p: &Path) -> String {
    p.strip_prefix(repo).unwrap_or(p).to_string_lossy().replace('\\', "/")
}

fn ilk_tarih(s: &str) -> String {
    thread_local! { static T: Regex = Regex::new(r"20\d{2}-\d{2}-\d{2}").unwrap(); }
    T.with(|t| t.find(s).map(|m| m.as_str().to_string()).unwrap_or_default())
}

// ---------------------------------------------------------------- toplayıcılar
fn kararlar(repo: &Path, v: &mut Vec<Belge>) {
    let bas = Regex::new(r"^\s*(?:[-*]\s+)?\*\*Karar (\d+(?: EK-\d+)?)").unwrap();
    let mut yollar = dosyalar(&repo.join("kuyruk"), "md").into_iter().filter(|p| p.file_name().is_some_and(|n| n.to_string_lossy().starts_with("senaryo-defteri"))).collect::<Vec<_>>();
    yollar.extend(dosyalar(&repo.join("arsiv/kuyruk-arsiv"), "md").into_iter().filter(|p| p.file_name().is_some_and(|n| n.to_string_lossy().starts_with("senaryo-defteri"))));
    for y in yollar {
        let Some(t) = oku(&y) else { continue };
        let arsiv = y.to_string_lossy().contains("arsiv");
        let l: Vec<&str> = t.split('\n').collect();
        let mut i = 0;
        while i < l.len() {
            if let Some(c) = bas.captures(l[i]) {
                let mut j = i + 1;
                while j < l.len() && !bas.is_match(l[j]) && !l[j].starts_with("## ") {
                    j += 1;
                }
                let metin = l[i..j].join("\n");
                v.push(Belge {
                    tur: "karar",
                    tarih: ilk_tarih(&metin),
                    yol: goreli(repo, &y),
                    satir: i + 1,
                    baslik: format!("Karar {}{}", &c[1], if arsiv { " (arşiv kopyası)" } else { "" }),
                    metin,
                });
                i = j;
            } else {
                i += 1;
            }
        }
    }
}

fn json_duz(v: &Value, on: &str, out: &mut String) {
    match v {
        Value::String(s) if !s.is_empty() => {
            out.push_str(on);
            out.push_str(": ");
            out.push_str(s);
            out.push('\n');
        }
        Value::Array(a) => a.iter().for_each(|x| json_duz(x, on, out)),
        Value::Object(m) => m.iter().for_each(|(k, x)| json_duz(x, k, out)),
        _ => {}
    }
}

fn seanslar(repo: &Path, v: &mut Vec<Belge>) {
    let d = repo.join("raporlar/seans");
    for y in dosyalar(&d, "json") {
        let Some(t) = oku(&y) else { continue };
        let Ok(j) = serde_json::from_str::<Value>(&t) else { continue };
        let mut metin = String::new();
        json_duz(&j, "", &mut metin);
        let ad = y.file_stem().unwrap_or_default().to_string_lossy().into_owned();
        v.push(Belge { tur: "seans", tarih: ilk_tarih(&ad), yol: goreli(repo, &y), satir: 1, baslik: ad, metin });
    }
    for y in dosyalar(&d, "md") {
        md_parcala(repo, &y, "seans", v);
    }
}

fn hafiza_dosyalari(repo: &Path, v: &mut Vec<Belge>) {
    let ev = std::env::var("USERPROFILE").or_else(|_| std::env::var("HOME")).unwrap_or_default();
    let tam = std::fs::canonicalize(repo).unwrap_or_else(|_| repo.to_path_buf());
    let mut adaylar = vec![];
    for kok in [tam.parent().map(Path::to_path_buf), Some(tam.clone())].into_iter().flatten() {
        let s = kok.to_string_lossy().trim_start_matches(r"\\?\").to_string();
        let anahtar: String = s.chars().map(|c| if c.is_ascii_alphanumeric() { c } else { '-' }).collect();
        adaylar.push(Path::new(&ev).join(".claude/projects").join(anahtar).join("memory"));
    }
    for d in adaylar {
        for y in dosyalar(&d, "md") {
            let ad = y.file_name().unwrap_or_default().to_string_lossy().into_owned();
            if ad == "MEMORY.md" {
                continue;
            }
            let Some(t) = oku(&y) else { continue };
            v.push(Belge { tur: "hafiza", tarih: ilk_tarih(&t), yol: y.to_string_lossy().replace('\\', "/"), satir: 1, baslik: ad, metin: t });
        }
    }
}

fn madde(s: &str) -> bool {
    let mut c = s.chars();
    let mut n = 0;
    while let Some(x) = c.next() {
        if x.is_ascii_digit() {
            n += 1;
        } else {
            return n > 0 && (x == '.' || (x.is_ascii_lowercase() && c.next() == Some('.'))) && c.next() == Some(' ');
        }
    }
    false
}

/// Başlık bölümlerine, bölüm uzunsa paragraf kümelerine (≈1500 karakter) ayırır.
fn md_parcala(repo: &Path, y: &Path, tur: &'static str, v: &mut Vec<Belge>) {
    let Some(t) = oku(y) else { return };
    let yol = goreli(repo, y);
    let tarih = ilk_tarih(&yol);
    let (mut baslik, mut tampon, mut bas) = (String::new(), String::new(), 1usize);
    let bosalt = |baslik: &str, tampon: &mut String, bas: usize, v: &mut Vec<Belge>| {
        if tampon.trim().len() > 20 {
            v.push(Belge { tur, tarih: tarih.clone(), yol: yol.clone(), satir: bas, baslik: baslik.to_string(), metin: std::mem::take(tampon) });
        } else {
            tampon.clear();
        }
    };
    for (i, s) in t.split('\n').enumerate() {
        if s.starts_with('#') {
            bosalt(&baslik, &mut tampon, bas, v);
            baslik = s.trim_start_matches('#').trim().to_string();
            bas = i + 1;
        } else if madde(s) && tampon.len() > 200 {
            // Numaralı madde (tüzük, AGENTS, skill adımı) kendi parçasıdır.
            bosalt(&baslik, &mut tampon, bas, v);
            bas = i + 1;
        } else if (s.trim().is_empty() && tampon.len() > 1500) || tampon.len() > 4000 {
            bosalt(&baslik, &mut tampon, bas, v);
            bas = i + 2;
            continue;
        }
        if tampon.is_empty() {
            bas = i + 1;
        }
        tampon.push_str(s);
        tampon.push('\n');
    }
    bosalt(&baslik, &mut tampon, bas, v);
}

fn kurallar(repo: &Path, v: &mut Vec<Belge>) {
    let mut yollar = dosyalar(&repo.join("core"), "md");
    yollar.extend(dosyalar(&repo.join("wiki"), "md"));
    for ad in ["CLAUDE.md", "KILAVUZ.md", "../AGENTS.md", "tools/SCRIPTLER.md", "veri/README.md"] {
        yollar.push(repo.join(ad));
    }
    if let Ok(rd) = std::fs::read_dir(repo.join(".claude/skills")) {
        for e in rd.flatten() {
            yollar.push(e.path().join("SKILL.md"));
        }
    }
    for y in yollar {
        if y.to_string_lossy().contains(".lean.md") {
            continue;
        }
        md_parcala(repo, &y, "kural", v);
    }
    for y in dosyalar(&repo.join("lean/Kanon"), "lean") {
        if let Some(t) = oku(&y) {
            let ad = y.file_name().unwrap_or_default().to_string_lossy().into_owned();
            v.push(Belge { tur: "kural", tarih: String::new(), yol: goreli(repo, &y), satir: 1, baslik: ad, metin: t });
        }
    }
}

fn isler(repo: &Path, v: &mut Vec<Belge>) {
    let y = repo.join("../ortak/durum-olay.jsonl");
    let Some(t) = oku(&y) else { return };
    let mut m: std::collections::BTreeMap<i64, (String, String, String, String, String)> = Default::default();
    for s in t.split('\n') {
        let Ok(j) = serde_json::from_str::<Value>(s) else { continue };
        let Some(id) = j.get("id").and_then(Value::as_i64) else { continue };
        let g = |k: &str| j.get(k).and_then(Value::as_str).unwrap_or("").to_string();
        let olay = g("olay");
        let e = m.entry(id).or_default();
        if olay == "ac" {
            *e = (g("is"), g("sonraki_eylem"), "acik".into(), g("alan"), g("ts"));
        } else if !olay.is_empty() && !olay.starts_with("seans") {
            e.2 = olay.clone();
            let ek = [g("kanit"), g("not"), g("sonraki_eylem")].join(" ");
            if !ek.trim().is_empty() {
                e.1 = format!("{} | {}: {}", e.1, olay, ek.trim());
            }
        }
    }
    for (id, (is, sonraki, durum, alan, ts)) in m {
        if is.is_empty() {
            continue;
        }
        v.push(Belge {
            tur: "is",
            tarih: ts.chars().take(10).collect(),
            yol: "../ortak/durum-olay.jsonl".into(),
            satir: 0,
            baslik: format!("#{id} [{durum}] {alan}"),
            metin: format!("{is}\nsonraki: {sonraki}"),
        });
    }
}

fn silver(repo: &Path) -> Option<Connection> {
    let p = repo.join("veri/baglam.sqlite");
    if !p.exists() {
        return None;
    }
    Connection::open_with_flags(p, rusqlite::OpenFlags::SQLITE_OPEN_READ_ONLY).ok()
}

fn konusmalar(repo: &Path, v: &mut Vec<Belge>) {
    let Some(c) = silver(repo) else { return };
    let Ok(mut st) = c.prepare("SELECT metin, tarih_tr, oturum_kisa, sira FROM prompt WHERE uzunluk_kar >= 60") else { return };
    let it = st.query_map([], |r| Ok((r.get::<_, String>(0)?, r.get::<_, Option<String>>(1)?, r.get::<_, Option<String>>(2)?, r.get::<_, Option<i64>>(3)?)));
    if let Ok(it) = it {
        for (metin, tarih, oturum, sira) in it.flatten() {
            if metin.starts_with('<') || metin.contains("task-notification") {
                continue;
            }
            v.push(Belge {
                tur: "konusma",
                tarih: tarih.unwrap_or_default(),
                yol: format!("konusma:{}", oturum.unwrap_or_default()),
                satir: sira.unwrap_or(0) as usize,
                baslik: "Salih mesajı".into(),
                metin,
            });
        }
    }
}

fn topla(repo: &Path) -> Vec<Belge> {
    let mut v = vec![];
    kararlar(repo, &mut v);
    seanslar(repo, &mut v);
    hafiza_dosyalari(repo, &mut v);
    kurallar(repo, &mut v);
    isler(repo, &mut v);
    konusmalar(repo, &mut v);
    v
}

// ---------------------------------------------------------------- sorgu
const DURAK: &[&str] = &[
    "ve", "ile", "bir", "bu", "su", "o", "ne", "mi", "mu", "icin", "neden", "nasil", "hangi", "kac", "nedir", "var", "yok", "da", "de", "ki", "ya", "gibi", "olan",
    "olarak", "daha", "en", "cok", "ama", "veya", "hakkinda", "zaman", "sonra", "once", "the", "of", "and", "ile", "biz", "ben", "sen", "diye", "sey", "oldu", "olmus",
];

fn terimler(sorgu: &str) -> Vec<String> {
    let w = Regex::new(r"[0-9a-z]+").unwrap();
    let k = kat(sorgu);
    let mut v: Vec<String> = w.find_iter(&k).map(|m| m.as_str().to_string()).filter(|s| s.len() >= 2 && !DURAK.contains(&s.as_str())).collect();
    v.dedup();
    v
}

fn fts_ifade(ter: &[String]) -> String {
    ter.iter()
        .map(|t| {
            if t.chars().all(|c| c.is_ascii_digit()) || t.len() < 4 {
                format!("\"{t}\"")
            } else if t.len() >= 6 {
                // Türkçe ek kuyruğu: kök çoğunlukla ilk 5 harfte (donduruldu → dondu*).
                format!("\"{}\"*", &t[..5])
            } else {
                format!("\"{t}\"*")
            }
        })
        .collect::<Vec<_>>()
        .join(" OR ")
}

fn ozetle(metin: &str, ter: &[String], n: usize) -> String {
    let duz: String = metin.split_whitespace().collect::<Vec<_>>().join(" ");
    let kd = kat(&duz);
    // kat() bayt uzunluğunu değiştirebilir; konumu karakter sayısıyla taşı.
    let konum = ter.iter().filter_map(|t| kd.find(&t[..t.len().min(6)])).min().map(|b| kd[..b].chars().count()).unwrap_or(0);
    let kr: Vec<char> = duz.chars().collect();
    let bas = konum.saturating_sub(n / 4);
    let son = (bas + n).min(kr.len());
    let mut s: String = kr[bas..son].iter().collect();
    if bas > 0 {
        s.insert(0, '…');
    }
    if son < kr.len() {
        s.push('…');
    }
    s
}

/// Tür ağırlığı × durum × tazelik. Açık iş kapalıdan, JSON seans kaydı eski md rapordan, son 45 gün eskisinden önde.
fn agirlik(b: &Belge, bugun: &str) -> f64 {
    let t = match b.tur {
        "karar" | "hafiza" => 1.3,
        "seans" => if b.yol.ends_with(".json") { 1.2 } else { 0.8 },
        "is" => if b.baslik.contains("[acik]") || b.baslik.contains("[al]") { 1.3 } else { 0.9 },
        "konusma" => 0.9,
        _ => 1.0,
    };
    let taze = b.tarih.len() == 10 && gun_farki(&b.tarih, bugun).is_some_and(|g| g <= 45);
    if taze && b.tur != "kural" { t * 1.15 } else { t }
}

fn gun_farki(a: &str, b: &str) -> Option<i64> {
    let p = |s: &str| chrono::NaiveDate::parse_from_str(s, "%Y-%m-%d").ok();
    Some((p(b)? - p(a)?).num_days())
}

fn ara(repo: &Path, sorgu: &str, k: usize, turler: &[String]) -> Vec<Isabet> {
    let belgeler: Vec<Belge> = topla(repo).into_iter().filter(|b| turler.is_empty() || turler.iter().any(|t| t == b.tur)).collect();
    let ter = terimler(sorgu);
    let mut out: Vec<Isabet> = vec![];
    if ter.is_empty() {
        return out;
    }
    // Doğrudan adres: "karar 117" → o karar bloğu başa.
    let kn = Regex::new(r"karar\s+(\d+)").unwrap();
    let ks = kat(sorgu);
    let dogrudan: Vec<String> = kn.captures_iter(&ks).map(|c| c[1].to_string()).collect();
    for b in &belgeler {
        if b.tur == "karar" && !b.baslik.contains("arşiv") && dogrudan.iter().any(|n| b.baslik == format!("Karar {n}") || b.baslik.starts_with(&format!("Karar {n} EK"))) {
            out.push(Isabet { b: b.clone(), skor: 1e6, ozet: ozetle(&b.metin, &ter, 600) });
        }
    }
    let c = Connection::open_in_memory().expect("bellek db");
    c.execute_batch("CREATE VIRTUAL TABLE b USING fts5(baslik, metin, tokenize='unicode61 remove_diacritics 2');").expect("fts5");
    {
        let tx = c.unchecked_transaction().unwrap();
        let mut st = tx.prepare("INSERT INTO b(rowid, baslik, metin) VALUES (?,?,?)").unwrap();
        for (i, b) in belgeler.iter().enumerate() {
            let _ = st.execute(rusqlite::params![i as i64, kat(&b.baslik), kat(&b.metin)]);
        }
        drop(st);
        tx.commit().unwrap();
    }
    let ifade = fts_ifade(&ter);
    let bugun = chrono::Local::now().format("%Y-%m-%d").to_string();
    if let Ok(mut st) = c.prepare("SELECT rowid, bm25(b, 3.0, 1.0) FROM b WHERE b MATCH ? ORDER BY 2 LIMIT 80") {
        if let Ok(it) = st.query_map([&ifade], |r| Ok((r.get::<_, i64>(0)?, r.get::<_, f64>(1)?))) {
            let mut ham: Vec<(usize, f64)> = it.flatten().map(|(i, s)| (i as usize, -s * agirlik(&belgeler[i as usize], &bugun))).collect();
            ham.sort_by(|a, b| b.1.partial_cmp(&a.1).unwrap());
            for (i, s) in ham {
                let b = &belgeler[i];
                if out.iter().any(|x| x.b.yol == b.yol && x.b.satir == b.satir) {
                    continue;
                }
                // Aynı kararın arşiv kopyası güncel kopyadan sonra gelsin.
                let s = if b.baslik.contains("arşiv") { s * 0.6 } else { s };
                out.push(Isabet { b: b.clone(), skor: s, ozet: ozetle(&b.metin, &ter, 360) });
            }
        }
    }
    out.sort_by(|a, b| b.skor.partial_cmp(&a.skor).unwrap());
    out.truncate(k);
    // Dolgu: rapor arşivi (silver kayit_fts); bayat olabilir, etiketi "rapor".
    if out.len() < k && (turler.is_empty() || turler.iter().any(|t| t == "rapor")) {
        if let Some(sc) = silver(repo) {
            let sql = "SELECT dosya_id, zaman, substr(metin,1,400) FROM kayit_fts WHERE kayit_fts MATCH ? AND (dosya_id LIKE 'raporlar/%' OR dosya_id LIKE 'cc/%') ORDER BY rank LIMIT ?";
            if let Ok(mut st) = sc.prepare(sql) {
                let n = (k - out.len()) as i64;
                if let Ok(it) = st.query_map(rusqlite::params![ifade, n], |r| Ok((r.get::<_, String>(0)?, r.get::<_, Option<String>>(1)?, r.get::<_, String>(2)?))) {
                    for (yol, zaman, metin) in it.flatten() {
                        let b = Belge { tur: "rapor", tarih: zaman.unwrap_or_default(), yol, satir: 0, baslik: String::new(), metin };
                        out.push(Isabet { ozet: ozetle(&b.metin, &ter, 300), b, skor: 0.0 });
                    }
                }
            }
        }
    }
    out
}

fn adres(b: &Belge) -> String {
    if b.satir > 0 && !b.yol.starts_with("konusma:") { format!("{}:{}", b.yol, b.satir) } else { b.yol.clone() }
}

fn metin_cikti(sorgu: &str, r: &[Isabet]) -> String {
    if r.is_empty() {
        return format!("hafiza: \"{sorgu}\" için kayıt bulunamadı. Daha az ve daha özgül sözcük dene (ad, karar no, araç adı).");
    }
    let mut s = format!("hafiza: \"{sorgu}\" · {} sonuç (tür · tarih · adres · başlık)\n", r.len());
    for (i, x) in r.iter().enumerate() {
        s.push_str(&format!("{}. [{}] {} · {} · {}\n   {}\n", i + 1, x.b.tur, if x.b.tarih.is_empty() { "-" } else { &x.b.tarih }, adres(&x.b), x.b.baslik, x.ozet));
    }
    s.push_str("Ayrıntı için adresi Read ile aç (satır numarası verilmişse offset kullan); karar gövdesi için: hafiza karar <N>.");
    s
}

fn kutuk(repo: &Path, kaynak: &str, sorgu: &str, r: &[Isabet]) {
    let satir = json!({"ts": chrono::Local::now().format("%Y-%m-%dT%H:%M:%S%:z").to_string(), "kaynak": kaynak, "sorgu": sorgu, "n": r.len(),
        "ilk": r.first().map(|x| adres(&x.b)).unwrap_or_default()});
    let _ = jarvis_ortak::bronz::ekle(&repo.join("veri/bronz"), "hafiza-ara-olay", &format!("{satir}\n"));
}

fn karar_oku(repo: &Path, n: &str) -> String {
    let mut v = vec![];
    kararlar(repo, &mut v);
    let hedef = format!("Karar {}", n.trim());
    let mut bulunan: Vec<&Belge> = v.iter().filter(|b| b.baslik == hedef || b.baslik.starts_with(&format!("{hedef} EK"))).collect();
    if bulunan.is_empty() {
        bulunan = v.iter().filter(|b| b.baslik.starts_with(&hedef) && b.baslik[hedef.len()..].starts_with(' ')).collect();
    }
    if bulunan.is_empty() {
        return format!("hafiza: {hedef} defterde ve arşiv kopyalarında bulunamadı.");
    }
    bulunan.iter().map(|b| format!("### {} · {} · {}:{}\n{}\n", b.baslik, b.tarih, b.yol, b.satir, b.metin.trim())).collect::<Vec<_>>().join("\n")
}

// ---------------------------------------------------------------- eval
fn eval(repo: &Path, yol: &Path) -> i32 {
    let Some(t) = oku(yol) else {
        eprintln!("soru dosyası yok: {}", yol.display());
        return 2;
    };
    let (mut n, mut r5, mut mrr) = (0f64, 0f64, 0f64);
    let mut kacan = vec![];
    for s in t.split('\n').filter(|s| s.trim_start().starts_with('{')) {
        let Ok(j) = serde_json::from_str::<Value>(s) else { continue };
        let soru = j["soru"].as_str().unwrap_or("");
        let bekl: Vec<String> = j["beklenen"].as_array().map(|a| a.iter().filter_map(|x| x.as_str().map(String::from)).collect()).unwrap_or_default();
        let r = ara(repo, soru, 5, &[]);
        let sira = r.iter().position(|x| bekl.iter().any(|b| adres(&x.b).contains(b.as_str()) || x.b.baslik == *b));
        n += 1.0;
        match sira {
            Some(i) => {
                r5 += 1.0;
                mrr += 1.0 / (i as f64 + 1.0);
            }
            None => kacan.push(format!("  KAÇTI {} | {} | beklenen {:?} | ilk: {}", j["id"].as_str().unwrap_or("?"), soru, bekl, r.first().map(|x| format!("{} {}", adres(&x.b), x.b.baslik)).unwrap_or_default())),
        }
    }
    println!("hafiza eval: n={n} recall@5={:.3} mrr={:.3}", r5 / n.max(1.0), mrr / n.max(1.0));
    kacan.iter().for_each(|k| println!("{k}"));
    let satir = json!({"ts": chrono::Local::now().format("%Y-%m-%dT%H:%M:%S%:z").to_string(), "n": n, "recall5": r5 / n.max(1.0), "mrr": mrr / n.max(1.0), "kacan": kacan.len()});
    let _ = jarvis_ortak::bronz::ekle(&repo.join("veri/bronz"), "hafiza-eval", &format!("{satir}\n"));
    0
}

// ---------------------------------------------------------------- MCP (stdio, satır başına bir JSON-RPC mesajı)
const TALIMAT: &str = "Jarvis hafıza araması. Geçmişe dair her soruda (neden böyle karar verdik, daha önce ne konuştuk, bu iş ne zaman açıldı, kural ne diyor) tahmin etmeden ve grep'ten önce hafiza_ara çağır: sorgu = 2-6 özgül sözcük (ad, araç, karar no). Bir işi ya da altyapıyı kapat, emekli et, rafa kaldır ya da \"kullanılmıyor\" demeden önce onu doğuran kararı karar_oku ile oku ve Salih'in gerekçe cümlesini alıntıla. Sonuçlar adres taşır; ayrıntı gerekiyorsa adresi Read ile aç.";

fn araclar() -> Value {
    json!([
        {"name": "hafiza_ara", "description": "Jarvis'in geçmişinde arar: kararlar (Salih'in gerekçe cümleleriyle), seans kayıtları, kalıcı hafıza dosyaları, kurallar (tüzük, core, wiki, skill), açık ve kapalı işler, Salih'in eski mesajları. Dizin her çağrıda dosyalardan taze kurulur. Dönüş: tür · tarih · adres · özet.",
         "inputSchema": {"type": "object", "properties": {
            "sorgu": {"type": "string", "description": "2-6 özgül sözcük; \"karar 117\" yazılırsa o karar başa gelir"},
            "k": {"type": "integer", "description": "sonuç sayısı (varsayılan 8)"},
            "tur": {"type": "array", "items": {"type": "string", "enum": ["karar", "seans", "hafiza", "kural", "is", "konusma", "rapor"]}, "description": "yalnız bu türler (boş = hepsi)"}},
            "required": ["sorgu"]}},
        {"name": "karar_oku", "description": "Karar defterinden bir kararın tam gövdesini (ekleriyle) getirir: Salih'in aynen cümleleri, hüküm, tarih, dosya adresi.",
         "inputSchema": {"type": "object", "properties": {"no": {"type": "integer", "description": "karar numarası"}}, "required": ["no"]}}
    ])
}

fn mcp(repo: &Path) -> i32 {
    let giris = std::io::stdin();
    let mut cikis = std::io::stdout();
    for satir in giris.lock().lines() {
        let Ok(satir) = satir else { break };
        let Ok(m) = serde_json::from_str::<Value>(&satir) else { continue };
        let Some(id) = m.get("id").cloned() else { continue }; // bildirim: cevap yok
        let yontem = m["method"].as_str().unwrap_or("");
        let sonuc = match yontem {
            "initialize" => Ok(json!({"protocolVersion": m["params"]["protocolVersion"].as_str().unwrap_or("2024-11-05"), "capabilities": {"tools": {}},
                "serverInfo": {"name": "jarvis-hafiza", "version": env!("CARGO_PKG_VERSION")}, "instructions": TALIMAT})),
            "ping" => Ok(json!({})),
            "tools/list" => Ok(json!({"tools": araclar()})),
            "tools/call" => {
                let a = &m["params"]["arguments"];
                let metin = match m["params"]["name"].as_str().unwrap_or("") {
                    "hafiza_ara" => {
                        let sorgu = a["sorgu"].as_str().unwrap_or("");
                        let k = a["k"].as_u64().unwrap_or(8).clamp(1, 20) as usize;
                        let tur: Vec<String> = a["tur"].as_array().map(|x| x.iter().filter_map(|v| v.as_str().map(String::from)).collect()).unwrap_or_default();
                        let r = ara(repo, sorgu, k, &tur);
                        kutuk(repo, "mcp", sorgu, &r);
                        Some(metin_cikti(sorgu, &r))
                    }
                    "karar_oku" => {
                        let n = a["no"].as_i64().map(|x| x.to_string()).or_else(|| a["no"].as_str().map(String::from)).unwrap_or_default();
                        kutuk(repo, "mcp", &format!("karar_oku {n}"), &[]);
                        Some(karar_oku(repo, &n))
                    }
                    _ => None,
                };
                match metin {
                    Some(t) => Ok(json!({"content": [{"type": "text", "text": t}], "isError": false})),
                    None => Err((-32602, "bilinmeyen araç")),
                }
            }
            _ => Err((-32601, "bilinmeyen yöntem")),
        };
        let cevap = match sonuc {
            Ok(r) => json!({"jsonrpc": "2.0", "id": id, "result": r}),
            Err((kod, ileti)) => json!({"jsonrpc": "2.0", "id": id, "error": {"code": kod, "message": ileti}}),
        };
        let _ = writeln!(cikis, "{cevap}");
        let _ = cikis.flush();
    }
    0
}

// ---------------------------------------------------------------- giriş
fn repo_bul(verilen: Option<String>) -> PathBuf {
    if let Some(v) = verilen {
        return PathBuf::from(v);
    }
    let cwd = std::env::current_dir().unwrap_or_default();
    for aday in [cwd.clone(), cwd.join("jarvis"), cwd.join("../jarvis")] {
        if aday.join("kuyruk/senaryo-defteri.md").exists() {
            return aday;
        }
    }
    cwd
}

fn main() {
    let mut a: Vec<String> = std::env::args().skip(1).collect();
    let mut al = |ad: &str| -> Option<String> {
        let i = a.iter().position(|x| x == ad)?;
        if i + 1 < a.len() {
            let v = a.remove(i + 1);
            a.remove(i);
            Some(v)
        } else {
            None
        }
    };
    let repo = repo_bul(al("--repo"));
    let k = al("--k").and_then(|x| x.parse().ok()).unwrap_or(8usize);
    let tur: Vec<String> = al("--tur").map(|x| x.split(',').map(String::from).collect()).unwrap_or_default();
    let sorular = al("--sorular");
    let gun = al("--gun").and_then(|x| x.parse().ok()).unwrap_or(30i64);
    let json_cikti = a.iter().any(|x| x == "--json");
    a.retain(|x| x != "--json");
    let kod = match a.first().map(String::as_str) {
        Some("ara") if a.len() >= 2 => {
            let sorgu = a[1..].join(" ");
            let r = ara(&repo, &sorgu, k, &tur);
            kutuk(&repo, "cli", &sorgu, &r);
            if json_cikti {
                let v: Vec<Value> = r.iter().map(|x| json!({"tur": x.b.tur, "tarih": x.b.tarih, "adres": adres(&x.b), "baslik": x.b.baslik, "skor": x.skor, "ozet": x.ozet})).collect();
                println!("{}", json!({"sorgu": sorgu, "sonuclar": v}));
            } else {
                println!("{}", metin_cikti(&sorgu, &r));
            }
            0
        }
        Some("karar") if a.len() >= 2 => {
            println!("{}", karar_oku(&repo, &a[1]));
            0
        }
        Some("eval") => eval(&repo, &sorular.map(PathBuf::from).unwrap_or_else(|| repo.join("veri/sozlesme/hafiza-eval-sorular.jsonl"))),
        Some("kullanim") => kullanim::kos(&repo, gun, json_cikti),
        Some("mcp") => mcp(&repo),
        _ => {
            eprintln!("kullanım: hafiza ara \"<sorgu>\" [--k N] [--tur a,b] [--json] | hafiza karar <N> | hafiza eval [--sorular <yol>] | hafiza kullanim [--gun 30] [--json] | hafiza mcp   [--repo <jarvis dizini>]");
            2
        }
    };
    std::process::exit(kod);
}

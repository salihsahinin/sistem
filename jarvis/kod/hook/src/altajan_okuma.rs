//! `pretool-altajan-okuma.sh` karşılığı: alt-ajan (agent_id var) başka bağlam pencerelerini okuyamaz (çıkış 2).
//! Karar 130 B11 (2026-11-26, iş #128): alt-ajan ve oda işçisi kök `ogrenme/` altını okuyamaz ve yazamaz
//! (`Kanon/Izolasyon.lean` `ogrenmeKilidiKeser`); `ogrenme/kaynaklar` salt-okur açık kalır. Yazma araçları
//! (Edit · Write · NotebookEdit) yalnız bu satır için denetlenir; ana oturum (agent_id yok) etkilenmez.
use crate::ortak::{Ortam, Sonuc, ev_dizini, ilk_n, json_oku, py_dumps, py_isabs, py_truthy, realpath, sep, ts_yerel};
use serde_json::{Value, json};
use std::path::{Path, PathBuf};

fn kelime(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}
fn yol_kar(c: char) -> bool {
    kelime(c) || c == '.' || c == '-'
}

/// `<<-?\s*['"]?(\w+)['"]?.*?\n\1\s*$` (S|M) -> `<<HEREDOC>>` (geri-başvuru Rust regex'te yok, elle).
fn heredoc_sil(s: &str) -> String {
    let c: Vec<char> = s.chars().collect();
    let n = c.len();
    let mut cikti = String::new();
    let mut i = 0;
    while i < n {
        if c[i] == '<' && i + 1 < n && c[i + 1] == '<' && let Some(son) = heredoc_dene(&c, i + 2) {
            cikti.push_str("<<HEREDOC>>");
            i = son;
            continue;
        }
        cikti.push(c[i]);
        i += 1;
    }
    cikti
}

fn heredoc_dene(c: &[char], mut p: usize) -> Option<usize> {
    let n = c.len();
    if p < n && c[p] == '-' {
        p += 1;
    }
    while p < n && c[p].is_whitespace() {
        p += 1;
    }
    if p < n && (c[p] == '\'' || c[p] == '"') {
        p += 1;
    }
    let bas = p;
    while p < n && kelime(c[p]) {
        p += 1;
    }
    if p == bas {
        return None;
    }
    for uzun in (1..=(p - bas)).rev() {
        let kel = &c[bas..bas + uzun];
        let mut q = bas + uzun;
        if q < n && (c[q] == '\'' || c[q] == '"') {
            q += 1;
        }
        let mut i = q;
        while i < n {
            if c[i] == '\n' && i + 1 + uzun <= n && &c[i + 1..i + 1 + uzun] == kel {
                let a = i + 1 + uzun;
                let mut b = a;
                while b < n && c[b].is_whitespace() {
                    b += 1;
                }
                // açgözlü \s*, ardından $ (satır sonu ya da dize sonu) sağlayan en büyük konum
                let mut e = b;
                loop {
                    if e == n || c[e] == '\n' {
                        return Some(e);
                    }
                    if e == a {
                        break;
                    }
                    e -= 1;
                }
            }
            i += 1;
        }
    }
    None
}

fn yol_adaylari(cmd: &str) -> Vec<String> {
    let c: Vec<char> = cmd.chars().collect();
    let n = c.len();
    let mut sonuc = vec![];
    let mut p = 0;
    while p < n {
        let onceki_yasak = p > 0 && (kelime(c[p - 1]) || c[p - 1] == '@' || c[p - 1] == ':');
        if !onceki_yasak && let Some(e) = yol_dene(&c, p) {
            sonuc.push(c[p..e].iter().collect());
            p = e;
            continue;
        }
        p += 1;
    }
    sonuc
}

/// `(?:[A-Za-z]:)?/?[\w.\-]+(?:/[\w.\-]+)+` bu konumda eşleşirse bitiş konumu.
fn yol_dene(c: &[char], p: usize) -> Option<usize> {
    let n = c.len();
    let surucu_secenek: &[bool] = if p + 1 < n && c[p].is_ascii_alphabetic() && c[p + 1] == ':' { &[true, false] } else { &[false] };
    for &surucu in surucu_secenek {
        let pos = if surucu { p + 2 } else { p };
        let slash_secenek: &[bool] = if pos < n && c[pos] == '/' { &[true, false] } else { &[false] };
        for &slash in slash_secenek {
            let pos2 = if slash { pos + 1 } else { pos };
            let mut q = pos2;
            while q < n && yol_kar(c[q]) {
                q += 1;
            }
            if q == pos2 {
                continue;
            }
            let mut seg = 0;
            while q < n && c[q] == '/' {
                let mut r = q + 1;
                while r < n && yol_kar(c[r]) {
                    r += 1;
                }
                if r > q + 1 {
                    q = r;
                    seg += 1;
                } else {
                    break;
                }
            }
            if seg >= 1 {
                return Some(q);
            }
        }
    }
    None
}

/// Git Bash / Cygwin sürücü önekini Windows biçimine çevirir: `/c/x` ve `/cygdrive/c/x` -> `C:/x`.
/// Önek yoksa yol aynen döner.
fn surucu_onek_cevir(yol: &str) -> String {
    let govde = yol.strip_prefix("/cygdrive").filter(|g| g.starts_with('/')).unwrap_or(yol);
    let b = govde.as_bytes();
    if b.len() >= 2 && b[0] == b'/' && b[1].is_ascii_alphabetic() && (b.len() == 2 || b[2] == b'/') {
        let harf = (b[1] as char).to_ascii_uppercase();
        let kalan = if b.len() == 2 { "/" } else { &govde[2..] };
        return format!("{harf}:{kalan}");
    }
    yol.to_string()
}

pub fn kos(o: &Ortam) -> Sonuc {
    let mut s = Sonuc::bos();
    let Some(Value::Object(g)) = json_oku(&o.stdin_metin()) else { return s };
    let agent_id = g.get("agent_id").cloned().unwrap_or(Value::Null);
    if !py_truthy(&agent_id) {
        return s;
    }
    let arac = g.get("tool_name").and_then(Value::as_str).unwrap_or("").to_string();
    let ti = match g.get("tool_input") {
        Some(Value::Object(m)) => m.clone(),
        _ => Default::default(),
    };
    let repo = realpath(&o.repo);
    let home = ev_dizini();
    let kok: PathBuf = repo.parent().map(Path::to_path_buf).unwrap_or_default();
    let r = |p: &str| -> PathBuf { repo.join(p) };
    let yasak: Vec<PathBuf> = vec![
        home.join(".claude").join("projects"),
        kok.join("friday"),
        home.join("staj başlangıç"),
        r("core").join("durum-kapsulu.md"),
        r("core").join("pano.md"),
        r("kuyruk").join("senaryo-defteri.md"),
        r("kuyruk").join("senaryo-defteri-k100.md"),
        r("kuyruk").join("senaryo-defteri-k104.md"),
        r("kuyruk").join("senaryo-defteri-k112.md"),
        r("kuyruk").join("senaryo-defteri-k118.md"),
        r("kuyruk").join("senaryo-defteri-k124.md"),
        r("fikir-kutusu.md"),
        // eski tek dosya yolları (fark testi uyumu) + aylık kütük dizinleri (Karar 130 D23)
        r("veri").join("bronz").join("hareket-olay.jsonl"),
        r("veri").join("bronz").join("baglam-olay.jsonl"),
        r("veri").join("bronz").join("altajan-okuma-olay.jsonl"),
        r("veri").join("bronz").join("hareket-olay"),
        r("veri").join("bronz").join("baglam-olay"),
        r("veri").join("bronz").join("altajan-okuma-olay"),
        r("cc").join("gelen"),
        r("cc").join("devir"),
    ];
    let proj = format!("{}{}", home.join(".claude").join("projects").to_string_lossy(), sep());
    let tr = format!("{0}tool-results{0}", sep());
    let gercek = |yol: &str| -> String {
        let cevrik = if cfg!(windows) { surucu_onek_cevir(yol) } else { yol.to_string() };
        let yol = cevrik.as_str();
        let tam = if py_isabs(yol) { PathBuf::from(yol) } else { repo.join(yol) };
        realpath(&tam).to_string_lossy().into_owned()
    };
    let altinda = |rs: &str, y: &Path| -> bool {
        let ys = y.to_string_lossy();
        rs == ys.as_ref() || rs.starts_with(&format!("{ys}{}", sep()))
    };
    let yasak_mi = |yol: &str| -> bool {
        if yol.is_empty() {
            return false;
        }
        let rs = gercek(yol);
        if rs.contains(&tr) && rs.starts_with(&proj) {
            return false;
        }
        yasak.iter().any(|y| altinda(&rs, y))
    };
    // Karar 130 B11: kök `ogrenme/`; `yazma` doğruysa salt-okur kaynak arşivi (`ogrenme/kaynaklar`) de kapalıdır.
    let ogrenme = realpath(&kok.join("ogrenme"));
    let kaynaklar = ogrenme.join("kaynaklar");
    let ogrenme_mi = |yol: &str, yazma: bool| -> bool {
        if yol.is_empty() {
            return false;
        }
        let rs = gercek(yol);
        altinda(&rs, &ogrenme) && (yazma || !altinda(&rs, &kaynaklar))
    };
    let yazma_araci = matches!(arac.as_str(), "Edit" | "Write" | "NotebookEdit");
    let mut adaylar: Vec<String> = vec![];
    if yazma_araci {
        for k in ["file_path", "notebook_path"] {
            if let Some(Value::String(x)) = ti.get(k) {
                adaylar.push(x.clone());
            }
        }
    } else if matches!(arac.as_str(), "Read" | "Grep" | "Glob") {
        for k in ["file_path", "path"] {
            if let Some(Value::String(x)) = ti.get(k) {
                adaylar.push(x.clone());
            }
        }
    } else if arac == "Bash" {
        let ham = ti.get("command").and_then(Value::as_str).unwrap_or("");
        let cmd = heredoc_sil(ham);
        let ev = home.to_string_lossy().replace(sep(), "/");
        let cmd = cmd.replace('~', &ev).replace("$HOME", &ev).replace("${HOME}", &ev);
        adaylar = yol_adaylari(&cmd);
    }
    let mut ogr: Vec<String> = adaylar.iter().filter(|a| ogrenme_mi(a, yazma_araci)).cloned().collect();
    ogr.sort();
    ogr.dedup();
    let mut kotu: Vec<String> =
        if yazma_araci { vec![] } else { adaylar.into_iter().filter(|a| !a.is_empty() && yasak_mi(a)).collect() };
    kotu.extend(ogr.iter().cloned());
    kotu.sort();
    kotu.dedup();
    if !kotu.is_empty() {
        if o.env("JARVIS_HOOK_TEST").is_none_or(str::is_empty) {
            let sid = g.get("session_id").and_then(Value::as_str).map(|x| ilk_n(x, 36)).unwrap_or_default();
            let satir = json!({"ts": ts_yerel(), "oturum": sid, "agent_id": agent_id,
                "agent_type": g.get("agent_type").cloned().unwrap_or(Value::Null), "arac": arac,
                "reddedilen": kotu, "kaynak": "pretool-altajan-okuma.sh"});
            let _ = crate::ortak::bronz_ekle(&o.repo, "altajan-okuma-olay", &py_dumps(&satir));
        }
        s.hata = if ogr.len() == kotu.len() {
            format!("OGRENME KİLİDİ (Karar 130 B11): `ogrenme/` Salih'indir; alt-ajan ve oda işçisi okuyamaz ve yazamaz. Yalnız Salih'in konuştuğu oturum, Salih'in o konuşmadaki isteğiyle erişir. Reddedilen: {}\n", kotu.join(", "))
        } else {
            format!("ALT-AJAN OKUMA KİLİDİ (İB-83): alt-ajan başka bağlam penceresini okuyamaz (transkript · kapsül/pano/defter/kutu · kütükler · Friday · dış projeler). Reddedilen: {}\n", kotu.join(", "))
        };
        s.kod = 2;
    }
    s
}

#[cfg(test)]
mod testler {
    use super::*;
    use std::collections::HashMap;

    fn kos_json(g: Value) -> Sonuc {
        let kok = realpath(&PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("..").join("..").join(".."));
        let mut env = HashMap::new();
        env.insert("JARVIS_HOOK_TEST".to_string(), "1".to_string());
        kos(&Ortam { stdin: g.to_string().into_bytes(), repo: kok.join("jarvis"), env })
    }
    fn kok_yol(alt: &str) -> String {
        let kok = realpath(&PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("..").join("..").join(".."));
        kok.join(alt).to_string_lossy().into_owned()
    }

    /// Karar 130 B11: alt-ajan kök `ogrenme/` altını okuyamaz ve yazamaz; ana oturum etkilenmez.
    #[test]
    fn ogrenme_alt_ajana_kapali_ana_oturuma_acik() {
        let m = kok_yol("ogrenme/mufredat.md");
        let oku = |ajan: bool| {
            let mut g = json!({"tool_name": "Read", "tool_input": {"file_path": m}});
            if ajan {
                g["agent_id"] = json!("a1");
            }
            kos_json(g)
        };
        assert_eq!(oku(false).kod, 0);
        let s = oku(true);
        assert_eq!(s.kod, 2);
        assert!(s.hata.starts_with("OGRENME KİLİDİ"), "{}", s.hata);
        for arac in ["Edit", "Write"] {
            assert_eq!(kos_json(json!({"tool_name": arac, "agent_id": "a1", "tool_input": {"file_path": m}})).kod, 2);
            assert_eq!(kos_json(json!({"tool_name": arac, "tool_input": {"file_path": m}})).kod, 0);
        }
        assert_eq!(kos_json(json!({"tool_name": "Bash", "agent_id": "a1", "tool_input": {"command": "cat ../ogrenme/mufredat.md"}})).kod, 2);
        assert_eq!(kos_json(json!({"tool_name": "Bash", "agent_id": "a1", "tool_input": {"command": "echo x >> ../ogrenme/dersler/a.md"}})).kod, 2);
    }

    /// `ogrenme/kaynaklar` alt-ajana salt-okur açık; yazma kapalı. Yazma araçları başka yolda bu kilitten geçer.
    #[test]
    fn ogrenme_kaynaklar_salt_okur_ve_yazma_kapsami() {
        let k = kok_yol("ogrenme/kaynaklar/README.md");
        assert_eq!(kos_json(json!({"tool_name": "Read", "agent_id": "a1", "tool_input": {"file_path": k}})).kod, 0);
        assert_eq!(kos_json(json!({"tool_name": "Write", "agent_id": "a1", "tool_input": {"file_path": k}})).kod, 2);
        let r = kok_yol("jarvis/raporlar/x.md");
        assert_eq!(kos_json(json!({"tool_name": "Write", "agent_id": "a1", "tool_input": {"file_path": r}})).kod, 0);
        // kendi dizinindeki `ogrenme/` (ör. alan ajanı şeridi) kök `ogrenme/` değildir
        let j = kok_yol("jarvis/ogrenme/x.md");
        assert_eq!(kos_json(json!({"tool_name": "Write", "agent_id": "a1", "tool_input": {"file_path": j}})).kod, 0);
    }

    #[test]
    fn git_bash_onek_windows_bicimine_cevrilir() {
        assert_eq!(surucu_onek_cevir("/c/sistem/sistem/jarvis/core/durum-kapsulu.md"), "C:/sistem/sistem/jarvis/core/durum-kapsulu.md");
        assert_eq!(surucu_onek_cevir("/cygdrive/d/x/y"), "D:/x/y");
        assert_eq!(surucu_onek_cevir("/c"), "C:/");
        assert_eq!(surucu_onek_cevir("core/pano.md"), "core/pano.md");
        assert_eq!(surucu_onek_cevir("/cc/gelen"), "/cc/gelen");
        assert_eq!(surucu_onek_cevir("C:/x/y"), "C:/x/y");
    }

    #[cfg(windows)]
    #[test]
    fn git_bash_ve_windows_yolu_ayni_realpath() {
        let a = realpath(&PathBuf::from(surucu_onek_cevir("/c/sistem/sistem/jarvis/core/durum-kapsulu.md")));
        let b = realpath(&PathBuf::from(surucu_onek_cevir("C:/sistem/sistem/jarvis/core/durum-kapsulu.md")));
        assert_eq!(a, b);
    }
}

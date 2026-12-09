//! `hafiza kullanim`: kurulan mekanizma gerçekten kullanılıyor mu? Kaynak: tam oturum dökümleri (`~/.claude/projects/**/*.jsonl`).
//! "Koştu" ile "kullanıldı" ayrıdır: burada sayılan şey ajanın ya da Salih'in doğrudan yaptığı çağrıdır.
//! Çıktı: skill · MCP aracı · Rust ikilisi · alt-ajan türü başına çağrı sayısı, sıfır kullanımlılar, tekrar eden komut kümeleri (skill adayı, tüzük m.43).
use serde_json::Value;
use std::collections::{BTreeMap, BTreeSet};
use std::path::{Path, PathBuf};

fn jsonl_topla(d: &Path, esik: std::time::SystemTime, out: &mut Vec<PathBuf>) {
    let Ok(rd) = std::fs::read_dir(d) else { return };
    for e in rd.flatten() {
        let p = e.path();
        if p.is_dir() {
            jsonl_topla(&p, esik, out);
        } else if p.extension().is_some_and(|x| x == "jsonl") && e.metadata().and_then(|m| m.modified()).is_ok_and(|t| t >= esik) {
            out.push(p);
        }
    }
}

fn adlar(d: &Path, uzanti: Option<&str>) -> Vec<String> {
    let mut v: Vec<String> = std::fs::read_dir(d)
        .map(|rd| {
            rd.flatten()
                .filter(|e| match uzanti {
                    Some(u) => e.path().extension().is_some_and(|x| x == u),
                    None => e.path().is_dir(),
                })
                .filter_map(|e| e.path().file_stem().map(|s| s.to_string_lossy().into_owned()))
                .collect()
        })
        .unwrap_or_default();
    v.sort();
    v
}

pub fn kos(repo: &Path, gun: i64, json_cikti: bool) -> i32 {
    let ev = std::env::var("USERPROFILE").or_else(|_| std::env::var("HOME")).unwrap_or_default();
    let esik_zaman = std::time::SystemTime::now() - std::time::Duration::from_secs((gun.max(1) as u64) * 86400);
    let esik_metin = (chrono::Utc::now() - chrono::Duration::days(gun)).format("%Y-%m-%dT%H:%M:%S").to_string();
    let mut dosyalar = vec![];
    jsonl_topla(&Path::new(&ev).join(".claude/projects"), esik_zaman, &mut dosyalar);

    let skiller = adlar(&repo.join(".claude/skills"), None);
    let ikililer: Vec<String> = adlar(&repo.join("../target/release"), Some("exe"));
    let (mut skill, mut mcp, mut ikili, mut ajan): (BTreeMap<String, u32>, BTreeMap<String, u32>, BTreeMap<String, u32>, BTreeMap<String, u32>) = Default::default();
    let mut kume: BTreeMap<String, (u32, BTreeSet<String>)> = Default::default();
    let (mut toplam, mut oturumlar) = (0u32, BTreeSet::new());

    for f in &dosyalar {
        let Ok(b) = std::fs::read(f) else { continue };
        for satir in String::from_utf8_lossy(&b).split('\n') {
            if !satir.contains("\"tool_use\"") {
                continue;
            }
            let Ok(r) = serde_json::from_str::<Value>(satir) else { continue };
            if r["timestamp"].as_str().is_some_and(|t| t < esik_metin.as_str()) {
                continue;
            }
            let oturum = r["sessionId"].as_str().unwrap_or("").to_string();
            let Some(c) = r["message"]["content"].as_array() else { continue };
            for blok in c.iter().filter(|x| x["type"] == "tool_use") {
                toplam += 1;
                oturumlar.insert(oturum.clone());
                let ad = blok["name"].as_str().unwrap_or("");
                let g = &blok["input"];
                match ad {
                    "Skill" => *skill.entry(g["skill"].as_str().unwrap_or("").rsplit(':').next().unwrap_or("").to_string()).or_default() += 1,
                    "Agent" | "Task" => *ajan.entry(g["subagent_type"].as_str().unwrap_or("genel").to_string()).or_default() += 1,
                    "Bash" => {
                        let k = g["command"].as_str().unwrap_or("");
                        for i in &ikililer {
                            if k.contains(&format!("{i}.exe")) || k.contains(&format!("release/{i} ")) || k.contains(&format!("release/{i}\n")) || k.ends_with(&format!("release/{i}")) {
                                *ikili.entry(i.clone()).or_default() += 1;
                            }
                        }
                        // Komut kümesi: `cd` ve ortam ataması atlanır; ilk komut + alt komut (ör. "gh pr", "git log", "python tools/x.py").
                        let ilk = k.split(['\n', ';', '|']).map(str::trim).find(|p| !p.is_empty() && !p.starts_with("cd ") && !p.contains('=')).unwrap_or("");
                        let ilk = ilk.rsplit("&&").next().unwrap_or(ilk).trim();
                        let s: Vec<&str> = ilk.split_whitespace().filter(|x| !x.starts_with('-')).take(2).collect();
                        if s.len() == 2 && s[0].len() > 1 {
                            let e = kume.entry(format!("{} {}", s[0].rsplit('/').next().unwrap_or(s[0]), s[1].rsplit('/').next().unwrap_or(s[1]))).or_default();
                            e.0 += 1;
                            e.1.insert(oturum.clone());
                        }
                    }
                    a if a.starts_with("mcp__") => *mcp.entry(a.to_string()).or_default() += 1,
                    _ => {}
                }
            }
        }
    }
    let sifir_skill: Vec<&String> = skiller.iter().filter(|s| !skill.contains_key(*s)).collect();
    let sifir_ikili: Vec<&String> = ikililer.iter().filter(|s| !ikili.contains_key(*s)).collect();
    let mut adaylar: Vec<(&String, &(u32, BTreeSet<String>))> = kume.iter().filter(|(_, v)| v.1.len() >= 3 && v.0 >= 8).collect();
    adaylar.sort_by(|a, b| b.1.0.cmp(&a.1.0));
    adaylar.truncate(15);

    if json_cikti {
        println!(
            "{}",
            serde_json::json!({"gun": gun, "oturum": oturumlar.len(), "arac_cagrisi": toplam, "skill": skill, "mcp": mcp, "ikili": ikili, "alt_ajan": ajan,
            "sifir_skill": sifir_skill, "sifir_ikili": sifir_ikili, "komut_kumesi": adaylar.iter().map(|(k, v)| serde_json::json!({"komut": k, "n": v.0, "oturum": v.1.len()})).collect::<Vec<_>>()})
        );
        return 0;
    }
    let sirali = |m: &BTreeMap<String, u32>| {
        let mut v: Vec<(&String, &u32)> = m.iter().collect();
        v.sort_by(|a, b| b.1.cmp(a.1));
        v.iter().map(|(k, n)| format!("{k} {n}")).collect::<Vec<_>>().join(" · ")
    };
    println!("hafiza kullanim: son {gun} gün · {} oturum · {toplam} araç çağrısı (yalnız bu makinenin dökümleri)", oturumlar.len());
    println!("SKILL: {}", sirali(&skill));
    println!("SIFIR SKILL ({}): {}", sifir_skill.len(), sifir_skill.iter().map(|s| s.as_str()).collect::<Vec<_>>().join(" · "));
    println!("MCP: {}", sirali(&mcp));
    println!("IKILI: {}", sirali(&ikili));
    println!("SIFIR IKILI ({}): {}", sifir_ikili.len(), sifir_ikili.iter().map(|s| s.as_str()).collect::<Vec<_>>().join(" · "));
    println!("ALT-AJAN: {}", sirali(&ajan));
    println!("KOMUT KÜMESİ (≥8 çağrı, ≥3 oturum; skill adayı m.43):");
    for (k, v) in adaylar {
        println!("  {k}: {} çağrı, {} oturum", v.0, v.1.len());
    }
    0
}

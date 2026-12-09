//! `antigravity-kopru [--kok <dizin>] <olay>`: Antigravity hook yükünü Claude Code biçimine çevirip kök dispatcher'ı
//! (`dispatch::kos`) aynı süreçte koşturur, sonucu Antigravity'nin beklediği JSON'a geri çevirir (Karar 101 EK: harness
//! eklenince yalnız dispatcher katmanı değişir; ajan hook'ları değişmez). Kayıt: kök `.agents/hooks.json`.
//! Sözleşme kaynağı: antigravity.google/docs/hooks (AS-OF 2026-12-06) + bu makinede sonda ölçümü (2026-12-06).
//!
//! Olay eşlemesi: SessionStart → SessionStart · PreInvocation → UserPromptSubmit (yalnız yeni kullanıcı girdisinde) ·
//! PreToolUse → PreToolUse · PostToolUse → PostToolUse · Stop → Stop.
//! Araç eşlemesi: run_command → Bash · read_file → Read · write_file → Write · edit_file → Edit ·
//! invoke_subagent → Agent · search_web → WebSearch; kalan adlar aynen geçer.
//! Alt ajan: `rootConversationId` ≠ `conversationId` ise `agent_id` = `conversationId` (alt-ajan frenleri böyle tetiklenir).
use jarvis_hook::{Ortam, dispatch};
use serde_json::{Value, json};
use std::collections::hash_map::DefaultHasher;
use std::hash::{Hash, Hasher};
use std::io::{Read, Write};
use std::path::PathBuf;
use std::process::ExitCode;

/// Windows yolu: sürücü harfi büyük, `\\?\` öneki yok (dispatcher kök ile cwd'yi önek olarak karşılaştırır).
fn yol_duzelt(y: &str) -> String {
    let y = y.strip_prefix(r"\\?\").unwrap_or(y);
    let mut h = y.chars();
    match (h.next(), h.next()) {
        (Some(a), Some(':')) => format!("{}:{}", a.to_ascii_uppercase(), &y[2..]),
        _ => y.to_string(),
    }
}

fn metin<'a>(g: &'a Value, anahtar: &str) -> &'a str {
    g.get(anahtar).and_then(Value::as_str).unwrap_or("")
}

/// Antigravity araç çağrısını Claude Code `tool_name` + `tool_input` çiftine çevirir.
fn arac_cevir(ad: &str, a: &Value) -> (String, Value) {
    let al = |k: &str| a.get(k).cloned().unwrap_or(Value::Null);
    match ad {
        "run_command" => ("Bash".into(), json!({"command": al("CommandLine"), "description": al("toolSummary")})),
        "read_file" => ("Read".into(), json!({"file_path": al("Path")})),
        "write_file" => ("Write".into(), json!({"file_path": al("Path"), "content": al("Content")})),
        "edit_file" => {
            ("Edit".into(), json!({"file_path": al("Path"), "old_string": al("Target"), "new_string": al("Replacement")}))
        }
        "invoke_subagent" => {
            let ilk = a.get("Subagents").and_then(Value::as_array).and_then(|d| d.first()).cloned().unwrap_or(Value::Null);
            ("Agent".into(), json!({
                "prompt": ilk.get("Prompt").cloned().unwrap_or(Value::Null),
                "subagent_type": ilk.get("TypeName").cloned().unwrap_or(Value::Null),
                "description": ilk.get("Role").cloned().unwrap_or(Value::Null),
            }))
        }
        "search_web" => ("WebSearch".into(), json!({"query": al("query")})),
        _ => (ad.to_string(), a.clone()),
    }
}

/// Aynı konuşmada kullanıcı girdisi değişti mi; değiştiyse yeni özeti kaydeder.
fn girdi_yeni(konusma: &str, girdi: &str) -> bool {
    let mut h = DefaultHasher::new();
    girdi.hash(&mut h);
    let ozet = format!("{:x}", h.finish());
    let dizin = std::env::temp_dir().join("jarvis-antigravity");
    let _ = std::fs::create_dir_all(&dizin);
    let ad: String = konusma.chars().filter(|c| c.is_ascii_alphanumeric() || *c == '-').collect();
    let dosya = dizin.join(format!("{ad}.girdi"));
    let eski = std::fs::read_to_string(&dosya).unwrap_or_default();
    if eski == ozet {
        return false;
    }
    let _ = std::fs::write(&dosya, &ozet);
    true
}

fn sistem_mesaji(m: &str) -> Value {
    json!({"injectSteps": [{"systemMessage": {"systemMessage": m, "metadata": {"source": "jarvis-hook"}}}]})
}

/// Claude Code araç adını Antigravity araç adına çevirir (ajan tanımı `tools` listesi için).
/// Kaynak: antigravity.google/docs/hooks "Supported tools" (AS-OF 2026-12-06). Arama aracı yok; Grep ve Glob kabuğa düşer.
fn arac_adi(claude: &str) -> &'static str {
    match claude {
        "Read" => "read_file",
        "Write" | "NotebookEdit" => "write_file",
        "Edit" => "edit_file",
        "Bash" | "Grep" | "Glob" => "run_command",
        "WebSearch" | "WebFetch" => "search_web",
        "Task" | "Agent" => "invoke_subagent",
        a if a.starts_with("mcp__") => "call_mcp_tool",
        _ => "",
    }
}

/// `antigravity-kopru uret <ajan dizini>`: ajanın Claude Code alt ajan tanımlarından `<ajan>/.agents/agents/*.md` üretir.
/// Gövde aynen kalır; yalnız ön-yazı Antigravity şemasına çevrilir. Model: opus ve sonnet → pro, haiku → flash.
fn uret(ajan_dir: &std::path::Path) -> ExitCode {
    let kaynak = ajan_dir.join(".claude").join("agents");
    let hedef = ajan_dir.join(".agents").join("agents");
    let _ = std::fs::create_dir_all(&hedef);
    let Ok(liste) = std::fs::read_dir(&kaynak) else {
        eprintln!("ajan dizini okunamadı: {}", kaynak.display());
        return ExitCode::from(1);
    };
    for d in liste.flatten() {
        let yol = d.path();
        if yol.extension().and_then(|e| e.to_str()) != Some("md") {
            continue;
        }
        let t = std::fs::read_to_string(&yol).unwrap_or_default().replace("\r\n", "\n");
        let Some(kalan) = t.strip_prefix("---\n") else { continue };
        let Some(son) = kalan.find("\n---\n") else { continue };
        let (on, govde) = (&kalan[..son], &kalan[son + 5..]);
        let alan = |ad: &str| {
            on.lines().find_map(|s| s.strip_prefix(&format!("{ad}:")).map(|v| v.trim().to_string())).unwrap_or_default()
        };
        let ad = alan("name");
        let mut araclar: Vec<&str> = Vec::new();
        for a in alan("tools").split(',') {
            let c = arac_adi(a.trim());
            if !c.is_empty() && !araclar.contains(&c) {
                araclar.push(c);
            }
        }
        let model = match alan("model").as_str() {
            "haiku" => "flash",
            "opus" | "sonnet" => "pro",
            _ => "inherit",
        };
        let mut c = String::from("---\n");
        c.push_str(&format!("name: {ad}\n"));
        c.push_str(&format!("description: {}\n", serde_json::to_string(&alan("description")).unwrap_or_default()));
        c.push_str("tools:\n");
        for a in &araclar {
            c.push_str(&format!("  - {a}\n"));
        }
        c.push_str("subagent: true\nmainAgent: false\n");
        c.push_str(&format!("model: {model}\ncommandExecutionPolicy: sandbox\n---\n"));
        c.push_str(&format!(
            "<!-- üretildi: antigravity-kopru uret; kaynak: Claude Code alt ajan tanımı {ad}.md; elle düzenleme, kaynağı değiştirip yeniden üret -->\n"
        ));
        c.push_str(govde);
        let cikis = hedef.join(format!("{ad}.md"));
        match std::fs::write(&cikis, c) {
            Ok(()) => println!("{} araçlar={:?} model={model}", cikis.display(), araclar),
            Err(e) => eprintln!("yazılamadı {}: {e}", cikis.display()),
        }
    }
    ExitCode::SUCCESS
}

fn main() -> ExitCode {
    let mut argv: Vec<String> = std::env::args().skip(1).collect();
    let mut kok: Option<PathBuf> = None;
    if argv.first().map(String::as_str) == Some("--kok") && argv.len() >= 2 {
        kok = Some(PathBuf::from(&argv[1]));
        argv.drain(0..2);
    }
    let olay = argv.first().cloned().unwrap_or_default();
    if olay == "uret" {
        return uret(std::path::Path::new(argv.get(1).map(String::as_str).unwrap_or(".")));
    }
    // Kök: --kok > ikilinin yeri (<kök>/target/release/) > cwd.
    let kok = kok
        .or_else(|| std::env::current_exe().ok().and_then(|p| p.ancestors().nth(3).map(PathBuf::from)))
        .unwrap_or_else(|| std::env::current_dir().unwrap_or_default());
    let kok = PathBuf::from(yol_duzelt(&kok.to_string_lossy()));

    let mut ham = Vec::new();
    let _ = std::io::stdin().read_to_end(&mut ham);
    let g: Value = serde_json::from_slice(&ham).unwrap_or(Value::Null);

    let konusma = metin(&g, "conversationId");
    let kok_konusma = metin(&g, "rootConversationId");
    let mut c = json!({
        "session_id": if kok_konusma.is_empty() { konusma } else { kok_konusma },
        "transcript_path": metin(&g, "transcriptPath"),
        "cwd": yol_duzelt(metin(&g, "cwd")),
        "harness": "antigravity",
        "model": metin(&g, "modelName"),
    });
    if !kok_konusma.is_empty() && kok_konusma != konusma {
        c["agent_id"] = json!(konusma);
        c["agent_type"] = json!("antigravity-subagent");
    }

    let claude_olay = match olay.as_str() {
        "SessionStart" => {
            c["source"] = json!("startup");
            "SessionStart"
        }
        "PreInvocation" => {
            let girdi = metin(&g, "lastUserInput");
            if girdi.is_empty() || !girdi_yeni(konusma, girdi) {
                print!("{{}}");
                return ExitCode::SUCCESS;
            }
            c["prompt"] = json!(girdi);
            "UserPromptSubmit"
        }
        "PreToolUse" | "PostToolUse" => {
            let ad = g.pointer("/toolCall/name").and_then(Value::as_str).unwrap_or("");
            let args = g.pointer("/toolCall/args").cloned().unwrap_or(json!({}));
            let (tool_name, tool_input) = arac_cevir(ad, &args);
            c["tool_name"] = json!(tool_name);
            c["tool_input"] = tool_input;
            c["tool_use_id"] = g.pointer("/toolCall/id").cloned().unwrap_or(Value::Null);
            c["antigravity_tool"] = json!(ad);
            if olay == "PostToolUse" {
                c["tool_response"] = g.get("result").cloned().unwrap_or(Value::Null);
            }
            if olay == "PreToolUse" { "PreToolUse" } else { "PostToolUse" }
        }
        "Stop" => {
            c["stop_hook_active"] = g.get("continuationActive").cloned().unwrap_or(json!(false));
            "Stop"
        }
        _ => {
            print!("{{}}");
            return ExitCode::SUCCESS;
        }
    };
    c["hook_event_name"] = json!(claude_olay);

    let o = Ortam { stdin: serde_json::to_vec(&c).unwrap_or_default(), repo: kok, env: std::env::vars().collect() };
    let s = dispatch::kos(claude_olay, &o);
    let cikti = String::from_utf8_lossy(&s.cikti).trim().to_string();
    let hata = s.hata.trim().to_string();
    // Claude Code hook'u karar JSON'u basmış olabilir (hookSpecificOutput.permissionDecision).
    let karar_json: Value = serde_json::from_str(&cikti).unwrap_or(Value::Null);

    let yanit = match olay.as_str() {
        "SessionStart" => {
            if cikti.is_empty() { json!({}) } else { sistem_mesaji(&cikti) }
        }
        "PreInvocation" => {
            if s.kod == 2 {
                json!({"injectSteps": [{"errorMessage": {"userMessage": hata}}], "terminationBehavior": "terminate"})
            } else if cikti.is_empty() {
                json!({})
            } else {
                sistem_mesaji(&cikti)
            }
        }
        "PreToolUse" => {
            let izin = karar_json.pointer("/hookSpecificOutput/permissionDecision").and_then(Value::as_str).unwrap_or("");
            let neden = karar_json
                .pointer("/hookSpecificOutput/permissionDecisionReason")
                .and_then(Value::as_str)
                .unwrap_or(&hata)
                .to_string();
            if s.kod == 2 || izin == "deny" {
                json!({"decision": "deny", "reason": neden})
            } else if izin == "ask" {
                json!({"decision": "ask", "reason": neden})
            } else {
                json!({"decision": "allow"})
            }
        }
        "Stop" => {
            let surdur = s.kod == 2 && g.get("continuationActive").and_then(Value::as_bool) != Some(true);
            if surdur { json!({"decision": "continue", "reason": hata}) } else { json!({"decision": "allow"}) }
        }
        _ => json!({}),
    };
    let _ = std::io::stdout().write_all(yanit.to_string().as_bytes());
    // Engel dışı hook uyarıları Antigravity günlüğüne düşsün diye stderr'e aynen geçer.
    if s.kod != 2 && !hata.is_empty() {
        let _ = std::io::stderr().write_all(hata.as_bytes());
    }
    ExitCode::SUCCESS
}

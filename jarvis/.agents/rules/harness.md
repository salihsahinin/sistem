---
trigger: always_on
description: "Antigravity harness eşlemesi: kanondaki Claude Code araç, model ve mekanizma adlarının bu harness'teki karşılıkları."
---

# Harness eşlemesi: Antigravity (Salih 2026-12-06, deneme süresi)

Kanon (`AGENTS.md`, `core/`, skill'ler) Claude Code sözlüğüyle yazıldı. Bu oturum Antigravity'de koşuyor. Kanonda geçen adı aşağıdaki karşılığıyla uygula; kanon dosyalarını bu yüzden değiştirme.

## Rol ve model

- Çalışma klasörü `jarvis/` olan Antigravity oturumu **ana-sıra** oturumdur; kanonda "ana-sıra = Claude Code" geçen yerde bu oturum kastedilir.
- Kanonda "en güçlü model" ya da "Fable" geçen yerde bu harness'te seçili en güçlü model kastedilir (Salih 2026-12-06: eşit sayılır).
- İşçi kademesi: kanondaki Opus ve Sonnet işçisi → `pro` kademesi alt ajan; Haiku işçisi → `flash` kademesi alt ajan.

## Araç adları

| Kanonda (Claude Code) | Bu harness'te |
|---|---|
| Read | `read_file` |
| Write | `write_file` |
| Edit | `edit_file` |
| Bash | `run_command` |
| Grep, Glob | `run_command` içinde `rg` ya da `ls` |
| WebSearch, WebFetch | `search_web`, gerekirse `browser` alt ajanı |
| Agent, Task (alt ajan) | `invoke_subagent`; kayıtlı ajanlar `hakem`, `hakem-kidemli`, `atlas`, `sokrates` |
| Skill aracı, `/<skill>` | aynı adla skill; `/<skill>` ya da skill'in `SKILL.md` dosyasını oku |
| AskUserQuestion | `ask_question` |
| SendUserFile | dosyanın tam mutlak yolunu ver; görsel ise artifact olarak göster |
| MCP aracı (`mcp__sunucu__arac`) | `call_mcp_tool` (sunucu `context7`) |
| ScheduleWakeup, CronCreate | `schedule` |

## Bu harness'te olmayan mekanizmalar

- **Oda modu (`oda_*` araçları) yok.** Çok ajanlı iş: plan sohbette yazılır, görev başına bir `invoke_subagent` açılır (yazan işçi için `Workspace: branch`), geniş işte `/swarm`. Her görev durum kütüğüne iş olarak yazılır: `../target/release/durum.exe ac --alan jarvis --is ".." --sonraki ".." --oturum <ad>`. Hakem ayrı alt ajandır; yapan ölçmez.
- **Graf paneli yok.** Graf istenirse `../target/release/durum.exe graf --alan jarvis --metin`.
- **Kalıcı hafıza:** yazma yeri `~/.claude/projects/C--sistem-sistem/memory/`; dosya başına tek olgu, ön-yazı (`name`, `description`, `metadata.type`), sonra `MEMORY.md` dizinine tek satır. Okuma dizini `kullanici` kuralında.
- **Hareket kütüğü:** `hareket-tablo` Claude Code transkriptini okur; Antigravity oturumunun araç çağrıları kütüğe inmez. Seans kapanışında bu adım "atlandı" diye raporlanır.

## Hook'lar

Kök `.agents/hooks.json` → `target/release/antigravity-kopru.exe` → aynı dispatcher, aynı ajan hook'ları. Bir araç çağrısı "TEL" ya da "kilit" gerekçesiyle reddedilirse bu kanon frenidir; başka yoldan aşma, gerekçeyi Salih'e bildir.

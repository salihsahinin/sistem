# rea repo anlatımı: REA (Reverse Engineer Anything)

AS-OF 2026-11-26 · kaynak: `C:\sistem\dis-repolar\rea` (klon, `--depth 50`, HEAD `68e1ec3`, sürüm `rea-agents` 6.10.1 `package.json`) · Salih beyanı: "bu repoyu indir anla bana da anlat"

## 1. Tek cümle

REA, bir yapay zekâ ajanına (Claude Code, Codex, Cursor) **kaynak kodu olmayan bir uygulamanın nasıl çalıştığını** inceletmek için yazılmış bir **MCP sunucusu + CLI**'dir. Ajan "Notes uygulamasında arama nasıl çalışıyor?" diye sorar; REA ikili dosyayı ya da paketi yerelde inceler, kanıt (Evidence) döndürür; ajan bu kanıtla açıklama yapar ya da benzer özelliği kendi projesine yazar.

## 2. Bileşenler (dışarıdan içe)

| Katman | Dizin | Ne yapar |
|---|---|---|
| Giriş | `src/main.ts`, `src/cli.ts` | stdio ya da HTTP üzerinden MCP sunucusunu başlatır; aynı iş akışları CLI komutu olarak da çağrılır |
| Adaptör (MCP) | `src/server/` | araç kaydı (`contractToolBindings.ts`), sonucu bağlam bütçesine sığdırma (`ToolResultDelivery.ts`), aşamalı katalog (`ProgressiveToolCatalog.ts`) |
| Uygulama | `src/application/` (299 öğe) | ortak iş akışları: ör. `javascript/JavaScriptApplicationService.ts` Electron uygulamasının modül grafiğini çıkarır |
| Alan | `src/domain/` (563 öğe) | anlamlar ve sözleşmeler: hata cebri (`analysisError*`), limitler, anlık görüntü (snapshot), Evidence |
| Bileşim | `src/composition/` | hangi sağlayıcının hangi işe bağlandığını kurar (`binary.ts`, `frida.ts`, `pcap.ts` …) |
| Sağlayıcı adaptörleri | `src/hopper/`, `src/ghidra/`, `src/ida/`, `src/kuna/`, `src/dotnet/`, `src/android/` … | dış analiz motorlarıyla konuşan kod |
| Köprüler | `bridge/` (Python) | motorun içinde koşan betikler; ör. `hopper_bridge.py` Hopper'ın Python iş parçacığında koşar, REA'ya soket + rastgele token ile bağlanır |
| Üçüncü parti | `third_party/` (git submodule) | binwalk, unblob (firmware açma), wakaru (JS çözme), jadx (Android) |
| Ajan talimatı | `.agents/skills/reverse-engineer-anything/SKILL.md` (489 satır) | ajana "hangi hedefte hangi araçla başla" yönlendirmesi |

Bağımlılık yönü içe doğrudur (`AGENTS.md` "Architecture"): alan → sağlayıcı adaptörü → uygulama → CLI/MCP adaptörü. Bu, **hexagonal (ports and adapters)** mimarisidir; `src/ports/` dizini adını buradan alır.

## 3. Bir isteğin yolu (örnek: Electron uygulaması)

1. Ajan MCP aracını çağırır (ya da terminalde `rea analyze-javascript-application <yol> --json`).
2. `src/server/` girdiyi şemaya göre doğrular, iş için kaynak limiti verir (admission).
3. `src/application/javascript/` ASAR/dizini okur, modülleri, import'ları, Electron sınırlarını (renderer → preload → IPC → main) çıkarır.
4. Sonuç **Evidence** kaydıdır: gözlem, türetme, çıkarım ve bilinmeyen ayrı etiketlenir (`AGENTS.md` ilk paragraf).
5. Sonuç ajanın bağlam bütçesini aşıyorsa kırpılır ama tamamı geri çağrılabilir saklanır.

Native ikili dosyada 2. adımdan sonra iş Hopper / Ghidra / IDA / Kuna'ya gider; dönen şey pseudocode + assembly'dir.

## 4. Tasarımın dikkat çeken üç kararı

1. **Token önce:** performans sırası "1. ajan token'ı, 2. analiz süresi, 3. CPU/bellek" (`AGENTS.md` "Performance"). Gerekçe: ajanın her istekte tüm araç şemalarını taşıması pahalı.
2. **Hot/cold katalog:** `REA_MCP_TOOL_CATALOG_PROFILE=hot-cold` açılınca başta yalnız 5 araç ilan edilir; diğerleri `discover_tools` ile istek anında yüklenir (`docs/reference/mcp-contracts.md` §Hot/cold). Bu oturumdaki `ToolSearch` ertelenmiş araç mekanizmasının sunucu tarafı karşılığı.
3. **Bilinmeyen = bilinmeyen:** çözülemeyen kimlik "yok" sayılmaz, `unknown` olarak taşınır; hatalar etiketli `Result` cebriyle modellenir.

## 5. Hacim (ölçüm, bu klon)

- `src/` altında 4.910 `.ts` dosyası, bunların 1.647'si test; test dışı ~838 bin satır (`find … | wc -l`).
- Son 50 commit 2026-11-26 10:25 ile 2026-11-27 03:43 (+0800) arasında: proje çok hızlı akıyor.
- README "400.000 GitHub yıldızı" diyor: repo içi iddia, doğrulanmadı `[?]`.

## 6. Kapsam notu

REA bir tersine mühendislik aracıdır. Lisans MIT; ticari motorlar (IDA, Hopper) kullanıcının kendi lisansıyla çalışır (`README.md` "License", `DISCLAIMER.md`).

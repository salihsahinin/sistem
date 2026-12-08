"""Antigravity hook sondası (2026-12-06; Salih: tam eşdeğerlik hedefi, ilk dilim).

Amaç: Antigravity'nin `.agents/hooks.json` kayıtlarını bu makinede gerçekten
ateşleyip ateşlemediğini ölçmek. Karar vermez, engellemez; yalnız stdin'deki
olay yükünü `ortak/antigravity-sonda.jsonl` dosyasına ekler ve olayın
istediği en küçük geçerli çıktıyı basar.

  python bin/antigravity-sonda.py <olay>

Sonda geçince bu dosyanın yerini hook-dispatch'in Antigravity uyarlayıcısı alır.
"""
import json
import pathlib
import sys
import time

KOK = pathlib.Path(__file__).resolve().parent.parent
KUTUK = KOK / "ortak" / "antigravity-sonda.jsonl"


def main():
    olay = sys.argv[1] if len(sys.argv) > 1 else "?"
    ham = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    try:
        yuk = json.loads(ham) if ham.strip() else {}
    except json.JSONDecodeError:
        yuk = {"_ham": ham[:2000]}
    arac = (yuk.get("toolCall") or {}).get("name")
    kayit = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "olay": olay,
        "hookEventName": yuk.get("hookEventName"),
        "arac": arac,
        "model": yuk.get("modelName"),
        "cwd": yuk.get("cwd"),
        "konusma": yuk.get("conversationId"),
        "anahtarlar": sorted(yuk.keys()),
        "arac_arg_anahtar": sorted(((yuk.get("toolCall") or {}).get("args") or {}).keys()),
    }
    KUTUK.parent.mkdir(parents=True, exist_ok=True)
    with KUTUK.open("a", encoding="utf-8") as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")
    cikti = {"decision": "allow"} if olay == "PreToolUse" else {}
    sys.stdout.write(json.dumps(cikti))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""TTS License Audit — check whether a TTS stack may be monetized.

Four licenses decide it: code, model weights, voice, and output.
"Free to generate" is not "free to monetize".

Usage:
    python3 tts_audit.py elevenlabs
    python3 tts_audit.py omnivoice capcut gemini
    python3 tts_audit.py --list
    python3 tts_audit.py --json libra-tts

Verdicts: AMAN (safe), WASPADA (caution, conditions apply),
JANGAN (do not monetize). Data in data/tools.json, re-verified
against official vendor pages on the date stored in that file.
Not legal advice.
"""
import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "tools.json"
ICON = {"AMAN": "✅", "WASPADA": "⚠️", "JANGAN": "⛔"}


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def find(db, query):
    q = query.strip().lower().replace("_", "-")
    for tool in db["tools"]:
        names = [tool["id"], tool["name"].lower()] + tool["aliases"]
        if q in names or any(q == n.replace(" ", "-") for n in names):
            return tool
    for tool in db["tools"]:
        if q in tool["name"].lower() or any(q in a for a in tool["aliases"]):
            return tool
    return None


def show(tool, checked):
    print(f"\n{ICON[tool['verdict']]} {tool['name']} — {tool['verdict']}")
    for layer in ("code", "weights", "voice", "output"):
        print(f"  {layer:<8} {tool['layers'][layer]}")
    print(f"  why      {tool['reason']}")
    print(f"  source   {tool['source']} (checked {checked})")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tools", nargs="*", help="tool/model names, e.g. elevenlabs omnivoice")
    ap.add_argument("--list", action="store_true", help="list supported tools")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args(argv)
    db = load()

    if args.list or not args.tools:
        print(f"Supported tools (license data checked {db['checked']}):")
        for t in db["tools"]:
            print(f"  {ICON[t['verdict']]} {t['id']:<18} {t['name']} — {t['verdict']}")
        if not args.tools and not args.list:
            print("\nRun: python3 tts_audit.py <tool> [tool...]")
        return 0

    results, missing = [], []
    for q in args.tools:
        tool = find(db, q)
        (results if tool else missing).append(tool or q)

    if args.json:
        print(json.dumps({"checked": db["checked"], "results": results,
                          "unknown": missing}, indent=2, ensure_ascii=False))
    else:
        for tool in results:
            show(tool, db["checked"])
        for q in missing:
            print(f"\n❓ {q} — not in the database yet. Check the four licenses "
                  "manually with skills/tts-license-audit/SKILL.md, and open an "
                  "issue/PR with the official license link.")
        print("\nNot legal advice. Terms change; re-check the source link "
              "before you monetize.")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())

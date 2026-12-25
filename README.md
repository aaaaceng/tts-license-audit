# tts-license-audit

**Can you legally monetize that AI voice? Check before you upload.**

Faceless creators lose videos, channels, and sponsor deals over one quiet trap:
*"free to generate" is not "free to monetize."* A TTS stack is governed by
**four separate licenses** — code, model weights, the voice itself, and the
generated output — and any one of them can block commercial use while the
others look fine.

`tts-license-audit` is a tiny zero-dependency CLI plus an AI-agent skill that
audits all four layers and gives a dated verdict:

- ✅ **AMAN** — safe to monetize under the stated conditions
- ⚠️ **WASPADA** — caution: conditions, regions, or unclear text apply
- ⛔ **JANGAN** — do not monetize with this plan/model

## Quick start

No install, Python 3.8+ only:

```bash
git clone https://github.com/aaaaceng/tts-license-audit
cd tts-license-audit
python3 tts_audit.py elevenlabs
python3 tts_audit.py omnivoice capcut gemini libra-tts
python3 tts_audit.py --list
python3 tts_audit.py --json elevenlabs   # for scripts and agents
```

Example output:

```text
⛔ ElevenLabs (Free plan) — JANGAN
  code     Hosted service, no code license granted
  weights  Hosted service, no weights license granted
  voice    Preset voices usable only within plan terms; cloning needs consent
  output   Free plan has NO commercial license; non-commercial only...
  why      Monetized video, ads, sponsorship, affiliate or client work on
           free-plan audio violates ElevenLabs terms...
  source   https://elevenlabs.io/pricing (checked 2026-12-25)
```

## Supported tools

License facts re-verified against official vendor pages / model cards on
**2026-12-25**. Terms change without notice — always re-check the source.

| Tool | Verdict for monetization | The catch |
| --- | --- | --- |
| ElevenLabs Free | ⛔ JANGAN | No commercial license; upgrading later does not fix free-plan audio |
| ElevenLabs paid (Starter+) | ✅ AMAN | Commercial license for audio generated while subscribed |
| OmniVoice weights | ⛔ JANGAN | Code Apache-2.0, but pretrained weights are CC-BY-NC |
| Libra-TTS | ✅ AMAN | Code and weights Apache-2.0, Indonesian included |
| Gemini TTS | ⚠️ WASPADA | Google claims no ownership; free-tier data terms + regional rules |
| CapCut TTS | ⚠️ WASPADA | FAQ says commercial OK; materials license is narrower |
| Fish Audio Free | ⛔ JANGAN | Personal, non-commercial only |
| MiniMax Audio Free | ⛔ JANGAN | Personal use with attribution; commercial starts on paid plans |

Full four-layer detail lives in [`data/tools.json`](data/tools.json).

## AI-agent skill

[`skills/tts-license-audit/SKILL.md`](skills/tts-license-audit/SKILL.md)
packages the full audit workflow for AI agents (Claude Code, Cursor, Copilot,
and other `SKILL.md`-compatible tools): split the stack into four licenses,
verify on official pages with dates, check voice-cloning consent, model quota
and cost per video, and build an evidence file before ads, sponsorships, or
affiliate links go live. Tuned for Indonesian narration; the licensing
principles apply in any language.

## Honest limits

- This is a dated snapshot, not a live license oracle and **not legal advice**.
- Only the tools above are in the database. Unknown tools get a manual-audit
  pointer, never a guessed verdict.
- Voice rights are separate: clone only your own voice or a voice you have
  explicit permission to use, whatever the software license says.
- Prices and quotas are deliberately not hard-coded; they change too often.
  The skill teaches how to verify them on the day you decide.

## Contributing

Found a tool that should be audited, or a license that changed? Open an issue
or PR with the **official** license/pricing/model-card link and the date you
checked it. Verdicts without an official source are not merged.

## License

MIT. The audit data summarizes third-party terms; those terms belong to their
owners and the linked source always wins.

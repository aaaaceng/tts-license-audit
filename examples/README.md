# Examples

```bash
# One tool
python3 tts_audit.py elevenlabs

# Compare a whole shortlist before choosing a voice stack
python3 tts_audit.py elevenlabs omnivoice libra-tts gemini capcut

# Machine-readable verdicts for scripts / AI agents
python3 tts_audit.py --json fish-audio-free minimax-free

# Everything in the database
python3 tts_audit.py --list
```

Exit code is `1` when a queried tool is unknown, so CI or an agent can stop
and audit it manually instead of guessing.

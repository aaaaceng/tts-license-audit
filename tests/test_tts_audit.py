import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(*args):
    return subprocess.run([sys.executable, str(ROOT / "tts_audit.py"), *args],
                          capture_output=True, text=True)


def test_known_verdicts():
    out = run("--json", "elevenlabs", "libra-tts", "omnivoice")
    assert out.returncode == 0
    verdicts = {r["id"]: r["verdict"] for r in json.loads(out.stdout)["results"]}
    assert verdicts == {"elevenlabs-free": "JANGAN",
                        "libra-tts": "AMAN", "omnivoice": "JANGAN"}


def test_unknown_tool_fails_loudly():
    out = run("no-such-tts")
    assert out.returncode == 1 and "not in the database" in out.stdout


def test_every_tool_has_four_layers_and_source():
    db = json.loads((ROOT / "data/tools.json").read_text())
    for t in db["tools"]:
        assert set(t["layers"]) == {"code", "weights", "voice", "output"}
        assert t["source"].startswith("https://") and t["verdict"] in {
            "AMAN", "WASPADA", "JANGAN"}

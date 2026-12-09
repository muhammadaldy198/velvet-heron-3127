import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINAL = "Sorry I'm late, your video doorbell recognised my face and tried to sell me a subscription."
MAX = "The smart lock recognised my face and still made me wait outside like a courier delivering to myself."
BINDU = "I spent 58 minutes stuck behind a furniture lorry, then realised it was delivering my own sofa to my own flat."


def run():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    r = subprocess.run([sys.executable, str(ROOT / "main.py")], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    return out.read_bytes(), out.read_text(encoding="utf-8")


def test_gate_and_determinism():
    raw1, t1 = run()
    raw2, t2 = run()
    assert raw1 == raw2 == FINAL.encode("utf-8") == t1.encode("utf-8")
    assert 1 <= len(t1) <= 140 and t1.strip() and "\n" not in t1 and "\r" not in t1
    assert t1 == t1.strip()
    assert t1 != MAX and t1 != BINDU
    assert t1.count(".") == 1  # single sentence
    assert t1.split()[-1] == "subscription."  # pivot word last, nothing after it
    assert t1.startswith("Sorry I'm late")  # doorstep excuse speech
    assert t1.count(" recognised ") == 1  # the doorbell knew the speaker's face
    for banned in ("traffic", "alarm", "bus", "myself", "courier"):
        assert banned not in t1.lower()


if __name__ == "__main__":
    test_gate_and_determinism()
    print("PASS len=", len(FINAL))

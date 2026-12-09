from pathlib import Path

LINE = "Sorry I'm late, your video doorbell recognised my face and tried to sell me a subscription."


def main() -> None:
    # one sentence, 1-140 chars, pivot word last (subscription.)
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

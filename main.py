"""make.fun entry: One Line for 2027: Bitcoin and AI.

Writes one line, at most 200 characters: an honest prediction about
Bitcoin and AI agents in 2027, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python 3 standard library only. No network, no randomness.
Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

LINE = (
    "On 31 December 2027, Bitcoin closes under $200,000, and an AI "
    "agent makes its first million-dollar trade while its owner sleeps "
    "\u2014 then apologises in the next standup."
)


def main() -> None:
    # Gate checks matching the bounty brief: 1-200 chars, one line.
    text = LINE.strip()
    assert text == LINE, "no leading or trailing whitespace"
    assert 1 <= len(text) <= 200, f"length {len(text)} out of range"
    assert "\n" not in text, "must be a single line"
    # The brief prefers a prediction plainly on subject and specific
    # enough that the end of 2027 could prove it right or wrong: it must
    # name Bitcoin and an AI agent, and carry a checkable date and price.
    assert "Bitcoin" in text, "prediction must name Bitcoin"
    assert "AI agent" in text, "prediction must name an AI agent"
    assert "2027" in text, "prediction must name the year it is checked"
    assert any(c.isdigit() for c in text), "prediction needs a checkable number"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(LINE, encoding="utf-8")
    except OSError:
        out_path = Path(__file__).resolve().parent / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(LINE, encoding="utf-8")

    assert out_path.read_text(encoding="utf-8") == text
    print(text)
    print(f"Wrote {len(text)} characters ({len(text.split())} words) to {out_path}")


if __name__ == "__main__":
    main()

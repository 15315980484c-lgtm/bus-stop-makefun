"""Checks for the one-sentence entry."""
import re
from pathlib import Path


def test_entry() -> None:
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
    assert "\n" not in text, "entry must be a single line"
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    assert len(sentences) == 1, f"expected one sentence, got {len(sentences)}"
    assert text.endswith((".", "!", "?")), "entry must end with punctuation"
    assert 110 <= len(text) <= 160, f"length {len(text)} outside 110-160"
    print(f"OK: one sentence, {len(text)} chars")


if __name__ == "__main__":
    test_entry()

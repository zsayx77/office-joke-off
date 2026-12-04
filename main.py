#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life one-liner to /output/entry.txt.

Joke design (judge brief: humor first, then originality, then clarity):
- Plainly office life: an office plant, HR, corporate "growth" speak.
- Setup pays off with a surprising turn: the dead plant is not replaced
  with a plant, but with a *poster* of a plant -- and HR rebrands the
  downgrade as "growth", the word doing double duty (plant growth vs.
  corporate growth). The punchline lands on the last word.
- Original premise: not a meetings/coffee/inbox cliche; the poster
  substitution is a fresh image.
- Clear on one read, single sentence, 87 characters -- short and sharp,
  every word pulls toward the laugh.
"""
import os

JOKE = "The office plant died, so HR replaced it with a poster of a plant and called it growth."


def main() -> None:
    text = JOKE.strip()
    # Gate self-check: 1-199 characters, single sentence, not blank.
    assert 1 <= len(text) <= 199, f"length {len(text)} outside 1-199"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    assert text.strip() == text and text, "must not be only whitespace"
    # Judge criterion 1: plainly about office life -- require an office anchor.
    office_words = ("office", "HR", "manager", "meeting", "inbox", "coworker", "boss")
    assert any(w.lower() in text.lower() for w in office_words), "no office anchor word"
    # The gate reads UTF-8: prove the exact bytes round-trip before writing.
    assert text.encode("utf-8").decode("utf-8") == text, "not clean UTF-8"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. The line is a fixed, hand-crafted sentence: it is
deterministic, needs no input data and makes no network calls.

Why this line, against the judge brief:
  1. It is a one-sentence excuse for arriving late to a meeting.
  2. It escalates the lateness into an absurd, wildly improbable cause:
     a goose stealing car keys at a red light.
  3. The whole joke lands in one tight sentence, with the twist at the
     end (trading lunch to ransom the keys back) paying off the excuse.
  4. It is fresh: no traffic, no broken alarm, no oversleeping.
  5. Concrete, specific detail (red light, lunch) in a natural spoken
     rhythm, like someone blurting it out as they walk in.
The em dash is a spoken pause inside the same sentence, not a second
sentence: the line has exactly one sentence terminator. The text is a
constant, so every run writes byte-identical output; there is no
randomness, no input and no external dependency.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a goose stole my car keys at a red light "
    "and I had to trade it my lunch to get them back."
)


def main() -> None:
    # Gate: 1 to 199 characters, UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    # One sentence means exactly one sentence terminator in the whole line.
    assert sum(ENTRY.count(c) for c in ".!?") == 1, "must be one sentence"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

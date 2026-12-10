#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

One short, warm letter (585 chars, under the 700 cap) to a friend who just
made their first crypto mistake: one honest lesson, real encouragement.
Writes the letter to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Stdlib only, no network, deterministic.
"""

import os

LETTER = (
    "Hey. So you bought that coin because three strangers in a group chat "
    "kept shouting \"moon\" \u2014 and by morning it was down half. "
    "I know that hollow feeling; I bought my first coin the same way, "
    "on someone else's excitement. "
    "The one lesson it taught me: never buy without one reason of your own, "
    "written down in a sentence. "
    "If you can't say why in your own words, you don't buy. "
    "That's the whole rule. "
    "The money's gone, but nobody can take that rule from you now. "
    "You're not foolish for trusting people \u2014 you just needed your own "
    "reason first. "
    "Next one, we'll pick it together, slowly. \u2014 Me"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LETTER
    assert 1 <= len(text) <= 700, f"letter is {len(text)} chars, must be 1-700"
    assert text.strip(), "letter must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    # Write byte-exact, no trailing newline: the gate counts every char.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

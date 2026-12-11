"""Write one short letter to a friend after their first crypto mistake.

The program writes a single letter (under the 700-character cap) to
``entry.txt`` inside the output directory named by ``OUTPUT_DIR``
(default ``/output``).
"""

import os
from pathlib import Path

LETTER = """Dear Ana,

You told me you checked that chart eleven times during dinner, and I laughed because I recognised myself. My first coin took $90 and, worse, a whole weekend: I refreshed it in the supermarket queue, at red lights, before I had even said good morning. The lesson I kept is simple: if an amount is big enough to steal your attention, it is too big. Shrink it until a red day is just a red day, not a verdict on you. You have not failed at this; you have found your real size, and that is useful knowledge. Put the phone in another room tonight. I will bring tea, and we will look at it together tomorrow, once.

— R"""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LETTER.strip()
    assert 1 <= len(text) <= 700, f"letter is {len(text)} chars, cap is 700"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

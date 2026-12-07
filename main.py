"""The worst sentence in a code review.

Writes the entry text to /output/entry.txt: one single sentence,
the most painful thing a person could hear in a code review,
said as the line itself with no setup or explanation.

Angle: the reviewer tells the author to rewrite working code in a
brand-new framework by Friday, then admits the migration guide
itself is unfinished. Different from the earlier variants: no blind
approval of dangerous code, no approving a vulnerability, no
reverting a fix, no deleting a failing test. The pain here is a
deadline plus a rug pull: the old stack is deprecated this morning,
the new one is barely documented, and the rewrite is due Friday.
One concrete scene, punchline at the end.
"""

ENTRY = (
    "Could you rewrite this in the new framework by Friday, we "
    "deprecated the old one this morning and the migration guide "
    "is a single TODO comment."
)

import os
from pathlib import Path


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry text must be 1 to 280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry text must be exactly one sentence")
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()

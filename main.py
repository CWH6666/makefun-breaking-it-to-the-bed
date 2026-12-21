"""Title: Breaking It to the Bed

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. In my dream, my dog slid me a stack of cash and a photo of the
   vacuum. - a whole crime film, but the excuse needs decoding.
2. The blanket says it'll release my other foot when the helicopter
   arrives. - strong hostage gag, slightly busy machinery.
3. I told my bed I was leaving, and it whispered, "Is it the couch?"
   - winner: jealous furniture, heartbreak in five words, and the
   five minutes become a breakup conversation nobody can rush.

Revision note: "said" became "whispered" on the second pass - the bed
is not arguing, it is hurt.
"""

import os
from pathlib import Path

ENTRY = (
    "Five more minutes, alarm\u2014I told my bed I was leaving, "
    "and it whispered, \"Is it the couch?\""
)
LIMIT = 140


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, it is not the couch)")


if __name__ == "__main__":
    main()

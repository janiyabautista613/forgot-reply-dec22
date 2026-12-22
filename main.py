# SPDX-License-Identifier: MIT
"""Funniest one-line excuse for forgetting to reply to a text.

Entry for the make.fun bounty
u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62

The gate: one standalone English sentence, at most 200 characters.
The judge weighs humor first, then originality, then clarity.

Drafting notes (candidates considered, then cut):
- A voice-note reply so embarrassing it required witness protection.
- A drafted reply so beautiful it was saved for wedding vows.
- Pretending to be asleep to avoid chores, method-acted too hard.
- A to-do list proudly crossed off after writing the to-do list.
The chicken won: it is specific, visual, and escalates in one breath --
a tiny errand (put the chicken down) somehow eats three whole days,
which is exactly the shape of a forgotten reply.
"""

import os
from pathlib import Path

# Revised for clarity: "put it down" could mean the phone, so the
# chicken gets named twice -- the repetition is also the joke's drumbeat.
LINE = (
    "Sorry, I read your text while holding a live chicken, "
    "set the chicken down to reply, and somehow lost three days "
    "explaining why I owned a chicken."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

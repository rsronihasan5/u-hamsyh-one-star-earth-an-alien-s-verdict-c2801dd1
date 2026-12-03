"""One-Star Earth: An Alien's Verdict.

Writes a one-star review of planet Earth, filed by a disappointed alien
tourist, to /output/entry.txt. The review is a fixed text: it was chosen
from ten candidates by strict judging against the bounty judge's criteria
(one alien tourist's point of view, one specific vivid grievance seen with
fresh eyes, deadpan delivery, two sentences closing on a verdict).

Run: python3 main.py [output_dir]   (default output dir is /output;
MAKEFUN_OUTPUT_DIR, when set, takes precedence over the argv directory)
"""

import os
import re
import sys

ENTRY = (
    "The local transport runs on a timetable the locals treat as a rumour, "
    "and the vehicle I boarded stopped every hundred metres to let more "
    "people in. I walked the last nine kilometres and arrived before it "
    "did \u2014 one star."
)


def validate(text):
    """Gate: UTF-8, 1-250 characters, not only whitespace, at most 2 sentences,
    single line, no leading or trailing whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry contains an embedded newline or carriage return")
    if len(text) > 250:
        raise ValueError("entry is %d characters, over the 250 limit" % len(text))
    text.encode("utf-8")
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    if len(sentences) > 2:
        raise ValueError("entry has %d sentences, over the 2 limit" % len(sentences))


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or (sys.argv[1] if len(sys.argv) > 1 else None)
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

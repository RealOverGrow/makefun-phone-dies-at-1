#!/usr/bin/env python3
"""Phone Dies at 1% — one-line joke entry (make.fun).

Gate (verbatim from the kit brief, RULES.txt):
  A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 140
  characters, not only white space, and gives the entry a Valid column of
  1 or 0. Only a valid entry goes before the judge; an invalid one is listed
  with 0 and no rate, and takes no prize.

The program writes exactly one line to /output/entry.txt and nowhere else:
the grading sandbox is read-only, so a repo-local output path would raise
PermissionError and the entry would never be judged (Lesson 22 / 0d).
"""

import os

# The line: the phone speaks, in-voice. Gran's voicemail is the escalation;
# dying mid-"I love-" at 9:41 p.m. is the event; "typing..." for three days
# is the consequence. 136 chars — inside the 1-140 gate, plain ASCII.
LINE = (
    "1%. I held on through Gran's 4-minute voicemail, then at 9:41 p.m. "
    "I died mid-'I love-' and her phone showed 'typing...' for three days."
)


def main():
    # Gate assert, in the entry program itself (Lesson 1).
    assert 1 <= len(LINE) <= 140, f"gate fail: entry is {len(LINE)} chars"
    assert LINE.strip(), "gate fail: entry is only whitespace"
    assert "\n" not in LINE, "gate fail: entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt: {len(LINE)} chars")


if __name__ == "__main__":
    main()

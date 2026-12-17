#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula entry.

Writes a reusable fill-in subject-line formula plus one filled
example, under 40 words in total. The formula leads with a named
peer who already fixed the exact leak, prices the recipient's
cost in one concrete number, and asks not for a meeting but for
a two-line note -- the lowest-friction yes a busy stranger can
give. Deterministic, standard library only.
"""
import os
import sys

# Revised from a leak-plus-meeting-ask draft ("[observed leak] is
# costing [company] [metric] -- worth a [minutes]-min look?"):
# that is the field's stock shape and still asks a stranger for
# calendar time before any proof. A named peer who fixed the
# leak supplies the proof, and a 2-line breakdown prices the ask
# in seconds. The [cost] slot takes a verb phrase ("loses 18%
# there") so the example follows the formula word for word.
ENTRY = (
    "Formula: [Name], [peer] fixed [leak]; [company] still [cost]. "
    "Want my 2-line breakdown?\n"
    "Example: Maya, Loop fixed mobile checkout drop-off; "
    "Northwind still loses 18% there. Want my 2-line breakdown?"
)


def main() -> None:
    # Gate self-check: 1-280 characters, not blank, under 40 words
    # in total (labels included), formula and example both present.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    assert len(ENTRY.split()) < 40
    assert ENTRY.startswith("Formula:") and "\nExample:" in ENTRY
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

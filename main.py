#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry.

Writes exactly one complaint line, in a cat's voice, to
/output/entry.txt (1-140 UTF-8 characters, not only whitespace),
as the sealed scorer's gate requires.
Deterministic, stdlib only, no network, no secrets, no randomness.
"""

import os

ENTRY = "He watches other cats on his phone for hours, then looks at me like I'm the boring one."

# Why this line: three candidates were drafted and program-counted (see
# BUILD_LOG.md). This one won because the joke is a reversal no other
# entry in the field can share: the human binges cat videos on his phone
# for hours, then judges the actual cat in front of him as boring. It is
# unmistakably a cat's grievance (he watches OTHER cats), it lands on the
# first read, it is built from one specific small grievance of pet life,
# and it dodges every usual angle — no walks, no dinner, no vacuum, no
# 3am zoomies, no knocked glasses, no litter box. One tight line, no setup.


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 140 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    # The gate counts characters but the file must be valid UTF-8: prove
    # the entry round-trips through UTF-8 before anything is written.
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry not UTF-8 clean"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()

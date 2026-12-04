#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case entry.

Writes one forecast text to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). The call
reads the tape after the November payrolls print: even a
soft -6k headline could not lift Bitcoin through its
realized price or the broken November floor, and longs
still pay funding, so a measured half-flush leg lands on
the big put wall.

Pure Python standard library. No network, no files read, no
input: the same bytes are written on every run.
"""

import os

LINE = (
    "$50,289 on Dec 5 at 21:00 WIB (14:00 UTC): BTC is "
    "under its $52,884 realized price; the $55,059 high "
    "stalled under the $55,501 floor despite a -6k payroll "
    "print, longs paying +0.007% funding. Half the $9,540 "
    "flush off $55,059 lands at the $50,000 put wall. "
    "Reclaim $52,884: void."
)
MAX_CHARS = 280


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 280 characters, not
    # only white space. Fail loudly here rather than write an
    # entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-280 gate"
    assert text.strip(), "entry is only white space"
    text.encode("utf-8")


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

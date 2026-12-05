#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case entry.

Writes one forecast text to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). Round 2
ranked the $54,870 squeeze eleventh of 2,650, and the tape
broke its premise outright: Friday's second leg ran from
$47,400 to a $42,000 print, the lowest since February
2024, liquidating $2.19B of longs while futures sold
$8.3B against $349M of spot. Forced sellers did that
damage, and Friday's ETF flow flattening to +$3.5M after
Thursday's $715.6M outflow says the spot bid stopped
bleeding. Three independent judges dueled five fresh
candidates against the live entry and the strongest
round-1 rivals: the 38.2% retracement of the full
$59,640-to-$42,000 flush won on every decisive pairing,
because its driver is a flow, its arithmetic is exact,
and it stops under the $50,730 breakdown with the $48.1k
short-liquidation cluster as fuel on the way.

Pure Python standard library. No network, no files read, no
input: the same bytes are written on every run.
"""

import os

LINE = (
    "BTC/USD $48,738 at 21:00 WIB (14:00 UTC) 5 Dec 2026. "
    "The $47,400->$42,000 flush liquidated $2.19B longs; "
    "futures sold $8.3B vs $349M spot, ETF +$3.5M: "
    "sellers spent. 38.2% of $59,640->$42,000 = $48,738, "
    "through $48.1k shorts, under $50,730. Hourly close "
    "under $42,000: void."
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

#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to $MAKEFUN_OUTPUT_DIR/entry.txt.

The call: BTC $54,100. Grounded in the market on 4 Dec 2026, when BTC
crashed -12.5% in a day (open $59,279, low $50,855) on a US
quantum-encryption warning, then steadied near $52,800. The forecast
expects buyers to defend the $51,000 28-month low, shorts to cover
into the weekend, and the bounce to stall at the 38% retracement of
the $59,279 -> $50,855 flush (about $54,100). A daily close below
$49,500 would invalidate the call.

Stdlib only. No network, no files read, no randomness: the output is
fully deterministic so both grader runs produce identical bytes.
"""

import os
import sys

FORECAST = (
    "BTC $54,100 at 21:00 WIB, 5 Dec 2026. After the -12.5% quantum-panic "
    "flush from $59,279 to $50,855, buyers defend the $51,000 28-month low "
    "and shorts cover into the weekend; the bounce stalls at the 38% "
    "retracement of the drop. A daily close below $49,500 breaks the call."
)


def main() -> int:
    text = FORECAST
    # Gate checks, mirroring the sealed scorer: UTF-8 text, 1-280 chars,
    # not only whitespace. Also require the price, the target hour and a
    # reason to be present, so a silent edit can never ship a bare number.
    if not (1 <= len(text) <= 280):
        print(f"forecast is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("forecast must be non-blank text", file=sys.stderr)
        return 1
    for required in ("$54,100", "21:00 WIB, 5 Dec 2026", "quantum-panic"):
        if required not in text:
            print(f"forecast is missing required part: {required}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

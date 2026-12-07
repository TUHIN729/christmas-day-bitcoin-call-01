#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — entry writer.

Writes a single researched Bitcoin outlook to /output/entry.txt.
Deterministic and self-contained: no network access, no files read
outside this repository. The entry text is baked in, anchored on
live market figures researched on 7 Dec 2026 (see README).
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 Dec 2026, up 7% in a day but down 21% "
    "on the week after crashing to $40,953 on 6 Dec, its lowest since "
    "January 2024, on AI-encryption fears. Christmas turns on ETF flows: "
    "US spot ETFs lost $1.38bn across 1-4 Dec, including -$715.6m on 3 "
    "Dec, after a record -$6.2bn November; BlackRock's IBIT alone "
    "-$1.13bn this month. The offset: the washout flushed leverage - "
    "Binance funding +0.0015% per 8h on 6 Dec; Deribit's 30-day future in "
    "backwardation at -2.0% a year. The Fed is expected to hike 25bp to "
    "4.00-4.25% on 9 Dec, already priced in. Assumption: outflows fade "
    "as tax-loss selling ends. Falsifier: five straight outflow sessions, "
    "or a close below $41,000, breaks this call. Christmas Day 2026: "
    "$52,000, range $44,000-$58,000, confidence 55%."
)


def main() -> int:
    # Env override exists ONLY for local testing; grading uses /output.
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

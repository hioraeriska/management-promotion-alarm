#!/usr/bin/env python3
"""Write the one-line alarm-clock excuse entry.

The clock rang on time; the five snoozed minutes got promoted to
management, run the morning now, and fired their owner.
"""

import os
from pathlib import Path

ENTRY = (
    "I rang at 7:00 sharp, you mumbled 'five more' in your sleep, "
    "so I promoted those five to management — they run the whole "
    "morning now, and they just fired you."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

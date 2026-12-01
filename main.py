#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon. Stdlib only,
deterministic: the same line on every run.
"""

import os

LINE = (
    "I dropped the production database at 4:47pm on a Friday, so I've "
    "filed it under 'weekend' and scheduled the restore for Monday, "
    "when humans return."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

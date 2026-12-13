#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One Line to Your Boss You'd Never Send'.

Writes the one-line entry to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output) and prints it.
"""

import os

ENTRY = (
    "You renamed my 'Lunch' invite to 'Quick Sync (optional)', then talked "
    "for 47 minutes — my sandwich sat through more of that meeting than "
    "your agenda did."
)


def main() -> None:
    # The bounty gate accepts 1-200 characters on a single line.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

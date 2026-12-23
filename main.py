"""Santa's Backup Reindeer — one-line naming contest entry.

Writes the single entry line to /output/entry.txt (gate: UTF-8,
1-160 characters, not only whitespace).
"""

import os

LINE = (
    "Meet Antlernate, Santa's backup reindeer: 214 years on standby, "
    "harness ironed nightly, still waiting for Rudolph's first sick day."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

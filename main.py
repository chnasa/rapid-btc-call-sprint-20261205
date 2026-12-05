"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Writes the tournament-winning call (v06, 147 chars) to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no input files.
The entry text is a fixed constant; the program only writes it out.
"""

import os

ENTRY = (
    "Bitcoin slides to $40,000 by Monday: record $715.6M ETF outflows "
    "plus $4B realized losses say sellers are not done, "
    "and $47,000 reclaimed voids it."
)

# Gate: entry must be 1-160 UTF-8 characters, not whitespace-only.
assert 1 <= len(ENTRY) <= 160 and ENTRY.strip(), "entry violates the 1-160 char gate"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the final boss name to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.

The name: "The Quiet Unmaking" — three words, 18 characters. "Unmaking"
is the last encounter's stake (creation itself undone); "quiet" is the
dread twist that makes it memorable instead of another loud fantasy title.
It names a force, not an event, and uses no familiar boss-name parts.
"""
import os

LINE = "The Quiet Unmaking"


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 60
    # characters, not only white space. Refuse to write anything else.
    if not 1 <= len(LINE) <= 60 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-60 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()

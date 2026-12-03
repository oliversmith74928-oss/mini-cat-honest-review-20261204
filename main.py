"""One Line Only: Your Cat's Honest Review of You.

Writes exactly one line -- the honest review the cat would give its
human -- to $MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard
library only. Never writes into the repository directory at run time.

The line covers the brief's four beats in one breath: late food
service, shut doors, the warm laptop claimed as a bed, and the 3am
zoomies -- with the twist that the cat, not the human, is the one
granting tenancy, rent-free.
"""

import os
import sys

ENTRY = (
    "Food's late, doors shut, my bed's a warm laptop \u2014 yet I let him "
    "stay rent-free. Three stars; the 3am zoomies are mine."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= 120):
        print(f"entry is {len(ENTRY)} characters, must be 1-120",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

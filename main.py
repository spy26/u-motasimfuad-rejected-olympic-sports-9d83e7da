#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry.

Writes the chosen one-liner to the output directory. The grader runs this
file; it only creates the output directory and writes one file into it.
"""

import os
import sys

ENTRY = "Competitive Duck Herding has been dropped from the programme after the ducks refused to sign the anti-doping forms."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and confirm the file holds exactly the chosen entry:
    # a partial write must fail loudly instead of submitting a cut line.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("ERROR: entry.txt does not match the chosen entry", file=sys.stderr)
        return 1
    if written.endswith(b"\n"):
        print("ERROR: entry must not end with a newline", file=sys.stderr)
        return 1
    print("Wrote %d characters to %s" % (len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

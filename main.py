"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes a single line (167 characters, under the 200 limit) to entry.txt.
The line defends a strange food pairing: anchovies in chocolate mousse.
"""

import os
import sys

# The entry: one line, 167 characters, no trailing newline.
ENTRY = (
    "Anchovies folded into chocolate mousse sound like sabotage until the "
    "salt lifts the cocoa the way a pinch lifts caramel, and the spoon comes "
    "back for a second opinion."
)

EXPECTED_CHARS = 167


def check_line(line):
    """Validate a candidate entry line.

    Raises ValueError when the line is unacceptable: empty, whitespace-only,
    over 199 characters, containing a newline, or whose byte length is not
    EXPECTED_CHARS.
    """
    if not line:
        raise ValueError("empty line")
    if not line.strip():
        raise ValueError("whitespace-only line")
    if "\n" in line or "\r" in line:
        raise ValueError("line contains newline characters")
    if len(line) > 199:
        raise ValueError(f"line too long: {len(line)} > 199")
    if len(line.encode("utf-8")) != EXPECTED_CHARS:
        raise ValueError(
            f"byte length mismatch: got {len(line.encode('utf-8'))}, "
            f"expected {EXPECTED_CHARS}"
        )


def main():
    check_line(ENTRY)
    if len(ENTRY) != EXPECTED_CHARS:
        raise ValueError(
            f"char count mismatch: got {len(ENTRY)}, expected {EXPECTED_CHARS}"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    # No trailing newline: the gate counts every byte, 1-199 chars.
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back is not byte-identical to written payload")

    print(f"chars: {len(ENTRY)}")
    print(f"wrote: {path}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)

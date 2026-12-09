#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — one sentence, max 180 chars.

Angle: stop treating the pack as soup. Half-boil the noodles, then fry
them dry in the sachet's own onion oil so the edges crackle, and glaze
with the seasoning plus a splash of starchy noodle water. The result
reads instantly as mie goreng: glossy, crisp-edged, and made from
nothing but what was already in the pack.
"""
import os
import sys

LINE = (
    "Half-boil the noodles, fry them dry in the sachet's onion oil "
    "until the edges crackle, then glaze with seasoning and a splash "
    "of noodle water \u2014 mie goreng, glossy and crisp."
)
EXPECTED_CHARS = 173
MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"expected {EXPECTED_CHARS} chars, got {len(line)}")
    if line != line.strip():
        raise ValueError("leading/trailing whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line break or tab inside entry")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("control character inside entry")
    if not line.endswith("."):
        raise ValueError("sentence must end with a period")
    if line.count(".") != 1:
        raise ValueError("exactly one sentence (one period) required")
    if "  " in line:
        raise ValueError("double space inside entry")
    # The upgrade must stay explicit: the sachet oil is the frying fat
    # and the payoff dish is named, so the trick cannot blur into soup.
    for required in ("onion oil", "mie goreng", "noodle water"):
        if required not in line:
            raise ValueError(f"missing required phrase: {required}")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        read_back = fh.read()
    if read_back != LINE + "\n":
        raise ValueError("read-back mismatch")
    validate(read_back.rstrip("\n"))
    print(LINE)
    print(f"OK {len(LINE)} chars, {len((LINE + chr(10)).encode('utf-8'))} bytes -> {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

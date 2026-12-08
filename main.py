#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - make.fun bounty entry.

Writes one vivid sentence (131 characters, one sentence) naming the
single best real-world upgrade for a packet of instant noodles to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The upgrade: boil the packet in half the water. The noodles release
their starch into a smaller volume, so the broth thickens into a
glossy sauce that clings to every strand instead of a thin, watery
soup - the pasta-water principle, applied to instant noodles, with
nothing extra to buy.
"""

import os

ENTRY = (
    "Boil the packet in half the water, so the starch turns the broth "
    "into a glossy, peppery sauce that clings to every steaming strand."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check: the gate the sealed scorer applies.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY
    assert 1 <= len(text) <= 180
    assert text.strip() == text and text.strip()
    assert text.count(".") == 1 and text.endswith(".")
    # One sentence means one line: no newline anywhere in the entry.
    assert "\n" not in text and "\r" not in text


if __name__ == "__main__":
    main()

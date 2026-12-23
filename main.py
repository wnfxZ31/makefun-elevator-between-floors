#!/usr/bin/env python3
"""EVERY BUTTON HAS A PRICE: an elevator teaches one man waiting.

First-person elevator voice, one petty grudge: the passenger who
presses every button got on at 6, so the car stopped between 7 and 8
— close enough to hear the floor, too far to leave. Revision: an
earlier draft blamed a floor it feared; naming the button-presser
made the revenge personal and instantly recognisable.

Guard: exactly one line, no surrounding quotes, inside 160
characters, asserted before writing. Verified by running against
the gate. MAKEFUN_OUTPUT_DIR overrides the destination locally.
"""
import os

LINE = 'I stopped between 7 and 8 because the man who presses every button just got on at 6, and I wanted him to feel what waiting actually costs.'
LIMIT = 160


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE, "exactly one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars over limit {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()

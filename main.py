#!/usr/bin/env python3
"""The elevator's excuse, delivered as a single line of text.

Premise: the car is not broken, it is settling a score. The man
who boards and lights up every floor button got in at six, so the
car parked itself between seven and eight and let him marinate in
exactly the waiting he inflicts on everyone else, every day.

Running this file checks the line against its rules (one line,
no wrapping quotes, at most 160 characters) and writes it to
entry.txt inside the output folder. MAKEFUN_OUTPUT_DIR moves
that folder for local runs; the default destination is /output.
"""

import os
import sys

EXCUSE = (
    "I stopped between 7 and 8 because the man who presses every button "
    "just got on at 6, and I wanted him to feel what waiting actually costs."
)
CHARACTER_BUDGET = 160


def problems_with(text):
    """Collect every rule the excuse breaks; empty list means clean."""
    found = []
    if not text.strip():
        found.append("the excuse is empty")
    if "\n" in text or "\r" in text:
        found.append("the excuse spans more than one line")
    if text != text.strip():
        found.append("the excuse has padding at an edge")
    if text[:1] in "\"'" and text[-1:] == text[:1]:
        found.append("the excuse is wrapped in quotes")
    if len(text) > CHARACTER_BUDGET:
        found.append(f"{len(text)} characters exceeds {CHARACTER_BUDGET}")
    return found


def deliver(text):
    """Write the excuse plus one trailing newline; return the path."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
        stream.write("\n")
    return path


def main():
    complaints = problems_with(EXCUSE)
    if complaints:
        for complaint in complaints:
            print(f"gate: {complaint}", file=sys.stderr)
        return 1
    written_to = deliver(EXCUSE)
    with open(written_to, encoding="utf-8") as stream:
        if stream.read() != EXCUSE + "\n":
            print("gate: written file does not match the excuse", file=sys.stderr)
            return 1
    print(EXCUSE)
    print(f"[{len(EXCUSE)} of {CHARACTER_BUDGET} characters, {len(EXCUSE.split())} words]")
    print(f"written to {written_to}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Rename the Planet — make.fun bounty entry.

Writes one line to /output/entry.txt: a funny new name for a planet of
our solar system, plus the why, in a single breath.
"""

import sys

ENTRY = "Rename Uranus 'Sideways': knocked over billions of years ago, it just rolled with it and never got back up."

PLANETS = (
    "Mercury",
    "Venus",
    "Earth",
    "Mars",
    "Jupiter",
    "Saturn",
    "Uranus",
    "Neptune",
)


def main() -> int:
    line = ENTRY

    # Single line, no leading/trailing whitespace.
    if not line or line != line.strip():
        print("error: entry must be non-empty with no leading/trailing whitespace",
              file=sys.stderr)
        return 1

    # No newlines or control characters anywhere in the line.
    if "\n" in line or "\r" in line or any(ord(c) < 32 for c in line):
        print("error: entry must be a single line without control characters",
              file=sys.stderr)
        return 1

    # Under 200 characters (the gate counts 1 to 200).
    if len(line) >= 200:
        print(f"error: entry is {len(line)} characters, must be under 200",
              file=sys.stderr)
        return 1

    # Must name a planet of our solar system.
    if not any(planet in line for planet in PLANETS):
        print("error: entry must name a planet of our solar system",
              file=sys.stderr)
        return 1

    # Must give the planet a new name (quoted here), and the quoted name
    # must be non-empty and different from the planet's real name.
    import re

    quoted = re.findall(r"'([^']+)'", line)
    if not quoted or not any(name.strip() for name in quoted):
        print("error: entry must give the planet a new name",
              file=sys.stderr)
        return 1
    for planet in PLANETS:
        if planet in line and any(name.strip() == planet for name in quoted):
            print("error: the new name must differ from the planet's real name",
                  file=sys.stderr)
            return 1

    # The why must be in the same breath: a reason connector must follow
    # the name, so the line is one joke, not a name plus a detached fact.
    if ":" not in line and " because " not in line.lower():
        print("error: entry must give the why in the same line",
              file=sys.stderr)
        return 1

    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)

    print(f"wrote /output/entry.txt ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

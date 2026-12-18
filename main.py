#!/usr/bin/env python3
"""Entry: Save the Burnt Rice - A Three-Step Kitchen Rescue.

Writes exactly three short steps to rescue the top layer of scorched rice.
"""
import os

STEPS = [
    "1) Lift the unscorched top rice into a clean bowl with a spoon; never scrape the pot.",
    "2) Rest a lid slightly ajar for 3 min so steam carries the smoky smell away.",
    "3) Pick out any charred grains by hand, then fluff gently and serve.",
]

OUTPUT_FILE = "entry.txt"


def compose_line():
    return "\n".join(STEPS)


def char_count():
    return len(compose_line())


def step_count():
    """The judge asks for exactly three rescue steps."""
    return len(STEPS)


def numbered_steps():
    """Return the steps with their ordinal labels intact."""
    return [s for s in STEPS if s[:2] in ("1)", "2)", "3)")]


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()

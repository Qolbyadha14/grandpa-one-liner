#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner -- make.fun entry.

Writes one line to ``entry.txt`` in the output directory: the text a
grandpa sends the family after being banned from the ladder and
hanging the Christmas lights anyway, broom in hand. The joke is built
for the published judge brief, in its order: a believable older
relative's voice first, then a laugh that lands on the first read,
then the warmth and stubborn mischief only a grandfather would type,
then freshness, then no wasted words.

The vehicle was chosen after scanning the field's submission titles
only: texting and Wi-Fi confusion, soup and Sunday dinner, and
grandma-as-punchline were already crowded, while a ladder ban,
Christmas lights, a broom and one stubborn bulb were untouched. One
concrete number carries the setup (43 years of confidence), the
twist is saved for the final clause, and the line uses nearly the
whole 200-character budget without padding.

Deterministic by construction: no network, no randomness, no clock,
no model call. Running it twice produces byte-identical output.
"""

import os

# The entry line. Kept as a single literal so what is reviewed here
# is exactly what the judge reads -- no assembly, no formatting.
ENTRY = (
    "Your grandmother banned me from the ladder, so I hung the "
    "Christmas lights with a broom and 43 years of confidence. "
    "One bulb won't light. I respect it. We are both retired and "
    "mostly decorative now."
)

# Gate from the kit rules: UTF-8 text of 1 to 200 characters,
# not only white space. Only a valid entry reaches the judge.
MAX_CHARS = 200


def output_dir() -> str:
    """Where the grader expects the entry file.

    Honours MAKEFUN_OUTPUT_DIR when set (local runs and the kit's
    own harness), otherwise the sealed scorer's /output.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def checked_entry() -> str:
    """Return the entry line after proving it passes the gate.

    The checks mirror the sealed scorer (1-200 UTF-8 characters, not
    only white space) plus the brief itself: a single line, plainly
    a grandpa speaking to his family, the concrete number present,
    and the final-clause twist intact at the end.
    """
    line = ENTRY.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "{" in line or "}" in line:
        raise ValueError("entry still contains a template placeholder")
    # Round-trip through UTF-8 so an unencodable character fails
    # here, loudly, instead of in front of the scorer.
    line.encode("utf-8").decode("utf-8")
    # Brief markers, checked so an accidental edit cannot quietly
    # flatten the joke: the ban and the broom set the scene, the
    # number makes it concrete, and the twist must stay last.
    for marker in ("ladder", "Christmas lights", "broom", "43 years"):
        if marker not in line:
            raise ValueError(f"entry lost its setup marker: {marker!r}")
    if not line.endswith("mostly decorative now."):
        raise ValueError("entry must end on the final-clause twist")
    return line


def main() -> None:
    line = checked_entry()

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()

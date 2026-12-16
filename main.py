#!/usr/bin/env python3
"""Entry generator: the 3 a.m. outage status page, one calm line.

Anyone who has refreshed a status page during an outage knows
the ritual: a row of green dots, a soothing banner, and not one
word about the fire everyone can already smell. The comedy is
structural. The page that still loads at 3 a.m. can only load
because it lives somewhere other than the thing that fell over,
so its calm is really a confession about its own address.

This program writes that single line, and nothing else, to
entry.txt. The first sentence performs the official serenity;
the second quietly gives the game away.
"""

import os

# The approved line, split at the sentence break so the turn
# from reassurance to admission stays visible while proofreading.
REASSURANCE = "Everything is fine. "
ADMISSION = "This page is hosted elsewhere."

EXPECTED_LENGTH = 50


def build_line():
    """Assemble the status line and check its exact length."""
    line = REASSURANCE + ADMISSION
    if "\n" in line:
        raise SystemExit("the entry must stay on one line")
    if len(line) != EXPECTED_LENGTH:
        raise SystemExit(
            f"expected {EXPECTED_LENGTH} characters, got {len(line)}"
        )
    if len(line.encode("utf-8")) != EXPECTED_LENGTH:
        raise SystemExit("the entry must stay at 50 bytes")
    # The joke needs exactly two beats: the calm claim, then the
    # admission that undercuts it. Guard both the sentence count
    # and the single space joining them, so a future edit cannot
    # quietly flatten the turn into one long reassurance.
    sentences = [part for part in line.split(". ") if part]
    if len(sentences) != 2:
        raise SystemExit("the entry needs exactly two sentences")
    if "  " in line or line != line.strip():
        raise SystemExit("the entry must not carry stray spaces")
    return line


def emit(line):
    """Save the line as entry.txt under the output directory.

    The grader reads /output/entry.txt. Setting the environment
    variable MAKEFUN_OUTPUT_DIR redirects the folder, which is
    handy for a local dry run that should not touch /output.
    A trailing newline ends the file; the line itself is one
    unbroken sentence pair with no line break inside it.
    """
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    return path


def main():
    """Build the line, write it out, and echo it for the log."""
    line = build_line()
    emit(line)
    print(line)


if __name__ == "__main__":
    main()

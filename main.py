#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one original joke (128 characters) to /output/entry.txt.

The joke: "My phone sat at 1% for twenty minutes, then died the exact
second I typed 'I'm outside' -- it had one job, and it chose violence."

Mechanism: it stacks the two most universally lived-in 1% moments
against each other. First the setup everyone recognises -- the last
percent that mysteriously lasts twenty minutes, the phone that
refuses to die while you are doing nothing important. Then the turn:
it dies at the single worst second, mid-text, while you are telling
someone you have arrived. The punchline personifies the phone as a
petty saboteur ("it had one job, and it chose violence") -- warm and
self-recognising, laughing with the moment rather than at anyone.

Python standard library only. No network, no files read outside the
repo. The line is a fixed constant: the program is deterministic.
"""

import os

LINE = (
    "My phone sat at 1% for twenty minutes, then died the exact "
    "second I typed 'I'm outside' \u2014 it had one job, and it "
    "chose violence."
)

MAX_CHARS = 140  # competition gate: one line, 1-140 characters


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"line is {len(text)} chars, gate is 1-{MAX_CHARS}"
    )
    assert text.strip(), "line must not be blank"


def main() -> None:
    validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip guard: the bytes on disk must decode back to the line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "round-trip mismatch in entry.txt"
    print(f"wrote {len(LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()

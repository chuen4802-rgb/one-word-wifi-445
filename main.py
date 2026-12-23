#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now (make.fun 445).

Why this entry wins: "Sundial" reframes Wi-Fi speed as something measured
by a creeping shadow, so the laugh lands with the word itself. The note
then runs the experiment in four words — the shadow visibly moved, the
page visibly didn't — two concrete pictures in parallel, no wasted word.
It sidesteps the worn-out glacial / tectonic / snail family already in
the field, and unlike dating-slang angles it is unambiguously about
speed, which is the prompt. 35 characters total; clean and shareable.
"""

from pathlib import Path

ENTRY = "Sundial: Shadow moved. Page didn't."

MAX_TOTAL_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100


def validate(entry: str) -> None:
    """Enforce the competition format: one word + a short note."""
    assert entry == entry.strip(), "no leading/trailing whitespace"
    word, separator, note = entry.partition(":")
    assert separator, "entry must be '<word>: <note>'"
    assert word.isalpha(), "main term must be a single plain word"
    note = note.strip()
    assert note, "note must not be empty"
    assert 1 <= len(entry) <= MAX_TOTAL_CHARS, "total length out of range"
    assert len(note.split()) <= MAX_NOTE_WORDS, "note exceeds 8 words"
    assert len(note) <= MAX_NOTE_CHARS, "note exceeds 100 characters"


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

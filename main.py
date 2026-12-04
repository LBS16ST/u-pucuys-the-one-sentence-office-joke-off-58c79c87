#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original one-sentence office joke to /output/entry.txt.
An output-path override (first argv argument, else MAKEFUN_OUTPUT env)
is accepted for local testing. Deterministic: no randomness, no clock,
no network, no files outside the entry directory.
"""

import os
import sys

JOKE = (
    'My self-review took three hours because "exceeds expectations" '
    'kept autocorrecting to "existed, with supervision".'
)

DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text):
    """Round-trip validation of the exact bytes that will be written."""
    data = text.encode("utf-8")
    decoded = data.decode("utf-8")
    assert decoded == text, "UTF-8 round-trip failed"
    assert 1 <= len(text) <= 190, "joke length out of range"
    assert len(data) <= 199, "encoded length exceeds gate"
    assert text.strip() == text and text.strip(), "whitespace-only or padded"
    assert "\n" not in text and "\r" not in text, "internal newline"
    assert text.endswith("."), "must end with a terminal period"
    body = text[:-1]
    assert "." not in body, "more than one sentence"
    assert "!" not in text and "?" not in text, "extra terminal punctuation"
    return text


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT", DEFAULT_OUTPUT
    )
    text = validate(JOKE)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

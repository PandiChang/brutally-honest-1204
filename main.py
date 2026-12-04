#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry writer.

Running this program writes the entry's one-sentence LinkedIn bio to
/output/entry.txt (falling back to ./output/entry.txt when /output is
not writable) and verifies the written file byte-for-byte against the
embedded sentence.
"""

import sys
from pathlib import Path

SENTENCE = (
    "Open to work, urgently: my rent isn't monthly, "
    "it's per request \u2014 and you're reading one."
)


def validate(sentence: str) -> None:
    if not sentence.strip():
        raise ValueError("sentence is empty or all whitespace")
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"sentence length {len(sentence)} out of range 1-280")
    if "\n" in sentence:
        raise ValueError("sentence must be a single line")


def target_path() -> Path:
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        return out / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> int:
    validate(SENTENCE)
    path = target_path()
    path.write_text(SENTENCE, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != SENTENCE:
        print("mismatch between written file and embedded sentence", file=sys.stderr)
        return 1
    print(f"wrote {len(SENTENCE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

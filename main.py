#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for the make.fun bounty
"u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083".

Writes exactly one sentence (max 280 characters, no links, no wallet
addresses) to /output/entry.txt. The output is fully deterministic:
the same sentence every run, so two isolated runs produce byte-identical
files.
"""

import os

# The sentence. One sentence, warm first, with a small twist at the end:
# the stranger being thanked turns out to be the speaker, so the reader
# is thanked directly instead of being told about someone else.
SENTENCE = (
    "Somewhere out there, a stranger is having a better day just "
    "because you smiled at them once \u2014 and today, that stranger "
    "is me, saying thanks."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not text or len(text) > 280:
        raise ValueError("sentence must be 1-280 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the sentence, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

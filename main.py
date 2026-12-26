# SPDX-License-Identifier: MIT
"""Write the houseplant's one-sentence excuse to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters that is
not only white space, so the sentence is validated against those bounds
(and the one-sentence, no-links brief) before it is written.
"""

import os

# The excuse, assembled from its beats: endurance, the postcard, the
# misread kindness, and the surrender.
_BEATS = (
    "I held on until your postcard arrived saying",
    "'wish you were here,'",
    "and I took it as permission to let go.",
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def compose_entry() -> str:
    """Join the beats into the single submitted sentence."""
    return " ".join(_BEATS)


def validate_entry(text: str) -> str:
    """Return text unchanged if it passes every gate, else raise."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "http" in text or "@" in text or "\n" in text:
        raise ValueError("entry must carry no links or account names")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the sentence and write it to path; return the sentence."""
    entry = validate_entry(compose_entry())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    return entry


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

"""Entry for the make.fun bounty 'One sentence that makes a stranger smile'.

Writes one warm sentence to /output/entry.txt. Warmth first: it tells
the reader they are somebody's evidence that people are still kind,
with the small forgotten act as the gentle twist.
"""

import os

LINE = (
    "To some stranger, you are proof that people are still kind "
    "— probably for something so small you have already forgotten you did it."
)
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    # Task shape: exactly one sentence, no links or wallet addresses.
    assert LINE.endswith("."), "sentence should end with a full stop"
    assert LINE.count(".") == 1, "exactly one sentence"
    assert "http" not in LINE and "@" not in LINE, "no links or addresses"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "read-back does not match the intended line"
    assert 1 <= len(written) <= MAX_CHARS
    print(f"Wrote {len(written)} chars to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()

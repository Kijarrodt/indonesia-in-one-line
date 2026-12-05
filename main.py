"""Indonesia in One Line — make.fun bounty entry.

Writes a single 232-character line about Indonesia to /output/entry.txt.
Standard library only; no external dependencies.
"""

import os
import stat

LINE = (
    "Sunrise over Ubud's rice terraces, satay smoke drifting from a street "
    "cart at noon, barefoot on black sand as the sun drops into the sea — "
    "Indonesia doesn't feel like a holiday, it feels like the life you were "
    "supposed to be living."
)

MAX_LEN = 280
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line: str) -> None:
    """Ensure the entry is exactly one line within the length limit.

    The bounty requires a single line of 1-280 characters with no
    trailing newline in the output file.
    """
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

"""Empty Mug, 3 PM: The Refill Text.

Writes the mug's 3 PM refill text to /output/entry.txt.
Pure Python standard library, deterministic, no inputs.
"""

from pathlib import Path

ENTRY_TEXT = (
    "3pm. The succulent got watered twice. Twice. I keep you awake "
    "and I get a ring stain. Refill me before I photosynthesize out of spite."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate guard: the entry must be 1-159 characters and not only whitespace.
    assert 1 <= len(ENTRY_TEXT) <= 159, "entry text must be 1-159 characters"
    assert ENTRY_TEXT.strip(), "entry text must not be only whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write the one-line grilled cheese recipe entry."""

from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("./entry.txt")

ENTRY_TEXT = (
    "Spread 1 tbsp mayo on the outside of two thick sourdough slices, "
    "fill with 40g each grated sharp cheddar and Gruyere, "
    "cook over medium-low 3 minutes per side, "
    "then rest 1 minute so the pull sets."
)


def validate(text):
    """Return text if it is a single sentence within the size gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a period")
    text.encode("utf-8")
    return text


def write_entry(text):
    payload = validate(text) + "\n"
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(payload, encoding="utf-8", newline="\n")
        return OUTPUT_PATH
    except OSError:
        FALLBACK_PATH.write_text(payload, encoding="utf-8", newline="\n")
        return FALLBACK_PATH


def main():
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()

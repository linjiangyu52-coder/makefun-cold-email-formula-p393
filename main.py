"""Cold-email subject-line formula entry.

Writes one reusable fill-in formula plus one filled example (under 40 words
in total, at most 280 characters) to /output/entry.txt.
"""

from pathlib import Path

FORMULA = (
    "[Name], saw [public trigger] — [similar company] cut [metric] "
    "[number] without [pain]; [minutes]-minute look?"
)
EXAMPLE = (
    "Maya, saw 3 SDR roles open — Ramp cut ramp time 31% "
    "without new headcount; 11-minute look?"
)

MAX_CHARS = 280
MAX_WORDS = 39


def entry_text() -> str:
    """Return the judged text: the formula, then the example filling it."""
    return f"Formula: {FORMULA}\nExample: {EXAMPLE}"


def validate(text: str) -> None:
    """Fail loudly if the entry breaks the gate or the brief."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, brief allows under 40")
    if "[" in EXAMPLE or "]" in EXAMPLE:
        raise ValueError("example still contains an unfilled slot")
    if FORMULA.count("[") < 4:
        raise ValueError("formula needs several obvious fill-in slots")


def main() -> None:
    text = entry_text()
    validate(text)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

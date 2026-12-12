"""A tiny pantry ledger that assembles one adult life loading tip."""

from pathlib import Path
import re


LEDGER = {
    "opening": "Tip: Never shop hungry;",
    "promise": "you'll buy ingredients for a personality",
    "expiry": "you abandon by Thursday,",
    "rescue": "plus emergency cheese for tonight.",
}


def assemble_tip(rows):
    """Join ledger rows in their declared order into one sentence."""
    ordered = [rows[key] for key in ("opening", "promise", "expiry", "rescue")]
    return " ".join(ordered)


def validate_tip(text):
    """Enforce the sealed gate plus the one sentence, 25 word brief."""
    problems = []
    if not 1 <= len(text) <= 160:
        problems.append("character count outside 1 to 160")
    if not text.strip():
        problems.append("blank entry")
    if len(text.split()) > 25:
        problems.append("more than 25 words")
    if len(re.findall(r"[.!?](?:\s|$)", text)) != 1:
        problems.append("not exactly one sentence")
    if "\n" in text:
        problems.append("contains a newline")
    if problems:
        raise ValueError("; ".join(problems))
    return text


def deliver(text, destination=Path("/output/entry.txt")):
    """Write the checked tip and return a small receipt for the caller."""
    checked = validate_tip(text)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(checked, encoding="utf-8")
    return {"chars": len(checked), "words": len(checked.split())}


if __name__ == "__main__":
    receipt = deliver(assemble_tip(LEDGER))
    print(f"wrote entry: {receipt['chars']} chars, {receipt['words']} words")

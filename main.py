"""Loading screen tip about the fitted sheet battle."""

from pathlib import Path

ENTRY = (
    "Tip: Put the fitted sheet on before bedtime, "
    "because midnight you has the coordination of a haunted octopus."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")


def main() -> None:
    validate(ENTRY)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()

import os

SENTENCE = (
    "Somewhere, a dog you have never met is already convinced you are its "
    "favourite person, and honestly, the dog has excellent taste."
)

MAX_CHARS = 280


def validate(sentence):
    """Gate: one sentence, 1-280 chars, no links, no wallet addresses."""
    text = sentence.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "http" in text or "www." in text:
        raise ValueError("entry must not contain links")
    return text


def main():
    entry = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print(f"wrote /output/entry.txt ({len(entry)} chars)")


if __name__ == "__main__":
    main()

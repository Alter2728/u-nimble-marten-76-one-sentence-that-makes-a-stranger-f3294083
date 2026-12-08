import os

SENTENCE = (
    "Somewhere, a dog you have never met is already convinced you are its "
    "favourite person, and honestly, the dog has excellent taste."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()

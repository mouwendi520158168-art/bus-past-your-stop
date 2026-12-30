"""Write the one-sentence bus excuse to /output/entry.txt (or ./entry.txt)."""

import os

# One-sentence excuse in the voice of the bus that drove right past your stop.
ENTRY = "I saw you waving, but with your umbrella inside-out and rain up to your ankles you looked less like a passenger and more like a man christening a boat, and I don't stop for ceremonies."


def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()

import os

SENTENCE = "I saw you waving, but with your umbrella inside-out and rain up to your ankles you looked less like a passenger and more like a man christening a boat, and I don't stop for ceremonies."


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

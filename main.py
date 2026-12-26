#!/usr/bin/env python3
"""Write the broken umbrella's one-sentence excuse to the output file."""

SENTENCE = (
    "I didn't break, I resigned at the bus stop after you flipped me "
    "inside-out, kept walking like nothing happened, and saved your "
    "laptop bag while I took the whole gust in the face."
)


def main():
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        # Probe writability; fall back only if /output is unusable.
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

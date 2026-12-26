"""Entry for the make.fun one-sentence competition.

The program writes a single sentence to entry.txt in the output
directory: the small lie I tell myself every morning to get
through the day.
"""

import os


SENTENCE = "I'll get up right after this one video, like the last three hundred one videos didn't already eat the whole morning."


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry must be between 1 and 240 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

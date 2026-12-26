# One sentence: the small lie I tell myself every morning.
# Writes that single sentence to /output/entry.txt.
import os

SENTENCE = "I'll get up right after this one video, like the last three hundred one videos didn't already eat the whole morning."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()

# The excuse treats a three-paragraph message like a terms-and-conditions page, so the one-letter reply becomes the signature at the bottom.
import os

LINE = "Your three paragraphs read like a terms-and-conditions page, so I scrolled to the bottom, hit accept, and k was the signature."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

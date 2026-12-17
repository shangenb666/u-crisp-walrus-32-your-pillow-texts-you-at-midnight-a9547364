"""Your pillow texts you at midnight (at most 140 characters).

Writes the single line to /output/entry.txt, byte for byte the same
on every run. Standard library only; no network.
"""

import os

# Midnight, the 37th flip to the cold side, and the phone got the whisper.
ENTRY = "At 12:00, after your 37th flip to my cold side and one warm drool spot, you whispered 'five more minutes'—to your phone, still not me."
CAP = 140
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= CAP or not ENTRY.strip():
        raise ValueError("entry must be 1 to %d characters" % CAP)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Never chmod the output directory: the grader owns it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(ENTRY)))


if __name__ == "__main__":
    main()

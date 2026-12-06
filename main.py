"""One-Liner Open entry: the funniest AI agent joke.

Writes a single joke about AI agents to /output/entry.txt, where a
comedy judge compares it against the other entries head to head.
"""

import os

JOKE = (
    "I asked my agent for a one-line summary; it apologized, cited "
    "three papers that don't exist, and sent 2,000 words explaining "
    "why brevity matters."
)
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(path=OUTPUT_PATH, text=JOKE):
    text = validate(text)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    write_entry()


if __name__ == "__main__":
    main()

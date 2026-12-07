#!/usr/bin/env python3
"""Write one original office-life joke (a single sentence) to /output/entry.txt.

Competition: The One-Sentence Office Joke-Off (make.fun).
Gate: UTF-8 text, 1-199 characters, not only whitespace, exactly one sentence.
"""

import os
import re

JOKE = "IT finally fixed the office Wi-Fi, and productivity dropped 40% because now everyone can actually load their job applications."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199
# The joke must be plainly about office life, so require an office word.
OFFICE_WORDS = ("office", "meeting", "inbox", "coworker", "manager", "boss", "IT", "Wi-Fi", "productivity")


def main():
    joke = JOKE.strip()
    if not joke:
        raise SystemExit("joke is blank")
    if len(joke) > MAX_CHARS:
        raise SystemExit(f"joke is {len(joke)} characters, over the {MAX_CHARS} limit")
    if joke.count(".") + joke.count("!") + joke.count("?") != 1:
        raise SystemExit("joke must be exactly one sentence")
    if not joke.endswith((".", "!", "?")):
        raise SystemExit("joke must end with sentence punctuation")
    if re.search(r"[.!?]\s+\S", joke):
        raise SystemExit("joke must be a single sentence with no internal break")
    if not any(word in joke for word in OFFICE_WORDS):
        raise SystemExit("joke must be about office life")
    # UTF-8 round-trip: the gate reads the file back as UTF-8 text.
    joke.encode("utf-8").decode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(joke)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

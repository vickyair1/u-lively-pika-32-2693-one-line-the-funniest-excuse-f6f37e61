"""NineOhOops: writes the entry text to /output/entry.txt."""

import os

ENTRY = """NineOhOops turns a late morning into one boss-ready excuse in a single tap, so you walk in with a laugh instead of a lecture.
• Pick how late you are and who is waiting
• Choose believable, funny, or legendary
• Copy the line into chat or email, like: "Sorry, my alarm and I are in couples therapy, and today it chose silence."
• Save what worked; never repeat an excuse
Download NineOhOops before your next 9 a.m. — arrive late, land the laugh."""


def validate(text: str) -> str:
    if not 1 <= len(text) <= 500 or not text.strip():
        raise ValueError("entry must be 1-500 characters of real text")
    return text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

import os
import re

REVIEW = (
    "Free trial lasted nine months, then billed me eight hours' sleep, "
    "three meals, and rent for a body I never ordered: 2 stars."
)


def validate(text):
    words = text.split()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert len(words) <= 25, "review must be 25 words or fewer"
    assert text.count(".") == 1 and text.endswith("."), "single sentence"
    assert re.search(r": [1-5] stars?\.$", text), "must close with star rating"
    assert "\n" not in text and text == text.strip(), "one clean line"
    assert not re.search(r"[!?]", text), "no extra sentence punctuation"
    text.encode("ascii")


def main():
    validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()

"""One-Star Earth: An Alien's Verdict — make.fun entry.

A disappointed alien tourist files a one-star review of planet Earth:
at most two sentences, one specific grievance, filed to
/output/entry.txt.
"""

import os

LINE = (
    "One star. The locals charge rent for a planet they did not build, "
    "then bill the sunshine as a premium upgrade called good weather."
)

MAX_CHARS = 250
MAX_SENTENCES = 2


def check_review(text):
    """Enforce the brief: 1-250 chars, no more than two sentences."""
    if not isinstance(text, str) or text.strip() == "":
        raise ValueError("entry must be non-empty text")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    if len(sentences) > MAX_SENTENCES:
        raise ValueError("entry must be no more than two sentences")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain a newline")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    if "star" not in text.lower():
        raise ValueError("entry must carry its one-star verdict")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a sentence mark")


def main():
    check_review(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

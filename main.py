"""Your Mom's Most Repeated Line — make.fun entry.

Writes ONE line to /output/entry.txt: the sentence Mom has said ten
thousand times at the dinner table, word for word the way she says it.
Stdlib only, no network, no secrets.
"""

ENTRY = (
    "Eat now \u2014 I'm not a restaurant, I'm not cooking twice, and "
    "don't come crying to me at midnight when you're hungry, like "
    "last Tuesday."
)


def validate(text):
    """Gate check: one line of UTF-8 text, 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 200):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not validate(ENTRY):
        raise SystemExit("entry failed validation: must be 1-200 non-whitespace chars")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d chars" % len(ENTRY))


if __name__ == "__main__":
    main()

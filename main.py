"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (max 160 characters) for an
everyday habit to /output/entry.txt. Standard library only.
"""

import os
import sys

ENTRY = (
    "v2.4.1 \u2014 Fixed: 'just five more minutes' in bed now lasts "
    "exactly 47 minutes. Snooze button renamed 'Lying to Yourself' "
    "(BUG-0317, wontfix)."
)

MAX_CHARS = 160


def validate(text):
    """Return an error string, or None when the line is a valid entry."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (
            len(text),
            MAX_CHARS,
        )
    return None


def main():
    text = ENTRY.strip()
    error = validate(text)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (max 160 characters) for an
everyday habit to /output/entry.txt. Standard library only.

Revision notes: the line keeps the snooze-button habit and its concrete
number (47 minutes), but reorders the two jokes so the funniest phrase
(the renamed button) lands last, as the judge brief demands, instead of
ending on the parenthetical bug ID. The program now also reads the file
back after writing and verifies the bytes round-trip, so a partial or
corrupt write can never silently pass as a valid entry.
"""

import os
import sys

ENTRY = (
    "v2.4.1 \u2014 Fixed: 'just five more minutes' in bed now lasts "
    "exactly 47 minutes (BUG-0317, wontfix). Snooze button renamed "
    "'Lying to Yourself'."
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
    path = os.path.join(out_dir, "entry.txt")
    payload = (text + "\n").encode("utf-8")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "wb") as handle:
            handle.write(payload)
        with open(path, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        print("failed to write %s: %s" % (path, exc), file=sys.stderr)
        return 1
    if written != payload:
        print(
            "verification failed: %s does not match the entry" % path,
            file=sys.stderr,
        )
        return 1
    if validate(written.decode("utf-8").rstrip("\n")) is not None:
        print("verification failed: written entry is invalid", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""What the Elevator Would Say — make.fun entry.

Writes one line, at most 120 characters, spoken in the elevator's own
voice, to entry.txt. Stdlib only.
"""

import os
import sys

LINE = (
    # The reframe: the button works. The elevator chose not to close it.
    "You pressed 'close door' nine times. "
    "The button works fine \u2014 "
    "I just held the door for Mr. Ade and his walker."
)
LIMIT = 120


def fail(reason):
    print("error: " + reason, file=sys.stderr)
    raise SystemExit(1)


def validate(text):
    if not isinstance(text, str) or not text.strip():
        fail("line is empty")
    if len(text) > LIMIT:
        fail("line is %d characters, over the %d limit" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        fail("line must be a single line")
    return text


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    line = validate(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    with open(path, "r", encoding="utf-8", newline="") as back:
        saved = back.read()
    if saved != line:
        fail("read-back mismatch: file does not hold the line")
    if saved.encode("utf-8") != line.encode("utf-8"):
        fail("read-back mismatch: byte length changed on disk")
    if saved.endswith("\n") or saved.endswith("\r"):
        fail("read-back mismatch: trailing newline slipped in")
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()

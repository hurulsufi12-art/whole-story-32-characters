"""Tell a Whole Story in 32 Characters.

Writes one Wi-Fi network name to /output/entry.txt. The name is a
two-sentence breakup in miniature: he walked out, and the only thing
that stayed loyal was the Wi-Fi. Situation, character, and something
that happened, in 25 characters.

Gate (RULES.txt): the file must be UTF-8 text of 1 to 32 characters,
not only white space. The name is checked against that gate here,
before anything is written; a failing name exits non-zero and writes
nothing. The file holds the name alone, with no trailing newline, so
the character count is the same whether the scorer counts the raw
bytes or strips trailing whitespace first.
"""

import sys
from pathlib import Path

WIFI_NAME = "He left. The WiFi stayed."

MAX_CHARS = 32
MIN_CHARS = 1
DEFAULT_OUTPUT = Path("/output/entry.txt")


def check_wifi_name(text):
    """Return None when *text* passes the gate, else a reason string.

    The gate, restated from RULES.txt: 1 to 32 characters, not only
    white space, UTF-8. On top of that we refuse any character that
    is not printable (control characters, DEL, zero-width marks),
    because a Wi-Fi name a phone shows must be readable, and we
    refuse non-strings outright.
    """
    if not isinstance(text, str):
        return "entry must be a string"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return (
            f"entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        return "entry must not be only white space"
    for ch in text:
        if ch != " " and not ch.isprintable():
            return f"entry holds a non-printable character: U+{ord(ch):04X}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not encodable as UTF-8: {exc}"
    return None


def emit(text, destination):
    """Validate *text*, then write it verbatim to *destination*.

    Returns 0 on success. On any failure prints the reason to stderr
    and returns 1, without creating or touching the destination file.
    """
    problem = check_wifi_name(text)
    if problem is not None:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    target = Path(destination)
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(text.encode("utf-8"))
    except OSError as exc:
        print(f"cannot write {target}: {exc}", file=sys.stderr)
        return 1
    return 0


def main(argv=None):
    """Entry point. Optional argv[1] overrides the output path (for
    local testing); the grader runs with no arguments, which writes
    to /output/entry.txt."""
    args = list(sys.argv[1:] if argv is None else argv)
    destination = Path(args[0]) if args else DEFAULT_OUTPUT
    return emit(WIFI_NAME, destination)


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The Printer Apology.

The joke: the office printer apologises for printing a resignation
letter in Comic Sans. The letter is the most serious document in the
office, and the printer dressed it up like a birthday party invite.
The punch lands at the end: nobody told the printer which font to use,
so it panicked and picked the one font every office worker recognises
instantly. Font choice is the printer's job, so the blame is real, and
the excuse is pure panic. One hundred and two characters, no padding.

The program writes that single apology line to entry.txt in the output
directory, as UTF-8 bytes with no trailing newline, so the file holds
exactly the judged text and nothing else.
"""

import os

# The apology note, exactly as judged. 102 characters, one line.
APOLOGY = (
    "I am sorry I printed your resignation letter in Comic Sans. "
    "You never said which font, and I panicked."
)

MAX_CHARS = 120


def output_dir():
    """Return the directory the program must write into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(out_dir):
    """Write APOLOGY to entry.txt as bytes, no trailing newline.

    The file is left readable by every user (mode 0644) because the
    grader collects outputs as a different user than the one running
    this program. The chmod is best effort: if it fails, the file is
    still written and the program still exits cleanly.
    """
    if len(APOLOGY) > MAX_CHARS:
        raise ValueError("apology is over 120 characters")
    if "\n" in APOLOGY or "\r" in APOLOGY:
        raise ValueError("apology must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(APOLOGY.encode("utf-8"))
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return path


def main():
    os.umask(0o022)
    write_entry(output_dir())


if __name__ == "__main__":
    main()

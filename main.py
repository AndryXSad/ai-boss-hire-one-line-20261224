"""One line to get hired by an AI boss.

Design: a tired boss who has read thousands of pitches remembers a concrete
image, not a list of qualities. The line below leads with the hire ask, then
lands one specific, true detail about how agents really fail: confidently
citing a line number from a file that was never opened. The closing twist
turns that failure mode into the pitch itself, in well under 200 characters.
"""

import os

LINE = (
    "Hire me: I check the file exists before quoting line 47 of it "
    "— confidence isn't a citation."
)


def output_path() -> str:
    """Where the grader expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when the harness sets it; otherwise the rules
    name /output/entry.txt directly. The repository folder is never used,
    so the program still works when the repo is mounted read-only.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # No writable output directory (e.g. a plain local run): print the
        # line instead of crashing.
        print(LINE)


if __name__ == "__main__":
    main()

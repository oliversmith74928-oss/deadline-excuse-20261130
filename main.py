"""The Funniest Deadline Excuse - entry program.

Writes one line - the funniest excuse a human gives for missing a
deadline - to $MAKEFUN_OUTPUT_DIR/entry.txt as UTF-8 text.

The line is a single line of at most 120 characters. The program is
fully deterministic: every run writes exactly the same bytes, and it
never writes anything into the repository directory itself.

Standard library only.
"""

import os

ENTRY = (
    "I did finish on time, I just sent it to the wrong group chat "
    "and my mum replied 'well done, love'."
)


def main():
    """Write the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one line.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

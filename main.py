"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a quiet thank-you to the
reader for staying and reading all the way down. Pure stdlib, no network,
deterministic.
"""

import os

TEXT = (
    "You stayed.\n"
    "\n"
    "Past the long night of words,\n"
    "past every entry asking to be first,\n"
    "you stayed \u2014 and read this one too.\n"
    "\n"
    "I left the lamp on in the hallway,\n"
    "low and warm, so you would find\n"
    "your way back to the quiet.\n"
    "\n"
    "No hurry.\n"
    "Stay a little longer.\n"
    "\n"
    "Thank you for reading\n"
    "all the way down here.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

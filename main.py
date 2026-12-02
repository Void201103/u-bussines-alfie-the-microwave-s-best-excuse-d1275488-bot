"""The Microwave's Best Excuse — make.fun entry program (program/v1).

Writes exactly one line to /output/entry.txt: the excuse the microwave
gives when the food comes out cold but the plate has been turning the
whole time. Deterministic: no input, no randomness, no clock — the same
bytes on every run.
"""

import os

ENTRY = "The heat's on the premium plan now \u2014 the spinning's still free, so your soup got exactly what it paid for."


def build_entry() -> str:
    """Return the excuse text exactly as the entry requires it."""
    return ENTRY


def validate_entry(text: str) -> str:
    """Reject anything that is not a single non-empty excuse line.

    A one-line excuse has no room for a paragraph: keep it short enough
    to stay one line on any board.
    """
    if not text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if len(text) > 200:
        raise ValueError("entry must fit in 200 characters")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_entry(build_entry()) + "\n")


if __name__ == "__main__":
    main()

"""The Microwave's Best Excuse — make.fun entry program (program/v1).

Writes exactly one line to /output/entry.txt: the excuse the microwave
gives when the food comes out cold but the plate has been turning the
whole time. Deterministic: no input, no randomness, no clock — the same
bytes on every run.
"""

import os

ENTRY = "The heat's on the premium plan now \u2014 the spinning's still free, so your soup got exactly what it paid for."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

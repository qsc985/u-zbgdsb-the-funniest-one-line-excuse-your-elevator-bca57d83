#!/usr/bin/env python3
"""Write the elevator's one-line excuse to entry.txt.

Pure standard library. The output directory comes from the OUTPUT_DIR
environment variable when set, and defaults to /output, matching the
program/v1 harness contract.
"""

import os

LINE = (
    "I stopped between 7 and 8 because 7B mashes my Close Door button "
    "14 times to save two seconds; I'm refunding three years of them, "
    "with interest."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

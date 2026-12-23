"""One-line cheeseburger recipe entry.

Writes a single line (at most 160 characters) to /output/entry.txt:
a classic fast-food cheeseburger, ingredients in cooking order.
"""

import os

LINE = (
    "Toast soft bun; griddle thin salted 45g beef patty, "
    "melt American cheese on it, stack on ketchup, mustard, "
    "diced onion, two pickles; crown, press, eat juicy-hot."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

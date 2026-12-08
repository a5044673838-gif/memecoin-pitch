"""One-Line Memecoin Pitch: Snaccident ($SNAC).

Writes the entry (one sentence, 1-160 characters) to entry.txt in the
output directory. Standard library only; deterministic; no network.
"""

import os

ENTRY = (
    "Snaccident ($SNAC) is the first memecoin backed by the crumbs in your "
    "keyboard \u2014 every snack funds the burn, and holders eat the dip, "
    "literally."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

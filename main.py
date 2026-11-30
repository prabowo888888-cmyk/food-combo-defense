"""Write one defended weird food combo line to MAKEFUN_OUTPUT_DIR/entry.txt.

Only the standard library is used. Nothing is written next to this script:
the grader runs the repo read-only, so the output goes to the directory
named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = (
    "Soy sauce on vanilla ice cream is salted caramel with a passport: "
    "cold cream tames the salt, dark umami deepens the sweet, and one "
    "spoonful turns skeptics into seconds."
)


def main() -> None:
    # The gate rejects anything outside 1-199 characters, so refuse to
    # write a bad entry rather than silently submitting an invalid one.
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} chars; must be 1-199")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

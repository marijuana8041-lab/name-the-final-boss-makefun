"""make.fun entry: Name the Final Boss.

Writes a single line of text (at most 60 characters) to
/output/entry.txt. Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = 'Vexhar, the Accountant of the Apocalypse'

MAX_CHARS = 60


def main() -> None:
    line = ENTRY
    assert line and line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

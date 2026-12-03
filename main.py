#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Deterministic writer (Python stdlib only, no network, no randomness, no
input files). Writes the single winning joke to entry.txt.

Output paths, in order:
  1. entry.txt next to this script (the repository snapshot), always.
  2. $MAKEFUN_OUTPUT when set, else /output/entry.txt, when that path is
     writable (the grader sandbox). A failure there never blocks path 1.
"""

import os
from pathlib import Path

ENTRY = "My manager asked for a quick sync, so I brought a sleeping bag and a will."


def _validate(entry: str) -> None:
    """Enforce the competition's own gates before anything is written.

    A bad entry must fail here, loudly, instead of ever reaching entry.txt:
    - 1-200 characters (the gate's length window)
    - exactly one line (no newline characters at all)
    - encodable as UTF-8
    - not only whitespace
    - no trailing newline (one line means exactly one line)
    """
    assert isinstance(entry, str) and entry, "entry must be a non-empty string"
    assert 1 <= len(entry) <= 200, f"entry must be 1-200 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be exactly one line"
    assert entry.strip(), "entry must not be only whitespace"
    assert not entry.endswith(("\n", "\r")), "entry must not end with a newline"
    entry.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8


def _write(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and one line means
    # exactly one line.
    path.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    _validate(ENTRY)
    here = Path(__file__).resolve().parent
    _write(here / "entry.txt")

    target = os.environ.get("MAKEFUN_OUTPUT") or "/output/entry.txt"
    try:
        _write(Path(target))
    except OSError:
        # Grader path not writable in this environment; the snapshot copy
        # above is the entry.
        pass


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Deterministic writer (Python stdlib only, no network, no randomness, no
input files). Writes the single winning joke to entry.txt.

Output paths:
  1. $MAKEFUN_OUTPUT when set, else /output/entry.txt — the PRIMARY,
     required write. The grader sandbox mounts the repository read-only
     and reads the entry from this path, so this write must succeed or the
     run fails loudly (non-zero exit).
  2. entry.txt next to this script (the repository snapshot) — best
     effort only, inside try/except. A failure there (e.g. read-only
     repository in the grader sandbox) must never fail the run.
"""

import os
import sys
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


def main() -> int:
    _validate(ENTRY)

    # Primary write first: the grader sandbox path. Any failure here is a
    # real failure and must exit non-zero.
    target = os.environ.get("MAKEFUN_OUTPUT") or "/output/entry.txt"
    _write(Path(target))

    # Best-effort repository copy. The grader mounts the repo read-only,
    # so this write raises OSError there; swallow it — the entry already
    # reached the sandbox path above.
    here = Path(__file__).resolve().parent
    try:
        _write(here / "entry.txt")
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

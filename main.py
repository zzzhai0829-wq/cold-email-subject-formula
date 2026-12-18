#!/usr/bin/env python3
"""Cold-email subject-line formula: print it and save it as the entry."""

from pathlib import Path

ENTRY = (
    "Formula: [Name], [trigger you spotted] — [quantified outcome] in "
    "[timeframe], without [usual cost]? Example: Priya, saw Acme hiring "
    "three SDRs — 12 qualified demos in 30 days, without new headcount?"
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Copy shared reference files into the skills that use them.

A skill has to work when it is installed alone, so it cannot read files from
elsewhere in the repo. Shared references are kept once under shared/ and
copied into each skill that needs them.

Usage:
    python3 scripts/sync-shared.py           # write the copies
    python3 scripts/sync-shared.py --check   # exit 1 if any copy is stale
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# source (under shared/) -> (file name inside the skill, skills that get a copy)
COPIES = {
    "scoring-system.md": ("SCORING.md", ["google-ads", "facebook-ads", "microsoft-ads", "cross-platform-audit"]),
}

NOTICE = "<!-- Generated copy of shared/{src}. Edit that file and run scripts/sync-shared.py. -->\n\n"


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for src, (name, skills) in COPIES.items():
        wanted = NOTICE.format(src=src) + (ROOT / "shared" / src).read_text()
        for skill in skills:
            dest = ROOT / "skills" / skill / name
            if not dest.parent.is_dir():
                sys.exit(f"ERROR: skills/{skill} does not exist")
            if not dest.exists() or dest.read_text() != wanted:
                stale.append(str(dest.relative_to(ROOT)))
                if not check:
                    dest.write_text(wanted)
    if check and stale:
        print("Stale shared copies: " + ", ".join(stale))
        print("Run: python3 scripts/sync-shared.py")
        return 1
    print(f"{'Checked' if check else 'Wrote'} shared copies; {len(stale)} {'stale' if check else 'changed'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Fail if the README's Skills section and the skills/ folder disagree.

Every folder in skills/ must be linked from the README's Skills section, every
link there must point at a folder that exists, and each category's stated count
must match its table.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    start = readme.index("## Skills\n")
    end = readme.index("\n## ", start + 1)
    section = readme[start:end]

    on_disk = {p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()}
    linked = set(re.findall(r"\]\(skills/([a-z0-9-]+)/\)", section))
    errors = []
    for name in sorted(on_disk - linked):
        errors.append(f"skills/{name} is not listed in the README Skills section")
    for name in sorted(linked - on_disk):
        errors.append(f"README lists skills/{name}, which does not exist")

    for block in re.split(r"\n### ", section)[1:]:
        title = block.split("\n", 1)[0]
        stated = re.search(r"^(\d+) skills?\.", block, re.M)
        rows = len(re.findall(r"^\| \*\*\[", block, re.M))
        if not stated:
            errors.append(f"category '{title}' has no skill count line")
        elif int(stated.group(1)) != rows:
            errors.append(f"category '{title}' says {stated.group(1)} skills but lists {rows}")

    total = re.search(r"All (\d+) skills live in", section)
    if total and int(total.group(1)) != len(on_disk):
        errors.append(f"README says {total.group(1)} skills; skills/ has {len(on_disk)}")

    for e in errors:
        print(f"[stale] {e}")
    if errors:
        return 1
    print(f"README Skills section matches skills/ ({len(on_disk)} skills).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

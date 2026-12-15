#!/usr/bin/env python3
"""Check that the hand-written site pages agree with the catalog.

docs/index.html and docs/quickstart.html are written by hand, so the skill
count and the install commands in them can drift from the repo. This fails
when the skill or category count on the home page is not the catalog's, when
either page stops showing the plugin install, or when either page names a
plugin that the marketplace does not have.

Usage:
    python3 scripts/check-site.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def main() -> int:
    catalog = json.loads((DOCS / "catalog.json").read_text())
    skills = sum(len(c["skills"]) for c in catalog["categories"])
    categories = len(catalog["categories"])
    marketplace = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    plugins = {p["name"] for p in marketplace["plugins"]}
    errors = []

    index = (DOCS / "index.html").read_text()
    patterns = [
        (r"(\d+) open-source Claude Code skills", skills, "skills"),
        (r"(\d+) marketing skills across", skills, "skills"),
        (r"marketing skills across (\d+) categories", categories, "categories"),
        (r"(\d+) skills, 3 specialized agents", skills, "skills"),
        (r'number-item-value">(\d+)</div>\s*<div class="number-item-label">Skills', skills, "skills"),
        (r'number-item-value">(\d+)</div>\s*<div class="number-item-label">Categories', categories, "categories"),
    ]
    for pattern, want, what in patterns:
        found = re.findall(pattern, index)
        if not found:
            errors.append(f"docs/index.html: no text matching '{pattern}'; update scripts/check-site.py if the wording changed")
        for value in found:
            if int(value) != want:
                errors.append(f"docs/index.html: says {value} {what} ('{pattern}'), catalog has {want}")

    for name in ("index.html", "quickstart.html"):
        text = (DOCS / name).read_text()
        if "/plugin marketplace add dgtldept/claude-marketing" not in text:
            errors.append(f"docs/{name}: does not show the marketplace add command")
        for plugin in re.findall(r"/plugin install ([a-z0-9-]+)@claude-marketing", text):
            if plugin not in plugins:
                errors.append(f"docs/{name}: installs '{plugin}', which is not a plugin in marketplace.json")

    for cat in catalog["categories"]:
        for skill in cat["skills"]:
            m = re.search(r"claude plugin install ([a-z0-9-]+)@claude-marketing", skill.get("install_command", ""))
            if not m or m.group(1) not in plugins:
                errors.append(f"catalog.json: {skill['name']} has no valid plugin install command; run scripts/collect-metadata.py")

    for e in errors:
        print(f"ERROR: {e}")
    print(f"Checked site pages against {skills} skills in {categories} categories; {len(errors)} problem{'s' if len(errors) != 1 else ''}.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

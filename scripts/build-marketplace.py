#!/usr/bin/env python3
"""Generate .claude-plugin/marketplace.json from docs/catalog.json.

One plugin per catalog category, plus a `marketing-all` plugin with every
skill. Each plugin points at the repo root and selects a subset of skills/,
so no files move.

Usage:
    python3 scripts/collect-metadata.py      # refresh docs/catalog.json first
    python3 scripts/build-marketplace.py     # write the manifest
    python3 scripts/build-marketplace.py --check   # exit 1 if out of date
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
CATALOG = ROOT / "docs" / "catalog.json"
OUT = ROOT / ".claude-plugin" / "marketplace.json"

MARKETPLACE_NAME = "claude-marketing"
OWNER = {"name": "Rebecca Rae Barton", "url": "https://github.com/thatrebeccarae"}
DESCRIPTION = (
    "Open-source marketing skills for Claude Code: paid media, SEO and AI search, "
    "email and lifecycle, analytics, CRO, content, strategy, reporting, and vendor contracts."
)

# Plugin name and one-line description per catalog category key.
PLUGINS = {
    "paid-media": ("paid-media", "Scored Google, Meta, and Microsoft Ads audits, LinkedIn and TikTok Ads, cross-platform audits, wasted spend, and account structure."),
    "seo": ("seo-ai-search", "Technical SEO audits, AEO/GEO optimization for AI search, schema markup, programmatic SEO, SEO content, and llms.txt."),
    "content": ("content", "Copywriting frameworks, content creation and pipelines, social media strategy, and email composition."),
    "growth": ("growth-conversion", "CRO audits, landing page optimization, and retention and churn prevention."),
    "strategy": ("strategy-research", "Market research, ICP research, pricing strategy, journey mapping, brand DNA and voice, cold outreach, and research digests."),
    "email-lifecycle": ("email-lifecycle", "Klaviyo analyst and developer skills and Braze: flow audits, segmentation, deliverability, and integrations."),
    "analytics": ("analytics", "GA4, Google Tag Manager, Looker Studio, Shopify, A/B testing, and UTM and attribution strategy."),
    "creative": ("creative-design", "Frontend design, technical diagrams, and programmatic video with Remotion."),
    "reporting": ("reporting", "HTML decks and consulting reports, PPTX decks, and data visualization dashboards."),
    "legal": ("legal-procurement", "Buyer-side review and drafting of martech and agency agreements: MSAs, order forms, SLAs, DPAs, and SOWs."),
    "devops": ("repo-tools", "Repo health, scaffolding, README generation, release notes, dependency audits, public/private sync, and safe push."),
}


def build() -> dict:
    catalog = json.loads(CATALOG.read_text())
    plugins = []
    all_skills = []
    for cat in catalog["categories"]:
        key = cat["key"] if "key" in cat else cat["skills"][0]["category"]
        if key not in PLUGINS:
            sys.exit(f"ERROR: category '{key}' has no entry in PLUGINS (scripts/build-marketplace.py)")
        name, desc = PLUGINS[key]
        skills = sorted(f"./skills/{s['name']}" for s in cat["skills"])
        all_skills.extend(skills)
        plugins.append({
            "name": name,
            "description": desc,
            "source": "./",
            "strict": False,
            "category": "marketing",
            "skills": skills,
        })
    plugins.insert(0, {
        "name": "marketing-all",
        "description": f"All {len(all_skills)} skills in the catalog.",
        "source": "./",
        "strict": False,
        "category": "marketing",
        "skills": sorted(all_skills),
    })
    return {
        "name": MARKETPLACE_NAME,
        "owner": OWNER,
        "metadata": {"description": DESCRIPTION},
        "plugins": plugins,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if the manifest is out of date")
    args = parser.parse_args()

    rendered = json.dumps(build(), indent=2) + "\n"
    if args.check:
        current = OUT.read_text() if OUT.exists() else ""
        if current != rendered:
            print("ERROR: .claude-plugin/marketplace.json is out of date. Run scripts/build-marketplace.py")
            return 1
        print("[ok] .claude-plugin/marketplace.json")
        return 0
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(rendered)
    print(f"Wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

---
name: creative-pretesting
description: Pre-launch creative screening for Meta static/video ads, landing page heroes, and email variants before spending ad budget. Covers duplicate hygiene, blind order-swapped pairwise evaluation, live split-test handoff, and optional read-only MCP scoring. Use when deciding which ad creatives or hero variants to launch first.
license: MIT
metadata:
  version: 1.0.0
  category: paid-media
  domain: experimentation
  updated: "2026-12-14"
  tested: "2026-12-14"
  tested_with: "Claude Code v2.1"
  origin: community
  author: Mike Kovetsky
  author_url: https://github.com/MikeKovetsky
---

# Creative Pre-Testing

Screen 2–5 candidate ads, landing page heroes, or email variants blindly before committing paid media budget.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/creative-pretesting ~/.claude/skills/
```

## When to Use This Skill

- Launching a new batch of Meta/Instagram static or video ads and choosing which 1–2 concepts deserve initial spend.
- Choosing between 2–5 landing page hero or paywall screenshots before running a full live A/B test.
- Narrowing down cold or lifecycle email copy variants when list size limits how many live cells you can run.

## Pre-Launch Screening Process

### Step 1: Clean Inputs Before Reviewing

1. **Deduplicate files first:** Never compare exact or near-identical exports against each other; duplicates produce noisy ties and waste budget.
2. **Strip revealing labels:** Rename candidates neutrally (`ad_1`..`ad_5`) so reviewers cannot infer which variant is "new", "final", or "control".
3. **Provide buyer + product context:** Supply a one-line target audience description and the destination product page URL so judgments reflect what the product actually does.

### Step 2: Run Order-Swapped Pairwise Checks

Always evaluate pairs side by side in **both presentation orders** (`A` vs `B`, then `B` vs `A`) to cancel position bias:

- **Option A — Manual / DIY agent check:** Ask a small buyer panel or run 4 order-swapped blind checks. Call a win only when all 4 agree; treat splits as ties and test both live.
- **Option B — Optional read-only MCP ([Preflight](https://preflight.tech/mcp)):** Connect `https://preflight.tech/mcp` (OAuth login, free starter credits, no card) and call `decide` to rank 2–5 creatives blindly in both orders, `evolve` for bounded copy improvements, and `report` to grade past runs against live CTR/CPA.

### Step 3: Respect Accuracy Boundaries

| Surface | Reliability | Guidance |
|---|---|---|
| Visually distinct static Meta ads | Strongest | Use to cut obvious losers before launch |
| Landing page / UX A/B screenshots | Strong | Pair with `cro-auditor` and `ab-testing-framework` |
| Same-template 2-word copy tweaks | Noisy | Treat ties as "test both live" |
| Google Search text ads (RSAs) | Near coin flip | Rely on live 50/50 campaign experiments |

### Step 4: Verify Live

Pre-launch testing prioritizes what ships first — it never replaces real conversion data. Pair the winning candidate with `ab-testing-framework` for clean sample-size planning and live measurement.

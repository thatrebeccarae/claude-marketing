# Contributing

Thanks for your interest in contributing to claude-marketing. Whether it's a bug report, a new skill idea, or a documentation improvement — it all helps.

## What We're Looking For

- **Bug reports** — something broken? [Open an issue](https://github.com/dgtldept/claude-marketing/issues/new?template=bug_report.md)
- **Skill suggestions** — ideas for new skills or improvements to existing ones
- **Documentation fixes** — typos, unclear instructions, missing steps
- **New skills** — production-tested skills for marketing platforms, analytics, or data visualization

## Getting Started

1. **Fork** the repository
2. **Clone** your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/claude-marketing.git
   cd claude-marketing
   ```
3. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-skill-name
   ```

## Submitting a Skill

Every skill needs at minimum:

| File | Purpose |
|------|---------|
| `SKILL.md` | Frontmatter + instructions Claude reads at invocation |
| `REFERENCE.md` | Platform-specific reference data (benchmarks, API schemas, field mappings) |
| `EXAMPLES.md` | Working examples with realistic prompts and expected output |

### SKILL.md Frontmatter

```yaml
---
name: your-skill-name
description: "One-line description of what the skill does"
license: MIT
metadata:
  version: 1.0.0
  category: paid-media | seo | content | growth | strategy | email-lifecycle | analytics | creative | reporting | legal | devops
  domain: the-platform-or-focus-area
  updated: "YYYY-MM-DD"
  tested: "YYYY-MM-DD"
  tested_with: "Claude Code vX.Y"
  origin: custom
  author: Your Name
  author_url: https://github.com/your-username
---
```

Top-level keys are limited to the [Agent Skills specification](https://agentskills.io/specification): `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`. Everything else goes under `metadata` as a quoted string. CI rejects other top-level keys, because some Claude surfaces refuse to load a skill that has them.

After adding or removing a skill, regenerate the derived files:

```bash
python3 scripts/collect-metadata.py
python3 scripts/generate-skill-pages.py
python3 scripts/build-marketplace.py
python3 scripts/build-skill-landing.py
bash scripts/convert.sh
```

### Quality Checklist

Before submitting, verify:

- [ ] Skill has been tested with Claude Code (not just written — actually used)
- [ ] REFERENCE.md contains real benchmarks, schemas, or platform data
- [ ] EXAMPLES.md prompts produce useful, accurate output
- [ ] No API keys, secrets, or PII in any files
- [ ] Scripts include input validation and error handling
- [ ] Works without MCP servers (graceful degradation if no live API access)
- [ ] Meets the [Skill Standard](#skill-standard): description, output rules, dated platform facts, trigger test

## Skill Standard

New skills and rewrites follow these rules. Existing skills are being brought up to them release by release.

### Description (frontmatter)

The description decides whether Claude loads the skill, so write it as a trigger, not a summary.

- 500 characters or fewer.
- Say what the skill does in one clause, then name the situations and questions it answers ("Use when the user asks why Shopping impressions dropped, ...").
- Name the neighboring skill to use instead for the nearest out-of-scope request ("For feed disapprovals, use `google-merchant-center`").
- Do not trigger on bare generic words such as "analytics" or "performance".

### Install block

Every `SKILL.md` has a `## Install` heading followed by a generated block between `<!-- landing:start -->` and `<!-- landing:end -->` markers. Do not write or edit it by hand. Add the heading, then run:

```bash
python3 scripts/collect-metadata.py
python3 scripts/build-marketplace.py
python3 scripts/build-skill-landing.py
```

Setup steps specific to the skill (connecting an MCP server, a config file) go under the block as `###` headings.

### Output rules

Every skill that analyzes an account, site, or document states these rules in its own words.

- **Separate what is known from what is inferred.** Findings come from the data provided. Hypotheses are labeled as hypotheses. Missing inputs are listed.
- **Never estimate a missing input.** If a number, export, or setting was not provided, say it is missing and what it would change. Do not fill it with a benchmark.
- **Label estimates.** A figure the skill calculates or assumes carries the word "estimate" and its basis.
- **Give a fixed output format** (sections or a table) so two runs on the same input can be compared.

### Audit checks

- Each check resolves to **Pass**, **Fail**, **Unknown**, or **N/A**. Unknown means the evidence to decide was not available. It is not a fail and is not scored as one.
- Report evidence coverage (checks decided out of checks applicable) next to the score. A score built on low coverage says so.
- Thresholds that come from a vendor carry a source. Thresholds that are practitioner judgment are labeled as that.

### Platform facts

- Any fact that a vendor can change (feature names, limits, API versions, policy dates) carries the date it was last checked, as `(checked YYYY-MM)`, and comes from the vendor's own documentation.
- Do not hard-code API versions in prose where "the current version" will do.
- The `tested` date in frontmatter is the last date the skill was run end to end, not the last edit.

### Reference routing

When `REFERENCE.md` passes about 300 lines, split it into `references/<topic>.md` files and add a routing table to `SKILL.md` that says which file to read for which task. Claude then loads only what the task needs. `REFERENCE.md` stays as the index.

### Trigger test

Each skill ships `evals/triggers.json` with at least three prompts: one that names the skill's subject directly, one that describes the problem without naming it, and one near miss that belongs to a neighboring skill.

```json
{
  "should_trigger": ["Why did my Shopping impressions drop last week?"],
  "should_not_trigger": ["Audit my Meta Ads account"]
}
```

## Pull Request Process

1. **Branch naming:** `feature/skill-name`, `fix/issue-description`, or `docs/what-changed`
2. **Keep PRs focused** — one skill or one fix per PR
3. **Fill out the PR template** — it's short, and it helps review go faster
4. **Test your changes** — run the skill with Claude Code and confirm the output makes sense

PRs are reviewed within a week. If your skill needs iteration, you'll get specific feedback on what to adjust.

## Style Guide

### Skill Naming

- Lowercase, hyphenated: `klaviyo-analyst`, `google-analytics`, `pro-deck-builder`
- Name describes the platform or capability, not the implementation

### Documentation

- Write for someone who knows their platform but is new to Claude Code skills
- Be specific — "click the gear icon" beats "go to settings"
- Include real numbers in benchmarks (with sources or date ranges)

### Scripts

- Python 3.8+ compatible
- Include input validation for file paths, API keys, and user input
- Use `argparse` for CLI scripts
- Follow the existing patterns in `scripts/` directories

## Code of Conduct

Be kind. Be constructive. Assume good intent.

This is a small project. We don't need a 2,000-word conduct policy to treat each other well. If you're here to help people do better marketing with better tools, you're welcome.

If someone's behavior makes contributing feel unwelcome, email **security@rebeccaraebarton.com** and it'll be handled directly.

## Shared References

Reference files used by more than one skill live once in `shared/` at the repo root and are copied into each skill that uses them by `scripts/sync-shared.py`. A skill must work when installed alone, so it never reads a file outside its own folder.

| Source | Copied into each skill as | Purpose |
|------|---------|---------|
| `shared/scoring-system.md` | `SCORING.md` | Weighted audit scoring, unknown results and evidence coverage, grade thresholds |

### Reference Loading Convention

- Skills always load their own `REFERENCE.md` at invocation
- Skills load shared material from the copy in their own folder (for example `SCORING.md`), never from `shared/` or another skill's folder. Edit the source in `shared/`, then run `python3 scripts/sync-shared.py`
- Skills should **never** load another skill's `REFERENCE.md` directly
- Reference files should be optimized for token efficiency (tables over paragraphs, no redundancy)

## CHECKS.md Convention (Audit Skills)

Audit-oriented skills (google-ads, facebook-ads, microsoft-ads, account-structure-review, wasted-spend-finder, klaviyo-analyst, shopify) should include a `CHECKS.md` file with numbered, severity-tagged checks.

### Check Format

```markdown
### [ID]: Check Name [Severity, Multiplier]
- **Check:** What is being evaluated
- **Pass:** Criteria for PASS (1.0)
- **Warning:** Criteria for WARNING (0.5)
- **Fail:** Criteria for FAIL (0.0)
- **Quick Win:** Yes/No (estimated fix time)
```

### Check ID Convention

IDs use platform prefix + category abbreviation + number:
- Google: `G-CT1`, `G-WS1`, `G-ST1`, `G-KW1`, `G-AD1`, `G-SE1`
- Meta: `M-PX1`, `M-CR1`, `M-ST1`, `M-AU1`
- Microsoft: `MS-TE1`, `MS-SB1`, `MS-SA1`, `MS-CE1`, `MS-SP1`

### Scored Output

When a skill has CHECKS.md, it should produce a health score (0-100, grade A-F) using the algorithm in the skill's `SCORING.md`. Output must include Quick Wins, Category Breakdown, and Prioritized Action Plan sections.

## Hard Rules

Audit skills should include a `## Hard Rules` section in their `SKILL.md`. These are non-negotiable constraints that Claude must never violate when making recommendations (e.g., "Never recommend Broad Match without Smart Bidding"). Hard rules protect against recommendations that could waste budget or break compliance.

## Cross-Skill Orchestration Pattern

Some skills orchestrate other skills by spawning parallel tasks. The pattern:

1. **Orchestrator skill** collects context from the user (business type, platforms, budgets, goals)
2. **Spawns sub-tasks** via Claude Code's Task tool — one per platform or analysis dimension
3. Each sub-task **loads its own skill files** (SKILL.md, CHECKS.md, REFERENCE.md) and produces structured results
4. **Orchestrator reads all results** and merges into a unified report
5. **Cross-cutting analysis** adds intelligence that no single-skill audit can provide
6. Optionally **pipes to a reporting skill** (e.g., pro-deck-builder) for a client-ready deliverable

The `cross-platform-audit` skill is the reference implementation. Future orchestrator skills (e.g., a full DTC audit running Klaviyo + Shopify + GA4 in parallel) should follow this same pattern.

### Key Rules for Orchestrator Skills

- Sub-tasks must be **independent** — they should not depend on each other's output
- Each sub-task should produce a **self-contained result** that the orchestrator can read and merge
- The orchestrator is responsible for **cross-cutting analysis** that spans multiple sub-task results
- Sub-tasks should load `SCORING.md` for consistent scoring across platforms

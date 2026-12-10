# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.9.0] - 2026-12-09

### Added

- **Claude Code plugin marketplace.** `.claude-plugin/marketplace.json` makes the repo installable with `/plugin marketplace add thatrebeccarae/claude-marketing`. One plugin per catalog category (`paid-media`, `seo-ai-search`, `content`, `growth-conversion`, `strategy-research`, `email-lifecycle`, `analytics`, `creative-design`, `reporting`, `legal-procurement`, `repo-tools`) plus `marketing-all`. The manifest is generated from `docs/catalog.json` by the new `scripts/build-marketplace.py`, and CI fails if it drifts.
- **`docs/llms.txt`** — generated index of the site and every skill for AI crawlers and answer engines.

- **`vendor-contract-review` skill (v1.0.0)** — the catalog's first legal and procurement skill. Reviews, redlines, and drafts the agreements marketing teams sign with software and service providers: MSAs, SaaS subscription terms, order forms, SLAs, DPAs, agency SOWs, creator agreements, and media insertion orders. Works from the customer's side, against a company `vendor-playbook.md` when one exists and in a labeled provisional mode when it does not. SKILL.md covers intake, a six-step review workflow, a Red/Yellow/Green/Missing risk scheme, a fixed output format, a drafting mode, fourteen marketing-specific traps (pricing metric drift, auto-upgrade tiers, AI training on customer data, consent record portability, agency-owned ad accounts, undisclosed media rebates), and twelve hard rules including a mandatory not-legal-advice notice, counsel escalation triggers, and a confirmation gate before anything is sent to a vendor. REFERENCE.md holds the clause playbook (typical vendor paper, why it matters, ask, fallback) across commercial, data and privacy, service levels, risk allocation, exit, agency, creator, and insertion-order terms, plus a playbook template, a key-terms abstract template, SLA downtime math, drafting outlines for an SLA schedule and order form special terms, and a 15-point DPA checklist. EXAMPLES.md has five worked examples. Tested end to end with Claude Code against a synthetic vendor agreement.
- **New catalog category: Legal & Procurement** (`category: legal`) in `scripts/collect-metadata.py`, the README skill tables, and the site.

### Changed

- **SKILL.md frontmatter now follows the Agent Skills specification.** `origin`, `author`, and `author_url` moved from top-level keys to `metadata` in all skills, and `updated`/`tested` dates are quoted strings. Top-level keys are now only `name`, `description`, `license`, and `metadata`. CI enforces the allowed key list and the 1,024-character description limit. `docs/catalog.json` and the tool exports are unchanged by the move.
- **README Quick Start leads with plugin install**, then `npx skills add` for other agents, then manual clone-and-copy.
- **`docs/sitemap.xml` is generated** by `scripts/generate-skill-pages.py` from the catalog, with per-skill `lastmod` dates. `quickstart.html` is now included.

### Fixed

- **Live skill pages shipped an empty GA4 ID.** The deploy workflow never passed `GA4_ID` to the page generator, so every deployed skill page loaded `gtag` with no ID. The workflow now reads it from the `GA4_ID` repository variable.
- **README pointed at a setup script that does not exist** (`scripts/setup.py`). The Setup Wizard table and troubleshooting step now name the real pack wizards in `skill-packs/scripts/`.
- **README listed A/B Testing Framework under Growth & Conversion** while the catalog and site list it under Analytics. README now matches.
- **Invalid `sameAs` URL** in the landing page structured data replaced.
- **Claude Code documentation links** updated to the current docs domain.

### Removed

- **`workflows/ga4-gtm-pipeline/GETTING_STARTED.md`** — the n8n build walkthrough now lives on page 6 ("Deploying Workflows (n8n)") of the Claude Marketing — The Complete Guide. The Notion page goes deeper than the repo file did — adds hosting-option trade-offs (n8n Cloud vs self-hosted vs hosted-with-storage), a who-does-what split between engineering and marketing, day-to-day use guidance, and operational notes on sGTM, Consent Mode v2, and the AEO scaffold.

### Added

- **`klaviyo-analyst` is now MCP-first (v1.1.0).** SKILL.md install steps lead with the official Klaviyo MCP server (`https://mcp.klaviyo.com/mcp`, OAuth + dynamic client registration, `?read-only=true` for audit-only sessions) and the `uvx klaviyo-mcp-server@latest` local alternative. The Python scripts are demoted to a "Fallback: Local CLI" section for CI/cron use cases. A Cowork callout in the 4-Phase Audit workflow notes that the audit is built for unattended execution. Troubleshooting and Security Notes sections now split between MCP-path and script-path guidance.
- **`klaviyo-developer` MCP awareness (v1.1.0).** New "MCP vs. SDK: When to Use Which" section near the top of the skill explains when to reach for the MCP (schema exploration, event-firing debugging, ad-hoc inventory) and when to stay with the SDK (production code, bulk imports, webhooks, CI). The skill remains SDK-first by design.
- **MCP Server Reference appendices** in both `klaviyo-analyst/REFERENCE.md` and `klaviyo-developer/REFERENCE.md`. Documents the full Klaviyo MCP tool inventory (40+ tools across Accounts, Campaigns, Catalogs, Events & Metrics, Flows, Groups, Images, Profiles, Reporting, Templates, Translations), read/write status per tool, OAuth setup, local install via `uvx`, read-only URL flag, required Klaviyo user role (Owner/Admin/Manager), and API revision pin (`2026-04-15`). The developer reference also includes integration debugging recipes mapping common problems to MCP tool sequences.
- **Root README Klaviyo MCP setup expanded** to document both the remote OAuth path (now Option A, recommended) and the local `uvx` path (Option B). The Klaviyo skill catalog rows note MCP-first status for the analyst skill and MCP-aware status for the developer skill.

### Fixed

- **`klaviyo-analyst` "Repeatable Audit Workflow" — aligned with the canonical MCP tool names.** The prior section used a `klaviyo_*` prefix convention (SDK-style) that doesn't match the official Klaviyo MCP server's naming. Updated to reference tools by their canonical names as published in [Klaviyo's MCP docs](https://developers.klaviyo.com/en/docs/klaviyo_mcp_server): `get_account_details`, `get_metrics`, `get_metric`, `get_flows`, `get_flow`, `get_flow_report`, `get_campaigns`, `get_campaign_report`, `get_segments`, `get_segment`, `get_lists`, `get_list`, `get_catalog_items`, `query_metric_aggregates`, `get_events` — in invocation order, with notes on the available write tools and how to gate them via `?read-only=true`.

### Changed

- **Root README — Complete Guide and companion essay surfaces.** Origin and the Complete Guide are now woven into the intro prose between the three-layer skill description and Quick Start, with the companion essay linked mid-sentence and a centered `Get the Complete Guide | Free` button after the Complete Guide pitch. The inline `Browse the Skill Catalog` link in the Skills section was replaced with a centered `View Catalog | Live` button, with the demo-site description folded into the preceding paragraph. The Workflows section pointer now references the Complete Guide for the n8n build walkthrough instead of the deleted GETTING_STARTED.md, and the Other Resources table uses asset titles as link text ("The Marketing Expertise Layer for Claude Code", "Claude Marketing — The Complete Guide") instead of generic descriptors.
- **`workflows/ga4-gtm-pipeline/README.md` trim and CTA rework.** Architecture Overview's full ASCII diagram condensed to a 3-stage prose summary. How It Works rewritten as a 3-paragraph narrative (was a 10-step list). Multi-property and Claude model cost tables removed. GTM Write Safety bullets dropped. What's Included simplified to a 2-line list. The Complete Guide CTA moved from the header badge row to the end of the What It Does section, with positioning prose ("the version of this README I'd hand to an engineer setting it up for a marketing team") and a centered `Get the build walkthrough | Free` button. Setup Step 3 trimmed to a one-sentence pointer. Resources section uses asset titles as link text. Stale Sonnet references in the Agents Used and Prerequisites tables corrected to Opus + adaptive thinking (matches the model swap shipped in 1.8.0).

### Fixed

- **Deploy Site CI workflow self-gates to public repo only** — `.github/workflows/deploy-site.yml` previously failed on every push to `claude-marketing-dev` because the private repo doesn't have GitHub Pages enabled. Added `if: github.repository == 'thatrebeccarae/claude-marketing'` to both jobs so the workflow no-ops on dev.
- **`skills/github-readme/REFERENCE.md` source genericized** — dev source previously contained literal hostnames and client names as documentation examples for pre-commit hook regex patterns. Replaced with the same placeholder values the public mirror already used. Removed the corresponding entries from `sync-public.conf` EXCLUDE_PATHS so future syncs don't need a manual restore step.
- **n8n reference workflow `Read Previous Counts` node provides multi-day history** — updated the node's JS to read `{monitoring_dir}/history/YYYY-MM-DD.json` snapshots and emit `{event_counts, history: [...]}` shape. Enables the W2 rolling_zscore anomaly detection mode to actually fire when sufficient history is present. Falls back gracefully (empty history array) when the history dir doesn't exist yet, in which case `compare-events.js` auto mode uses binary detection.

### Added

- **`scripts/build-skill-packs.py` regenerates root README pack list and pack docs table** — two new marker blocks in `README.md` (`<!-- PACK-LIST-START/END -->` and `<!-- PACK-DOCS-START/END -->`) are now populated from pack frontmatter. Eliminates the drift class that produced the dev-tools-pack count error before. CI's `--check` mode catches drift in the README sections in addition to the pack files themselves.

### Changed

- **Skill packs now derive composition from a single source of truth.** Each `skill-packs/*-pack.md` file gains YAML frontmatter declaring its `skills:` list. The "What's Included" table and the compound install command are regenerated from that frontmatter by `scripts/build-skill-packs.py` between marker-bounded sections. Skill descriptions in pack tables are pulled from each skill's own SKILL.md frontmatter (single source of truth for descriptions too). Adding or removing a skill from a pack now requires editing one place — the pack's frontmatter — and rerunning the build script.
- **Setup wizards (`setup-dtc.py`, `setup-paid-media.py`) read pack composition from frontmatter** instead of a hardcoded `SKILLS = {...}` dict. Per-skill setup metadata (API key prompts, requirements, health checks) stays in the script as `SKILL_METADATA`. Skills listed in pack frontmatter without a `SKILL_METADATA` entry are treated as "no setup required" — wizard skips API key collection but reports them as configured.

### Added

- **`scripts/build-skill-packs.py`** — generator that reads each pack's frontmatter and rewrites the table + install command between `<!-- SKILLS-TABLE-START/END -->` and `<!-- INSTALL-CMD-START/END -->` markers. Supports `--check` for CI drift detection. Errors loudly when a pack references a non-existent skill.
- **CI guard (`validate-skill-packs` job in `.github/workflows/lint.yml`)** — validates every skill in pack frontmatter exists in `skills/`, and runs `build-skill-packs.py --check` to ensure the generated sections are in sync.

## [1.8.0] - 2026-04-29

Audit 2026-04 — agent-script modernization across `ga4-gap-analyzer`, `ga4-monitor`, and `gtm-implementer`. See `.planning/ROADMAP.md` plan 05-03 for the full audit context. The remaining W4 (n8n workflow JSON re-wiring) stays in the parking lot pending parallel pipeline work.

### Changed

- **`ga4-gap-analyzer` modernization (W1)** — gap analysis now uses Claude Opus 4.6 with adaptive thinking (`thinking: { type: "adaptive" }`) instead of Sonnet 4.6 standard. Trades higher per-call cost for stronger root-cause reasoning on missing events. Anomaly analysis still on Haiku 4.5 (unchanged — fast pattern matching is the right shape there).
- **`ga4-gap-analyzer` AEO awareness** — when the client config sets `aeo_tracking_enabled: true`, the gap-analysis system prompt is augmented with LLM-traffic context (~70% Direct attribution caveat, AI referrer host regex, `ai_referral` event scaffold recommendation). Default (`false` or unset) preserves baseline prompt behavior.

### Added

- **`agents/ga4-gap-analyzer/AB_TEST_OPUS_4_7.md`** — sidecar A/B test plan for evaluating Opus 4.7 against the Opus 4.6 baseline once initial production data is available. Covers token-efficiency, cost, latency, and quality decision criteria.
- **Per-client model override** — `gap_analysis.model` and `gap_analysis.max_tokens` fields in the client config now flow through to the Anthropic request body, enabling A/B testing without code changes.

### Documentation

- **`agents/ga4-gap-analyzer/README.md`** rewritten — new "Reasoning model" section explains the Opus + adaptive thinking choice and the forced-tool-use tradeoff; new "AEO awareness" section documents the `aeo_tracking_enabled` flag; cost notes recalibrated for the new model + thinking pricing.
- **`agents/ga4-monitor/README.md`** rewritten — new "Auto-Collected Event Exclusion List" and "Anomaly Detection" sections document the data file, the `auto`/`binary`/`rolling_zscore` method modes, and the upstream input shape required for multi-baseline detection.

### Changed (W2)

- **`ga4-monitor` auto-event exclusion list externalized** — moved from a 6-event hardcoded set inside `compare-events.js` to `data/ga4-auto-events.json`. The new list covers GA4's full Enhanced Measurement set (form_*, video_*, file_download, view_search_results) plus mobile-app events (first_open, screen_view, notification_*) that today get false-flagged as "unexpected." The script reads from a `Read Auto Events` n8n node when available; falls back to an embedded synced copy otherwise.
- **`ga4-monitor` multi-baseline anomaly detection** — replaces the binary "previous count >100, now exactly 0" check with a multi-baseline approach: rolling 7-day mean + z-score, same-day-last-week, same-day-4-weeks-ago. Alerts only when ≥2 of 3 baselines flag the same event. Catches partial drops the old check missed; avoids false-fires on legitimate event deletions. Configurable via `anomaly_detection.{method,min_history_days,z_threshold,drop_floor_pct}`. Defaults to `auto` mode — uses rolling_zscore when enough history, falls back to binary otherwise.

### Added (W2)

- **`agents/ga4-monitor/data/ga4-auto-events.json`** — canonical GA4 auto-event exclusion list, organized by category (`automatic`, `enhanced_measurement_web`, `enhanced_measurement_mobile`).
- **Client config schema additions** (`schemas/client-config.schema.json`):
  - `aeo_tracking_enabled: bool` — toggles AEO context injection in W1's gap-analyzer prompt
  - `anomaly_detection: object` — knobs for the new W2 multi-baseline detection
  - `gap_analysis: object` — backports W1's `model` and `max_tokens` overrides into the schema (previously the script accepted these but the schema rejected them)
- **Event spec schema** (`schemas/event-spec.schema.json`) — `trigger_type` enum bumped to include `CLICK`, `LINK_CLICK`, `FORM_SUBMISSION` (the GTM Implementer already handles these; the schema previously didn't allow them).

### Changed (W3)

- **`gtm-implementer` server-side container guard** — `workspace-preflight.js` now detects sGTM containers via the GTM API response and exits with `route: "unsupported_container_type"` instead of falling through to the web-container resource builders. The downstream `gaawe`/`gaawc` payloads don't apply to sGTM's resource model; this prevents creating broken resources.
- **`gtm-implementer` AEO scaffold** — when `aeo_tracking_enabled: true` and the spec doesn't already define `ai_referral`, `build-gtm-resources.js` appends a self-contained scaffold: a Custom JS variable matching `document.referrer` against the AI host regex, a pageview trigger keyed on the variable, and a GA4 Event tag posting the matched host as an event parameter. Idempotent — the existing resource-name dedup handles re-runs.

### Added (W3)

- **`agents/gtm-implementer/README.md`** — new "Server-Side GTM (sGTM)" section documenting the safety guard, "AEO Scaffolding" section documenting the `ai_referral` resources, and a "Consent Mode v2" awareness note (P3 — not implemented; current US-only client base).
- **`workflows/ga4-gtm-pipeline/architecture.md`** — model reference updated from stale `claude-sonnet-4-20250514` to current Opus 4.6 + adaptive thinking; cost table notes calibration is now per-client; tech stack row reflects Opus + Haiku split.

## [1.7.0] - 2026-04-21

### Changed

- **Renamed `gtm` skill to `google-tag-manager`** — the `name:` frontmatter field now matches the folder name (`skills/google-tag-manager/`), restoring consistency with every other skill in the catalog. Install commands, catalog entries, and generated integrations/ files updated.

### Documentation

- **CHANGELOG backfill** — previously undocumented skills from 2026-03-18 and 2026-03-19 added to their corresponding version entries. The `skills/` directory now matches what the CHANGELOG claims is shipped.

## [1.6.0] - 2026-03-19

### Added

- **Quickstart site** — hosted walkthrough at [/quickstart.html](https://thatrebeccarae.github.io/claude-marketing/quickstart.html) covering install, top picks, the full catalog, compatibility matrix, and common fixes. Catalog-driven search indexes every skill's description and capabilities.
- **DevOps pack** (6 skills): `repo-health`, `repo-scaffold`, `sync-repos`, `release-notes`, `social-preview`, `dep-audit`
- **google-tag-manager** — standalone GTM expertise skill (container auditing, tag architecture, consent mode v2, server-side tagging). Replaces the inline GTM guidance previously split across google-analytics and the GTM Implementer agent.
- **llms-txt** — `/llms.txt` manifest generator for AI answer-engine discoverability. Complements the AEO stack.

## [1.5.0] - 2026-03-18

### Added

- **Multi-Tool Support** — Skills now work with Cursor, Aider, Windsurf, GitHub Copilot, and Gemini CLI in addition to Claude Code
- **convert.sh** — Transforms all skills into 5 tool-specific formats; handles YAML frontmatter extraction, Windsurf size limits, and Gemini @import structure without external dependencies
- **install.sh** — Interactive installer with auto-detection for installed tools; installs to correct location per tool
- **integrations/** — Pre-built converted output for all 5 tools, committed and ready to copy into any project
- **CI validation** — Workflow checks integrations/ for drift from source skills and validates format compliance on every push
- **21 new skills shipped alongside multi-tool support** across content, SEO/AEO, growth, email, paid media, reporting, and strategy:
  - **Content** (4): `brand-voice-guidelines`, `content-creator`, `content-pipeline`, `copywriting-frameworks`
  - **SEO & AEO** (5): `aeo-geo-optimizer`, `schema-markup-generator`, `technical-seo-audit`, `programmatic-seo`, `utm-attribution-strategy`
  - **Growth & Conversion** (4): `ab-testing-framework`, `cro-auditor`, `landing-page-optimizer`, `pricing-strategy`
  - **Email & Lifecycle** (3): `cold-email-outreach`, `customer-journey-mapping`, `retention-churn-prevention`
  - **Paid Media** (2): `linkedin-ads`, `tiktok-ads`
  - **Strategy & Research** (1): `social-media-strategy`
  - **Reporting & Deliverables** (2): `data-viz-deck`, `pro-report-builder`

## [1.4.0] - 2026-03-16

### Added

- **Unified Scoring System** — Weighted audit scoring algorithm with severity multipliers (Critical 5.0, High 2.5, Medium 1.5, Low 0.5), A-F health grades, Quick Wins identification, and cross-platform budget-weighted aggregation
  - New `skills/shared/scoring-system.md` — shared scoring methodology for all audit skills
  - New `skills/shared/README.md` — index for shared cross-skill references
- **Google Ads CHECKS.md** — 74 numbered, severity-tagged audit checks across 6 categories (Conversion Tracking 25%, Wasted Spend 20%, Structure 15%, Keywords 15%, Ads 15%, Settings 10%)
- **Meta Ads CHECKS.md** — 46 numbered, severity-tagged audit checks across 4 categories (Pixel/CAPI 30%, Creative 30%, Structure 20%, Audience 20%)
- **Microsoft Ads CHECKS.md** — 30 numbered, severity-tagged audit checks across 5 categories (Technical 25%, Syndication 20%, Structure 20%, Creative 20%, Settings 15%)
- **Hard Rules** sections added to Google Ads, Meta Ads, and Microsoft Ads SKILL.md — non-negotiable constraints Claude must never violate in recommendations
- **Scored Audit examples** added to all three paid media EXAMPLES.md — health score output with category breakdown, Quick Wins, and prioritized action plans
- **CHECKS.md convention** documented in CONTRIBUTING.md — standardized format for audit skills with check IDs, severity tags, and Pass/Warning/Fail criteria
- **Shared References convention** documented in CONTRIBUTING.md — cross-skill reference loading pattern
- **Cross-Platform Audit** — New orchestrator skill that spawns parallel scored audits across Google Ads, Meta Ads, and Microsoft Ads, merges into budget-weighted aggregate health score (A-F), adds cross-platform analysis (budget allocation, tracking consistency, creative alignment, attribution overlap, kill list, scaling opportunities), and optionally generates client-ready decks via pro-deck-builder
  - New `skills/cross-platform-audit/SKILL.md` — orchestration workflow with context intake, parallel task spawning, result merging, and cross-platform intelligence
  - New `skills/cross-platform-audit/REFERENCE.md` — cross-platform benchmarks, attribution setup, budget allocation frameworks, kill list criteria
  - New `skills/cross-platform-audit/EXAMPLES.md` — full worked example with 3-platform audit, cross-platform analysis, and 90-day action plan
- **Brand DNA** — New skill that extracts brand identity (voice, colors, typography, imagery, values, audience) from a website URL into a structured `brand-profile.json` consumed by downstream skills
  - New `skills/brand-dna/SKILL.md` — extraction workflow using WebFetch (zero external dependencies)
  - New `skills/brand-dna/REFERENCE.md` — brand-profile.json schema with field reference and CSS extraction targets
  - New `skills/brand-dna/EXAMPLES.md` — full extraction, quick mode, downstream usage, and competitor comparison examples
- **Brand Context sections** added to seo-content-writer, email-composer, frontend-design, and pro-deck-builder — each skill now reads brand-profile.json when present for brand-consistent output
- **Cross-Platform Audit** — New orchestrator skill that spawns parallel scored audits across Google Ads, Meta Ads, and Microsoft Ads, merges into budget-weighted aggregate health score (A-F), adds cross-platform analysis (budget allocation, tracking consistency, creative alignment, attribution overlap, kill list, scaling opportunities), and optionally generates client-ready decks via pro-deck-builder
  - New  — orchestration workflow with context intake, parallel task spawning, result merging, and cross-platform intelligence
  - New  — cross-platform benchmarks, attribution setup, budget allocation frameworks, kill list criteria
  - New  — full worked example with 3-platform audit, cross-platform analysis, and 90-day action plan

### Changed

- Updated README skill descriptions for Google Ads, Meta Ads, and Microsoft Ads to reflect scored audit capabilities
- Fixed remaining dgtl dept* references in README.md and CONTRIBUTING.md


## [1.3.0] - 2026-03-13

### Added

- **14 new skills** across 5 categories:
  - **Content**: SEO Content Writer, Content Workflow, Email Composer
  - **Strategy & Research**: Market Research, ICP Research, Research Digest
  - **Creative & Design**: Frontend Design, Tech Diagram, Remotion Video
  - **Reporting & Deliverables**: HTML Report Builder
  - **Developer Tools**: Safe Push, GitHub README
  - **Paid Media**: Competitor Ads Analyst, Wasted Spend Finder
- **4 new skill packs** with pack-specific taglines, "Who This Is For" sections, and FAQ:
  - Content Pack (3 skills)
  - Strategy & Research Pack (3 skills)
  - Creative & Design Pack (3 skills)
  - Developer Tools Pack (2 skills)

### Changed

- **Paid Media Pack** expanded from 4 to 6 skills (added Competitor Ads Analyst, Wasted Spend Finder)
- **README rewritten**: 7 category tables, Claude Code definition for first-time visitors, "Why This Exists" replacing first-person "Why I Built This," heading hierarchy fixes, nav updated
- **Skill Packs section** promoted to H2, "How It Works > Skill Packs" renamed to "How Skills Work" with AEO-ready skill definition
- CONTRIBUTING.md frontmatter example updated to match actual SKILL.md schema
- Total skill count: 11 → 25
- Total skill packs: 2 → 6

## [1.2.0] - 2026-03-11

### Added

- **Paid Media Pack** — 4 skills for paid advertising (`skill-packs/paid-media-pack.md`)
  - Google Ads: Campaign auditing, Quality Score optimization, PMax, Shopping, bidding strategies, GAQL queries
  - Meta Ads (Facebook & Instagram): Account audit, creative fatigue diagnosis, pixel/CAPI health, Advantage+ evaluation, iOS 14.5+ attribution
  - Microsoft Ads (Bing): Google import optimization, LinkedIn Profile Targeting, UET tracking, Shopping campaigns, Clarity integration
  - Account Structure Review: Cross-platform structural audit with conversion volume thresholds, budget fragmentation analysis, targeting overlap detection, consolidation roadmaps
- **Braze** — Standalone skill for Braze customer engagement (`skills/braze/`)
  - Canvas audit, segmentation review, cross-channel orchestration, data architecture, deliverability and IP warming
- Interactive setup wizard for Paid Media Pack (`skill-packs/scripts/setup-paid-media.py`)
- Getting started guide for paid media platforms (`skill-packs/paid-media-getting-started.md`)

### Changed

- **Restructured repo layout**: flat `skills/` for all 11 individual skills, `skill-packs/` for curated collection docs and setup wizards, `agents/` for standalone agent logic, `workflows/` for n8n orchestration
- Extracted 3 standalone agents from analytics-agents workflow: GA4 Monitor, GA4 Gap Analyzer, GTM Implementer — each usable independently without n8n
- Renamed `workflows/analytics-agents/` → `workflows/ga4-gtm-pipeline/` for platform-clear naming
- Updated root README with Paid Media Pack in "What's Inside" table and new "Skill Packs" section
- Updated "Coming Soon" — Google Ads and Meta Ads are now shipped

## [1.1.0] - 2026-03-09

### Added

- **Analytics Agents** — autonomous GA4 monitoring + GTM implementation pipeline (`workflows/analytics-agents/`)
  - Daily GA4 event monitoring with tracking spec comparison
  - Claude Sonnet gap analysis with GTM implementation recommendations
  - Claude Haiku anomaly detection for event volume drops/spikes
  - Rate-limited, idempotent GTM tag/trigger/variable creation in isolated workspaces
  - Slack notifications at every pipeline stage
  - Multi-tenant design (one pipeline, multiple GA4 properties)
  - JSON schemas for client config and event spec validation
  - Comprehensive getting-started guide for non-technical users
- New top-level `workflows/` category for autonomous n8n + Claude pipelines

### Changed

- Repositioned claude-marketing from "Claude Code skills" to a broader toolkit: skills, agent workflows, and automation pipelines for solo marketers and small teams
- Updated root README with new positioning, "What's Inside" overview, and Agent Workflows section
- Private development repo (`claude-marketing-dev`) with `sync-public.sh` for PII-safe downstream sync

### Removed

- LinkedIn Data Viz (moved to [linkedin-toolkit](https://github.com/thatrebeccarae/linkedin-toolkit))

## [1.0.0] - 2026-02-23

### Added

- **DTC Skill Pack** — 6 production-tested skills for e-commerce marketing
  - Klaviyo Analyst: 4-phase account audit, flow gap analysis, segment health, deliverability diagnostics, revenue attribution
  - Klaviyo Developer: Event schema design, SDK integration, webhook handling, rate limit strategy, catalog sync
  - Shopify: 12-step store audit, conversion funnel analysis, site speed diagnostics
  - Google Analytics: GA4 traffic analysis, channel comparison, conversion funnels
  - Looker Studio: Cross-platform dashboards via Google Sheets pipeline, DTC templates
  - Pro Deck Builder: Polished HTML slide decks and PDF-ready reports
- **LinkedIn Data Viz** — 9 interactive visualizations from LinkedIn data exports (D3.js, Chart.js)
- Interactive setup wizard with API key validation and health checks
- Live demos for [DTC Skill Pack](https://thatrebeccarae.github.io/claude-marketing/skills/dtc-skill-pack/demo/) and [LinkedIn Data Viz](https://thatrebeccarae.github.io/claude-marketing/skills/linkedin-data-viz/demo/)
- SECURITY.md, CONTRIBUTING.md, and GitHub issue/PR templates

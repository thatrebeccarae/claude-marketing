<div align="center">

<img src="assets/claude-marketing-hero.png" alt="dgtl dept claude-marketing: The marketing expertise layer for Claude Code" width="100%">

<h1>claude-marketing: Claude Code skills for marketers</h1>

<br>

**claude-marketing is a set of 57 open-source Claude Code skills for marketing teams, plus specialized agents and autonomous n8n workflows.** It covers paid media, SEO and AI search, email and lifecycle, analytics, content, strategy, creative, and reporting. Install it as a Claude Code plugin in two lines, or install converted versions in Cursor, GitHub Copilot, Gemini CLI, Aider, or Windsurf. Specialist depth without specialist headcount.

<br>

<a href="https://dgtldept.github.io/claude-marketing/"><img src="assets/badges/claude-marketing.svg" alt="Claude Marketing: browse the skills" height="34"></a>
<a href="https://thatrebeccarae.kit.com/claude-marketing-guide"><img src="assets/badges/complete-guide.svg" alt="Get the Complete Guide (free)" height="34"></a>

<br>

[New Here?](#new-here) · [Quick Start](#quick-start) · [Start With These](#start-with-these) · [Pick by Role](#pick-by-role) · [Skills](#skills) · [How Skills Work](#how-skills-work) · [FAQ](#faq) · [Contributing](#contributing) · [License](#license)

</div>

---

## New Here?

- **What this is.** [Claude Code](https://code.claude.com/docs/en/overview) is Anthropic's AI assistant. It runs on your computer and works with your files. These skills teach it marketing work.
- **Do I need to code?** Setup is two pasted lines. After that you ask in plain English.
- **What you need.** Claude Code, installed. **Works on Mac, Windows, and Linux.**
- **Want a walkthrough?** For installing and using them properly, the [**Claude Marketing — The Complete Guide**](https://thatrebeccarae.kit.com/claude-marketing-guide) is the deeper reference — free, in Notion, six pages on install, credentials, the six skills to start with, how the scored audits work, five workflow chains I run on engagements, and the n8n pipeline build. Read it before you start, or keep it open on a second monitor while you work.

## Quick Start

**Claude Code plugin (recommended).** Add the marketplace once, then install a category or everything:

```
/plugin marketplace add dgtldept/claude-marketing
/plugin install marketing-all@claude-marketing
```

Then ask Claude Code anything:

```
"Run a scored audit of my Google Ads account"
```

Claude runs 74 checks and returns a 0-100 health score with an A-F grade, quick wins, and a prioritized action plan. If too few checks have evidence, it gives a provisional score and lists the missing inputs instead of a grade.

To install one category, swap `marketing-all` for a plugin name. Each skill works independently — install only what you need.

Plugins: `marketing-all`, `paid-media`, `seo-ai-search`, `content`, `growth-conversion`, `strategy-research`, `email-lifecycle`, `analytics`, `creative-design`, `reporting`, `legal-procurement`, `repo-tools`.

<details>
<summary><strong>Other ways to install</strong> (clone and copy, skills CLI, Cursor, Aider, Windsurf, GitHub Copilot, Gemini CLI, skill packs)</summary>

**Manual.** Clone and copy what you need:

```bash
git clone https://github.com/dgtldept/claude-marketing.git

# Copy any skill
cp -r claude-marketing/skills/google-ads ~/.claude/skills/

# Or run a pack's setup wizard (installs dependencies, collects API keys, and ends with an optional question about starring the repo)
python claude-marketing/skill-packs/scripts/setup-paid-media.py
```

**Other agents that read `SKILL.md`.** Install with the skills CLI:

```bash
npx skills add dgtldept/claude-marketing
```

**Other tools.** Run `install.sh` for interactive setup, or follow the per-tool instructions below. It auto-detects your installed tools and lets you choose which to install for.

```bash
bash claude-marketing/scripts/install.sh

# Cursor — One rule file per skill, auto-suggested by Cursor agent.
cp claude-marketing/integrations/cursor/*.mdc your-project/.cursor/rules/

# Aider — Skills load every session via config.
cp claude-marketing/integrations/aider/CONVENTIONS.md your-project/
echo "read: CONVENTIONS.md" >> your-project/.aider.conf.yml

# Windsurf — All skills in one file, always active.
cp claude-marketing/integrations/windsurf/.windsurfrules your-project/

# GitHub Copilot — Works in VS Code and on GitHub.com.
cp claude-marketing/integrations/copilot/*.instructions.md your-project/.github/instructions/

# Gemini CLI — Modular loading via @import.
cp -r claude-marketing/integrations/gemini/* your-project/
```

**Skill packs.** Grouped collections with setup wizards for installing related skills together:

<!-- PACK-LIST-START -->
- **[Content Pack](skill-packs/content-pack.md)** — 3 skills for SEO content, editorial pipelines, and client communication. (seo-content-writer, content-workflow, email-composer)
- **[Creative & Design Pack](skill-packs/creative-pack.md)** — 3 skills for frontend interfaces, technical diagrams, and programmatic video. (frontend-design, tech-diagram, remotion-video)
- **[Developer Tools Pack](skill-packs/dev-tools-pack.md)** — 2 skills for pre-push security scanning and README generation. (safe-push, github-readme)
- **[DTC Skill Pack](skill-packs/dtc-pack.md)** — 6 skills that give Claude Code deep expertise in DTC e-commerce marketing. (klaviyo-analyst, klaviyo-developer, shopify, google-analytics, looker-studio, pro-deck-builder)
- **[Paid Media Pack](skill-packs/paid-media-pack.md)** — 6 skills for cross-platform paid media — Google Ads, Meta Ads, Microsoft Ads, competitive analysis, waste detection, and account structure review. (google-ads, facebook-ads, microsoft-ads, competitor-ads-analyst, wasted-spend-finder, account-structure-review)
- **[Strategy & Research Pack](skill-packs/strategy-pack.md)** — 3 skills for market research, ICP development, and research synthesis. (market-research, icp-research, research-digest)
<!-- PACK-LIST-END -->

</details>

## What You Get Back

<!-- TODO(owner): image of a scored audit result -->

The scored audits return this format. The numbers below are a made-up example.

```text
## Account Health Score: 68/100 (Grade C — Needs Improvement)
Evidence coverage: 82% (58 of 71 applicable checks decided)

### Quick Wins (fix in ≤15 min, high impact)
1. [Critical] G-CT2: Enhanced Conversions not active (5 min)
2. [Critical] G-WS2: No negative keyword lists (10 min)
3. [Critical] G-ST5: Brand and non-brand keywords share a campaign (10 min)

### Category Breakdown
| Category                 | Score | Grade | Top Issue                            |
|--------------------------|-------|-------|--------------------------------------|
| Conversion Tracking      | 55    | D     | Enhanced Conversions not active      |
| Wasted Spend / Negatives | 48    | D     | No negative keyword lists            |
| Account Structure        | 72    | C     | Brand and non-brand share a campaign |
| Keywords & Quality Score | 81    | B     | Zero-impression keywords             |
| Ads & Assets             | 84    | B     | RSA ad strength                      |
| Settings & Targeting     | 90    | A     | Fewer than 4 sitelinks               |

### Detailed Findings
### Not Assessed
### Prioritized Action Plan
```

## Start With These

The [Complete Guide](https://thatrebeccarae.kit.com/claude-marketing-guide) and the [site's quickstart](https://dgtldept.github.io/claude-marketing/quickstart.html) start with these six.

- **[Google Analytics](skills/google-analytics/)**: `"Compare last 30 days vs prior 30 days for GA4 property 123456789. What's working, what's broken, and where should I double down?"`
- **[Google Tag Manager](skills/google-tag-manager/)**: `"Audit this GTM container: GTM-XXXX"`
- **[Account Structure Review](skills/account-structure-review/)**: `"Review this Google Ads account structure: [paste campaign names and budgets]. Is this over-segmented?"`
- **[Klaviyo Analyst](skills/klaviyo-analyst/)**: `"Audit our Klaviyo account. Which flows are leaking revenue?"`
- **[Shopify](skills/shopify/)**: `"Audit this Shopify store's marketing plumbing: [URL]"`
- **[Wasted Spend Finder](skills/wasted-spend-finder/)**: `"Find wasted spend in the Google Ads account for the last 60 days. Produce negative keyword lists grouped by theme."`

## Pick by Role

| If you work in | Install | What it covers |
|----------------|---------|----------------|
| Paid media | `paid-media` | Scored Google, Meta, and Microsoft Ads audits, LinkedIn and TikTok Ads, cross-platform audits, wasted spend, and account structure. |
| Lifecycle | `email-lifecycle` | Klaviyo analyst and developer skills and Braze: flow audits, segmentation, deliverability, and integrations. |
| SEO and content | `seo-ai-search`<br>`content` | Technical SEO audits, AEO/GEO optimization for AI search, schema markup, programmatic SEO, copywriting frameworks, content pipelines, and social media strategy. |
| Analytics | `analytics` | GA4, Google Tag Manager, Looker Studio, Shopify, A/B testing, and UTM and attribution strategy. |
| Marketing leadership | `strategy-research`<br>`reporting`<br>`legal-procurement` | Market research, ICP research, pricing strategy, journey mapping, brand DNA and voice, cold outreach, research digests, decks and consulting reports, dashboards, and buyer-side review of martech and agency agreements. |
| An agency | `marketing-all` | All 57 skills in the catalog. |

## What's Inside

The platform skills for Google Ads, Meta, Microsoft Ads, GA4, Tag Manager, Shopify, Klaviyo, and Braze carry the reference material a specialist would reach for. In Google Ads, that goes down to bid strategies, target CPA and ROAS, and Google Ads scripts.

**Three layers per skill.** Skills are built in three files: **SKILL.md** (frameworks and decision trees), **REFERENCE.md** (platform facts, API schemas, rate limits), and **EXAMPLES.md** (worked prompts with expected output). In 15 skills, REFERENCE.md is still a placeholder.

**Scored audits.** Google Ads (74 checks), Meta Ads (46 checks), and Microsoft Ads (30 checks) each return an A-F health grade. The cross-platform audit runs all three and returns a budget-weighted aggregate health score. A score is only as good as the evidence behind it, so every score reports its evidence coverage and lists the checks it could not decide. Below 60% coverage, the audit gives a provisional score and the list of missing inputs instead of a grade.

**Where it came from.** The catalog came out of [a client engagement where the team was drowning in meetings](https://dgtldept.substack.com/p/the-marketing-expertise-layer-for-claude-code) and grew from there. The companion essay on dgtl dept\* walks through three of the skills with the exact prompts I run on live engagements, the output they return, and what they replace.

## Skills

All 57 skills live in [`skills/`](skills/). The [skill catalog](https://dgtldept.github.io/claude-marketing/skills.html) on the site has search and a page for each skill with details and install steps. Each skill's SKILL.md includes a `tested` date and `tested_with` version in its frontmatter metadata.

[Paid Media](#paid-media) · [SEO & AI Search](#seo--ai-search) · [Content](#content) · [Growth & Conversion](#growth--conversion) · [Strategy & Research](#strategy--research) · [Email & Lifecycle](#email--lifecycle) · [Analytics](#analytics) · [Creative & Design](#creative--design) · [Reporting & Deliverables](#reporting--deliverables) · [Legal & Procurement](#legal--procurement) · [DevOps](#devops)

### Paid Media

9 skills. Install with `/plugin install paid-media@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Google&nbsp;Ads](skills/google-ads/)** | Scored account audits (74 checks, A-F health grade), Quality Score optimization, Performance Max, Shopping, bidding strategies, wasted spend identification |
| **[Meta&nbsp;Ads](skills/facebook-ads/)** | Scored account audits (46 checks, A-F health grade), creative fatigue diagnosis, pixel/CAPI health, iOS 14.5+ attribution, Advantage+ readiness |
| **[Microsoft&nbsp;Ads](skills/microsoft-ads/)** | Scored account audits (30 checks, A-F health grade), Google import optimization, LinkedIn Profile Targeting, UET tracking, Clarity integration |
| **[LinkedIn&nbsp;Ads](skills/linkedin-ads/)** | B2B advertising — campaign setup, professional targeting, Lead Gen Forms, ABM campaigns, Matched Audiences |
| **[TikTok&nbsp;Ads](skills/tiktok-ads/)** | Short-form video ads — Spark Ads, TikTok Shop, creative strategy, pixel/Events API, audience targeting |
| **[Cross-Platform&nbsp;Audit](skills/cross-platform-audit/)** | Unified multi-platform scored audit — parallel execution across Google, Meta, and Microsoft with budget-weighted aggregate health score (A-F) |
| **[Account Structure Review](skills/account-structure-review/)** | Cross-platform structural audit — conversion volume thresholds, budget fragmentation, consolidation roadmaps |
| **[Competitor Ads Analyst](skills/competitor-ads-analyst/)** | Competitor ad creative analysis from public ad libraries — messaging patterns, creative formats, positioning gaps |
| **[Wasted Spend Finder](skills/wasted-spend-finder/)** | Systematic Google Ads and Meta waste analysis — produces uploadable exclusion lists with thematic categorization |

### SEO & AI Search

6 skills. Install with `/plugin install seo-ai-search@claude-marketing`.

| Skill | What it does |
|---|---|
| **[AEO/GEO&nbsp;Optimizer](skills/aeo-geo-optimizer/)** | AI search readiness for ChatGPT search, Perplexity, and Google AI Overviews: AI crawler access and robots.txt rules. It promises no citations. |
| **[Technical SEO Audit](skills/technical-seo-audit/)** | Deep crawl analysis, Core Web Vitals, indexation health, site architecture, canonical tags, structured data validation |
| **[Schema Markup Generator](skills/schema-markup-generator/)** | JSON-LD structured data for Google rich results: Article, Product, Review, LocalBusiness, BreadcrumbList |
| **[Programmatic&nbsp;SEO](skills/programmatic-seo/)** | Template-based page generation at scale — integration pages, location pages, comparison pages, internal linking |
| **[SEO Content Writer](skills/seo-content-writer/)** | SEO-optimized content with brand voice analysis — blog posts, social media, email campaigns, landing pages |
| **[llms.txt](skills/llms-txt/)** | Generate llms.txt files: a curated Markdown index of a site or repo for tools and agents pointed at it. Google Search does not use them. |

### Content

6 skills. Install with `/plugin install content@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Content&nbsp;Creator](skills/content-creator/)** | Brand voice analysis, SEO optimization scripts, content calendar planning, multi-platform strategy |
| **[Copywriting&nbsp;Frameworks](skills/copywriting-frameworks/)** | AIDA, PAS, BAB, 4Ps, StoryBrand, QUEST, FAB — framework-driven copy for ads, pages, emails |
| **[Social Media Strategy](skills/social-media-strategy/)** | Platform-specific organic strategy, content pillar framework, engagement tactics, content calendars |
| **[Email&nbsp;Composer](skills/email-composer/)** | Client outreach, deliverable handoffs, scope discussions, and follow-up cadence — with tone calibration per context |
| **[Content&nbsp;Pipeline](skills/content-pipeline/)** | Multi-agent orchestration — chains research, editorial review, and social distribution agents in sequence |
| **[Content&nbsp;Workflow](skills/content-workflow/)** | End-to-end content pipeline: research → draft → editorial review → social distribution |

### Growth & Conversion

3 skills. Install with `/plugin install growth-conversion@claude-marketing`.

| Skill | What it does |
|---|---|
| **[CRO&nbsp;Auditor](skills/cro-auditor/)** | Conversion rate optimization — LIFT model heuristic evaluation, ICE/PIE prioritization, A/B test hypothesis generation |
| **[Landing Page Optimizer](skills/landing-page-optimizer/)** | Page audit and optimization — above-the-fold, value props, CTAs, social proof, forms, mobile |
| **[Retention & Churn Prevention](skills/retention-churn-prevention/)** | Churn analysis, customer health scoring, cohort analysis, win-back campaigns, CLV calculation |

### Strategy & Research

8 skills. Install with `/plugin install strategy-research@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Brand&nbsp;DNA](skills/brand-dna/)** | Extract brand identity from a URL — voice, colors, typography, imagery, values, audience — into brand-profile.json for downstream skill consumption |
| **[Brand Voice & Guidelines](skills/brand-voice-guidelines/)** | Voice development, personality archetypes, tone matrices, messaging frameworks, style guides |
| **[Market&nbsp;Research](skills/market-research/)** | Consulting-grade research reports (50+ pages) — Porter's Five Forces, PESTLE, SWOT, TAM/SAM/SOM, competitive positioning |
| **[ICP&nbsp;Research](skills/icp-research/)** | Ideal customer profiles with pain points, objections, buying triggers, community research, and voice-of-customer extraction |
| **[Customer Journey Mapping](skills/customer-journey-mapping/)** | Journey stage mapping, touchpoint inventory, drop-off analysis, persona-based journey variants |
| **[Pricing&nbsp;Strategy](skills/pricing-strategy/)** | Pricing models, value metric selection, competitive analysis, pricing page optimization, tier design |
| **[Research&nbsp;Digest](skills/research-digest/)** | Structured research briefs from RSS feeds and web sources — source synthesis, credibility assessment, content angles |
| **[Cold Email & Outreach](skills/cold-email-outreach/)** | Outbound prospecting sequences, deliverability optimization, personalization tiers, CAN-SPAM/GDPR compliance |

### Email & Lifecycle

3 skills. Install with `/plugin install email-lifecycle@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Klaviyo&nbsp;Analyst](skills/klaviyo-analyst/)** *(MCP-first)* | Full Klaviyo audit — 4-phase account review, flow gap analysis, segment health, deliverability diagnostics, and revenue attribution, with benchmark ranges to compare against. Built around the official Klaviyo MCP server. |
| **[Klaviyo&nbsp;Developer](skills/klaviyo-developer/)** | Event schema design, SDK integration, webhook handling, rate limit strategy, catalog sync. MCP-aware for exploration; SDK-first for production integrations. |
| **[Braze](skills/braze/)** | Canvas audit, segmentation, cross-channel orchestration, data architecture, deliverability, IP warming |

### Analytics

6 skills. Install with `/plugin install analytics@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Google&nbsp;Analytics](skills/google-analytics/)** | GA4 traffic analysis, channel comparison, conversion funnels, content performance |
| **[Google Tag Manager](skills/google-tag-manager/)** | Container audits, consent mode v2, server-side tagging, debugging, tag architecture |
| **[Looker&nbsp;Studio](skills/looker-studio/)** | Cross-platform dashboards via Google Sheets pipeline, DTC dashboard templates, calculated field library |
| **[Shopify](skills/shopify/)** | 12-step store audit, conversion funnel analysis, site speed diagnostics, marketing stack integration |
| **[A/B Testing Framework](skills/ab-testing-framework/)** | Experiment design, sample size calculation, statistical significance, Bayesian vs frequentist analysis |
| **[UTM & Attribution Strategy](skills/utm-attribution-strategy/)** | UTM taxonomy design, attribution model selection, cross-channel measurement, GA4 attribution configuration |

### Creative & Design

3 skills. Install with `/plugin install creative-design@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Frontend&nbsp;Design](skills/frontend-design/)** | Distinctive, production-grade web interfaces — typography, color theory, motion, spatial composition. Commits to a specific aesthetic direction, not generic defaults. |
| **[Tech&nbsp;Diagram](skills/tech-diagram/)** | Technical architecture diagrams as standalone HTML — pipeline flows, layer stacks, component maps, timelines |
| **[Remotion&nbsp;Video](skills/remotion-video/)** | Programmatic video production — spring animations, chart animations, scene transitions, audio sync |

### Reporting & Deliverables

4 skills. Install with `/plugin install reporting@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Pro Deck Builder](skills/pro-deck-builder/)** | Polished HTML slide decks and PDF-ready reports — dark covers, warm light content, component library |
| **[Pro Report Builder](skills/pro-report-builder/)** | HTML consulting reports — dark cover, warm cream pages, KPI cards, data tables, recommendation cards, PDF export |
| **[HTML Report Builder](skills/html-report-builder/)** | Multi-page HTML reports for consulting deliverables — KPI cards, data tables, callout boxes, recommendation cards |
| **[Data Viz Deck](skills/data-viz-deck/)** | PPTX decks, interactive HTML dashboards, and chart generation from audit data |

### Legal & Procurement

1 skill. Install with `/plugin install legal-procurement@claude-marketing`.

| Skill | What it does |
|---|---|
| **[Vendor Contract Review](skills/vendor-contract-review/)** | Review, redline, and draft martech and agency agreements from the buyer's side — MSAs, order forms, SLAs, DPAs, SOWs. Risk-rated findings, paste-ready redlines with fallbacks, renewal deadline math, and a key-terms abstract. Not legal advice. |

### DevOps

8 skills. Install with `/plugin install repo-tools@claude-marketing`.

| Skill | What it does |
|---|---|
| **[GitHub&nbsp;README](skills/github-readme/)** | Project-type-aware README generation, audit (scored 0-100), and update — with voice calibration and SEO/AEO discoverability guidance |
| **[Repo&nbsp;Health](skills/repo-health/)** | One-command repo health audit — checks standard files, GitHub config, branch protection, documentation quality |
| **[Repo&nbsp;Scaffold](skills/repo-scaffold/)** | Initialize repos with standard files — LICENSE, CONTRIBUTING, SECURITY, issue/PR templates, CI config |
| **[Sync&nbsp;Repos](skills/sync-repos/)** | Manage public/private repo pairs — verify parity, detect drift, run sync scripts, validate no data leaks |
| **[Dep&nbsp;Audit](skills/dep-audit/)** | Cross-repo dependency audit — outdated packages, security advisories, version conflicts, license issues |
| **[Release&nbsp;Notes](skills/release-notes/)** | Generate changelogs and GitHub releases from git history — conventional commits, PR grouping, semver |
| **[Social&nbsp;Preview](skills/social-preview/)** | Generate OG social preview images (1280x640) for GitHub repos — branded templates, dark/light themes |
| **[Safe&nbsp;Push](skills/safe-push/)** | Pre-push hygiene — PII/secrets scanning, commit message audit, rate-limited pushing, allowlist support |

## How Skills Work

A Claude Code skill is a folder of Markdown that Claude loads when your request matches it. Each skill here follows the Agent Skills format and contains diagnostic frameworks and platform-specific reference data.

1. You ask a question in natural language (e.g., *"Audit my Klaviyo flows"*)
2. Claude loads the relevant skill's SKILL.md, which contains the diagnostic framework
3. Claude references REFERENCE.md for thresholds and platform-specific data
4. If an MCP server is configured (e.g., Klaviyo), Claude pulls live data from your account
5. Claude returns structured analysis with specific recommendations

<details>
<summary><strong>For developers</strong> (agents, n8n workflows, composing skills, configuration)</summary>

**Agents and workflows.** Agents are standalone analysis modules with portable logic — comparison engines, prompt builders, response parsers. Each agent works independently and can be used without n8n. Workflows are autonomous n8n pipelines that wire agents together on a schedule. Workflows use Claude via the Anthropic API (not Claude Code).

- **[GA4 Monitor](agents/ga4-monitor/)**: Compares GA4 event data against a tracking spec, flags gaps, unexpected events, and volume anomalies
- **[GA4 Gap Analyzer](agents/ga4-gap-analyzer/)**: Diagnoses tracking gaps and anomalies, generates GTM implementation specs
- **[GTM Implementer](agents/gtm-implementer/)**: Creates GTM variables, triggers, and tags — rate-limited, idempotent, workspace-isolated
- **[GA4-GTM Pipeline](workflows/ga4-gtm-pipeline/)**: Daily GA4 monitoring + GTM implementation. See the [GA4-GTM Pipeline README](workflows/ga4-gtm-pipeline/README.md) for the architecture overview, or the [Complete Guide](https://thatrebeccarae.kit.com/claude-marketing-guide) for the full n8n build walkthrough.

**Composing skills.** Skills can run in a chain. Each skill's output becomes context for the next. See the [full composing guide](examples/) for how context flows between skills.

- **[DTC Account Audit](examples/dtc-account-audit.md)**: ICP Research → Klaviyo Analyst → Google Analytics → Pro Deck Builder
- **[Paid Media Optimization](examples/paid-media-optimization.md)**: Wasted Spend Finder → Competitor Ads Analyst → Google Ads → Account Structure Review
- **[Content Production](examples/content-production.md)**: Research Digest → ICP Research → SEO Content Writer → Content Workflow

**Configuration.** Platform setup, API keys, and setup wizard options are in [DTC Getting Started](skill-packs/dtc-getting-started.md) and [Paid Media Getting Started](skill-packs/paid-media-getting-started.md). Klaviyo MCP server setup is in the [Klaviyo Analyst skill](skills/klaviyo-analyst/SKILL.md).

**Regenerating exports.** To regenerate `integrations/` after editing skills, run `bash scripts/convert.sh`. See [CONTRIBUTING.md](CONTRIBUTING.md) for adding new skills and keeping converted output in sync.

</details>

## FAQ

**What are Claude Code skills?**<br>
A skill is a folder of Markdown that Claude Code loads when your request matches it. A prompt tells the model what to do. A skill tells it what good looks like. [What's Inside](#whats-inside) describes the three files each skill uses.

**How do I install these Claude Code skills?**<br>
Two commands inside Claude Code, shown in [Quick Start](#quick-start). To install by hand, copy a folder from `skills/` into `~/.claude/skills/`.

**Is claude-marketing free?**<br>
Yes. It is open source under the MIT license. You need your own Claude Code access, and the n8n workflows call the Anthropic API, which is billed separately.

**Which marketing platforms does it cover?**<br>
Google Ads, Meta Ads, and Microsoft Ads have scored audits. Other skills cover LinkedIn Ads, TikTok Ads, Klaviyo, Braze, GA4, Google Tag Manager, Looker Studio, and Shopify. The [Skills](#skills) section lists all 57.

**Do I need to know how to code?**<br>
No. You paste two lines to install, then ask in plain English.

**Do I have to connect my ad or email accounts?**<br>
No. Skills work without MCP servers. You can paste data, share screenshots, or use the included scripts to export data. Where an MCP server exists (Klaviyo, for example), Claude can pull live data from your account.

**Does it work with Cursor, GitHub Copilot, or Gemini CLI?**<br>
Yes. The repo ships converted versions for Cursor, GitHub Copilot, Gemini CLI, Aider, and Windsurf. Cursor, Copilot, and Gemini CLI get the full core instructions. Aider and Windsurf get a shorter summary. The commands are under [Other ways to install](#quick-start).

**Where do my API keys and account data go?**<br>
The setup wizards save API keys in a `.env` file inside each skill's folder, readable only by your user account, and `.env` files are in the repo's `.gitignore`. Klaviyo's recommended connection is its MCP server with OAuth, which stores no key locally. For audits, use read-only keys, and add `?read-only=true` to the Klaviyo MCP address. Skills work with aggregates, not individual customer data, and output goes to local files you control. See [SECURITY.md](SECURITY.md) for credential handling.

**A skill isn't loading. What do I check?**<br>
Restart Claude Code first. For a plugin install, run `/plugin` in Claude Code (or `claude plugin list` in a terminal) and check that the plugin is installed and enabled. For skills you copied by hand, verify they are in the right directory (`ls ~/.claude/skills/`) and that each skill folder contains at least a `SKILL.md` file. The [Complete Guide](https://thatrebeccarae.kit.com/claude-marketing-guide) has a troubleshooting page.

**How current are the skills?**<br>
Each skill's frontmatter carries the date it was last tested. Changes by version are in the [CHANGELOG](CHANGELOG.md).

## Stay Current

- **Releases.** Watch the repo and choose Custom → Releases to hear when skills change.
- **Essays.** [The Marketing Expertise Layer for Claude Code](https://dgtldept.substack.com/p/the-marketing-expertise-layer-for-claude-code) is the companion essay on [dgtl dept\*](https://dgtldept.substack.com/welcome).
- **Star.** If the skills save you time, star the repo so other marketers can find it.

<div align="center">

<a href="https://thatrebeccarae.kit.com/claude-marketing-guide"><img src="assets/badges/complete-guide.svg" alt="Get the Complete Guide (free)" height="34"></a>

</div>

## Contributing

Contributions are welcome — bug reports, documentation fixes, skill suggestions, and new skills. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on submitting skills, the required file structure, and the PR process.

Questions and ideas go in [Discussions](https://github.com/dgtldept/claude-marketing/discussions). If a skill states a platform fact that is no longer true, open an issue with the **Outdated or Wrong Fact** template.

## License

MIT — see [LICENSE](LICENSE) for details.

<a href="https://dgtldept.github.io/claude-marketing/"><img src="assets/badges/footer.svg" alt="Claude Marketing, built by Rebecca Rae Barton. Browse the skill catalog." width="100%"></a>

<div align="center">

---

[LinkedIn](https://linkedin.com/in/rebeccaraebarton) · [X](https://x.com/rebeccarae) · [Substack](https://dgtldept.substack.com/welcome) · [dgtldept.com](https://dgtldept.com) · [rebeccaraebarton.com](https://rebeccaraebarton.com)

<br>

**The expertise layer your AI agent is missing.**<br>Add the marketplace. Install what you need. Ask in plain English.

<br>
<br>

_Take the files. Please don't be a jerk and strip my name off them._

</div>

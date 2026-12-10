---
name: vendor-contract-review
description: Review, redline, and draft marketing vendor agreements from the customer's side — MSAs, SaaS subscription terms, order forms, SLAs, DPAs, agency SOWs, creator agreements, and media insertion orders for martech platforms (ESP/SMS, CDP, analytics, ad tech) and marketing service providers. Flags auto-renewal traps, usage-based overages, data ownership and AI-training rights, weak SLA remedies, liability caps, and privacy gaps, then produces a risk-rated issue list, redline language with fallback positions, and a key-terms abstract. Use when the user asks to review a contract, MSA, SLA, DPA, order form, SOW, or terms of service from a marketing software or agency vendor, negotiate a renewal, compare vendor paper, or draft an SLA or agency agreement. Not legal advice.
license: MIT
metadata:
  version: 1.0.0
  category: legal
  domain: vendor-contracts
  updated: "2026-12-09"
  tested: "2026-12-09"
  tested_with: "Claude Code v2.1"
  origin: custom
  author: Rebecca Rae Barton
  author_url: https://github.com/thatrebeccarae
---

# Vendor Contract Review

Review, redline, and draft the agreements a marketing team actually signs: SaaS subscriptions for martech platforms, SLAs, DPAs, order forms, agency or freelancer SOWs, creator agreements, and media insertion orders. Built for the marketing lead who owns the vendor relationship and needs to walk into legal or procurement already knowing where the problems are.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/vendor-contract-review ~/.claude/skills/
```

## What This Skill Is and Is Not

This skill is a commercial and operational first pass. It reads vendor paper the way an experienced marketing operator and a contracts manager would: it finds the terms that cost money, trap data, or leave the team without a remedy, and it proposes specific language to fix them.

It is **not legal advice** and it does not replace an attorney. Contract enforceability depends on jurisdiction and facts this skill cannot verify. Every output must carry the notice in [Hard Rules](#hard-rules) and must list the items that need counsel.

## Intake

Collect these before reviewing. Ask for whatever is missing in one message, then proceed; if the user cannot answer, state the assumption used.

| Question | Why it changes the review |
|----------|---------------------------|
| Which side are we on? | Default is **customer/buyer**. Positions invert if the user is the vendor or agency. |
| What documents exist? | MSA, order form, SLA, DPA, SOW, security exhibit, and any terms incorporated by URL. An order form alone is never the whole deal. |
| Deal shape | Annual contract value, term length, pricing metric (contacts, profiles, events, seats, % of ad spend). Sets how hard to push and what the liability cap is worth. |
| What data goes in? | Customer PII, email/SMS consent records, purchase history, health or financial data, EU/UK residents. Drives DPA and security requirements. |
| How critical is it? | Revenue-critical (ESP, checkout, ad delivery) vs. nice-to-have. Drives SLA requirements. |
| New deal or renewal? | Renewals have a notice deadline. Find it first. |
| Is there a company playbook? | If the user has standard positions or a legal-approved fallback list, those override the defaults in REFERENCE.md. See [Playbook and Provisional Mode](#playbook-and-provisional-mode). |
| Leverage | Competing quotes, quarter-end timing, multi-year commitment, logo value. Determines which asks are realistic. |

## Playbook and Provisional Mode

The positions in REFERENCE.md are generic buyer-side defaults. A company's own positions always win.

- **Look for a playbook first.** Check the working directory for `vendor-playbook.md` (or a file the user names). If it exists, review against it and cite it in findings ("Playbook: liability cap minimum 2x fees").
- **No playbook: provisional mode.** Review against the REFERENCE.md defaults and say so once at the top of the report: "Reviewed against generic defaults, not your company's approved positions." Do not present a default as the company's policy.
- **Offer to build one.** After a review, offer to save the positions the user accepted as `vendor-playbook.md` using the template in REFERENCE.md, so the next review is consistent. Positions on liability, indemnity, and data protection should be confirmed by counsel before they go in.

## Review Workflow

### 1. Assemble the full agreement

Vendor contracts are stacks. Identify every document and the order of precedence between them.

- List each document, its version or date, and whether it was provided.
- Find every **incorporated-by-reference** term (URLs for acceptable use policy, SLA, DPA, support policy, security policy). Fetch and review them if a web tool is available; otherwise list them as **unreviewed** in the output.
- Note whether the vendor can change URL terms unilaterally. A signed order form that points to a page the vendor can edit is a contract the vendor can rewrite.
- Check the order-of-precedence clause. If the order form does not win over the MSA, negotiated order-form terms may be overridden.

### 2. Abstract the key terms

Before judging anything, extract the facts into the Key Terms Abstract (format in REFERENCE.md): parties, term, renewal mechanics, notice deadline as a calendar date, fees, pricing metric and overage rate, payment terms, uplift, SLA commitment, liability cap, governing law. Quote the section number for every entry. Write "Not stated" rather than inferring.

### 3. Run the clause review

Work through the six categories below against the playbook in REFERENCE.md. For every finding record the section reference, a short quote of the operative words, the risk level, the business consequence in plain language, and the requested change.

| Category | What to examine |
|----------|-----------------|
| **Commercial** | Term and auto-renewal, notice window, renewal price uplift, pricing metric definition, overage rates and true-ups, minimum commitments, payment terms, late fees, suspension for non-payment, taxes, downgrade rights |
| **Data and privacy** | Ownership of customer data and derived data, vendor's license to use it, AI/ML training, aggregated or benchmark data, DPA presence and role allocation, subprocessors, cross-border transfer mechanism, breach notification timing, data export format, return and deletion at exit |
| **Service levels** | Uptime commitment and how it is measured, exclusions, scheduled maintenance, support response and resolution targets, service credits, credit claim process, sole-remedy language, chronic-failure termination right, API rate limits and deliverability commitments |
| **Risk allocation** | Limitation of liability cap and carve-outs, exclusion of consequential damages, indemnities each way, warranty disclaimers, insurance, compliance responsibility for messaging and advertising law |
| **Exit and control** | Termination for convenience, termination for cause and cure periods, refunds of prepaid fees, transition assistance, suspension rights, assignment and change of control, unilateral modification |
| **Marketing-specific** | Publicity and logo use, ad account and pixel ownership, media pass-through and rebates, work product IP, sending reputation and dedicated IPs, consent record portability, beta and AI feature terms |

### 4. Rate each finding

| Level | Meaning | Typical handling |
|-------|---------|------------------|
| **Red** | Could cause material financial loss, loss of data or accounts, regulatory exposure, or leaves no remedy for a critical failure | Must change or get explicit sign-off from legal and the budget owner |
| **Yellow** | Unfavorable and worth negotiating; acceptable with a fallback | Ask; accept fallback if vendor resists |
| **Green** | Market-standard or favorable | No action; note it so the reader knows it was checked |
| **Missing** | A protection that should exist and does not | Treat as Red or Yellow by impact; silence usually favors the drafter |

Rate by consequence for **this** deal, not by how unusual the clause is. A 12-month fee cap is routine on a $6K tool and a serious problem on the platform that holds every customer record.

### 5. Draft the redlines

For each Red and Yellow finding give:

1. **Ask** — replacement or added language, ready to paste.
2. **Fallback** — the position to accept if the vendor refuses.
3. **Rationale** — one sentence the user can say on the call. Vendors concede faster to a business reason than to "our lawyers want it."

Make the **smallest edit that fixes the problem**: change a word before a phrase, a phrase before a sentence, a sentence before a clause. Small redlines get accepted; rewritten clauses get sent to vendor legal and stall.

Prefer adding terms to the **order form** over rewriting the MSA. Most vendors will not edit their MSA for mid-size deals but will add "Special Terms" to an order form, and a properly drafted order form overrides the MSA.

### 6. Deliver

Produce the report in the output format below, then offer the follow-ups: a negotiation email to the vendor, a one-page summary for legal or finance, or a renewal calendar entry.

## Output Format

```markdown
# Contract Review — [Vendor] [Document type]

> Commercial and operational review, not legal advice. Items marked for counsel need an attorney before signature.

## Bottom Line
[2-4 sentences: sign / sign with changes / do not sign as written, the top reasons, and the deadline that matters.]

## Documents Reviewed
| Document | Version/Date | Status |
[Provided / Incorporated by URL and reviewed / Incorporated and NOT reviewed]

## Key Terms Abstract
[Table per REFERENCE.md]

## Findings
| # | Level | Clause (§) | What it says | Why it matters | Ask |
[Red first, then Missing, Yellow, Green]

## Redlines
### [#]. [Clause name] (§ x.x) — [Level]
**Current:** "[short quote]"
**Ask:** [replacement language]
**Fallback:** [acceptable alternative]
**Rationale:** [one sentence]

## Questions for the Vendor
[Facts the contract does not settle]

## For Counsel
[Issues needing an attorney, with the reason]

## Negotiation Plan
[Order of asks: must-haves, trades, giveaways; who to send it to; timing]
```

## Drafting Mode

When the user asks to draft rather than review, produce a working draft from the customer-favorable structures in REFERENCE.md and mark every business decision that still needs an answer in `[BRACKETS]`.

| Request | Produce |
|---------|---------|
| SLA for a vendor | SLA schedule: definitions, uptime commitment, measurement, exclusions, support tiers, credit table, chronic-failure termination |
| Order form special terms | A numbered "Special Terms" block that overrides the MSA for the negotiated points |
| Agency or freelancer SOW | Scope, deliverables and acceptance, fees and media handling, account and data ownership, work product IP, term and termination, transition |
| MSA from scratch | Outline-level MSA with each clause drafted customer-favorable. Flag prominently that a from-scratch master agreement needs attorney review before use |
| DPA requirements | A requirements checklist to send the vendor, or a comparison of the vendor's DPA against it. Do not draft transfer clauses or statutory language from memory |
| Negotiation email | Short, specific, ranked asks with business rationale; no legal argument |
| Renewal notice | Non-renewal or renegotiation notice that satisfies the contract's notice clause (method, address, deadline) |

Draft in plain, numbered clauses with defined terms capitalized and used consistently. Never leave a defined term undefined or a cross-reference pointing nowhere.

## Marketing-Specific Traps

These are the terms general contract checklists miss and marketing teams pay for.

1. **Pricing metric drift.** "Active profiles," "contacts," "monthly tracked users," and "events" are defined by the vendor. Check whether suppressed, unsubscribed, bounced, or anonymous records count, and whether the count is a peak or an average. Overages billed at list rate on a peak count are the most common surprise invoice in martech.
2. **Auto-upgrade tiers.** Some plans move the account to the next tier automatically when a threshold is crossed and do not move it back down.
3. **Renewal notice windows.** A 60 to 90 day non-renewal notice on an annual term means the decision date is in month nine. Convert it to a calendar date in every review.
4. **Your data training their models.** Broad licenses to use customer data "to improve the services" or to build "aggregated insights" can cover model training and competitor benchmarks. Customer lists and campaign performance are competitive assets.
5. **Getting the data out.** Export rights that cover profiles but not event history, consent timestamps, suppression lists, or flow and template definitions make migration expensive. Consent records are a compliance asset; losing them can mean re-permissioning a list.
6. **Compliance sits with the sender.** ESP and SMS agreements place responsibility for consent, opt-out handling, and message content on the customer and often add an indemnity for it. That allocation is normal; an uncapped indemnity with no vendor obligation to operate compliant opt-out tooling is not.
7. **Suspension on suspicion.** Acceptable-use clauses commonly allow immediate suspension for deliverability or policy concerns. For a revenue-critical sender, ask for notice, a cure window, and no suspension for good-faith disputes.
8. **Agency-owned accounts.** Ad accounts, pixels, analytics properties, tag containers, and audience lists created by an agency under its own business manager stay with the agency unless the contract says otherwise. The client should own them from day one with the agency as a user.
9. **Undisclosed media economics.** Agency agreements that allow the agency to act as principal, keep volume rebates, or mark up media and third-party tools without disclosure. Require pass-through at net cost and disclosure of any rebate or incentive.
10. **Work product IP.** Creative, copy, audiences, and reporting built by an agency should be assigned to the client on payment. Watch for carve-outs that leave "pre-existing materials" or "tools" so broad the client cannot use the deliverable without the agency.
11. **Logo rights.** Publicity clauses grant the vendor the right to use the customer's name and logo by default. Make it require prior written approval, or trade it deliberately for a discount.
12. **Beta and AI features.** New AI features are often carved out of the SLA, warranties, and indemnities, and may carry their own data terms. If the team will depend on the feature, the carve-out matters.
13. **Creator content usage rights.** A creator agreement that licenses content for "organic social" does not cover paid amplification, whitelisting, email, or the website. Usage, term, territory, and paid-media rights each need to be stated, along with who is responsible for required sponsorship disclosures.
14. **Paying for media twice.** Insertion orders and agency media terms may make the advertiser liable to the publisher even after it has paid the agency. Check for sequential liability language and what happens if the agency does not pass payment through.

## Hard Rules

1. **Always include the notice.** Every review and draft opens with a plain statement that it is a commercial and operational review, not legal advice, and that items flagged for counsel need an attorney before signature.
2. **Never invent contract text.** Quote only what is in the document, with section references. If a clause is absent, say "Not stated" or "Missing."
3. **Never state that a clause is enforceable, unenforceable, legal, or illegal.** Say what it does, why it is a risk, and that enforceability is a question for counsel in the governing jurisdiction.
4. **Never review part of a stack as if it were the whole.** If incorporated documents were not provided or fetched, list them as unreviewed and say the conclusion is conditional.
5. **Never recommend signing when a Red finding is open** without naming who must accept the risk.
6. **Always convert notice windows to calendar dates** when the term start or renewal date is known, and state the calculation.
7. **Never draft regulatory text from memory.** For standard contractual clauses, statutory disclosures, or jurisdiction-specific required wording, direct the user to the official source and to counsel.
8. **Escalate to counsel** for: uncapped or unusual indemnities, any dispute or threatened litigation, regulated data (health, financial, children's), cross-border transfers, exclusivity or non-compete terms, IP assignment of core assets, personal guarantees, and contracts above the user's signing authority.
9. **Stay on the user's side of the table.** Do not soften a finding because the clause is "standard." Standard for the vendor's paper is not the same as acceptable for this deal.
10. **Keep the contract confidential.** Do not send contract text to external services beyond fetching the vendor's own public terms.
11. **Gate anything that leaves the building.** Before producing a redline, email, or notice meant to be sent to the vendor, confirm who has authority to send it and whether legal has seen the Red and For Counsel items. Drafting is fine; say plainly that sending is the user's decision.
12. **Mark what is not from the document.** Any statement about what a law requires or what is market practice comes from general knowledge, not from the contract. Label it "verify with counsel" (law) or "negotiating heuristic" (market practice).

## Integration with Other Skills

- **pricing-strategy** — Understand the vendor's packaging and value metric before negotiating the pricing clause
- **email-composer** — Tone-calibrated negotiation and renewal emails once the asks are set
- **klaviyo-analyst**, **braze**, **shopify**, **google-analytics** — Pull actual usage (profile counts, send volume, event volume) to size the right tier before committing to minimums
- **market-research** — Build the competing-vendor comparison that creates negotiating leverage
- **pro-report-builder** — Turn the review into a document for legal, finance, or procurement

This skill is written for the marketing owner of a vendor relationship. If the company's legal team uses a dedicated legal plugin such as Anthropic's [claude-for-legal](https://github.com/anthropics/claude-for-legal), hand the "For Counsel" section to that workflow rather than duplicating it.

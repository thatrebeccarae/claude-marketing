# vendor-contract-review


# Vendor Contract Review

Review, redline, and draft the agreements a marketing team actually signs: SaaS subscriptions for martech platforms, SLAs, DPAs, order forms, agency or freelancer SOWs, creator agreements, and media insertion orders. Built for the marketing lead who owns the vendor relationship and needs to walk into legal or procurement already knowing where the problems are.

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

---

# Vendor Contract Review Reference

Clause playbook, output templates, SLA math, and drafting structures for the vendor-contract-review skill.

The positions and ranges here are **negotiating heuristics from customer-side practice**, not legal standards and not statistics. What a vendor will accept depends on deal size, competition, and timing. If the user has a company playbook or legal-approved positions, those override everything in this file.

## Key Terms Abstract

Fill every row. Cite the section. Write "Not stated" when the contract is silent.

| Term | Value | § |
|------|-------|---|
| Vendor legal entity | | |
| Customer legal entity | | |
| Documents and order of precedence | | |
| Effective date / service start date | | |
| Initial term | | |
| Renewal mechanism | Auto-renews for [x] / expires / mutual agreement | |
| Non-renewal notice window | [x] days before term end | |
| **Notice deadline (calendar date)** | | |
| Notice method and address | | |
| Fees (annual / total contract value) | | |
| Pricing metric and included volume | | |
| Overage rate and how measured | | |
| Renewal price uplift | | |
| Payment terms / invoicing | | |
| Termination for convenience | Customer: [y/n] · Vendor: [y/n] | |
| Cure period for breach | | |
| Uptime commitment | | |
| Service credits / sole remedy | | |
| Liability cap | | |
| Cap carve-outs | | |
| DPA in place / customer's role | | |
| Breach notification timing | | |
| Data return and deletion at exit | | |
| Governing law / venue | | |
| Vendor may modify terms unilaterally | | |
| Publicity / logo rights | | |

### Notice deadline calculation

```
Term end date        = service start date + term length − 1 day
Notice deadline      = term end date − notice window (days)
Working deadline     = notice deadline − 14 days (internal buffer for approvals and delivery)
```

Check whether the clause counts calendar or business days, whether notice must be **received** or merely sent by the deadline, and the required method (email to a named address, portal, certified mail). A notice sent the wrong way can be treated as not given.

## Clause Playbook

Each row: what vendor paper usually says, why a marketing team cares, the position to ask for, and the fallback.

### Commercial

| Clause | Typical vendor paper | Why it matters | Ask | Fallback |
|--------|---------------------|----------------|-----|----------|
| Auto-renewal | Renews for successive terms equal to the initial term unless notice is given 60-90 days before expiry | A missed date commits a full year of budget | No auto-renewal; renewal by signed order form | Auto-renew with 30-day notice window, plus vendor must send a renewal reminder 90 days out |
| Renewal pricing | Renewal at then-current list price, or uplift at vendor's discretion | Discount from year one disappears | Renewal at the same unit pricing | Uplift capped at the lesser of a fixed percentage and CPI, applied to current discounted pricing |
| Pricing metric | Defined by vendor; counts all stored profiles/contacts or peak monthly usage | Bills grow with list hygiene problems, not value | Metric counts only active, marketable records; suppressed and unsubscribed excluded; definition fixed for the term | Right to delete or archive records before the count date; written definition attached to the order form |
| Overages | Billed automatically at list rate; or auto-upgrade to next tier for the remainder of the term | Uncapped surprise invoices | Overage at the same effective unit rate as the committed tier; notice at 80% and 100% of allowance | Overage at contracted rate plus a small premium; no automatic tier change without written approval |
| Downgrade | No reduction in committed volume during the term | Seasonal or shrinking lists pay for unused capacity | Annual right to reduce commitment by a set percentage at renewal anniversary | Downgrade allowed at renewal only, without loss of discount level |
| Payment terms | Annual in advance, net 30; late fees; suspension after short non-payment period | Cash flow; suspension risk during invoice disputes | Net 45-60; quarterly billing; no suspension while an invoice is disputed in good faith | Net 30 annual; 15 days' written notice before suspension |
| Price changes mid-term | Vendor may change fees on notice | Removes budget certainty | Fees fixed for the term | Changes apply only at renewal, with 90 days' notice and a right to terminate |
| Professional services | Time-and-materials, estimates non-binding | Onboarding overruns | Fixed fee with defined deliverables and acceptance | Not-to-exceed cap; change orders in writing |

### Data and Privacy

| Clause | Typical vendor paper | Why it matters | Ask | Fallback |
|--------|---------------------|----------------|-----|----------|
| Data ownership | Customer owns "Customer Data"; vendor owns "usage data," "derived data," or "insights" | Derived data can include campaign performance and audience attributes | Customer owns all data it submits and all outputs specific to its account | Vendor may use de-identified, aggregated data that cannot identify the customer or its end customers |
| Vendor license to data | License to use Customer Data "to provide and improve the services" | "Improve" can cover model training and product development | License limited to providing the services to the customer | Improvement use allowed only for de-identified, aggregated data |
| AI / ML training | Silent, or permitted under "improve the services" | Customer lists and creative performance train features sold to competitors | No use of Customer Data or outputs to train models other than customer-specific models | Opt-out right honored within a set number of days; no training on personal data |
| Benchmarking | Vendor may publish aggregated benchmarks | Small segments can be re-identified | Customer excluded from published benchmarks by default | Aggregated only, with a minimum cohort size and no identification of customer |
| DPA | Linked by URL; vendor may update | Core privacy obligations sit in a document that can change | Signed DPA attached and fixed for the term; vendor is processor/service provider | DPA changes require notice and cannot materially reduce protections |
| Role under privacy law | Vendor is independent controller or "third party" for some processing | May make the data flow a "sale" or "sharing" that triggers opt-out duties | Vendor acts only as processor/service provider on documented instructions | Any controller-side processing listed specifically and limited to security, billing, and legal compliance |
| Subprocessors | Vendor may appoint at will; list on a web page | No visibility into who holds customer data | Current list provided; advance notice of new subprocessors with a right to object | Notice via subscription to the subprocessor page; right to terminate affected services if objection is not resolved |
| Cross-border transfers | Data may be processed in any country where vendor operates | Transfer rules for EU/UK data | Named processing regions; valid transfer mechanism documented | Vendor identifies the transfer mechanism it relies on — **confirm with counsel; do not draft from memory** |
| Security | "Commercially reasonable" measures | No measurable standard | Maintains a current independent audit report or certification and provides it on request; encryption in transit and at rest; annual penetration test summary | Security exhibit with specific controls; report available under NDA |
| Breach notification | "Without undue delay," or after vendor's investigation | Customer has its own regulatory clocks that start on awareness | Notice within a fixed number of hours of discovery, with ongoing updates and cooperation | Fixed outer limit in hours; notice not conditional on completing the investigation |
| Data export | Export "via standard functionality" during the term | Event history, consent records, and suppression lists may not be exportable | Export of all Customer Data in a documented, machine-readable format at any time, including consent and suppression records | Full export on request at exit at no charge |
| Return and deletion | Data deleted on termination, sometimes immediately | Risk of losing data before migration completes | 30-90 day post-termination retrieval period, then certified deletion | 30 days' retrieval; deletion certificate on request |

### Service Levels

| Clause | Typical vendor paper | Why it matters | Ask | Fallback |
|--------|---------------------|----------------|-----|----------|
| Uptime commitment | 99.9% or lower; sometimes "commercially reasonable efforts" with no number | An effort standard cannot be measured or enforced | Numeric commitment measured monthly | Numeric commitment measured quarterly |
| What "available" means | Login page or status page reachable | The UI can be up while sends, APIs, or tracking are down | Availability defined per critical function: message sending, API, data ingestion, tracking, UI | UI and API availability measured separately |
| Exclusions | Scheduled maintenance, emergency maintenance, beta features, third-party failures, force majeure, "factors outside reasonable control" | Broad exclusions can swallow the commitment | Scheduled maintenance capped in hours per month, announced in advance, outside business peak; vendor's own subprocessors are not an exclusion | Maintenance notice period and cap; emergency maintenance counted as downtime beyond a small allowance |
| Measurement | Vendor's own monitoring; status page is authoritative | Customer cannot verify | Vendor provides monthly availability report; customer monitoring accepted as evidence | Report on request |
| Service credits | Small percentage of monthly fee, capped; must be claimed within a short window; applied to future invoices | Credits rarely match the business impact and require a renewal to realize | Tiered credits rising with severity; automatic application; refund if no future invoice | Claim window of at least 30 days; credit paid out at termination |
| Sole remedy | Credits are the "sole and exclusive remedy" for any availability failure | Removes termination and damages even for repeated outages | Credits are not exclusive; termination right preserved | Sole remedy for a single miss, with a separate chronic-failure termination right |
| Chronic failure | None | Customer stays locked in to a service that keeps failing | Terminate without penalty and receive pro-rata refund if the SLA is missed in a set number of months within a rolling period | Same right with a higher threshold |
| Support | Response targets only, by severity; business hours | A response is not a fix | Response **and** resolution or workaround targets by severity; 24x7 for critical | Response targets with defined escalation path and named contact |
| Rate limits / throughput | Vendor may throttle at its discretion | Campaign sends and data syncs miss windows | Documented rate limits fixed for the term; advance notice of reductions | Notice of changes; right to terminate if limits materially reduce |
| Deliverability (ESP/SMS) | No commitment; vendor may move sender to shared pools or suspend | Revenue depends on inbox placement | Dedicated IP or sending domain terms documented; notice and cure before suspension except for legal requirement | Notice before pool changes; documented reinstatement process |

### Risk Allocation

| Clause | Typical vendor paper | Why it matters | Ask | Fallback |
|--------|---------------------|----------------|-----|----------|
| Liability cap | Fees paid in the prior 12 months, sometimes less | A data incident can cost far more than the subscription | Higher general cap; separate higher cap for data protection and security breaches | 12-month fees general cap with a multiple of fees as a "super-cap" for data breach |
| Cap carve-outs | None, or only for customer's payment obligations | Vendor's worst failures are capped at the price of the tool | Uncapped for indemnity obligations, breach of confidentiality, gross negligence, willful misconduct | Those items under the super-cap rather than uncapped |
| Consequential damages | Mutual exclusion, including lost profits, lost data, and lost revenue | Lost data and breach costs are the realistic harms | Exclusion does not apply to data breach costs (notification, credit monitoring, regulatory response), or to indemnified claims | Listed breach costs treated as direct damages |
| Vendor IP indemnity | Covers third-party IP claims against the service, with exclusions | Standard; check it exists and is not capped below usefulness | Defend and indemnify, outside the cap | Inside the super-cap |
| Customer indemnity | Customer indemnifies for its data, content, and any violation of law or the acceptable use policy; uncapped | Open-ended exposure for messaging and advertising compliance | Limited to third-party claims arising from customer's breach of specified obligations; subject to the same cap | Mutual, symmetric indemnity structure |
| Messaging and ad compliance | All responsibility for consent, opt-out, and content on customer | Allocation is normal, but vendor controls the tooling | Vendor warrants its platform's consent capture, opt-out, and suppression features work as documented and comply with applicable law as tools | Vendor responsible for failures caused by platform defects |
| Warranties | Service provided "as is" beyond conformity with documentation | No remedy for a feature that never works | Warranty that the service performs materially per documentation, with a fix-or-refund remedy | Same, with the remedy limited to termination and pro-rata refund |
| Insurance | Silent | Ability to pay a claim | Cyber and E&O coverage at stated limits, certificate on request | Vendor confirms coverage in writing |

### Exit and Control

| Clause | Typical vendor paper | Why it matters | Ask | Fallback |
|--------|---------------------|----------------|-----|----------|
| Termination for convenience | Vendor may; customer may not, or may without refund | Asymmetric lock-in | Customer may terminate on 30-60 days' notice with pro-rata refund | Termination for convenience after the first year; or mutual-only |
| Termination for cause | 30-day cure; no refund language | Customer must keep paying or lose prepaid fees | Pro-rata refund of prepaid fees on termination for vendor breach | Same, limited to fees for the period after termination |
| Suspension | Immediate, at vendor's discretion, for suspected policy violations or risk | Revenue-critical service can go dark without warning | Prior written notice and cure period except where legally required or for active security threats; restore promptly on cure | Notice at the time of suspension with reasons and a named escalation contact |
| Unilateral modification | Vendor may update terms by posting; continued use is acceptance | The signed deal can be changed after signature | Changes require written agreement; signed terms prevail over posted terms | Material adverse changes give a right to terminate with refund |
| Assignment / change of control | Vendor may assign freely; customer needs consent | Vendor acquired by a competitor or a weaker operator | Mutual consent requirement; right to terminate if vendor is acquired by a named competitor | Notice of assignment and termination right on change of control |
| Transition assistance | None | Migration needs cooperation the contract does not require | Continued service at contracted rates for a transition period, plus reasonable migration assistance | Paid transition services at contracted rates |
| Order of precedence | MSA prevails over order form | Negotiated order-form terms are overridden | Order form prevails where it expressly states it overrides | Special terms section expressly overrides |
| Governing law / venue | Vendor's home state; mandatory arbitration; class and jury waivers | Cost and practicality of enforcing rights | Customer's home jurisdiction or a neutral one | Vendor's law with venue where the defendant is located — **for counsel** |

### Agency and Services Agreements

| Clause | Typical agency paper | Why it matters | Ask | Fallback |
|--------|---------------------|----------------|-----|----------|
| Account ownership | Agency creates ad accounts, analytics properties, tag containers under its own manager account | Client loses history, audiences, and pixel data on exit | Client owns all accounts; agency is granted user access; anything agency-created is transferred within a set number of days | Transfer at termination at no charge, with full historical data |
| Media handling | Agency buys as principal; may retain rebates, incentives, and markups | Client cannot see true media cost | Agency acts as agent; media and third-party costs passed through at net; all rebates and incentives disclosed and credited | Disclosed fixed markup; annual audit right |
| Fees | Percentage of spend | Incentive to raise spend rather than efficiency | Flat or tiered retainer, optionally with a performance component tied to an agreed metric | Percentage of spend with a cap and tier breaks |
| Work product IP | Agency retains ownership; client gets a license, sometimes only while engaged | Client cannot reuse creative or audiences after exit | All deliverables assigned to client on payment; license to any embedded pre-existing agency materials is perpetual and irrevocable | Assignment of final deliverables; working files provided on request |
| Performance commitments | None, or aspirational targets | No consequence for missed outcomes | Defined KPIs with a review and termination right if missed for consecutive periods | Quarterly business review with a documented remediation plan |
| Staffing | Agency may substitute personnel freely | The senior team from the pitch disappears | Named key personnel; notice and client approval for changes | Notice of changes; equivalent seniority |
| Term and exit | 12-month term, 90-day termination notice | Slow exit from an underperforming relationship | 30-day termination for convenience after an initial period | 60 days; no fees for work not performed |
| Non-solicit | Client may not hire agency staff for 12-24 months | Standard; check scope and whether mutual | Mutual and limited to staff who worked on the account | Conversion fee instead of prohibition |
| Exclusivity | Agency may serve competitors | Conflict and data leakage | Category exclusivity or a disclosed conflict process with separate teams | Notice before taking a direct competitor |
| Third-party tools | Agency licenses tools in its own name | Data and configurations leave with the agency | Tools holding client data licensed in client's name | Export of configurations and data at exit |

### Creator Agreements and Media Insertion Orders

| Clause | Typical paper | Why it matters | Ask | Fallback |
|--------|--------------|----------------|-----|----------|
| Content usage rights | License for "social media" or "promotional use," undefined | Paid amplification, whitelisting, email, site, and retail use may not be covered | Usage listed by channel, including paid media and whitelisting, with term and territory | Organic use included; paid usage at a pre-agreed rate |
| Usage term | Short license (30-90 days) or silent | Content must come down, or keeps running unlicensed | Term stated; option to extend at a fixed fee | Sell-off period for ads already in flight |
| Exclusivity | None, or broad category exclusivity priced in | Creator promotes a competitor the next week; or brand overpays for unneeded exclusivity | Narrow competitor list for a defined window around the posting dates | Named-competitor exclusivity only |
| Disclosure and claims | Silent, or all responsibility on brand | Sponsorship disclosure and claim substantiation obligations — **verify requirements with counsel** | Creator makes required disclosures and uses only approved claims; brand has pre-publication approval | Brand supplies disclosure language and claim list |
| Approval and reshoots | One round, creator's discretion | Off-brief content with no remedy | Defined brief, approval right, and a set number of revisions | One revision included; further at a set rate |
| Morals / termination | None | Brand tied to a creator after a public incident | Right to terminate and require takedown | Right to pause and remove brand content |
| Sequential liability (IOs) | Agency liable only to the extent paid by advertiser; or advertiser jointly liable | Advertiser can owe the publisher after paying the agency | Payment to agency discharges advertiser's obligation | Agency holds media funds separately; proof of payment on request |
| Make-goods and cancellation (IOs) | Publisher decides remedy for under-delivery; long cancellation notice | Paying for impressions not delivered; locked into poor placements | Credit or refund for under-delivery at advertiser's election; short cancellation window | Make-goods of equal value within the flight |
| Measurement (IOs) | Publisher's numbers control | No way to dispute delivery | Advertiser's or an agreed third-party's measurement controls above a stated discrepancy | Reconciliation process with a discrepancy threshold |
| Brand safety (IOs) | General commitment | Ads beside unsuitable content | Exclusion lists honored; refund for violating impressions | Takedown on notice and make-good |

## Playbook Template

Save as `vendor-playbook.md` in the working directory. One row per clause the company has a position on.

```markdown
# Vendor Contract Playbook — [Company]

Last reviewed by legal: [date / name / not yet reviewed]
Signing authority: [who can sign up to what value]

| Clause | Our standard position | Acceptable fallback | Never accept | Who approves an exception |
|--------|----------------------|--------------------|--------------|---------------------------|
| Auto-renewal | | | | |
| Renewal price uplift | | | | |
| Liability cap | | | | |
| Data breach liability | | | | |
| AI training on our data | | | | |
| Data export and retrieval period | | | | |
| Governing law | | | | |
| Publicity / logo use | | | | |
| Ad account ownership (agencies) | | | | |
```

## SLA Math

Allowed downtime at common availability levels.

| Uptime | Per 30-day month | Per quarter (90 days) | Per year (365 days) |
|--------|------------------|-----------------------|---------------------|
| 99.0% | 7h 12m | 21h 36m | 3d 15h 36m |
| 99.5% | 3h 36m | 10h 48m | 1d 19h 48m |
| 99.9% | 43m 12s | 2h 9m 36s | 8h 45m 36s |
| 99.95% | 21m 36s | 1h 4m 48s | 4h 22m 48s |
| 99.99% | 4m 19s | 12m 58s | 52m 34s |

```
Allowed downtime = total minutes in period × (1 − uptime %)
Availability %   = (total minutes − excluded minutes − downtime minutes) / (total minutes − excluded minutes) × 100
```

Points to check in the calculation:

- **Measurement period.** Annual measurement lets one long outage hide inside a good year. Monthly is the stronger position.
- **Excluded minutes.** Each exclusion shrinks both numerator and denominator. Ask what the last 12 months' availability was **with and without** exclusions.
- **Minimum incident length.** Some SLAs only count outages longer than a set number of consecutive minutes. Repeated short outages then count as zero.
- **Partial degradation.** Slow sends, delayed event ingestion, and elevated API error rates are usually not "downtime." Ask for an error-rate or latency threshold that counts.
- **Credit value check.** Compute the maximum credit in dollars for the worst plausible month and compare it to revenue the channel produces in a day. State both numbers in the review.

## SLA Schedule Structure (Drafting)

Use this outline when drafting an SLA schedule. Bracketed items are business decisions.

```
1. Definitions
   Available / Availability; Downtime; Excluded Downtime; Scheduled Maintenance;
   Measurement Period; Monthly Fees; Severity 1-4; Response Time; Resolution Time

2. Availability Commitment
   2.1 Vendor will make each Covered Service Available [__]% of the time in each
       calendar month.
   2.2 Covered Services: [message sending] [API] [data ingestion] [tracking] [user interface].
   2.3 Downtime begins when [vendor monitoring detects / customer reports, whichever is earlier].

3. Excluded Downtime
   3.1 Scheduled Maintenance not exceeding [__] hours per month, notified at least
       [__] days in advance, performed between [window].
   3.2 Customer-caused outages; customer's own internet connectivity.
   3.3 Force majeure, excluding failures of Vendor's subprocessors and hosting providers.

4. Support
   | Severity | Definition | Response | Update cadence | Target resolution / workaround |
   Hours of coverage: [24x7 for Severity 1] [business hours for Severity 3-4]

5. Service Credits
   | Monthly Availability | Credit (% of Monthly Fees) |
   5.1 Credits are applied automatically to the next invoice, or refunded within
       [30] days if no further invoice is due.
   5.2 Maximum credit in a month: [__]% of Monthly Fees.

6. Chronic Failure
   If Availability falls below the commitment in [__] months of any rolling
   [__]-month period, or below [__]% in any single month, Customer may terminate
   the affected services on written notice and receive a pro-rata refund of prepaid fees.

7. Reporting
   Vendor will provide a monthly availability and incident report within [__] days
   of month end, including root cause for each Severity 1 incident.

8. Remedies
   Service Credits are not Customer's exclusive remedy for [chronic failure / breach
   of data protection obligations].
```

## Order Form Special Terms Structure (Drafting)

```
Special Terms. The following terms apply to this Order Form and prevail over any
conflicting term in the Agreement, including any terms incorporated by reference:

1. Renewal. [No auto-renewal / notice window / vendor reminder]
2. Renewal pricing. [Cap]
3. Pricing metric. [Definition; what is excluded; when measured]
4. Overages. [Rate; notices; no automatic tier change]
5. Data use. [No model training; aggregated-only use]
6. Data export and retrieval period. [Format; days]
7. Service levels. [Commitment; chronic-failure termination]
8. Suspension. [Notice and cure]
9. Publicity. [Prior written approval]
10. Fixed terms. [URL-incorporated terms fixed as of the Order Form date]
```

## DPA Requirements Checklist

Use to compare a vendor's DPA or to send as a requirements list. This is an operational checklist; applicable law and required wording are for counsel.

| # | Requirement | Present? | § |
|---|-------------|----------|---|
| 1 | Subject matter, duration, nature and purpose of processing, data types, and data subject categories are described | | |
| 2 | Vendor processes only on the customer's documented instructions | | |
| 3 | Vendor does not sell or share personal data, or combine it with data from other sources, except as needed to provide the service | | |
| 4 | Personnel are bound by confidentiality | | |
| 5 | Technical and organizational security measures are specified, not just referenced | | |
| 6 | Subprocessors: list provided, flow-down of obligations, notice of changes, right to object | | |
| 7 | Assistance with data subject requests (access, deletion, opt-out) | | |
| 8 | Assistance with security assessments and regulator inquiries | | |
| 9 | Breach notification with a fixed outer time limit and required content | | |
| 10 | Deletion or return of data at end of service, with certification | | |
| 11 | Audit rights or equivalent (independent audit reports) | | |
| 12 | Cross-border transfer mechanism identified | | |
| 13 | Vendor's liability under the DPA is not capped below the main agreement's data protection cap | | |
| 14 | DPA prevails over the MSA for data protection matters | | |
| 15 | DPA cannot be changed unilaterally to reduce protections | | |

## Negotiation Sequencing

| Tier | Typical contents | Approach |
|------|-----------------|----------|
| **Must-have** | Red findings: data use and export, suspension notice, chronic-failure exit, liability for data breach, account ownership | State as conditions of signing. Bring legal in early. |
| **Trade** | Renewal uplift cap, notice window, overage rate, payment terms, logo rights, case study participation | Offer something the vendor values: multi-year term, reference call, logo, faster signature, quarter-end timing |
| **Give** | Governing law on small deals, mutual non-solicit, reasonable AUP | Concede visibly so the must-haves read as reasonable |

Leverage notes:

- The strongest position is before signature and before the internal team has announced the tool.
- Vendor fiscal quarter-end and year-end are when discounts and non-standard terms are approved most easily.
- Sales reps can change the order form; MSA changes go to vendor legal and take longer. Sequence asks accordingly.
- Ask for the vendor's last 12 months of availability history and current subprocessor list regardless of outcome. Refusal is information.
- For renewals, send non-renewal notice to preserve the right to leave, then negotiate. Check first that the notice does not forfeit renewal pricing.

## Document Types

| Document | What it does | Where problems hide |
|----------|--------------|---------------------|
| MSA / Terms of Service | Governing legal terms | Liability, indemnity, modification, data license |
| Order form | Commercial terms for this purchase | Term, renewal, metric, overages; often silently incorporates everything else |
| SLA | Availability and support commitments | Definitions, exclusions, sole-remedy language |
| DPA | Personal data processing terms | Role allocation, subprocessors, liability, transfers |
| SOW | Scope and deliverables for services | Vague deliverables, no acceptance criteria, change-order terms |
| AUP | Rules for using the service | Suspension triggers, content restrictions, vendor discretion |
| Security exhibit | Security controls | "Commercially reasonable" with no specifics |
| NDA | Confidentiality before the deal | Residuals clauses; one-way obligations |
| Creator / influencer agreement | Content creation and usage license | Usage channels, term, paid amplification rights, disclosures |
| Insertion order (IO) | A specific media buy | Sequential liability, make-goods, whose measurement controls, cancellation |
| Click-through / online terms | Self-serve terms accepted at sign-up | May still apply underneath a later signed order form |

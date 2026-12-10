# Vendor Contract Review — Examples

Five examples covering a SaaS renewal, an SLA review, an agency agreement, drafting, and a DPA comparison. Vendor names and contract text are fictional.

---

## Example 1: ESP Renewal With an Order Form and Linked Terms

### User Request

"Our email platform renewal came in. Order form attached, and it links to their MSA online. We're at about 310K profiles, paying $84K a year, term ends March 31. Anything I should push back on before I sign?"

### Analysis Steps

1. **Assemble the stack** — Order form provided. MSA, SLA, DPA, and acceptable use policy are incorporated by URL. Fetch the vendor's public terms; list any that could not be retrieved as unreviewed.
2. **Find the deadline** — Order form §4: auto-renews for 12 months unless either party gives 60 days' written notice. Term ends March 31, so the notice deadline is January 30. Working deadline January 16.
3. **Abstract the key terms** — Fill the Key Terms Abstract with section references.
4. **Run the clause review** — Focus on renewal mechanics, pricing metric, overages, data license, suspension, liability.
5. **Draft redlines as order form Special Terms** — The vendor will not edit its MSA for a deal this size; route every ask through the order form.

### Sample Output

```markdown
# Contract Review — Lumenmail Renewal Order Form + Online MSA

> Commercial and operational review, not legal advice. Items marked for counsel need an attorney before signature.

## Bottom Line
Sign with changes. Three terms will cost real money as written: the profile count includes
suppressed records, overages auto-upgrade the plan for the rest of the term, and renewal pricing
is uncapped. All three can be fixed in the order form. Your non-renewal notice deadline is
**January 30**; send notice by January 16 to keep leverage, then negotiate.

## Documents Reviewed
| Document | Version/Date | Status |
|---|---|---|
| Renewal Order Form | Q-20931, dated Dec 2 | Provided |
| Master Subscription Agreement | Online, "Last updated Aug 14" | Incorporated by URL — reviewed |
| Service Level Agreement | Online | Incorporated by URL — reviewed |
| Data Processing Addendum | Online | Incorporated by URL — reviewed |
| Acceptable Use Policy | Online | Incorporated by URL — NOT retrieved |

## Key Terms Abstract (excerpt)
| Term | Value | § |
|---|---|---|
| Initial term | 12 months, Apr 1 – Mar 31 | OF §2 |
| Renewal mechanism | Auto-renews for 12 months | OF §4 |
| Non-renewal notice window | 60 days, written, to legal-notices address | OF §4, MSA §14.3 |
| **Notice deadline** | **January 30** (Mar 31 − 60 days) | — |
| Pricing metric | "Active Profiles": all profiles stored in the account | MSA §1.2 |
| Included volume | 350,000 Active Profiles | OF §3 |
| Overage | Automatic upgrade to next tier for remainder of term | MSA §5.4 |
| Renewal price uplift | "Then-current pricing" | MSA §5.6 |
| Liability cap | Fees paid in prior 12 months | MSA §11.1 |
| Vendor may modify terms | Yes, by posting; 30 days' notice for material changes | MSA §15.2 |

## Findings
| # | Level | Clause (§) | What it says | Why it matters | Ask |
|---|---|---|---|---|---|
| 1 | Red | Pricing metric (MSA §1.2) | Every stored profile counts, including suppressed | You pay for ~40K profiles you cannot email | Count marketable profiles only |
| 2 | Red | Overages (MSA §5.4) | Crossing 350K moves you to the 500K tier for the rest of the term | One list import could add ~$30K with no way back down | Overage at contracted unit rate; no auto-upgrade |
| 3 | Red | Data license (MSA §7.2) | Vendor may use Customer Data "to develop and improve products and services" | Covers model training on your list and campaign data | Limit to de-identified, aggregated data; no model training |
| 4 | Yellow | Renewal pricing (MSA §5.6) | Renews at then-current pricing | Your 22% discount is not protected | Cap uplift at 5% on current discounted rate |
| 5 | Yellow | Suspension (MSA §4.5) | Immediate suspension for suspected AUP violation | Revenue channel can go dark without warning | 48 hours' notice and cure, except legal requirement |
| 6 | Yellow | Unilateral modification (MSA §15.2) | Terms change by posting | Signed deal can shift mid-term | Fix online terms as of order form date |
| 7 | Yellow | SLA sole remedy (SLA §5) | Credits are sole remedy; no chronic-failure exit | Locked in through repeated outages | Add chronic-failure termination |
| 8 | Green | Data export (MSA §7.5) | Full export available via API during term | Adequate | Confirm consent timestamps are included |
| 9 | Green | Breach notification (DPA §8) | Within 48 hours of confirmation | Reasonable | — |

## Redlines
### 1. Pricing metric (MSA §1.2) — Red
**Current:** "'Active Profiles' means all profiles stored in Customer's account."
**Ask (Order Form Special Term):** "For this Order Form, 'Active Profiles' means profiles that are
eligible to receive marketing messages. Profiles that are suppressed, unsubscribed, or bounced
are excluded from the Active Profile count."
**Fallback:** Count measured on the last day of each month after Customer has had the opportunity
to delete or archive profiles.
**Rationale:** "We shouldn't be billed for people your own platform prevents us from emailing."

### 2. Overages (MSA §5.4) — Red
**Ask:** "If Customer exceeds the included volume, Vendor will notify Customer at 80% and 100% of
the allowance. Excess usage is billed monthly at the per-profile rate implied by this Order Form.
No plan change takes effect without Customer's written approval."
**Fallback:** Overage at contracted rate plus 10%; no automatic tier change.
**Rationale:** "I need a bill I can forecast. I'll pay for what we use at the rate we agreed."

## Questions for the Vendor
1. How many of our current profiles are suppressed, and what would our count be under a marketable-only definition?
2. Does the export API include consent timestamps and source for each profile?
3. What was platform availability for message sending over the last 12 months, with and without exclusions?

## For Counsel
- MSA §11.1 liability cap applies to data breach with no carve-out. The platform holds 310K customer records.
- MSA §12.2 customer indemnity for "any violation of applicable law" is uncapped.
- The Acceptable Use Policy could not be retrieved and is incorporated by reference.

## Negotiation Plan
1. Send non-renewal notice by January 16 to the address in MSA §14.3 (confirm this does not forfeit renewal pricing — OF is silent).
2. Lead with findings 1-3 as conditions of renewal. Offer a 24-month term in exchange.
3. Trade logo/case study participation for the uplift cap.
4. Route the liability and indemnity points through legal in parallel so they do not stall the commercial asks.
```

---

## Example 2: SLA Review for a Revenue-Critical Platform

### User Request

"We're moving SMS to a new provider. They say 99.9% uptime. Here's the SLA PDF — is it actually any good? SMS does about $140K a month for us."

### Analysis Steps

1. **Read the definitions first** — What counts as "available," what is excluded, and how it is measured decide whether 99.9% means anything.
2. **Do the math** — 99.9% monthly allows 43 minutes of downtime. Check the measurement period and minimum incident length.
3. **Value the remedy** — Compute the maximum credit and compare it to revenue at risk.
4. **Check for an exit** — Sole-remedy language and chronic-failure rights.

### Sample Output

```markdown
## Bottom Line
The headline number is fine; the definitions behind it are not. As written, an outage of message
sending would not count as downtime, and the most you could ever recover in a month is $420.
Ask for four changes before signing.

## Findings
| # | Level | Clause (§) | What it says | Why it matters | Ask |
|---|---|---|---|---|---|
| 1 | Red | Availability definition (§1.1) | "Available" = dashboard login succeeds | Sends and API can fail with the dashboard up | Define availability per function: send API, delivery pipeline, dashboard |
| 2 | Red | Measurement period (§2.1) | 99.9% measured annually | Allows one 8h 45m outage per year with no breach | Measure monthly |
| 3 | Red | Sole remedy (§4.3) | Credits are the exclusive remedy | No exit after repeated outages | Chronic-failure termination with pro-rata refund |
| 4 | Yellow | Minimum incident (§1.3) | Only outages over 10 consecutive minutes count | Repeated short outages count as zero | Count all downtime over 1 minute |
| 5 | Yellow | Credits (§4.1) | 5% of monthly fee per 0.1% below target, max 10%; claim within 5 days | Max credit ≈ $420 on a $4,200 monthly fee vs. ~$4,700 of SMS revenue per day | Higher tiers, 30-day claim window, automatic application |
| 6 | Yellow | Exclusions (§3) | Excludes carrier and "third-party network" failures | Reasonable for carriers, but also excludes the vendor's own cloud host | Vendor's subprocessors are not excluded |
| 7 | Green | Maintenance (§3.2) | Max 4 hours/month, 5 days' notice, 1-5am ET | Acceptable | — |

## Credit Value Check
- Monthly fee: $4,200 → maximum monthly credit (10%): **$420**
- SMS revenue: ~$140K/month → **~$4,700 per day**
- One full day of lost sending costs about 11 months of maximum credits.

Credits will never make you whole; that is normal. The terms that protect you are the
availability definition, monthly measurement, and the right to leave.
```

---

## Example 3: Agency Master Services Agreement

### User Request

"We're hiring a paid media agency. They sent their MSA and a SOW — 12% of spend, 12-month term. I've been burned before on account ownership. Review it."

### Analysis Steps

1. **Check account and data ownership first** — Who creates and owns ad accounts, pixels, analytics properties, audiences.
2. **Follow the money** — Principal vs. agent, rebates, markups on tools, fee basis.
3. **Check what the client keeps** — Work product IP, working files, audience lists.
4. **Check the exit** — Notice period, transition duties, fees during notice.

### Sample Output

```markdown
## Bottom Line
Do not sign as written. Under §3.2 the agency creates all ad accounts in its own business
manager and §9.4 gives you only "reporting access." If you leave, the accounts, pixel history,
and audiences stay with them. That one clause is the thing you said burned you before, and it
is here again. Fix it and three money terms, and this is a reasonable agreement.

## Findings
| # | Level | Clause (§) | What it says | Why it matters | Ask |
|---|---|---|---|---|---|
| 1 | Red | Account ownership (MSA §3.2, §9.4) | Agency creates and owns platform accounts | You lose history, audiences, and learning at exit | Client owns all accounts; agency added as partner/user |
| 2 | Red | Media purchasing (MSA §5.3) | Agency "may act as principal" and retain "volume incentives" | True media cost is invisible | Agent only; net pass-through; rebates disclosed and credited |
| 3 | Red | Work product (MSA §8.1) | Agency owns all creative; client licensed "during the Term" | Creative unusable after termination | Assignment on payment |
| 4 | Yellow | Fee basis (SOW §4) | 12% of spend, no cap or tiers | Incentive to increase spend | Tiered percentage with a monthly cap, or flat retainer |
| 5 | Yellow | Termination (MSA §10.1) | 90 days' notice; fees continue through notice | Slow, paid exit | 30 days after month 3 |
| 6 | Yellow | Staffing (SOW §2) | No named team | Pitch team may not be the working team | Named lead; notice of changes |
| 7 | Missing | Transition | Nothing on handover | No duty to cooperate at exit | Add transition clause |
| 8 | Green | Non-solicit (MSA §12) | Mutual, 12 months, account staff only | Standard | — |

## Redlines
### 1. Account ownership (MSA §3.2) — Red
**Ask:** "Client owns all advertising, analytics, tag management, and data platform accounts used
to perform the Services, including all data, audiences, pixels, and conversion history in them.
Agency will perform the Services through user or partner access granted by Client. Any account
or asset created by Agency for Client will be created in Client's name or transferred to Client
within 10 business days of Client's request, at no charge."
**Fallback:** Transfer of all accounts and historical data within 10 business days of
termination, at no charge, as a condition of final payment.
**Rationale:** "The account history is our asset. We're hiring you to run it, not to hold it."
```

---

## Example 4: Drafting Special Terms for an Order Form

### User Request

"The CDP vendor agreed in principle to no AI training on our data, a 5% renewal cap, and 60 days to get our data out after termination. Their rep said to send over language. Draft it."

### Sample Output

```markdown
> Draft for negotiation, not legal advice. Have counsel review before signature.

**Special Terms.** The following terms apply to this Order Form and prevail over any conflicting
term in the Agreement, including any terms incorporated by reference.

1. **Data use.** Vendor will not use Customer Data, or any output generated from Customer Data,
   to train, fine-tune, or improve any machine learning or artificial intelligence model, other
   than models used solely to provide the Services to Customer. Vendor may use data that is
   aggregated and de-identified such that it cannot reasonably be used to identify Customer or
   any individual.

2. **Renewal pricing.** Fees for any Renewal Term will not increase by more than five percent
   (5%) over the Fees in effect for the immediately preceding term, calculated on the discounted
   Fees stated in this Order Form.

3. **Data retrieval.** For sixty (60) days after expiration or termination of this Order Form for
   any reason, Vendor will make all Customer Data available for export by Customer in
   [a documented, machine-readable format], at no additional charge. Vendor will delete Customer
   Data within thirty (30) days after the end of that period and will confirm deletion in writing
   on request.

**Open items for you to decide:**
- [Format in term 3 — name the formats you need: CSV/JSON via API, including event history and consent records?]
- Does the vendor's MSA define "Customer Data," "Fees," and "Renewal Term"? These terms use the
  MSA's definitions; if the MSA uses different defined terms, match them.
```

---

## Example 5: DPA Comparison

### User Request

"Compare this analytics vendor's DPA to what we should be asking for. We have EU customers."

### Analysis Steps

1. Run the 15-point DPA Requirements Checklist from REFERENCE.md against the document.
2. Flag role allocation and any controller-side processing by the vendor.
3. List transfer-mechanism and statutory-wording questions for counsel rather than answering them.

### Sample Output

```markdown
## DPA Checklist Result: 10 of 15 present

| # | Requirement | Present? | § | Note |
|---|---|---|---|---|
| 3 | No sale/sharing/combining | Partial | §2.4 | Vendor may combine data "for product analytics" — undefined |
| 6 | Subprocessor notice and objection | Partial | §5 | List provided; no objection right |
| 9 | Breach notification with fixed time | No | §7 | "Without undue delay"; no outer limit |
| 12 | Transfer mechanism identified | Yes | §9 | Named — **counsel to confirm it is valid for your transfers** |
| 13 | DPA liability not capped below MSA | No | §11 | Subject to MSA general cap |
| 15 | No unilateral reduction | No | §12 | Vendor may update by posting |

## For Counsel
- Whether the vendor's "product analytics" use makes it a controller for that processing.
- Validity and completeness of the transfer mechanism in §9 for EU and UK data.
- Whether §11 leaves adequate recourse given the data volume.
```

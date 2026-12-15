# microsoft-ads


# Microsoft Advertising (Bing Ads)

Expert-level guidance for Microsoft Advertising — auditing, building, and optimizing search, shopping, audience, and Performance Max campaigns.

## Core Capabilities

### Campaign Auditing & Optimization
- Audit account structure, campaign settings, bid strategies, and budget allocation
- Review keyword match types, negative keywords, and search term reports
- Analyze quality scores and ad relevance
- Identify wasted spend and missed opportunity gaps

### Campaign Types
- **Search** — Text ads on Bing, Yahoo, DuckDuckGo, and partner sites
- **Shopping** — Product ads from Microsoft Merchant Center feed
- **Audience** — Native display ads on Microsoft Audience Network (MSN, Outlook, Edge)
- **Performance Max** — Automated cross-format campaigns (search, shopping, audience, display)
- **App Install** — Mobile app promotion campaigns
- **Dynamic Search** — Auto-generated ads from website content

### Audience Targeting
- **LinkedIn Profile Targeting** (Microsoft-exclusive) — Target by company, industry, job function
- In-market audiences, custom audiences, remarketing lists
- Customer match (email upload), similar audiences
- Combined audiences with AND/OR logic

### Tracking & Attribution
- UET (Universal Event Tracking) tag setup and validation
- Conversion goals: URL, event, duration, pages per visit, app install
- Offline conversion import (GCLID-based)
- Multi-touch attribution models
- Microsoft Clarity integration for session recordings

### Import & Sync
- Google Ads import (campaigns, keywords, ads, extensions)
- Scheduled sync from Google Ads (daily/weekly auto-import)
- Differences to watch: audience targeting, bid modifiers, ad formats, extensions

## Key Benchmarks

| Metric | Good | Great | Warning |
|--------|------|-------|---------|
| Search CTR | 3-5% | 6%+ | <2% |
| Search CPC | Typically 30-40% lower than Google Ads | — | Higher than Google |
| Conversion Rate | 3-5% | 6%+ | <2% |
| Quality Score | 7-8 | 9-10 | <6 |
| Impression Share | 60-70% | 80%+ | <40% |
| Search Term Relevance | 80%+ relevant | 90%+ | <60% |

## Microsoft Ads vs Google Ads

| Feature | Microsoft Ads | Google Ads |
|---------|--------------|------------|
| Search Volume | ~10-15% of Google | Dominant |
| Avg CPC | 30-40% lower | Higher |
| Audience | Older, higher income, desktop-heavy | Broader |
| Unique Targeting | LinkedIn Profile Targeting | None |
| Import | One-click from Google Ads | N/A |
| Shopping | Merchant Center (separate from Google) | Google Merchant Center |
| Performance Max | Available (newer) | More mature |

## Account Structure Best Practices

```
Account
├── Brand Search Campaign (Exact + Phrase)
│   ├── Brand Terms Ad Group
│   └── Brand + Product Ad Groups
├── Non-Brand Search Campaign (by theme)
│   ├── [Product/Service Category] Ad Groups
│   └── [High-Intent Keywords] Ad Groups
├── Shopping Campaign
│   ├── Priority: High (top products)
│   ├── Priority: Medium (categories)
│   └── Priority: Low (catch-all)
├── Audience Campaign (Audience Network)
│   ├── Remarketing
│   ├── In-Market
│   └── LinkedIn Targeting
├── Competitor Campaign (optional)
│   └── Competitor Brand Terms
└── Performance Max Campaign
    └── Asset Groups by theme
```

## Workflow: Full Account Audit

When asked to audit a Microsoft Ads account:

1. **Account Settings** — Conversion tracking (UET), attribution model, auto-tagging, time zone
2. **Campaign Structure** — Organization, naming conventions, budget distribution
3. **Keyword Analysis** — Match types, quality scores, search term relevance, negative keyword coverage
4. **Ad Copy Review** — RSA asset quality, ad extensions (sitelinks, callouts, structured snippets)
5. **Bid Strategy** — Manual vs automated, target CPA/ROAS, portfolio strategies
6. **Audience Targeting** — Remarketing lists, LinkedIn targeting, in-market audiences
7. **Shopping Feed** — Product data quality, feed errors, competitive pricing
8. **Budget Analysis** — Budget pacing, lost impression share (budget vs rank)
9. **Google Ads Sync** — Import freshness, divergence from Google, Microsoft-specific optimizations
10. **Recommendations** — Prioritized by expected ROAS impact

## How to Use This Skill

Ask me questions like:
- "Audit my Microsoft Ads account structure"
- "Help me set up LinkedIn Profile Targeting"
- "My Google Ads import isn't performing well on Microsoft — what should I change?"
- "Design a Shopping campaign structure for my product catalog"
- "What Microsoft-specific optimizations should I make beyond the Google import?"
- "Help me set up UET tracking and conversion goals"
- "Plan a Performance Max campaign on Microsoft"

For detailed Microsoft Ads API reference, UET implementation, and advanced configurations, see [REFERENCE.md](REFERENCE.md).

## Hard Rules

These constraints must never be violated in recommendations:

1. **UET tag must be verified and firing** before any optimization recommendations.
2. **Auto-tagging (MSCLKID) must be enabled** — without it, conversion tracking and analytics break.
3. **Brand syndication must be excluded** from brand campaigns — syndication network delivers low-quality traffic for brand terms.
4. **Google imports must be reviewed and adjusted** — raw imports without Microsoft-specific optimization waste the CPC advantage.
5. **Microsoft search terms must be reviewed independently** — different query patterns than Google, Google-imported negatives are insufficient.
6. **LinkedIn Profile Targeting must be tested** for any B2B account — it is Microsoft's unique differentiator.

## Scored Audit

Any request for an audit, a health score, or a grade is a scored audit. Before scoring, read two files that sit in the same folder as this `SKILL.md`:

- `SCORING.md`: the weighted scoring algorithm, the rules for unknown results and evidence coverage, and the output format
- `CHECKS.md`: the 30-check Microsoft Ads audit checklist

Do not produce a score without reading both. Score each check Pass, Warning, Fail, Unknown, or N/A. A check is Unknown when the data to decide it was not provided; never fail it, assume it passes, or estimate the missing input. Report evidence coverage beside the score, and below 60% coverage give a provisional score and the list of missing inputs in place of a grade. Output the health score (0-100), Quick Wins, the category breakdown, what was not assessed, and a prioritized action plan.

---

# Microsoft Ads Reference

## Account Hierarchy

```
Customer (MCC)
└── Account
    └── Campaign
        └── Ad Group
            ├── Keywords (Search)
            ├── Product Groups (Shopping)
            ├── Ads (RSA, Dynamic, Product)
            └── Audiences (targeting/observation)
```

## Campaign Types & Settings

### Search Campaigns
- **Networks**: Bing, AOL, Yahoo, DuckDuckGo, partner sites
- **Ad Format**: Responsive Search Ads (RSA) — up to 15 headlines, 4 descriptions
- **Match Types**: Broad, Phrase, Exact (same syntax as Google: keyword, "keyword", [keyword])
- **Ad Extensions**: Sitelinks, callouts, structured snippets, call, location, price, image, action, flyer

### Shopping Campaigns
- **Feed Source**: Microsoft Merchant Center (separate from Google Merchant Center)
- **Product Groups**: Subdivide by category, brand, condition, product type, custom label, item ID
- **Priority Levels**: Low (0), Medium (1), High (2) — higher priority campaigns match first
- **Local Inventory Ads**: Show in-store availability

### Audience Campaigns (Microsoft Audience Network)
- Native ads on MSN, Outlook.com, Microsoft Edge, Microsoft Start
- Image and video ad formats
- Audience targeting required (in-market, custom, remarketing)
- Automated bidding recommended

### Performance Max
- Cross-network automation (Search, Shopping, Audience, Display)
- Asset groups with text, image, video assets
- Audience signals (suggestions, not hard constraints)
- URL expansion settings

### Dynamic Search Ads (DSA)
- Auto-generated ads from website content
- Target by: all webpages, specific categories, or URL rules
- Good for long-tail keyword coverage

## Keyword Reference

### Match Type Behavior
| Type | Syntax | Matches |
|------|--------|---------|
| Broad | running shoes | running shoes, jogging sneakers, athletic footwear |
| Phrase | "running shoes" | best running shoes, running shoes near me |
| Exact | [running shoes] | running shoes, running shoe |

### Negative Keywords
- Apply at campaign or ad group level
- Shared negative keyword lists across campaigns
- Match types: broad negative, phrase negative, exact negative
- Broad negative: blocks if ALL words present (any order)

### Quality Score Components
- **Expected CTR** — How likely your ad gets clicked (Above/Average/Below)
- **Ad Relevance** — How well your ad matches the keyword intent
- **Landing Page Experience** — Quality, relevance, load speed of landing page
- Score: 1-10 (aim for 7+)

## Audience Types

### LinkedIn Profile Targeting (Microsoft Exclusive)
```
Targeting options:
├── Company — Target by company name (100+ employees)
├── Industry — Company industry vertical
└── Job Function — User's job function category
```
- Available for Search, Shopping, and Audience campaigns
- Layer on top of keyword targeting for B2B refinement
- Bid adjustments: -90% to +900%

### Other Audience Types
| Audience | Description |
|----------|-------------|
| In-market | Users actively researching/comparing products |
| Custom | Created from keywords, URLs, or app names |
| Remarketing | Website visitors (UET), customer lists, app activity |
| Similar | Lookalike audiences based on remarketing lists |
| Combined | AND/OR logic across multiple audiences |
| Customer Match | Email/phone list upload for matching |
| Dynamic Remarketing | Product-specific retargeting from feed |

## UET (Universal Event Tracking)

### Tag Installation
```html
<!-- UET Base Tag -->
<script>
(function(w,d,t,r,u){
  var f,n,i;
  w[u]=w[u]||[];
  f=function(){
    var o={ti:"YOUR_TAG_ID",enableAutoSpa498:true};
    o.q=w[u];
    w[u]=new UET(o);
    w[u].push("pageLoad");
  };
  n=d.createElement(t);
  n.src=r;
  n.async=1;
  n.onload=n.onreadystatechange=function(){
    var s=this.readyState;
    s&&s!=="loaded"&&s!=="complete"||(f(),n.onload=n.onreadystatechange=null);
  };
  i=d.getElementsByTagName(t)[0];
  i.parentNode.insertBefore(n,i);
})(window,document,"script","//bat.bing.com/bat.js","uetq");
</script>
```

### Conversion Goals
| Type | Description |
|------|-------------|
| URL | Page visit (e.g., /thank-you) |
| Event | Custom event firing |
| Duration | Session longer than X seconds |
| Pages Per Visit | More than X pages viewed |
| App Install | Mobile app installation |

### Custom Event Tracking
```javascript
// Track a conversion event
window.uetq = window.uetq || [];
window.uetq.push('event', 'purchase', {
  'revenue_value': 99.99,
  'currency': 'USD',
  'transaction_id': 'TXN-12345'
});

// Track a custom event
window.uetq.push('event', 'add_to_cart', {
  'ecomm_prodid': 'SKU123',
  'ecomm_pagetype': 'product',
  'revenue_value': 49.99
});
```

### Offline Conversion Import
```csv
# Required columns
Microsoft Click ID,Conversion Name,Conversion Time,Conversion Value,Conversion Currency
CjwKCAjw...,Purchase,2024-01-15 10:30:00,99.99,USD
```
- Upload via Microsoft Ads UI or API
- GCLID (Microsoft Click ID) captured from ad click URL parameter `msclkid`
- Import within 90 days of click

## Bid Strategies

| Strategy | Description | Best For |
|----------|-------------|----------|
| Manual CPC | Set bids manually per keyword | Control, testing |
| Enhanced CPC | Manual + auto-adjustments (up to 30%) | Moderate automation |
| Maximize Clicks | Auto-bid for most clicks within budget | Traffic goals |
| Maximize Conversions | Auto-bid for most conversions | Volume goals |
| Target CPA | Auto-bid targeting specific cost per conversion | Efficiency goals |
| Target ROAS | Auto-bid targeting specific return on ad spend | Revenue goals |
| Target Impression Share | Auto-bid for ad position | Visibility goals |

### Bid Adjustments
| Dimension | Range |
|-----------|-------|
| Device | -100% to +900% |
| Location | -90% to +900% |
| Ad Schedule | -90% to +900% |
| Age | -90% to +900% |
| Gender | -90% to +900% |
| Audience (LinkedIn, etc.) | -90% to +900% |
| Network (Search Partners) | -100% to +900% |

## Google Ads Import

### What Imports
- Campaign structure, settings, budgets
- Ad groups, keywords, negative keywords
- Responsive Search Ads, Dynamic Search Ads
- Sitelinks, callouts, structured snippets
- Audiences and bid adjustments
- Shopping campaigns (requires separate Merchant Center)

### What Doesn't Import (or Needs Adjustment)
- Performance Max (limited import support)
- Display campaigns (different network)
- Discovery/Demand Gen campaigns
- App campaigns
- Some automated bid strategies may reset
- Merchant Center feed (must set up separately)

### Post-Import Optimization
1. Review bid strategies — may need to reset learning period
2. Check all extensions imported correctly
3. Add LinkedIn Profile Targeting (Microsoft-exclusive)
4. Review search partner settings
5. Adjust budgets — Microsoft typically needs lower budgets for similar impression share
6. Check negative keyword lists transferred
7. Set up UET conversion tracking (separate from Google Tag)

## API Reference (Bing Ads API)

### Base URL
```
https://bingads.microsoft.com/CampaignManagement/v13/
```

### Authentication
- OAuth 2.0 with Microsoft Account
- Developer Token required
- Client ID and Client Secret from Azure AD app

### Key Service Operations

#### Campaign Management
```
AddCampaigns, UpdateCampaigns, DeleteCampaigns, GetCampaignsByAccountId
AddAdGroups, UpdateAdGroups, GetAdGroupsByIds
AddKeywords, UpdateKeywords, GetKeywordsByAdGroupId
AddAds, UpdateAds, GetAdsByAdGroupId
```

#### Reporting
```
SubmitGenerateReport — Async report generation
PollGenerateReport — Check report status
Available reports: KeywordPerformance, SearchQuery, AudiencePerformance, ShareOfVoice
```

#### Bulk Operations
```
DownloadCampaignsByAccountIds — Full account download
GetBulkUploadUrl — Upload changes in bulk
```

### Reporting Dimensions & Metrics
| Dimension | Description |
|-----------|-------------|
| TimePeriod | Date aggregation (Day, Week, Month) |
| CampaignName | Campaign level |
| AdGroupName | Ad group level |
| Keyword | Keyword level |
| DeviceType | Computer, Smartphone, Tablet |
| Network | Bing and Yahoo, Syndicated |

| Metric | Description |
|--------|-------------|
| Impressions | Times ad shown |
| Clicks | Times ad clicked |
| Spend | Total cost |
| Conversions | Conversion count |
| Revenue | Conversion value |
| QualityScore | 1-10 score |
| ImpressionSharePercent | % of available impressions won |

## Microsoft Clarity Integration

Microsoft Clarity (free analytics) can be linked to Microsoft Ads:
- Session recordings for ad landing pages
- Heatmaps showing click and scroll behavior
- Rage clicks and dead clicks identification
- Smart sessions filtering by campaign/ad group
- No sampling, unlimited traffic, free

### Setup
```html
<script type="text/javascript">
(function(c,l,a,r,i,t,y){
  c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
  t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
  y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
})(window,document,"clarity","script","YOUR_PROJECT_ID");
</script>
```

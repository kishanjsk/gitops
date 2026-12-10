# Internal Linking Architecture Plan (`INTERNAL-LINK-PLAN.md`)

**Date:** 2026-12-04  
**Baseline Evidence:** `research/link-graph-2026-12-01.md` (`1,644` internal links across `69` pages on `origin/main`; `141` static-server 404s on SPA app routes; `5` ambiguous anchor texts; `16` overused exact-match anchors).

---

## 1. Hub-and-Spoke Architecture

```
Homepage (/)
 ├── Product Hubs (Overview, Copilot, Actions, Codespaces, Storage, Runners, AI Spend, Budgets, Attribution, Governance)
 │     └── Linked to: Matching Solutions pages + Dashboard Guides (/blog/how-to-read-*) + Demo (/copilot/ or /overview)
 ├── Solutions Hubs (/solutions/ & 6 core commercial solutions)
 │     └── Linked to: Cornerstone Blog Articles + Comparisons + Interactive Calculator + /setup/
 ├── Resources (/blog/, /solutions/, Comparisons, Methodology)
 │     └── Every article links UP to its `guide:` (/solutions/<slug>/) & ACROSS to 2-3 sibling articles
 ├── Documentation (/setup/, Permissions, Dashboard Guides, Integrations, Troubleshooting, FAQ)
 │     └── Linked from Product pages, Solutions limits blocks, and Footer
 └── Trust (/security/, /privacy/, /terms/, /third-party-services/, /trust/attribution-methodology/, /about/)
       └── Linked from Homepage Security band, Pricing, Setup, and Footer
```

---

## 2. Specific Link Fixes Required (`FIX_REQUIRED`)

| Existing URL / Surface | Problem Found (`link-graph-2026-12-01.md` & Code) | Proposed Change | Validation Method |
| --- | --- | --- | --- |
| **Blog articles → App routes** (`/overview`, `/budgets`, `/cost`, `/alerts`, `/developers`, `/security`, `/runners`, `/teams`, `/savings`, `/licenses`, `/storage`, `/codespaces`, `/reports`, `/benchmarking`, `/anthropic`, `/cloud-ai`) | `141` broken links in static `dist/` crawl (`link-graph-2026-12-01.md:83-100`); in IIS production they route to un-prerendered SPA shell with empty `#root`. | Point educational/feature body links to their corresponding prerendered **Dashboard Guide** (`/blog/how-to-read-*/`) or **Product/Solutions** page; keep `/overview` and `/copilot/` strictly for explicit `"Try live demo"` buttons. | Static `dist/` link check shows 0 broken links to unprerendered non-demo routes. |
| **`FOOTER_MAP` (`src/pages/marketing.tsx:313,324`)** | Two different URLs (`/solutions/github-actions-cost-allocation/` and `/solutions/actions-cost-allocation/`) share the exact same anchor `"Actions cost allocation"`. | Differentiate anchor labels or consolidate overlapping pages; enforce unique anchor-to-URL mapping in build check. | Check `FOOTER_MAP` for duplicate labels & `link_graph` ambiguous-anchor count = 0. |
| **Logo / Icon Empty Anchors (`02-GitOps-Frontend.md:45`)** | Link graph flagged empty anchor text on icon/logo links. | Ensure `<a className="brand">` and any icon links carry explicit visible or `sr-only` text / `aria-label`. | Re-run link-graph crawl: empty anchor count = 0. |
| **Overused Exact-Match Anchors (`link-graph-2026-12-01.md:28`)** | `16` pages reuse identical exact-match anchors across body/nav/footer. | Vary contextual in-body anchors naturally (e.g., `"read-only setup guide"`, `"see Copilot AI credits math"`) while keeping nav concise. | Re-run link-graph crawl and review anchor diversity. |
| **Header Nav (`MarketingNav`)** | Only exposes `Guides, Demo, Pricing, Blog, About` (`5` destinations + `2` home anchors). New IA requires `PRODUCT`, `SOLUTIONS`, `RESOURCES`, `DOCUMENTATION`, `TRUST`, `PRICING`. | Implement clean accessible dropdown / mega-nav groups in `MarketingNav` (desktop + mobile drawer) without exceeding mobile tap-target/breakpoint limits (`1040px` rule in `marketing.tsx:240`). | Verify `MarketingNav` desktop + mobile render, keyboard Esc/Tab navigation, and link counts. |
| **`/blog/` index vs 22 Reading Guides** | 22 `how-to-read-*` product docs dilute editorial blog discoverability. | Surface 22 reading guides in `DOCUMENTATION -> Dashboard Guides` and filter `/blog/` tabs cleanly (`Articles` vs `Dashboard Guides`). | Verify all 22 guides have inbound links from Documentation hub & corresponding Product pages. |
| **`FEATURED_POSTS` on `/` (`Landing.tsx:14-22`)** | Currently links 6 Copilot/chargeback posts; none cover Actions, self-hosted runners, or Codespaces/storage. | Balance homepage featured resources across Copilot, Actions/runners, Codespaces/storage, and attribution methodology. | `prerender.mjs` build check verifies all slugs exist. |

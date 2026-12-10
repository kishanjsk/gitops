# FinOpsAid Content Strategy & Information Architecture (`CONTENT-STRATEGY.md`)

**Date:** 2026-12-04  
**Scope:** Homepage repositioning (Section 4), Trust & accuracy fixes (Section 5), New IA mapping without duplicate URLs (Section 6), Commercial page upgrades (Section 7), and Blog/Docs separation.

---

## 1. Homepage Repositioning Blueprint (Section 4)

- **Existing URL:** `/` (`src/pages/Landing.tsx` + `scripts/prerender.mjs`)
- **Problem found:** Current H1 (`"GitHub FinOps & Copilot Cost Management — The GitHub spend no one is metering."`) and lede lead with abstract "Meter Room" phrasing, omit the core buyer problem (GitHub usage vs. billed invoice gap), show unverified claims (`$226K/yr`, `286 runners`, `±10%`, `One in five`, `19 connectors`, `100 days`), and bury/omit visible demo labels on the spend meter.
- **Proposed H1:** `Know What Your Engineering Platforms Really Cost`
- **Proposed Opening:** Exact Section 4 opening copy (refined only where verified facts require — noting Anthropic live collection vs Cloud AI credential-ready status).
- **Required 12-Section Homepage Order:**
  1. **Hero:** Problem, audience (CTOs, Finance, FinOps, Platform/DevOps), outcome, primary CTA (`Try with your org` / `See the demo`).
  2. **Product Demonstration:** Interactive demo CTA + clearly labeled representative dashboard visuals (`Illustrative demo data — not customer results`).
  3. **Actual Billed vs. Modeled Cost Explanation:** Side-by-side comparison showing `billed` facts (GitHub Billing Usage API, Cost Centers) vs. `modeled` estimates (`EST`, "as-of" timestamps, lag transparency).
  4. **Engineering Spend Categories:** Copilot seats & AI credits, GitHub Actions, Codespaces, Storage (Artifacts, Packages, LFS), Self-hosted Runners, and Anthropic (plus Vertex AI/Azure OpenAI/Bedrock credential-ready status).
  5. **Product Capabilities:** SCD2 historical snapshots, Cost Explorer, Team/Repo/Department attribution, Budgets & Forecasts, Savings recommendations with confidence labels, Exports (CSV/Excel/JSON), Governance/2FA.
  6. **How FinOpsAid Works:** Read-only GitHub App → Scheduled sync (interval/nightly) → SCD2 Warehouse → Transparent attribution & reconciliation → Dashboards & exports (no "19 connectors" claim).
  7. **Attribution and Reconciliation Methodology:** Explicit explanation of what GitHub attributes natively vs. what is modeled, plus link to `/trust/attribution-methodology/` (or `/methodology/`).
  8. **Security and Read-Only Integration:** Strictly read-only scopes (remove `Landing.tsx:411` `"unless you scope that decision separately"`), zero source code storage, permission-gated developer views, k-anonymity benchmarking.
  9. **Use Cases by Role:** CTO / VP Engineering, CFO / Finance, FinOps Manager, Platform / DevOps Engineering — linking to persona/solution pages.
  10. **Customer Evidence or Explicitly Labelled Demo Scenarios:** Since no real customer stories are approved (`BRAND.md §10` empty, `DO_NOT_CLAIM`), show explicitly labelled **Demo Scenarios** matching `demoData.ts` (`Product demo data`).
  11. **Guides and Research:** Curated entry points into `/solutions/` and cornerstone `/blog/` articles.
  12. **Pricing and Conversion CTA:** Clear per-org pricing model, 14-day activity-armed trial (`NEEDS_CONFIRMATION` on live tier status), and conversion CTA.
- **Visual Design Constraint:** Preserve the existing `"Meter Room"` (`.mk`) dark instrument aesthetic, typography (`Space Grotesk`, `JetBrains Mono`, `Inter`), and CSS token system — do **not** replace with a generic template.
- **Label:** `FIX_REQUIRED`

---

## 2. Information Architecture Mapping (Section 6 — Zero Duplicate URLs)

Before creating new URLs, every Section 6 navigation item maps cleanly to existing routes where possible, or identifies exact new routes needed where none exist:

| Nav Group | Required Item | Existing Route (Reuse/Consolidate?) | Action & Status |
| --- | --- | --- | --- |
| **PRODUCT** | Product Overview | `/` or `/about/` (`NEEDS_CONFIRMATION`: `/product/` hub vs `/about/`) | `FIX_REQUIRED` — Decide `/product/` hub vs existing `/about/` |
| **PRODUCT** | Copilot Analytics | `/solutions/github-copilot-spend-analytics/` & `/solutions/copilot-seat-optimizer/` (note `/copilot/` is `noindex` live demo) | `FIX_REQUIRED` — Consolidate or create `/product/copilot-analytics/` & 301 overlap |
| **PRODUCT** | GitHub Actions Analytics | `/solutions/actions-cost-allocation/` (overlaps `github-actions-cost-allocation`) | `FIX_REQUIRED` — Repurpose `actions-cost-allocation` or move to `/product/actions-analytics/` with 301 |
| **PRODUCT** | Codespaces Analytics | `/solutions/codespaces-and-storage-waste/` | `FIX_REQUIRED` — Split Codespaces vs Storage or create dedicated Product pages |
| **PRODUCT** | Storage Analytics | `/solutions/codespaces-and-storage-waste/` (and `/blog/why-is-github-storage-on-the-bill/`) | `FIX_REQUIRED` — Dedicated Storage Analytics view or anchor |
| **PRODUCT** | Self-hosted Runner Analytics | None (only `/blog/are-self-hosted-github-runners-cheaper/` + `/blog/how-to-read-the-runners-page/`) | `FIX_REQUIRED` — Create Product page (reuse `solutions` data engine or dedicated route) |
| **PRODUCT** | AI Spend Analytics | `/solutions/ai-token-spend-reconciliation/` & `/solutions/github-ai-coding-cost/` | `FIX_REQUIRED` — Map to AI Spend Analytics (disclose Cloud AI stub state) |
| **PRODUCT** | Budgets and Forecasts | `/solutions/github-spend-forecasting/` | `VERIFIED` — Reuse/link (avoid duplicate URL) |
| **PRODUCT** | Cost Attribution | `/solutions/github-team-chargeback/` | `FIX_REQUIRED` — Distinguish Product Cost Attribution vs Solution Engineering Cost Attribution |
| **PRODUCT** | Governance and Security | None (only `/blog/how-to-read-the-security-page/`) | `FIX_REQUIRED` — Create Governance & Security product overview |
| **SOLUTIONS** | GitHub Copilot Cost Management | `/solutions/github-copilot-cost-management/` | `FIX_REQUIRED` — Upgrade per Section 7.A |
| **SOLUTIONS** | GitHub Actions Cost Allocation | `/solutions/github-actions-cost-allocation/` | `FIX_REQUIRED` — Upgrade per Section 7.B (`NEEDS_CONFIRMATION` on truncated part) |
| **SOLUTIONS** | Engineering Cost Attribution | `/solutions/github-engineering-cost-attribution/` | `VERIFIED` — Existing URL matches |
| **SOLUTIONS** | GitHub FinOps | `/solutions/finops-for-github/` (and `/solutions/github-copilot-finops/`) | `VERIFIED` — Existing URL matches |
| **SOLUTIONS** | AI Spend Management | `/solutions/github-ai-coding-cost/` (or `/solutions/ai-token-spend-for-ai-platform-teams/`) | `VERIFIED` — Reuse existing URL |
| **SOLUTIONS** | Executive Engineering Spend Reporting | `/solutions/github-finops-for-finance-teams/` | `FIX_REQUIRED` — Align title/copy for executive reporting |
| **RESOURCES** | Guides | `/solutions/` | `VERIFIED` — Existing Guides hub |
| **RESOURCES** | Blog | `/blog/` | `FIX_REQUIRED` — Filter out `how-to-read-*` product docs into Documentation |
| **RESOURCES** | Comparisons | `/solutions/best-github-copilot-cost-tools/` + 9 `vs` / `alternative` pages in `solutions-compare.ts` | `FIX_REQUIRED` — Add filtered `/comparisons/` or `#compare` hub link |
| **RESOURCES** | Research and Methodology | None (`solutions.ts` methodology prose scattered) | `FIX_REQUIRED` — Create Research & Methodology view (`DO_NOT_CLAIM` unverified benchmarks) |
| **DOCUMENTATION** | Getting Started | `/setup/` | `FIX_REQUIRED` — Map/link `/setup/` under Documentation |
| **DOCUMENTATION** | Connect GitHub Organization | `/setup/` (Phase A & B) | `VERIFIED` — Reuse `/setup/` |
| **DOCUMENTATION** | Permissions and Security | `/setup/` (`#permissions` section) | `FIX_REQUIRED` — Dedicated docs view or verified section; fix `Contents` scope mismatch |
| **DOCUMENTATION** | Dashboard Guides | 22 `/blog/how-to-read-*/` posts | `FIX_REQUIRED` — Surface all 22 guides under Documentation -> Dashboard Guides |
| **DOCUMENTATION** | Integrations | `/third-party-services/` + GitHub/Anthropic/Cloud AI docs | `FIX_REQUIRED` — Accurate docs (Anthropic live, Cloud AI credential-ready only) |
| **DOCUMENTATION** | Troubleshooting | None publicly (internal `docs/TROUBLESHOOTING.md` + `deriveSetupIssues` rules) | `FIX_REQUIRED` — Add public Troubleshooting doc covering metrics lag, Copilot policy 403, org/repo scope |
| **DOCUMENTATION** | FAQ | Home FAQ + Pricing FAQ + Solution FAQs | `FIX_REQUIRED` — Add consolidated public FAQ view or hub |
| **TRUST** | Security | None dedicated (sections on `/about/`, `/setup/`, `/privacy/`) | `FIX_REQUIRED` — Create dedicated `/security/` page (read-only App, no code stored, RLS, encryption) |
| **TRUST** | Privacy | `/privacy/` | `NEEDS_CONFIRMATION` — Add registered address (`TODO(legal-address)`) |
| **TRUST** | Data Handling | `/third-party-services/` + `/privacy/` | `FIX_REQUIRED` — Expose clear Data Handling / Retention page or section |
| **TRUST** | Attribution Methodology | None dedicated | `FIX_REQUIRED` — Dedicated Trust page detailing billed vs modeled rules (`CLAUDE.md` rules 1–8) |
| **TRUST** | About | `/about/` | `FIX_REQUIRED` — Add Dheerva Technologies details & qualify 100-day claim |
| **TRUST** | Customer Stories | None (`BRAND.md §10` empty) | `DO_NOT_CLAIM` / `NEEDS_CONFIRMATION` — Do NOT publish fabricated stories; either omit from nav until real approved customers exist or explicitly label as Demo Walkthroughs |
| **PRICING** | Pricing | `/pricing/` | `NEEDS_CONFIRMATION` — Confirm live DB pricing vs beta-free copy |

---

## 3. Commercial Page Upgrade Specs (Section 7)

### A. `/solutions/github-copilot-cost-management/` (`FIX_REQUIRED`)
- **Primary Audience:** CTOs, Engineering Directors, Finance teams.
- **Primary Question:** *"How can I manage and optimize GitHub Copilot costs across an organization?"*
- **Required Elements Audit vs Current `solutions.ts:191-250`:**
  - Seat & license management: Present (needs clearer active-vs-inactive breakdown).
  - AI credit consumption & June 2026 billing: Present ($19/1,900 credits, $39/3,900 credits, $0.01/credit, code completions free).
  - Model and usage analysis: Mentioned briefly; expand with concrete model-mix cost multiplier explanation.
  - Actual billed amounts vs usage signals: Present (`SIGNAL_NOT_DOLLAR`).
  - **Missing:** Explicit **Cost per active developer formula** (`(Seat subscription cost + AI credit overage) / Active Copilot developers` — labeled with seat floor and modeled caveats).
  - **Missing:** Cost allocation to teams *where supported* (GitHub cost centers vs FinOpsAid modeled team allocation).
  - **Missing:** Forecasting & budgets section (currently only mentions cadence).
  - **Missing:** Relevant **dashboard screenshots** (`/product/copilot-kpis.png`, `/product/copilot-funnel.png`, `/product/idle-seats.png`, `/product/model-mix.png` — currently `Solutions.tsx` renders no screenshots!).
  - **Missing:** Dedicated **GitHub native reporting limitations** verified against `docs.github.com` (links + exact rolling windows/thresholds).
  - **Missing:** FinOpsAid implementation methodology & dedicated Security/Permissions summary.
  - **CTA:** Add `"Analyze Your GitHub Copilot Spend"` primary CTA.

### B. `/solutions/github-actions-cost-allocation/` (`FIX_REQUIRED` / `NEEDS_CONFIRMATION`)
- **Primary Question:** *"How can I allocate GitHub Actions costs to teams, repositories and workflows?"*
- **Observed Partial Spec:** Includes GitHub Actions usage metrics, workflow and job analysis, and `- Runner...` (**truncated in user prompt**).
- **Current Gap:** Existing page covers cost centers, Insights → Actions Usage Metrics, 4-hop allocation chain, runner per-minute rates, shared/monorepo edge cases, and showback-before-chargeback, but overlaps `/solutions/actions-cost-allocation/` and lacks dashboard screenshots (`/product/spend-by-product.png`, `/product/chargeback.png`, `/product/runner-health.png`).
- **Action:** Wait for complete Section 7.B+ instructions from user before editing.

# Competitor & AI Citation Gaps (`COMPETITOR-CITATION-GAPS.md`)

**Date:** 2026-12-04  
**Sources:** `GitOps-Frontend/docs/2026-11-27-AI-citation-action-plan.md`, `GitOps-Repo/founder/competitors.md`, `GitOps-Frontend/src/content/solutions-compare.ts`, `GitOps-Frontend/src/content/solutions.ts`.

---

## 1. Baseline Citation State (`VERIFIED` from repo docs)

Per `docs/2026-11-27-AI-citation-action-plan.md` (baseline recorded `2026-11-29`):
- `site:finopsaid.com` returned **0 indexed results** in web search.
- Branded search for `"FinOpsAid"` returned **0 results**.
- Tracked buyer queries cited: `docs.github.com`, Microsoft Tech Community, Torii, Datadog, DoiT, Vantage, Zylo, and Langfuse — **FinOpsAid was cited in 0 answers**.
- IndexNow key (`public/98db6c5dd0f4c35222f27bac48ee8747.txt`) and `scripts/indexnow.mjs` were added; initial submission (`68 URLs`, HTTP 200) recorded `2026-11-30` (`docs/01-project-understanding.md:45`).
- Live AI-overview / Perplexity / ChatGPT citation re-checks on the current date (`2026-12-04`): `NEEDS_CONFIRMATION` (requires live browser/search check outside sandbox).

---

## 2. Competitor Landscape & Positioning Gaps (`VERIFIED` from `competitors.md` & `solutions-compare.ts`)

| Competitor / Category | What They Cover (from `competitors.md` / vendor docs) | FinOpsAid Verified Differentiation | Current Website / Citation Gap |
| --- | --- | --- | --- |
| **GitHub Native Billing & `copilot-metrics-viewer`** | Free ($0); cost-center AI credit pools, user/cost-center budgets, 31-day detailed CSV / 1-yr summarized usage reports, `ai_credits_used`. | Long-term SCD2 history past GitHub API rolling windows, modeled team/repo attribution beyond single cost-center-per-resource limits, self-hosted runner modeling, reconciliation of signals vs billed invoice. | Homepage & blog overgeneralize GitHub retention as "100 days" (`FIX_REQUIRED`), and some copy risks implying GitHub exposes no native data. Must clearly contrast exact GitHub API limits vs. FinOpsAid value. |
| **Multi-Cloud FinOps (Vantage, Finout, CloudZero, DoiT)** | Cross-cloud (AWS/GCP/Azure) + GitHub billing integrations. Vantage $30–$200/mo; others enterprise/undisclosed. | Deep GitHub-only workflows: modeled self-hosted runner idle cost, idle Copilot seat detection, Codespaces idle/oversized flags, explicit signal-vs-billed separation. | Comparison pages exist (`solutions-compare.ts`), but there is no top-level `Resources -> Comparisons` or `Solutions` navigation entry to surface them in header nav. |
| **Engineering Intelligence (Jellyfish, LinearB, Swarmia, DX)** | Delivery metrics + AI cost/adoption across tools ($5–$59+/dev/mo). | FinOps-first (not developer performance scoring), priced per org rather than per developer, reconciled to invoice. | `/solutions/jellyfish-alternative-github-costs/` was rewritten `2026-12-04`; LinearB, Swarmia, DX lack dedicated comparison pages (`NEEDS_CONFIRMATION` whether desired). |
| **SaaS Management Platforms (Torii, Zylo)** | License discovery & automated reclamation workflows across SaaS stack. | Read-only GitHub App (zero write risk), deeper CI/Actions/runners/Codespaces/storage & AI-credit reconciliation. | Existing compare pages (`finopsaid-vs-torii`, `finopsaid-vs-zylo`) are solid, but homepage still shows unverified SaaS-style claims (`$226K/yr`, `One in five`) that undermine credibility vs. enterprise tools. |
| **Observability (Datadog GitHub Costs)** | Estimates GitHub costs from usage + list prices alongside APM/infra telemetry. | Read-only GitHub App (no classic PAT), authoritative invoice reconciliation, Codespaces/runner modeling. | Covered in `finopsaid-vs-datadog-github-costs/`, needs internal linking from Product & Solutions hubs. |

---

## 3. Structural AI Citation (GEO/AEO) Gaps Found on FinOpsAid

| Gap | Existing URL(s) | Evidence | Impact on AI Citations | Label |
| --- | --- | --- | --- | --- |
| **Entity Disambiguation & Empty `sameAs`** | Site-wide (`scripts/prerender.mjs:59-76`) | `ORG` JSON-LD has `sameAs` missing/empty (`prerender.mjs:56-58` comment), no legal entity name (`Dheerva Technologies`) in `Organization` schema, Gmail address `info.finopsaid@gmail.com` instead of branded domain email. | Answer engines struggle to verify FinOpsAid as a distinct software entity rather than the generic "FinOps" discipline. | `FIX_REQUIRED` / `NEEDS_CONFIRMATION` |
| **No Named Human Authors / E-E-A-T** | `/blog/*` (`scripts/prerender.mjs:132`, `blog-audit-report.md:80`) | Every post sets `author: FinOpsAid`. `authorNodes()` only emits `Person` schema if a human name is set. | AI engines and Google E-E-A-T favor verifiable domain experts over anonymous corporate bylines. | `NEEDS_CONFIRMATION` |
| **Unverified / Uncited Homepage Stats** | `/` (`Landing.tsx:229-250`) | `"One in five"`, `"$226K"`, `"286 runners"`, `"±10%"` have zero source, date, or methodology. | Destroys trust with technical buyers & AI grounders looking for verifiable primary facts. | `FIX_REQUIRED` |
| **AI Pattern Tells Across Blog** | `/blog/*` (`blog-audit-report.md`) | `1,072` em dashes, `56` identical closing lines, `58/68` formulaic titles, `53.6/100` avg human-feel score. | High risk of Google scaled-content / helpful-content suppression and low citation preference. | `FIX_REQUIRED` |
| **Missing Dedicated Product / Trust / Docs Surfaces** | Header Nav (`marketing.tsx:74-80`) | Header only links `Guides, Demo, Pricing, Blog, About`. No `PRODUCT`, `DOCUMENTATION`, or `TRUST` top-level hubs; 22 product docs sit inside `/blog/`. | Buyers and crawlers cannot easily navigate product capabilities, security posture, or attribution methodology. | `FIX_REQUIRED` |
| **No Original First-Party Study** | Site-wide (`2026-11-27-AI-citation-action-plan.md` #4) | No original anonymized benchmark study exists yet (k-anonymity cohort lacks enough live tenants). | Cannot publish original research yet (`DO_NOT_CLAIM` fabricated study data). | `DO_NOT_CLAIM` / `SKIP` |
| **Zero Published Video Assets** | `/solutions/*` (`solutions.ts:89-94`) | `VideoObject` JSON-LD support is built in `prerender.mjs:790`, but `videos` array is empty across all guides. | Missing YouTube citation surface (note: requires owner recording). | `NEEDS_CONFIRMATION` |

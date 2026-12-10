# FinOpsAid Verified Brand Facts & Claim Audit (`BRAND-FACTS.md`)

**Date:** 2026-12-04  
**Rule:** Never state an unverified fact as true. Every public metric must declare its source category: `Actual customer data` | `Product demo data` | `Company research` | `Estimated/modeled value` | `Marketing illustration`.

---

## 1. Core Brand & Legal Identity

| Fact | Value | Label | Evidence / Source |
| --- | --- | --- | --- |
| **Product Name** | `FinOpsAid` (single word, exact casing) | `VERIFIED` | `GitOps-Frontend/CLAUDE.md:30`, `Legal.tsx:76` |
| **Website** | `https://finopsaid.com/` (apex canonical; `www` 301s to apex) | `VERIFIED` | `public/web.config:61-67`, `scripts/prerender.mjs:25` |
| **Operating Organization** | `Dheerva Technologies` (GitHub App publisher account: `Dheerva`) | `VERIFIED` | `Legal.tsx:76,229`, `docs/github-app/README.md:8` |
| **Registered Postal Address** | Not present anywhere in either repository (`TODO(legal-address)`) | `NEEDS_CONFIRMATION` | `Legal.tsx:15-20` |
| **Governing Law & Jurisdiction** | India / competent courts of India | `VERIFIED` | `Legal.tsx:312` |
| **Contact Email (Live on Site)** | `info.finopsaid@gmail.com` (Note: `docs/github-app/*.md` draft mentions `hello@finopsaid.com`; `inboundForward.ts` exists uncommitted in `GitOps-Repo`) | `NEEDS_CONFIRMATION` | `Legal.tsx:28`, `docs/01-project-understanding.md:38-39` |
| **Primary Product Category** | GitHub FinOps and engineering spend analytics / intelligence | `VERIFIED` | `Landing.tsx`, `About.tsx`, `GitOps-Repo/CLAUDE.md` |
| **Named Human Author / Spokesperson** | None on site (`author: FinOpsAid` everywhere) | `NEEDS_CONFIRMATION` | `blog-audit-report.md:80-83`, `scripts/prerender.mjs:132` |
| **Customer Logos / Testimonials / Case Studies** | None approved or present (`BRAND.md §10` empty) | `DO_NOT_CLAIM` | `BRAND.md:139-143`, `GitOps-Frontend/BRAND.md:79` |

---

## 2. GitHub Integration & Read-Only Verification

| Check Surface | Observed Behaviour | Label | Evidence |
| --- | --- | --- | --- |
| **GitHub App Registrations** | Two Apps owned by `@Dheerva`: `AI-GitOps-Full-Reader-Access` (`4313899`, 5+1 repo read + 9 org read) and `AI-GitOps-Copilot-Reader-Access` (`4314863`, 1 repo read + 7 org read). | `VERIFIED` | `docs/github-app/README.md:15-18`, `*-app-details.md` |
| **GitHub API Calls (`packages/gh/src/`)** | All data connectors use `GET` only. The single `POST` in `packages/gh/src/auth.ts:35` mints short-lived installation access tokens (`POST /app/installations/{id}/access_tokens`). | `VERIFIED` | `grep method: packages/gh/src/`, `GITHUB_APIS_USED.md` |
| **Source Code Storage** | Connectors read metadata, metrics, billing, PR metadata/reviews, and `community/profile` health percentages/file-presence booleans — never file contents or git blobs. | `VERIFIED` | `packages/gh/src/connectors/communityProfile.ts`, `repos.ts`, `pulls.ts` |
| **Setup.tsx Permission Table Discrepancy** | `Setup.tsx:213` lists `Repository: Contents (Community-health files — read-only)`, whereas `ai-gitops-full-reader-access-app-details.md:66-73` lists `Metadata, Actions, Administration, Artifact metadata, Codespaces, Pull requests` (and NO `Contents` permission). | `FIX_REQUIRED` | `Setup.tsx:208-214` vs `ai-gitops-full-reader-access-app-details.md:66-73` |
| **Homepage Read-Only Contradiction** | `Landing.tsx:411` states: *"unless you scope that decision separately"* (leaked from internal dev note `GitOps-Repo/CLAUDE.md:103-104`). Contradicts `About.tsx`, `Setup.tsx`, `Legal.tsx`, and `solutionCopy.ts`. | `FIX_REQUIRED` | `Landing.tsx:411` vs `Legal.tsx:92,239`, `About.tsx:82-85` |

---

## 3. Core Data Categories & Third-Party Provider Verification

| Category / Provider | Genuine Support Status | Label | Evidence |
| --- | --- | --- | --- |
| **Copilot Usage & AI Credits** | Supported (`copilot_seats`, `copilot_billing`, `copilot_org_metrics`, `copilot_user_report`, `copilot_user_teams`, `copilot_repo_metrics`, `ai_credit_usage`, `copilot_user_cost`). | `VERIFIED` | `GITHUB_APIS_USED.md`, `apps/workers/src/index.ts` |
| **GitHub Actions & Self-hosted Runners** | Supported (`actions_runs`, `actions_cache`, `runners`, `hosted_runners`). Self-hosted runner cost is **modeled** from user-entered infra rates. | `VERIFIED` | `GITHUB_APIS_USED.md`, `GitOps-Repo/CLAUDE.md:63-64` |
| **Codespaces & Storage** | Supported (`codespaces`, `billing_usage` storage SKUs). Codespaces billed org-wide; per-Codespace cost is not itemized by GitHub. | `VERIFIED` | `GITHUB_APIS_USED.md:66`, `03-FEATURES.md:69-71` |
| **Repositories, Teams, Cost Centers & Governance** | Supported (`repos`, `teams`, `team_invitations`, `members`, `permissions`, `pulls`, `repo_stats`, `community_profile`, `cost_centers`, `cost_center_usage`, `org_budgets`). | `VERIFIED` | `GITHUB_APIS_USED.md`, `apps/workers/src/index.ts` |
| **Anthropic / Claude** | Live HTTP client (`LiveAnthropicClient`) supported when customer supplies Admin (and optional Enterprise Analytics) API key. | `VERIFIED` | `GitOps-Repo/CLAUDE.md:384-385`, `apps/workers/src/index.ts:68-87` |
| **Google Cloud (Vertex AI), Azure OpenAI, AWS (Bedrock)** | Credentials accepted & stored in Settings; `CLOUD_AI_LIVE_READY` is `false` for all three (`Live*Client` stubs return `[]`). Demo mode only. | `VERIFIED` (must disclose "not collecting live yet") | `packages/gh/src/cloudAi.ts:49-53`, `GitOps-Repo/CLAUDE.md:383-390` |
| **Exports, Forecasts, Snapshots, Benchmarks** | SCD2 versioned warehouse, MoM/YTD run-rate forecasts, CSV/Excel/JSON exports, k-anonymity-gated benchmarking, page-level RBAC (`Users.tsx`). | `VERIFIED` | `03-FEATURES.md`, `GitOps-Repo/CLAUDE.md` |

---

## 4. Audit of Section 5 Public Claims (Every Occurrence Located)

| Claim | Locations Found | Repository Basis / Calculation | Source Category | Verdict & Required Action |
| --- | --- | --- | --- | --- |
| **"One in five Copilot seats..."** (`20%` idle) | `Landing.tsx:229` | Copied from static HTML mockup `GitOps-Repo/marketing/index.html:383`. Not derived from customer data; demo screenshot `idle-seats.png` actually shows `21 / 185 = 11.4%`. | `Marketing illustration` (unverified) | `DO_NOT_CLAIM` / `FIX_REQUIRED`: Remove unqualified "One in five" stat or replace with verifiable product mechanic without invented percentages. |
| **"$226K/yr reclaimable"** | `Landing.tsx:230` | Copied from `GitOps-Repo/marketing/index.html:384`. Absent from `demoData.ts`. Demo screenshot `idle-seats.png` shows `$4,788/yr` and `top-savings.png` shows `$16,907` total savings. | `Marketing illustration` (fabricated/stale) | `DO_NOT_CLAIM` / `FIX_REQUIRED`: Remove `$226K/yr` immediately; label demo numbers strictly as demo data (`Product demo data`). |
| **"286 runners, modeled"** | `Landing.tsx:235` | Copied from `GitOps-Repo/marketing/index.html:389`. Not in `demoData.ts`. | `Marketing illustration` (arbitrary) | `DO_NOT_CLAIM` / `FIX_REQUIRED`: Remove `286 runners` figure or replace with labeled demo scenario matching actual `demoData.ts`. |
| **"±10% signal vs. billed"** | `Landing.tsx:250` | Copied from `GitOps-Repo/marketing/index.html:404`. No calculation in `GitOps-Repo` outputs `±10%`. | `Marketing illustration` (unverified) | `DO_NOT_CLAIM` / `FIX_REQUIRED`: Remove `±10%` claim; explain reconciliation mechanics (lag, pooled allowance, promo credits, credit-free completions) qualitatively. |
| **"19 connectors"** | `Landing.tsx:180,290`, `Pricing.tsx:105`, `Setup.tsx:194`, `docs/github-app/{datadrivenai,magnusminds}` | **Misleading & stale count.** `packages/gh/src/connectors/` contains **29 files** (25 GitHub REST API endpoint collectors + 2 Anthropic + 1 Cloud AI scaffold + `copilotMetricsDay.ts`). These are **API data collectors/modules**, not 19 separate third-party SaaS integrations. (`GitOps-Repo/CLAUDE.md:108` even says "18 connectors"). | Internal engineering module count (outdated) | `FIX_REQUIRED`: Replace "19 connectors" with exact scope: e.g., *"GitHub App data collectors across billing, Copilot, Actions, runners, Codespaces, storage, repos, teams, and permissions, plus Anthropic Admin API"* (and note Cloud AI collectors are credential-ready/in progress). |
| **"GitHub throws away telemetry in 100 days"** | `Landing.tsx:173,464`, `About.tsx:35`, `Pricing.tsx:105`, `prerender.mjs:117,174,239`, `content/blog/*.md` (4 posts) | Overgeneralization. Actual GitHub retention varies by API/report: e.g., Copilot metrics 28-day latest / 1-yr or 100-day reports depending on endpoint, Copilot `last_activity_at` ~90 days, Actions logs 90 days default, Repo Stats ~52 weeks, Billing usage API ~24 months (`solutions.ts:438-439`, `05-CHALLENGES.md:23`). | `Company research` (overgeneralized) | `FIX_REQUIRED`: Distinguish retention per GitHub API/report type and cite official `docs.github.com` pages. |
| **"Read-only by design"** | `Landing.tsx:411`, `solutions-compare.ts:75`, `solutions.ts:1190`, `Setup.tsx`, `About.tsx`, `Legal.tsx` | Verified in `packages/gh/src/` (`GET` only + token mint `POST`) and App manifests — **EXCEPT** `Landing.tsx:411` adds *"— unless you scope that decision separately"*. | `VERIFIED` (except `Landing.tsx:411`) | `FIX_REQUIRED`: Remove *"unless you scope that decision separately"* from `Landing.tsx:411`; reconcile `Setup.tsx:213` `Contents` permission mismatch. |
| **"No source code is stored"** | `Setup.tsx:51,222`, `About.tsx:80-83`, `Legal.tsx:93-94`, `prerender.mjs` | Verified in `packages/gh/src/connectors/` (no `/contents/` or `/git/blobs/` calls; `communityProfile.ts` fetches boolean file presence only). | `VERIFIED` | `VERIFIED`: Keep claim; fix `Setup.tsx:213` listing `Contents` permission if the live GitHub App manifest does not request it (`NEEDS_CONFIRMATION` against GitHub App settings). |

---

## 5. Exact Connector Inventory (from `GitOps-Repo/packages/gh/src/connectors/`) (`VERIFIED`)

29 files in `packages/gh/src/connectors/`:
1. **GitHub Billing & Copilot (11 files):** `billingUsage` (`billing_usage`, `enterprise_billing_usage`), `aiCreditUsage` (`ai_credit_usage`), `copilotSeats` (`copilot_seats`), `copilotBilling` (`copilot_billing`), `copilotUserReport` (`copilot_user_report`), `copilotUserTeams` (`copilot_user_teams`), `copilotOrgMetrics` (`copilot_org_metrics`, `enterprise_copilot_metrics`), `copilotRepoMetrics` (`copilot_repo_metrics`), `copilotUserCost` (`copilot_user_cost`), `costCenters` (`cost_centers`, `cost_center_usage`), `orgBudgets` (`gh_budgets`), `copilotMetricsDay` (shared helper).
2. **GitHub Actions, Runners, Codespaces & Repos (14 files):** `workflowRuns` (`actions_runs`), `actionsCache` (`actions_cache`), `runners` (`runners`), `hostedRunners` (`hosted_runners`), `codespaces` (`codespaces`), `repos` (`repos`), `userRepos` (`repos`), `repoStats` (`repo_stats`, `repo_contributors`), `communityProfile` (`community_profile`), `pulls` (`pulls`), `teams` (`teams`), `teamInvitations` (`team_invitations`), `members` (`members`), `permissions` (`permissions`).
3. **External AI Providers (3 files):** `anthropicCost` (`anthropic_cost`, `anthropic_usage` — LIVE), `anthropicAnalytics` (`anthropic_user_cost`, `anthropic_user_usage` — LIVE for Claude Enterprise), `cloudAi` (`cloud_{vertex,azure,bedrock}_{cost,usage}` — **SCAFFOLD ONLY**, `CLOUD_AI_LIVE_READY = false`).

---

## 6. Pricing & Trial Verification (`NEEDS_CONFIRMATION`)

- **Confirmed in code:** Priced **per connected GitHub organization** (not per seat), monthly & yearly options ("2 months free" yearly), INR (India) and USD (Rest of world), tax-exclusive, **14-day free trial armed on first login after first successful sync**, **Dodo Payments** merchant of record.
- **Conflicting / Unconfirmed state:**
  - `GitOps-Frontend/docs/billing-trial-lifecycle.md:3-9,356-366,402-404` states billing is **dormant / free during beta** (`migrations 0051–0054 unapplied`, INR prices are `TODO(pricing)` placeholders, USD base sheet shows Limited `$10/mo / $100/yr` & Full `$20/mo / $200/yr` unconfirmed).
  - `scripts/prerender.mjs:97` JSON-LD `APP.offers` says `price: "0", description: "Free during beta"`.
  - `Pricing.tsx` renders dynamic `/api/pricing` plans (returns `"No plans are published yet"` if DB table is empty/offline).
- **Action:** `NEEDS_CONFIRMATION` from owner on current live production DB pricing state and whether public pricing copy should state live tiers vs. beta-free + upcoming tier structure.

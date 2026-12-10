# FinOpsAid Website Baseline Report (`SITE-BASELINE.md`)

**Date:** 2026-12-04  
**Subject:** `https://finopsaid.com/` (FinOpsAid, operated by Dheerva Technologies)  
**Scope:** Pre-implementation repository, architecture, inventory, SEO/AEO/GEO, product capability, and accuracy baseline.  
**Status:** `NEEDS_CONFIRMATION` — Baseline audit complete; implementation paused pending missing skill files and truncated prompt continuation (see §8 Blockers).

---

## 1. Repository & Framework Discovery (`VERIFIED`)

The workspace `/mnt/c/Kishan/Project/GitOps` contains two application repositories plus growth-ops project tracking files:

| Item | Verified Reality | Evidence |
| --- | --- | --- |
| **Frontend Repo** | `GitOps-Frontend` (`@finops/gitops`), currently on branch `seo/jellyfish-alternative` with uncommitted changes (`blog-audit-report.md`, `scripts/prerender.mjs`, `src/pages/Landing.tsx`, `src/pages/marketing.tsx`) | `GitOps-Frontend/package.json`, `git status` |
| **Backend Repo** | `GitOps-Repo`, currently on branch `leads/seed-trial-followup-template` with uncommitted edits in `apps/api/src/warehouse.ts`, `founder/`, `marketing/` | `GitOps-Repo/CLAUDE.md`, `git status` |
| **Frontend Stack** | React `^18.3.1`, TypeScript `^5.6.3` (strict), Vite `^5.4.11`, Tailwind CSS `^3.4.15`, Recharts `^2.13.3`, `marked` `^12.0.2`, `@resvg/resvg-js` `^2.6.2`, `@sentry/react` `^10.74.0`, `@microsoft/clarity` `^1.0.2` | `GitOps-Frontend/package.json` |
| **Routing** | Hand-rolled history-based router (`src/navigation.ts`, `src/App.tsx`, `src/nav.ts`). Legacy hash links (`#/…`) migrated via `migrateLegacyHash()`. No `react-router`. | `GitOps-Frontend/src/App.tsx`, `src/nav.ts` |
| **Build & Prerender** | `npm run build` runs 4 steps: `gen-heroes.mjs` → `vite build` → `vite build --ssr src/entry-server.tsx --outDir dist-ssr` → `node scripts/prerender.mjs`. Emits static HTML in `dist/<route>/index.html`, `.md` twins (`index.md`), rasterized PNG blog OG images, `sitemap.xml`, `llms.txt`, and `llms-full.txt`. | `GitOps-Frontend/package.json`, `scripts/prerender.mjs` |
| **Testing & Linting** | **No test runner and no linter** in `GitOps-Frontend`; `npm run typecheck` (`tsc --noEmit`) + `npm run build` link/SERP checks are the gates. Backend `GitOps-Repo` reports unit/integration tests (`packages/db/test/...`). | `GitOps-Frontend/CLAUDE.md:26`, `package.json` |
| **Production Hosting & Deploy** | **IIS on an Azure Windows VM** (blue-green `physicalPath` swap via `.github/workflows/deploy.yml` on self-hosted Windows runner on push to `main`). **Not Vercel**, despite stale `vercel.json`. | `GitOps-Frontend/CLAUDE.md:68-75`, `.github/workflows/deploy.yml`, `public/web.config` |

---

## 2. Content vs. Product Documentation vs. Application Functionality (`VERIFIED`)

Total rows inventoried in `PAGE-INVENTORY.csv`: **139**.

### A. Public Marketing & Trust Pages (Prerendered SSR + Hydration, Indexable)
- `/` (`src/pages/Landing.tsx`) — Homepage ("The Meter Room" `.mk` dark theme)
- `/pricing/` (`src/pages/Pricing.tsx`) — Per-org pricing, Monthly/Yearly toggle, India (INR) / Rest of world (USD) selector, 14-day activity-armed trial copy
- `/about/` (`src/pages/About.tsx`) — Product overview, "usage signal is not a dollar" principle, read-only summary
- `/privacy/`, `/terms/`, `/third-party-services/` (`src/pages/Legal.tsx`) — Legal & sub-processors
- `/solutions/` (`src/pages/Solutions.tsx`) — Guides hub (33 solution/compare/feature/persona pages across 6 groups in `src/content/solutions*.ts`)
- `/blog/` (`src/pages/Blog.tsx`) — Blog index + **45 editorial articles** (`content/blog/*.md`, excluding `how-to-read-*`)

### B. Product Documentation & Onboarding (Currently Mixed Across Marketing/Blog)
- `/setup/` (`src/pages/Setup.tsx`) — Two-phase GitHub App installation + embeds `OnboardWizard` (`src/pages/system.tsx`)
- `/blog/how-to-read-*/` — **22 console documentation guides** (`content/blog/how-to-read-*.md`) explaining each UI screen. Previously `noindex`, flipped to indexable + sitemap (`priority: 0.6`) on `2026-12-01` in `scripts/prerender.mjs:634-637` and grouped in `llms.txt`.
- `/solutions/github-copilot-cost-calculator/` — Interactive Copilot cost estimator widget (`src/pages/CopilotCalculator.tsx`) embedded in a solutions page.

### C. Application Functionality (Authenticated / Demo Console — `SKIP` for marketing edits)
- `/copilot/` — `noindex, follow` prerendered crawler shell (`hydrate: false`) booting `src/pages/Copilot.tsx` in demo mode.
- **29+ in-app routes** (`src/nav.ts`, SPA-rewritten by `public/web.config`):
  - Core/Executive: `/overview`, `/cost`, `/billing`, `/budgets`, `/savings`, `/reports`
  - Resources: `/repos`, `/pull-requests`, `/teams`, `/developers`, `/actions`, `/copilot`, `/anthropic`, `/cloud-ai`, `/licenses`, `/storage`, `/codespaces`, `/runners`
  - Governance & Ops: `/security`, `/benchmarking`, `/alerts`
  - Account/Onboarding: `/install`, `/subscription`, `/users`, `/settings` (owner-only), `/integrations` (hidden stub), `/ask` (unlinked)
  - Platform Admin only: `/sync-activity`, `/leads`, `/accounts` (note: `accounts` is missing from `public/web.config` allowlist)

---

## 3. Current Build & Sitemap Snapshot (`VERIFIED` on `seo/jellyfish-alternative` branch)

- `dist/sitemap.xml` built `2026-12-04`: **109 URLs** (`7` fixed marketing/legal + `1` `/solutions/` + `33` `/solutions/<slug>/` + `1` `/blog/` + `67` `/blog/<slug>/` [45 articles + 22 reading guides]).
- `/copilot/` is `noindex, follow` and excluded from sitemap (bringing total prerendered HTML routes to **110**).
- Note vs. `origin/main`: `inventory/INVENTORY.md` (`2026-12-01`) recorded **69 URLs** on `origin/main` because the 22 reading guides were `noindex` and the `compare`/`feature`/`persona` expansion pages were uncommitted.

---

## 4. Current Product Capabilities Verified in Code (`VERIFIED`)

From `GitOps-Frontend/src/pages/*`, `GitOps-Repo/CLAUDE.md`, `GitOps-Repo/packages/gh/src/`, and `GitOps-Repo/apps/api/src/`:
1. **GitHub Data Ingestion (Read-only GitHub App):**
   - Two registered GitHub Apps (`AI-GitOps-Full-Reader-Access` App ID `4313899`, `AI-GitOps-Copilot-Reader-Access` App ID `4314863`, owned by `Dheerva`).
   - Nightly / interval sync (`75` min recommended interval for interval tenants) into a Postgres SCD2 (`valid_from`/`valid_to`/`is_current`) warehouse on Supabase.
   - Covers Copilot seats, Copilot billing, Copilot org/user/team/repo metrics, AI credits (`ai_credit_usage`), Billing usage (`billing_usage`, enterprise billing usage), Cost centers (`cost_centers`, `cost_center_usage`), Org budgets (`gh_budgets`), GitHub Actions (`actions_runs`, `actions_cache`), Self-hosted & hosted runners (`runners`, `hosted_runners`), Codespaces (`codespaces`), Repositories/stats/community profile (`repos`, `repo_stats`, `repo_contributors`, `community_profile`), Pull requests & reviews (`pulls`), Teams & invitations (`teams`, `team_invitations`), Members & permissions/2FA (`members`, `permissions`).
2. **Anthropic / Claude (`LIVE` when customer supplies Admin/Enterprise key):**
   - `LiveAnthropicClient` calls Anthropic Admin Cost & Usage APIs (and Enterprise Analytics per-member APIs).
3. **Cloud AI (`NOT COLLECTING LIVE YET`):**
   - Vertex AI, Azure OpenAI, Amazon Bedrock accept and store credentials in Settings, but `CLOUD_AI_LIVE_READY` in `packages/gh/src/cloudAi.ts:49-53` is `false` for all three (`Live*Client` stubs return `[]`). Live data displays in demo mode only; UI shows "connected, not collecting yet".
4. **Honesty & Governance Guardrails:**
   - Models per-repo Copilot cost, self-hosted runner cost (from user-entered infra rates), and modeled team/developer splits; surfaces `modeled` / `EST` flags and "as-of" timestamps.
   - Enforces k-anonymity suppression on cross-tenant Benchmarking.
   - Billing via Dodo Payments is implemented in code (`dodo.ts`, `billing.ts`) but dormant (`billing-trial-lifecycle.md`: beta free / migrations `0051`–`0054` unapplied / prices unconfirmed).

---

## 5. Summary of Baseline Critical Findings (`FIX_REQUIRED` / `NEEDS_CONFIRMATION`)

1. **Unverified & Contradictory Homepage Claims (`FIX_REQUIRED`):**
   - `"One in five Copilot seats..."`, `"$226K/yr reclaimable"`, `"286 runners modeled"`, `"±10% signal vs. billed"` come from static mockup `GitOps-Repo/marketing/index.html`, not real customer data or `demoData.ts` (`Landing.tsx` demo screenshots actually show `21 idle seats` / `$4,788/yr`).
   - `"19 connectors"` is inaccurate/unclear: `packages/gh/src/connectors/` has **29 connector files** emitting distinct GitHub REST API data collectors + Anthropic + 3 Cloud AI stubs (not 19 third-party SaaS integrations).
   - `"GitHub throws away telemetry in 100 days"` overgeneralizes across endpoints (e.g., 28-day rolling reports, 90-day Actions logs/seat activity, 1-year metrics, 52-week stats, 24-month billing API).
   - `"Read-only"` contradiction in `Landing.tsx:411`: *"No seat or permission changes, ever — unless you scope that decision separately"* contradicts strict read-only guarantees on `/about/`, `/setup/`, `/privacy/`, `/terms/`, and the GitHub App manifest.
   - `Landing.tsx:187-212` spend meter (`$124,560`, `18.7M`, `$72,430`) has `aria-label="Live spend meter (illustrative)"` only — no visible label telling visitors it is illustrative sample data.
2. **Search & AI Citation Baseline (`VERIFIED` zero visibility):**
   - `docs/2026-11-27-AI-citation-action-plan.md`: as of 2026-11-29, `site:finopsaid.com`, brand searches, and tracked buyer queries returned **0 citations** (0 GA4/GSC/Bing connectors enabled in `growth.json`).
3. **Blog Quality & E-E-A-T Gaps (`FIX_REQUIRED`):**
   - `GitOps-Frontend/blog-audit-report.md` (2026-11-17): avg human-feel score `53.6/100`, `1,072` em dashes, `56` identical closing lines, `author: FinOpsAid` on all posts (no named human author/reviewer).
4. **Legal & Trust Gaps (`NEEDS_CONFIRMATION`):**
   - `Legal.tsx` lacks Dheerva Technologies' registered postal address (`TODO(legal-address)`), uses `info.finopsaid@gmail.com` instead of an `@finopsaid.com` address, and lacks a dedicated `/security/` or `/trust/` or `/methodology/` page.

---

## 6. Blockers Before Website Code Implementation

1. **`NEEDS_CONFIRMATION` — Missing Skill File:** Step 1.2 requires reading the *"Universal AI Citation & Website Growth Skill and its Website Implementation Instructions"*. No file matching that skill exists inside `/mnt/c/Kishan/Project/GitOps` or accessible `~/.gemini` directories (note: `/mnt/c/Kishan/Project/SpaceO/growth-ops-kit` referenced in root `CLAUDE.md` is outside the accessible workspace).
2. **`NEEDS_CONFIRMATION` — Truncated Prompt:** The master prompt terminates mid-bullet under Section `7.B GitHub Actions Cost Allocation` (`- Runner`), omitting the remainder of 7.B and any subsequent sections (e.g., 7.C+, Section 8+).

# Technical SEO, AEO & GEO Audit (`TECHNICAL-AUDIT.md`)

**Date:** 2026-12-04  
**Scope:** `GitOps-Frontend` (`https://finopsaid.com/`) architecture, metadata, schema, sitemaps, robots, redirects, internal links, and rendering.

---

## 1. Architecture & Rendering Verification (`VERIFIED`)

| Component | Current Behavior | Verdict |
| --- | --- | --- |
| **Prerendering & Hydration** | `scripts/prerender.mjs` injects SSR HTML (`src/entry-server.tsx`) into `#root` for all marketing, legal, `/solutions/*`, and `/blog/*` routes, plus `<noscript id="static-fallback">`. Client hydrates via `src/main.tsx`. | `VERIFIED` — Crawlers receive full HTML without JS execution. |
| **Markdown Twins & `llms.txt`** | `scripts/prerender.mjs` generates `index.md` beside every prerendered page, `<link rel="alternate" type="text/markdown">`, `dist/llms.txt`, and `dist/llms-full.txt`. `public/web.config:35-36` maps `.md` to `text/markdown; charset=utf-8`. | `VERIFIED` — Strong GEO foundation. |
| **Robots.txt** | `public/robots.txt` explicitly allows `*`, social bots, and AI bots (`GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `Claude-User`, `Claude-SearchBot`, `PerplexityBot`, `Perplexity-User`, `Google-Extended`, `Applebot-Extended`, `CCBot`) and points to `sitemap.xml` + `llms.txt`. | `VERIFIED` |
| **Canonicalization & HTTPS** | `public/web.config` 301-redirects `www.finopsaid.com` → apex `https://finopsaid.com` in one hop, forces `http` → `https`, and serves real 404s (`/404.html`) for unknown non-SPA URLs. | `VERIFIED` |

---

## 2. Technical Audit Findings & Required Fixes

### Finding T-01: Unverified & Contradictory Claims on Homepage and Core Pages
- **Existing URL:** `/`, `/pricing/`, `/setup/`, `/about/`
- **Problem found:** Homepage states unverified metrics (`One in five Copilot seats`, `$226K/yr reclaimable`, `286 runners modeled`, `±10% signal vs. billed`), outdated `"19 connectors"`, overgeneralized `"100 days"` retention, and contradictory read-only exception (`Landing.tsx:411`: *"unless you scope that decision separately"*). Hero spend meter (`$124,560`, `18.7M`, `$72,430`) lacks visible demo labeling.
- **Evidence:** `Landing.tsx:173,180,187-212,229-250,290,411,464`; `Pricing.tsx:105`; `Setup.tsx:194`; `About.tsx:35`; `GitOps-Repo/marketing/index.html`; `GitOps-Repo/packages/gh/src/connectors/`.
- **Proposed change:** Remove unsupported numeric claims (`$226K`, `286`, `±10%`, `One in five`), replace `"19 connectors"` with accurate collector scope, qualify GitHub API retention per endpoint with links to `docs.github.com`, remove `Landing.tsx:411` write-back caveat, and add visible `"Illustrative demo data"` badge to the hero widget.
- **Business reason:** Eliminates false/misleading claims during technical and financial buyer diligence.
- **SEO/AEO reason:** Prevents AI answer engines from extracting contradicted or hallucinated stats and improves E-E-A-T trustworthiness.
- **Implementation owner:** Frontend Engineering + Product/Growth
- **Validation method:** Grep source and built `dist/` HTML/MD for banned/stale claims; verify `npm run build` and visual check.
- **Label:** `FIX_REQUIRED`

### Finding T-02: `Setup.tsx` Permission Table vs. GitHub App Manifest Discrepancy
- **Existing URL:** `/setup/`
- **Problem found:** `Setup.tsx:213` lists `Repository: Contents — Community-health files (README, LICENSE) — read-only`, whereas `docs/github-app/ai-gitops-full-reader-access-app-details.md:66-73` does NOT list `Contents` permission (only `Metadata`, `Actions`, `Administration`, `Artifact metadata`, `Codespaces`, `Pull requests`), and `communityProfile.ts` calls `/community/profile` (not `/contents/`).
- **Evidence:** `src/pages/Setup.tsx:208-214` vs. `docs/github-app/ai-gitops-full-reader-access-app-details.md:66-73` & `packages/gh/src/connectors/communityProfile.ts:45`.
- **Proposed change:** Reconcile `PERMS` in `Setup.tsx` (and new `/docs/permissions-and-security/` page) against the actual live GitHub App configuration on GitHub.
- **Business reason:** Security/DevOps reviewers verify App scopes on GitHub during install; a mismatch causes install drop-off.
- **SEO/AEO reason:** Accurate technical documentation improves trust citations for security queries.
- **Implementation owner:** Engineering / Owner confirmation of live GitHub App settings
- **Validation method:** Compare live GitHub App manifest in Developer Settings against `Setup.tsx` `PERMS`.
- **Label:** `NEEDS_CONFIRMATION` / `FIX_REQUIRED`

### Finding T-03: Internal Links to Client-Only App Routes Cause Static-Server 404s & Thin Crawler Views
- **Existing URL:** `/`, `/about/`, `/blog/*` linking to `/overview`, `/cost`, `/budgets`, `/alerts`, `/developers`, `/security`, `/runners`, `/teams`, `/savings`, `/licenses`, `/storage`, `/codespaces`, `/reports`, `/benchmarking`, `/anthropic`, `/cloud-ai`
- **Problem found:** `research/link-graph-2026-12-01.md:83-100` reported **141 broken links** on static local preview (`http://localhost:5174`) because app routes rely on IIS `web.config` SPA rewrites. In production IIS, those URLs serve the generic `dist/index.html` fallback shell (with homepage `<title>` and empty `#root`), creating soft-duplicate shells if crawled.
- **Evidence:** `research/link-graph-2026-12-01.md:24,83-100`; `public/web.config:100-107`; `scripts/prerender.mjs:301-341` (only `/copilot/` has a `noindex, follow` prerendered shell).
- **Proposed change:** (a) Where marketing/blog prose links to a capability explanation, point to crawlable `/product/*` or `/solutions/*` or `/docs/*` pages rather than unauthenticated app shells; (b) reserve `/overview` (or `/copilot/`) strictly for explicit `"Demo"` CTAs (`rel="nofollow"` or prerendered `noindex, follow` shells like `/copilot/`). Also check whether `accounts` needs inclusion in `public/web.config` or remains admin-direct.
- **Business reason:** Visitors clicking educational links land on explanatory pages or cleanly labeled interactive demos.
- **SEO/AEO reason:** Eliminates crawl waste and soft-duplicate homepage HTML on app deep links.
- **Implementation owner:** Frontend Engineering + SEO Architect
- **Validation method:** Re-run `npm run build` + link crawler across `dist/` and verify 0 broken links to non-demo routes.
- **Label:** `FIX_REQUIRED`

### Finding T-04: JSON-LD Entity & Offer Alignment (`Organization`, `SoftwareApplication`, `Person`)
- **Existing URL:** All pages (`scripts/prerender.mjs:59-145`, `index.html:85-175`)
- **Problem found:**
  1. `ORG` node names `"FinOpsAid"` without referencing legal operator `"Dheerva Technologies"`, has no `sameAs` links, and uses `info.finopsaid@gmail.com`.
  2. `APP` node (`SoftwareApplication`) hardcodes `offers: { price: "0", description: "Free during beta" }`, which conflicts with `/pricing/` ("First 14 days free" + paid monthly/yearly tiers).
  3. All blog posts emit `author: FinOpsAid` (`Organization`) rather than a named `Person` (`blog-audit-report.md:80`).
- **Evidence:** `scripts/prerender.mjs:59-98,132-138`; `Pricing.tsx:110-116`.
- **Proposed change:** Add `parentOrganization` or `legalName: "Dheerva Technologies"` (once confirmed), populate `sameAs` once official LinkedIn/GitHub URLs are confirmed, align `APP.offers` with confirmed pricing status, and support a named author `Person` node once confirmed.
- **Business reason:** Clear corporate accountability for finance and procurement buyers.
- **SEO/AEO reason:** Stronger Knowledge Graph disambiguation ("FinOpsAid" software vs generic "FinOps").
- **Implementation owner:** SEO Architect + Owner
- **Validation method:** JSON-LD validation in Rich Results Test / schema validator on built `dist/` HTML.
- **Label:** `NEEDS_CONFIRMATION` / `FIX_REQUIRED`

### Finding T-05: Duplicate / Overlapping Solution Slugs (`actions-cost-allocation` vs `github-actions-cost-allocation`)
- **Existing URL:** `/solutions/github-actions-cost-allocation/` and `/solutions/actions-cost-allocation/`
- **Problem found:** Both pages target Actions cost allocation under `solutions.ts` (`actions` group) and `solutions-features.ts` (`feature` group), risking keyword cannibalization. Similarly, `github-team-chargeback` vs `github-engineering-cost-attribution` and `copilot-seat-optimizer` vs `github-copilot-cost-optimization` share close intent.
- **Evidence:** `src/content/solutions.ts:492-569`, `src/content/solutions-features.ts:11-160`, `src/pages/marketing.tsx:313,324`.
- **Proposed change:** Map feature-oriented pages cleanly under `PRODUCT` IA (e.g., `/product/actions-analytics/`, `/product/cost-attribution/`) or consolidate overlapping solution pages with 301 redirects in `public/web.config` (`vercel.json` synced) if routes are merged.
- **Business reason:** Eliminates buyer confusion in footer/nav ("Actions cost allocation" appears twice in `FOOTER_MAP` under two headings!).
- **SEO/AEO reason:** Enforces one canonical URL per buyer query to avoid internal cannibalization.
- **Implementation owner:** Content Strategist + Frontend Engineering
- **Validation method:** Keyword-to-URL map audit + `FOOTER_MAP` link uniqueness check.
- **Label:** `FIX_REQUIRED`

### Finding T-06: Blog / Documentation Separation & Editorial Quality (`blog-audit-report.md`)
- **Existing URL:** `/blog/` and `/blog/how-to-read-*/` (22 docs) + `/blog/*` (45 articles)
- **Problem found:** 22 console reference docs (`how-to-read-*`) live inside `/blog/` (mixed with thought-leadership articles in the blog index). Additionally, `blog-audit-report.md` flagged 1,072 em dashes, 56 identical closing CTAs, 58/68 formulaic titles, and 0 human-feel scores ≥90.
- **Evidence:** `GitOps-Frontend/blog-audit-report.md`, `scripts/prerender.mjs:634-637`, `src/pages/Blog.tsx`.
- **Proposed change:** Surface the 22 `how-to-read-*` guides under `DOCUMENTATION -> Dashboard Guides` (keep existing `/blog/how-to-read-*/` URLs or 301 if moved — prefer keeping/aliasing without breaking links), filter them cleanly from editorial `/blog/` cards, and remediate em dashes/closing CTAs/overgeneralized 100-day claims.
- **Business reason:** Buyers looking for documentation find it immediately under Documentation; blog readers see credible editorial posts.
- **SEO/AEO reason:** Clear content-type separation and higher human-written quality signals.
- **Implementation owner:** Technical Writer + Frontend Engineering
- **Validation method:** Re-run blog quality audit script and `npm run build`.
- **Label:** `FIX_REQUIRED`

### Finding T-07: Anchor Text & Internal Link Hygiene (`link-graph-2026-12-01.md`)
- **Existing URL:** Site-wide (`MarketingNav`, `Landing.tsx`, `Solutions.tsx`, `Blog.tsx`)
- **Problem found:** `research/link-graph-2026-12-01.md:25-28` flagged **5 anchor texts pointing to 2+ distinct pages** (including empty-anchor logo/icon links in `02-GitOps-Frontend.md:45`) and **16 pages overusing exact-match anchors**.
- **Evidence:** `research/link-graph-2026-12-01.md:25-28`, `docs/02-GitOps-Frontend.md:45`.
- **Proposed change:** Ensure logo/brand links include accessible text/`aria-label`, diversify internal anchor text naturally, and enforce one URL per descriptive anchor label (`FOOTER_MAP` currently uses `"Actions cost allocation"` twice for two different URLs!).
- **Business reason:** Clear navigation labels for buyers and screen readers.
- **SEO/AEO reason:** Clean link-equity distribution and accessibility compliance.
- **Implementation owner:** Frontend Engineering
- **Validation method:** Link-graph crawl check (`Anchor words that go to 2+ pages == 0`).
- **Label:** `FIX_REQUIRED`

### Finding T-08: Stale `public/sitemap.xml`, `vercel.json`, and `deploy.yml` Healthcheck / Comments
- **Existing URL:** Infra/build files (`public/sitemap.xml`, `vercel.json`, `.github/workflows/deploy.yml`, `public/web.config`)
- **Problem found:** `public/sitemap.xml` is only used in `vite dev` (overwritten in `dist/` at build time); `vercel.json` is unused in IIS production; `deploy.yml` header comment falsely says "hash router, no web.config", and `docs/02-GitOps-Frontend.md:42-44` notes recent deploy runs reported failing on `HEALTHCHECK_URL` HTTP→HTTPS redirect cert mismatch; `accounts` admin page is absent from `web.config` allowlist.
- **Evidence:** `.github/workflows/deploy.yml:12-14`, `docs/02-GitOps-Frontend.md:42-44`, `public/web.config:101`.
- **Proposed change:** Keep `public/web.config` as the authoritative redirect/rewrite file, update stale comments, and flag `HEALTHCHECK_URL` config check to ops/owner before next deploy.
- **Business reason:** Prevents failed deploy false alarms and missing redirects.
- **SEO/AEO reason:** Ensures redirects (`301`) live in IIS `web.config` rather than unused `vercel.json`.
- **Implementation owner:** DevOps / Frontend Engineering
- **Validation method:** Inspect IIS deploy logs and test 301 redirects on staging/production.
- **Label:** `FIX_REQUIRED` / `NEEDS_CONFIRMATION`

### Finding T-09: Missing Legal Postal Address & Branded Email (`Legal.tsx`)
- **Existing URL:** `/privacy/`, `/terms/`, `/about/`, footer
- **Problem found:** No registered postal address (`TODO(legal-address)`), no social profiles, and public email is `info.finopsaid@gmail.com`.
- **Evidence:** `src/pages/Legal.tsx:15-20,28`, `docs/brand-scan.md:9-13,43-49`.
- **Proposed change:** Request confirmed registered address, branded `@finopsaid.com` email, and official social URLs from owner before publishing updates.
- **Business reason:** Required for enterprise trust, Dodo Payments verification, and GitHub Marketplace compliance.
- **SEO/AEO reason:** Critical E-E-A-T and `Organization` schema completeness signal.
- **Implementation owner:** Owner (Kishan / Dheerva Technologies)
- **Validation method:** Verify presence in `Legal.tsx` and `ORG` JSON-LD.
- **Label:** `NEEDS_CONFIRMATION`

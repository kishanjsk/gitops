# FinOpsAid Website Transformation Implementation Plan (`IMPLEMENTATION-PLAN.md`)

**Date:** 2026-12-04  
**Status:** `NEEDS_CONFIRMATION` — Baseline documentation complete. **Code implementation is paused** until:
1. The **Universal AI Citation & Website Growth Skill + Website Implementation Instructions** are made accessible inside the workspace.
2. The **truncated prompt** (cut off at Section `7.B GitHub Actions Cost Allocation ... - Runner`) is provided in full.
3. Open brand/legal/pricing items below are confirmed by the owner (`Kishan`).

---

## 1. Open Owner Confirmations Required Before Publishing

| ID | Item | Evidence / Gap | Label |
| --- | --- | --- | --- |
| **Q-01** | Registered business address for **Dheerva Technologies** | Missing (`TODO(legal-address)` in `Legal.tsx:15-20`) | `NEEDS_CONFIRMATION` |
| **Q-02** | Contact email: use `@finopsaid.com` (`hello@finopsaid.com` from `docs/github-app/`, `inboundForward.ts`) vs `info.finopsaid@gmail.com`? | Mixed (`Legal.tsx:28` uses Gmail; `docs/github-app/` uses `hello@finopsaid.com`) | `NEEDS_CONFIRMATION` |
| **Q-03** | Live pricing & trial posture: show concrete USD/INR tiers or "Free during beta" + planned tiers? | `billing-trial-lifecycle.md` says beta free & migrations unapplied, while `/pricing/` shows 14-day trial & `prerender.mjs` JSON-LD says `"Free during beta"` | `NEEDS_CONFIRMATION` |
| **Q-04** | Named author/reviewer (`Person`) and official social URLs (`sameAs`: LinkedIn, GitHub) | `blog-audit-report.md:83` notes founder identity undecided; `prerender.mjs:56` notes `sameAs` empty | `NEEDS_CONFIRMATION` |
| **Q-05** | Live GitHub App manifest check for `Repository: Contents` | `Setup.tsx:213` lists `Contents · Read`, while `ai-gitops-full-reader-access-app-details.md:66-73` does not | `NEEDS_CONFIRMATION` |
| **Q-06** | Uncommitted `seo/jellyfish-alternative` branch state | `GitOps-Frontend` currently has uncommitted edits on `Landing.tsx`, `marketing.tsx`, `prerender.mjs`, `blog-audit-report.md` | `NEEDS_CONFIRMATION` |

---

## 2. Prioritized Implementation Recommendations

### P0 — Trust, Accuracy & Homepage Repositioning
- **Existing URL:** `/` (`src/pages/Landing.tsx`, `scripts/prerender.mjs`)
- **Problem found:** Abstract hero copy; unverified claims (`One in five`, `$226K/yr`, `286 runners`, `±10%`, `19 connectors`, unqualified `100 days`); leaked write-back caveat (`Landing.tsx:411`); unlabeled demo spend meter (`Landing.tsx:187-212`).
- **Evidence:** `Landing.tsx:173-250,287-290,411,464`; `GitOps-Repo/marketing/index.html`; `GitOps-Repo/packages/gh/src/`.
- **Proposed change:** Implement Section 4 H1 (`"Know What Your Engineering Platforms Really Cost"`), opening copy, and 12-section narrative order inside the `.mk` design system; remove all unverified claims; replace `"19 connectors"` with exact collector scope; qualify GitHub retention per API with `docs.github.com` links; remove `Landing.tsx:411` caveat; add visible `"Illustrative demo data"` badge to the meter and demo screenshots.
- **Business reason:** Technical and CFO buyers reject dashboards with fabricated savings numbers or contradictory security promises.
- **SEO/AEO reason:** Aligns H1/intro with commercial category intent and gives AI answer engines verified, consistent entity facts.
- **Implementation owner:** Frontend Engineer + Technical Writer
- **Validation method:** Grep built `dist/index.html` and `dist/index.md` for banned claims; visual light/dark & responsive QA; `npm run typecheck && npm run build`.
- **Label:** `FIX_REQUIRED`

### P0 — Pricing, Setup, About & Legal Accuracy Fixes
- **Existing URL:** `/pricing/`, `/setup/`, `/about/`, `/privacy/`, `/terms/`, `/third-party-services/`
- **Problem found:** `Pricing.tsx:105` & `Setup.tsx:194` repeat `"19 connectors"`; `About.tsx:35` & `prerender.mjs` repeat unqualified `100 days`; `Setup.tsx:213` lists `Contents · Read`; `Legal.tsx` missing registered address.
- **Evidence:** `Pricing.tsx:105`, `Setup.tsx:194,213`, `About.tsx:35`, `Legal.tsx:15-20`.
- **Proposed change:** Update connector wording and retention wording consistently across all public pages and `prerender.mjs` `<noscript>` / JSON-LD; reconcile `Setup.tsx` permission table with GitHub App settings; add confirmed legal address & contact email; align `APP.offers` JSON-LD with `/pricing/`.
- **Business reason:** Eliminates legal/security friction during GitHub App approval and checkout.
- **SEO/AEO reason:** Keeps `SoftwareApplication`, `Organization`, and `FAQPage` schema truthful and synchronized with visible text.
- **Implementation owner:** Frontend Engineer + Owner
- **Validation method:** Schema validator + diff check across `src/pages/` and `dist/`.
- **Label:** `FIX_REQUIRED`

### P1 — Website Information Architecture & Header/Footer Navigation (`Section 6`)
- **Existing URL:** Global navigation (`src/pages/marketing.tsx`, `src/App.tsx`, `src/nav.ts`, `src/entry-server.tsx`, `scripts/prerender.mjs`)
- **Problem found:** Top nav lacks `PRODUCT`, `SOLUTIONS`, `RESOURCES`, `DOCUMENTATION`, `TRUST` groupings; `FOOTER_MAP` duplicates `"Actions cost allocation"` across two overlapping URLs; 22 console docs live under `/blog/`.
- **Evidence:** `src/pages/marketing.tsx:74-80,313,324`; `src/content/solutions*.ts`; `content/blog/how-to-read-*.md`.
- **Proposed change:** Implement the 6-group IA (`PRODUCT`, `SOLUTIONS`, `RESOURCES`, `DOCUMENTATION`, `TRUST`, `PRICING`) reusing existing routes first, creating missing Trust/Product/Docs pages (`/security/`, `/trust/attribution-methodology/`, `/product/runners-analytics/`, `/product/governance-security/`, `/docs/troubleshooting/`) as prerendered SSR routes, and surfacing the 22 `how-to-read-*` guides under Documentation without breaking existing `/blog/how-to-read-*/` URLs. Add 301s in `public/web.config` for any consolidated URLs.
- **Business reason:** Lets CTOs, CFOs, FinOps, and DevOps visitors navigate directly to product capabilities, trust proof, and setup docs.
- **SEO/AEO reason:** Establishes clear topical silos and eliminates duplicate/cannibalizing URLs.
- **Implementation owner:** Frontend Engineer + SEO Architect
- **Validation method:** `npm run build` zero dead links; `public/web.config` allowlist/301 verification; link-graph crawl.
- **Label:** `FIX_REQUIRED`

### P1 — Core Commercial Pages Upgrade (`Section 7`)
- **Existing URL:** `/solutions/github-copilot-cost-management/`, `/solutions/github-actions-cost-allocation/` (+ any remaining Section 7.C+ pages once prompt continuation is received)
- **Problem found:** Section 7.A lacks cost-per-active-developer formula block, dashboard screenshots, explicit native GitHub API limits with official doc links, security/permissions block, and `"Analyze Your GitHub Copilot Spend"` CTA. Section 7.B awaits full specification past `- Runner` and overlaps `/solutions/actions-cost-allocation/`.
- **Evidence:** `src/content/solutions.ts:191-250,492-569`, `src/pages/Solutions.tsx` (no screenshot renderer currently).
- **Proposed change:** Extend `Solution` schema in `src/content/solutions.ts` + `Solutions.tsx` + `prerender.mjs` to support verified dashboard screenshots (clearly captioned as demo workspace) and formula/code callouts; upgrade 7.A and 7.B+ once full prompt is confirmed.
- **Business reason:** Increases conversion on primary high-intent commercial pages.
- **SEO/AEO reason:** Deep, verifiable commercial answers with comparison tables, screenshots, and aligned FAQ schema.
- **Implementation owner:** Product Marketer + Technical Writer + Frontend Engineer
- **Validation method:** `npm run build` SERP budget check (50–70 title, 120–170 desc) + screenshot rendering check.
- **Label:** `FIX_REQUIRED` / `NEEDS_CONFIRMATION`

### P2 — Internal Linking, Blog Editorial Cleanup & Entity Schema (`T-03`, `T-04`, `T-06`, `T-07`)
- **Existing URL:** `/blog/*`, `MarketingNav`, `Landing.tsx`
- **Problem found:** 141 static-server 404s on links to un-prerendered app routes; 1,072 em dashes and 56 identical closing CTAs in blog; `author: FinOpsAid`; empty `ORG.sameAs`.
- **Evidence:** `research/link-graph-2026-12-01.md`, `blog-audit-report.md`, `scripts/prerender.mjs:59-76`.
- **Proposed change:** Re-point educational app links to prerendered Docs/Product/Solutions pages; remediate blog AI tells and 100-day statements; add confirmed human author + `sameAs` links to `ORG` JSON-LD.
- **Business reason:** Raises editorial credibility with engineering leadership.
- **SEO/AEO reason:** Eliminates thin/soft-duplicate crawl targets and strengthens E-E-A-T + entity graph.
- **Implementation owner:** Technical Writer + Frontend Engineer
- **Validation method:** Re-run blog audit script + link graph crawl (`0` broken links, `0` ambiguous anchors).
- **Label:** `FIX_REQUIRED`

### P3 — Measurement & Post-Deploy Verification
- **Existing URL:** Site-wide (`Google Search Console`, `Bing Webmaster Tools`, `IndexNow`, `GA4`)
- **Problem found:** No analytics/GSC/Bing connectors enabled (`growth.json`), `HEALTHCHECK_URL` deploy check flagged in `docs/02-GitOps-Frontend.md:42`.
- **Evidence:** `growth.json:53-72`, `docs/02-GitOps-Frontend.md:42-44`.
- **Proposed change:** Keep `MEASUREMENT-LOG.csv` updated at Day 7 / 14 / 28 / 56 post-deploy after owner-approved merge to `main`.
- **Business reason:** Proves organic and AI-citation ROI of the transformation.
- **SEO/AEO reason:** Tracks indexing, impressions, clicks, and answer-engine referrals.
- **Implementation owner:** Growth Strategist + Owner
- **Validation method:** GSC, Bing Webmaster, and `MEASUREMENT-LOG.csv` updates.
- **Label:** `NEEDS_CONFIRMATION`

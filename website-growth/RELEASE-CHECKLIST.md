# Release & Deployment Checklist (`RELEASE-CHECKLIST.md`)

**Deployment Target:** Static files served by IIS on Azure Windows VM via `.github/workflows/deploy.yml` (push to `main` after explicit owner approval).  
**Mandatory Rule:** Never merge to `main` or deploy to production without Kishan's explicit approval.

---

## Phase 1: Pre-Implementation & Content Gates
- [ ] Universal AI Citation & Website Growth Skill + Website Implementation Instructions read and verified (`NEEDS_CONFIRMATION` — blocked on missing file).
- [ ] Full prompt requirements past Section 7.B `- Runner` confirmed (`NEEDS_CONFIRMATION`).
- [ ] Owner confirms open `BRAND-FACTS.md` items: registered postal address (`TODO(legal-address)`), branded email (`@finopsaid.com` vs Gmail), live pricing/trial status (`billing-trial-lifecycle.md` vs `/pricing/`), named author/reviewer for E-E-A-T, and official social URLs (`sameAs`).
- [ ] All Section 5 claims audited: zero occurrences of `$226K`, `286 runners`, `±10%`, `One in five`, outdated `19 connectors`, unqualified `100 days`, or `Landing.tsx:411` write-back caveat.
- [ ] Every demo screenshot / widget visibly labeled as illustrative demo data (`Product demo data`) and every modeled dollar clearly marked as an estimate (`EST` / `modeled`).
- [ ] No fabricated customer logos, testimonials, case studies, or benchmarks (`BRAND.md §10`).

## Phase 2: Code, Build & Technical SEO Gates (`GitOps-Frontend`)
- [ ] `npm run typecheck` exits `0` (`tsc --noEmit`).
- [ ] `npm run build` exits `0` (`gen-heroes.mjs` → `vite build` → `vite build --ssr` → `scripts/prerender.mjs`).
- [ ] Zero `prerender.mjs` SERP length warnings: all page `<title>` tags within `50–70` chars and `<meta name="description">` within `120–170` chars.
- [ ] `dist/sitemap.xml` contains all intended indexable routes (`200`), zero `noindex` URLs (`/copilot/` excluded), and accurate `<lastmod>` dates (only bumped on genuine content revisions).
- [ ] `dist/llms.txt`, `dist/llms-full.txt`, and `<route>/index.md` Markdown twins regenerate cleanly and match visible HTML copy.
- [ ] `JSON-LD` (`Organization`, `WebSite`, `SoftwareApplication`, `WebPage`/`AboutPage`, `FAQPage`, `BreadcrumbList`, `BlogPosting`) matches visible copy character-for-character on FAQ pages.
- [ ] Any consolidated or moved URLs have `301` permanent redirects in **`public/web.config`** (authoritative in IIS production) and synced in `vercel.json`.
- [ ] New prerendered marketing/product/docs/trust routes are **NOT** added to the `public/web.config` `"SPA app routes"` allowlist (so unknown slugs return real `404`, not soft-200).
- [ ] Local preview test on built `dist/` confirms: zero console/hydration mismatches, zero broken internal links, both dark `.mk` marketing pages and light/dark app shell views legible, mobile menu accessible.

## Phase 3: Post-Approval Release & Indexing
- [ ] Owner (`Kishan`) reviews staging/preview URL and explicitly approves merge to `main`.
- [ ] Merge PR to `main` → monitor `.github/workflows/deploy.yml` (`build-and-deploy` + IIS blue-green swap + `HEALTHCHECK_URL` + `Ping IndexNow`).
- [ ] Verify live production URLs: apex canonical (`www` → apex 301, `http` → `https` 301), `.md` twins return `200` with `text/markdown; charset=utf-8`, `/404.html` returns `404`.
- [ ] Submit updated `sitemap.xml` in Google Search Console & Bing Webmaster Tools; request indexing for core updated URLs (`/`, `/solutions/github-copilot-cost-management/`, `/solutions/github-actions-cost-allocation/`, new Product/Trust/Docs hubs).
- [ ] Record launch metrics in `website-growth/MEASUREMENT-LOG.csv` and schedule Day 7 / 14 / 28 / 56 follow-ups.

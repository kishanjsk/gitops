# 02 · Site repo — GitOps-Frontend (finopsaid.com)

Studied 2026-12-01. Repo: `GitOps-Frontend` (GitHub `kishanjsk/GitOps-Frontend`, private), local clone
`/mnt/c/Kishan/Project/GitOps/GitOps-Frontend`. Its own agent rules: `GitOps-Frontend/CLAUDE.md` (they win inside the repo).
Backend lives in a separate repo, `GitOps-Repo` (API, sync workers, Postgres warehouse).

## Stack
- React 18 + TypeScript 5 (strict) + Vite 5 + Tailwind 3. Hand-rolled history router (`src/navigation.ts`, `src/App.tsx`,
  page registry `src/nav.ts`). No test runner, no linter: `npm run typecheck` is the gate.
- Build (`npm run build`): client bundle → SSR bundle (`src/entry-server.tsx`) → `scripts/prerender.mjs`, which writes a
  static `dist/<route>/index.html` for every public page, plus `sitemap.xml`, `llms.txt`, `.md` twins of blog posts and
  guides, and the blog hero PNGs. The build enforces title 50–70 / description 120–170 chars and fails on dead blog links.

## Page types → files
| Page type | URL | Source |
| --- | --- | --- |
| Home, pricing, about, setup, legal | `/`, `/pricing/`, `/about/`, `/setup/`, `/privacy/`… | `src/pages/{Landing,Pricing,About,Setup,Legal}.tsx`; head/meta in the `routes` array of `scripts/prerender.mjs` |
| Guides (search-intent pages) | `/solutions/<slug>/` + hub `/solutions/` | **data**, not components: `src/content/solutions.ts` (+ `solutions-*.ts` on the in-progress branch), rendered by `src/pages/Solutions.tsx`; adding one touches no routing (`docs/ADD-A-PAGE.md`) |
| Blog posts | `/blog/<slug>/` | Markdown in `content/blog/*.md` (frontmatter parsed twice: `src/blog/posts.ts` and `scripts/blog-posts.mjs` — keep in sync); SVG heroes in `public/blog-hero/` |
| App (demo + customer console) | `/overview`, `/copilot`, … | `src/pages/*.tsx`, data from `/api/*` (backend repo); `/copilot/` also has a prerendered crawler shell |
| Shared chrome | nav + footer | `src/pages/marketing.tsx` (`MarketingNav`, `MarketingFooter`) |

## Publishing (branch → checks → approval → live)
1. Work on a branch, open a PR to `main` on GitHub.
2. **Approver: Kishan** (setup answer, 2026-11-30). Nothing is merged by an agent.
3. Merge to `main` triggers `.github/workflows/deploy.yml` on a **self-hosted Windows runner on the VM**:
   `npm ci → typecheck → build → copy dist/ to a timestamped release folder → repoint the IIS site root (blue-green)
   → optional health check (HEALTHCHECK_URL) → IndexNow ping (pages changed in 7 days, best-effort) → prune old releases`.
   Rollback = repoint IIS to `PREVIOUS_RELEASE.txt`.
4. IIS serves static files; `public/web.config` holds the URL Rewrite rules (www → apex, http → https, SPA fallback
   allowlist for app routes only, `.md` MIME type). A new app route must be added to `src/nav.ts` **and** the allowlist;
   prerendered pages must stay out of it.
- `VITE_*` values are baked in at build time from the workflow `env:` block; setting them on the VM does nothing.
- No queues or cron jobs on the frontend. The only post-deploy job is the IndexNow ping (key file in `public/`).

## Checks run 2026-12-01
- origin/main (1787168) in a clean worktree: `npm ci`, `npm run build` — OK (8 marketing, 67 blog, 14 guides + hub;
  69 sitemap URLs; all titles/descriptions within budget).
- Served `dist/` locally (static server on :5174) for the kit's inventory and link graph: 69/69 pages 200.

## Open issues seen
- Last deploy run(s) reported failing on GitHub while the site did update — likely the post-swap health check
  (`HEALTHCHECK_URL` on http://localhost is redirected to https and fails the cert). Log not yet read (gh CLI signed in
  as another account). See chat 2026-11-30.
- Link graph: several links with empty anchor text (logo/icon links) — rule 90; filed for page work.

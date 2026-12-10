# SEO audit "Fix checklist" — what was done, row by row (10 Dec 2026)

Source: `finopsaid.com - SEO audit.xlsx`, sheet "Fix checklist" (F001–F105). The workbook was not edited.
Site changes are on branch `seo/audit-h1-titles-meta` of GitOps-Frontend (commits 08a507c, 9aca397). **Not pushed, not live.**

## Analysis first
The 94 "not in Google" rows are four problems, not 94:
- 38 never found by Google, 19 found but not crawled, 35 crawled but not indexed, 2 stale noindex.
- Cause on our side: the static /blog/ page linked to only 6 of 67 posts; 13 posts had no "related" links; indexed pages had ~15 contextual inbound links, never-found pages ~4.5.
- Demand is tiny (19 of 94 pages ever had an impression), so internal links and distinctness matter more than rewriting 94 pages.

## Disposition
| Rows | Fix | Status |
|---|---|---|
| F001–F094 (not in index) | /blog/ now links all 67 posts (grouped by guide); every post has 2–5 related inlinks (min 2, median 2, max 5, was 13 with zero); one H1 per page; titles/descriptions inside budget | Done in code. Google must re-crawl: owner step below |
| F018, F047 (stale noindex) | Pages already build as indexable. Nothing to change | Owner: "Test live URL" in Search Console |
| F095 | `/copilot` → `/copilot/` in the November metrics post | Done |
| F096 (near-duplicate pair) | The two compare pages were 39% shared. Rewrote every shared passage on the Faros page; no identical paragraph is left. Faros `updated` set to 2026-12-10 (real content change) | Done in the working tree of solutions.ts (see note) |
| F097 (bulk "updated" dates) | No change. 32 of 37 posts were simply published that day; the 5 revised posts gained 18–40% prose. Bumping dates without edits would be dishonest | Declined, with evidence |
| F098–F101 (titles, descriptions, H1) | Titles 50–60, descriptions 120–160 enforced by the build; duplicate H1 in the noscript block demoted to H2 | Done |
| F102 | Byline now reads "Published …" and "Updated …" | Done |
| F103, F104 | /blog/ structured data has datePublished (oldest) and dateModified (newest); visible "Last updated" line | Done |
| F105 | Resubmit sitemap, request indexing | **Owner**, after deploy |

## Needs the owner
1. Say yes to push `seo/audit-h1-titles-meta` to main (deploys the site). Nothing here is live until then.
2. After deploy: Search Console → Sitemaps → resubmit `sitemap.xml` (112 URLs). Then "Request indexing" on the highest-value URLs first (about 10 a day is the quota).
3. "Test live URL" on the F018 and F047 pages.
4. growth doctor A5, A8, A14 stay owner-only.
5. Not in the checklist: app routes such as /overview return the home page canonical through the SPA shell. Needs an IIS/app-shell decision.

## Note on src/content/solutions.ts
This file holds both a staged edit of yours (departed-engineer seat content) and the Faros rewrite. I left it uncommitted so your edit is not swept into my commit. Commit it when you are ready.

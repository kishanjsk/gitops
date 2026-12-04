# 01 · Project understanding — FinOpsAid

Written 2026-12-01 from `growth brand-scan` (local preview of origin/main, `docs/brand-scan.md`), the site repo and the
owner's conversations. Sources are named per line; nothing here is a claim the site doesn't make.

## What is sold
- **FinOpsAid**: a FinOps console for GitHub spend. A read-only GitHub App snapshots Copilot seats and AI credits,
  Actions minutes, self-hosted runners, Codespaces and storage nightly into a versioned warehouse, attributes spend to
  teams, forecasts it and reconciles usage signals against billed dollars (home page, /solutions/ guides).
- Also tracks Anthropic token spend; Vertex AI, Azure OpenAI and Amazon Bedrock accept credentials but are not yet
  collecting (GitOps-Repo CLAUDE.md, `CLOUD_AI_LIVE_READY`).
- Core principle, on every page: **a usage signal is not a dollar** — modeled figures are labelled estimates.
- Pricing: per connected GitHub organization (not per seat), monthly or yearly, 14-day free trial that starts when the
  app is in use; INR for India, USD rest of world (/pricing/). Payments via Dodo Payments (merchant of record).

## Who buys (the four buyers tracked in CiteFox)
1. Engineering or platform leader at a 200–2,000-developer software company — idle Copilot seats, renewals.
2. FinOps lead / finance analyst at a mid-market tech company — the GitHub invoice is one unexplained number.
3. DevOps / platform engineer running CI at scale — Actions minutes and runner cost.
4. Head of AI platform / CTO shipping LLM features — AI token spend across providers.

## The one conversion
- **"Try with your org"** → /setup/ (connect a GitHub org, free, read-only). Secondary: the live demo (/overview, labelled
  "Demo" in the nav). Brand scan saw "Demo" on 5 pages and "Try with your org" variants; the owner's rule
  (frontend CLAUDE.md) is that user copy says "Try with your org", never "Install".

## Market
- Primary: United States, English (`growth.json` market). India is a second billing region (INR + GST).

## The site
- https://finopsaid.com — React 18 + Vite SPA, prerendered to static HTML at build (marketing, blog, /solutions/*), served
  by IIS on an Azure Windows VM (details: `docs/02-GitOps-Frontend.md`).
- 69 sitemap URLs on origin/main 2026-12-01: 8 marketing, 15 solutions (hub + 14 guides), 46 blog (+ 22 "how to read"
  guides currently noindex). llms.txt present; llms-full.txt not yet (brand scan).

## What the site does not say (brand-scan gaps)
- No legal company name, postal address, phone, booking link or social profiles on the site.
- The only contact email is **info.finopsaid@gmail.com** (not on the company domain). Inbound mail to @finopsaid.com is
  received by Resend; a forwarder to that Gmail address is built in GitOps-Repo (uncommitted, 2026-12-01).
- Terms and privacy: last updated 2 September 2026; governing law and courts: India.
- The GitHub Apps are owned by the account "Dheerva" (memory: GitHub Marketplace apps).

## Known state, 2026-12-01
- AI-citation baseline: not cited for any tracked buyer query; brand search returns nothing (WORK_LOG §18).
- IndexNow wired into deploy; first full submission done 2026-11-30 (68 URLs, HTTP 200).
- In progress (branch `seo/jellyfish-alternative`, uncommitted): 8 compare, 4 role, 7 feature pages (incl. a Copilot cost
  calculator), honest-limits block, Markdown twins, llms-full.txt, footer site map, reading guides made indexable.

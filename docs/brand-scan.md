# Brand scan: draft lines for BRAND.md

Read from http://localhost:5174 on 2026-12-01 by `growth brand-scan` (6 pages). **A draft, not BRAND.md:** check every line, then paste what is right into BRAND.md section 1a and section 4. Each line shows the page it came from.

## 1a. Company and contact facts

| Field | Wording | Source |
| --- | --- | --- |
| Legal name | not found |  |
| Postal address | not found |  |
| Governing law | India | `/terms` |
| Courts or jurisdiction | India | `/terms` |
| Emails on other domains | `info.finopsaid@gmail.com` (other) | `/terms`, `/privacy`, `/pricing` +5 more |
| Terms page last updated | September 2, 2026 | `/terms` |
| Privacy page last updated | September 2, 2026 | `/privacy` |

## 4. How people buy: rows to add

| Field | Wording | Source |
| --- | --- | --- |
| The one CTA label (the most common on the site) | "Demo" (10 times on 5 pages) | `/`, `/terms`, `/privacy` +2 more |
| The one conversion path (where it points) | https://finopsaid.com/overview | `/`, `/terms`, `/privacy` +2 more |
| Booking link | none found |  |
| Other CTA wordings found on the site | "See the demo" (2 pages); "Talk to us about enterprise" (1 page); "Try with your org — free" (1 page); "Try with your org" (5 pages) | the pages listed in `docs/brand-scan.json` |

## What the site tells AI tools

- llms.txt (`/llms.txt`): title "FinOpsAid"; summary: A FinOps console for GitHub spend. It meters Copilot seats and AI credits, Actions minutes, Codespaces, storage and self-hosted runners, attributes that spend to teams and developers, forecasts it, and reconciles every usage signal against the billed dollars.; 90 links in 4 sections
  - Product: FinOpsAid — GitHub Copilot & Actions Cost Analytics, FinOpsAid Pricing — Per GitHub Org, Not Per Developer, Set up FinOpsAid — Connect your GitHub org (read-only), About FinOpsAid — FinOps for GitHub and Copilot Spend, FinOpsAid Privacy Policy — How We Handle Your GitHub Data, FinOpsAid Terms of Service — Usage & Billing Terms
  - Guides — one page per question about GitHub cost: All guides, GitHub Copilot cost management, GitHub Copilot cost optimization, GitHub Copilot AI credits, GitHub Copilot FinOps, GitHub Actions cost allocation
  - Reading guides — what every number in the console means: How do I read this dashboard? The grammar behind every number in FinOpsAid, Should I be worried about this spike? Reading the Alerts page and the anomaly feed, What is Claude actually costing us? Reading the Anthropic page tab by tab, Are we normal? Reading the Benchmarking page and its percentile bands, How do I set a budget that actually fires? Reading and using the Budgets page, What are we spending on LLMs across three clouds? Reading the Cloud AI Spend page
  - Articles on GitHub cost management: You can finally see what one Copilot code review costs. Measure it before you set the policy., GitHub's AI Scan spends your Copilot allowance first. Your security team holds the button., December's Copilot model swaps aren't all price cuts. Two of them double., Copilot's metrics now flag their own blind spots. Read those before you read the rest., Which cost center is this developer in? GitHub now answers in one call., Copilot Automations can now cap their own AI credits. None of them do by default.
- llms-full.txt: not found.

## Home page words

- Title: FinOpsAid — GitHub Copilot & Actions Cost Analytics
- Description: Track the GitHub spend no one is metering — Copilot seats, AI credits, Actions, Codespaces & storage, attributed to teams, forecast and reconciled against your real bill.
- H1: GitHub FinOps & Copilot Cost Management The GitHub spendno one is metering.

## Not found

- legal company name
- postal address
- email on the company's own domain
- phone number
- booking link (Calendly and the like)
- llms-full.txt
- social profiles

# Steps log

Every owner instruction and every step, dated, newest last. Log each new instruction the moment it is given (flow
stage F), before reporting. `growth owner_messages check` fails on any owner message that is not logged here.

How to read a row: **What the owner said** is their words (quote them); **What was done** is what it meant and what
happened; **Where** names the file, task or commit.

Example of one row (do not copy it as it is): `| I-1 | 2026-11-18 | "Our one button on every page is 'Get a quote'." | Recorded the CTA label in BRAND.md section 4 and in growth.json; the gate checks it (rules 32a, 33). | BRAND.md, growth.json, task T1 |`
Dates are YYYY-MM-DD. Numbers go up by one, with no gaps.
A row that only answers a question (no rule set or changed) says "(no new rule)" in What was done, so page briefs stay current (ev.brief).

| ID | Date | What the owner said | What was done | Where |
| --- | --- | --- | --- | --- |
| I-1 | 2026-12-01 | "Lets implement all" (the Skald-style list: Markdown copies, llms-full.txt, footer site map, honest-limits block, home FAQ, compare/role/feature pages, indexing the reading guides, a calculator, a Skald setup note) | Most of it is built in GitOps-Frontend branch seo/jellyfish-alternative, uncommitted; paused because growth doctor shows setup 8/17 and page work waits for setup (no new rule). | GitOps-Frontend, docs/steps-log.md |
| I-2 | 2026-12-01 | "continue" | Ran growth doctor (through WSL): 8/17 setup steps done, so page work is held until setup is finished (no new rule). | docs/steps-log.md |
| I-3 | 2026-12-01 | "yes start the setup" | Ran onboarding: A1, A3, A7, A7b done and the page tracker mapped to source files (growth.json page_tracker); brand kit learned and corrected from the site's CSS; left for the owner: research browser, brand-kit review, control check, Search Console (no new rule). | docs/01-project-understanding.md, docs/02-GitOps-Frontend.md, growth.json, brand/ |
| I-4 | 2026-12-01 | "DONE" (after being asked to type /chrome) | Checked list_connected_browsers and tabs_context: still no browser connected (extension not connected) (no new rule). | docs/steps-log.md |
| I-5 | 2026-12-01 | "done" (after restarting Chrome and /chrome) | Browser 1 connected and recorded (growth wizard confirm browser). Google Results region read as Current Region; two tries to set United States were refused (Can't update your setting right now) - owner asked to set it by hand (no new rule). | setup-state.json |
| I-6 | 2026-12-01 | "done" (after setting the region by hand) | Reloaded Google's Language and region page in the research browser: Results region still reads Current Region, so it is not recorded yet (no new rule). | setup-state.json |

# Growth Ops for FinOpsAid: instructions for the agent

This project folder holds the facts and the data of one website's growth work. The method is in the Growth Ops Kit
(the book and the tools). The kit is at `/mnt/c/Kishan/Project/SpaceO/growth-ops-kit`. Set its location once: `export GROWTH_KIT=/mnt/c/Kishan/Project/SpaceO/growth-ops-kit` and put
`$GROWTH_KIT` on your PATH so `growth` works from this folder (`growth` is the kit's one command; `setup.sh` also links it
into `~/.local/bin`).

Read, before any work, in this order:
1. The book's `01-flow.md` (the order of work) and `02-owner-rules.md` (the default working rules), in the kit's
   `book/` folder.
2. This folder's own files: `OWNER-RULES.md` (the owner's extra rules), `BRAND.md` (what may be claimed), `SETUP.md`
   (the project's facts), `growth.json` (the config every tool reads).
3. `docs/steps-log.md` (every owner instruction, dated) and `growth tasks list` (where the work is).

Each rule has one home: link to it, never copy it here.

Before you act:
- `growth doctor` must say every step OK before any page work.
- Open the job's playbook (the book's `playbooks/`) and copy every step into the task (`growth tasks step`). No
  shortcuts.
- Before any page code: `growth preflight <path> --type ... --key ...` must say PASS (rule 0a); the gate runs after
  every commit; no URL to the owner before `growth ready` says READY.
- The site repo (`growth.json` `site_repo`) follows its own agent rules. A push to its production branch may be a live
  deploy: never push or merge without the owner's explicit yes in this conversation.
- The keys file named in `growth.json` `keys_file`: never print, copy or commit it.
- Every owner instruction: flow stage F (log it in `docs/steps-log.md` first, put the rule in its one home).
- Write to the owner in simple English, answer first.

<!-- growth-harness:start -->
Before you act (written by `growth wizard`; edit outside these markers):
- The workflow is the rule: every job is a task. Open it with `growth tasks add`, copy the playbook's steps into it, tick each
  step with its proof. Setup itself is task "Project setup".
- Re-read the job's checkpoints at the start of each stage, not only at the start of the job.
- Show progress: the status bar at the bottom of the window follows the open task; say which step you are on, and never go
  silent for long.
- No research step starts until the research browser is connected and Google is set to the target country (`growth doctor` A14).
- Talk to the owner simply and quietly (owner, 24 Nov 2026: "not to create so much updates and noise in chat"): simple English,
  short sentences, the answer first. One short line when a step finishes, not a running commentary. Never paste tool output,
  logs, hook text or file dumps. End with what you need from the owner, or "nothing". One question at a time, with your
  recommendation. Book-keeping (logging owner messages, ticking steps) happens silently and is never reported.
- Every next step or question is explained, never a bare label like "the WordPress copy, when you say go" (owner, 24 Nov 2026:
  "what is that why are we doing"): say what it is, why we do it, what changes and what does not, how long it takes, and then
  ask one clear question the owner can answer with yes or no.
<!-- growth-harness:end -->

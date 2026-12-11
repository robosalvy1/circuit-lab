# AGENTS.md — operating manual for every agent in this repo

You are working on a **Science Olympiad Division B Circuit Lab** prep project. The goal is **1st place at the
Harvard (HUSO) Invitational on Sunday, February 7, 2027.** Everything in this repo exists to make two middle-school
competitors faster and more accurate on a 50-minute written + hands-on event.

## Read first (in this order)

1. [`docs/00-event-brief.md`](docs/00-event-brief.md): target, format, strategy, open questions
2. [`docs/01-rules-2027-circuit-lab-b.md`](docs/01-rules-2027-circuit-lab-b.md): the official rules (the PDF is authoritative)
3. [`docs/03-syllabus.md`](docs/03-syllabus.md): module IDs M0–M10, scope boundaries
4. [`docs/06-agent-workstreams.md`](docs/06-agent-workstreams.md): the backlog. Pick your task here.

Also useful: [`docs/02-rule-changes-2026-to-2027.md`](docs/02-rule-changes-2026-to-2027.md),
[`docs/04-hands-on-guide.md`](docs/04-hands-on-guide.md), [`docs/05-training-plan.md`](docs/05-training-plan.md),
[`resources/README.md`](resources/README.md).

## Hard rules

1. **The 2027 rules are the scope.** Every piece of content maps to a module (M0–M10) and cites its rule
   (`R3.c.v`, `R-II.c.iii`, …). Don't teach or test out-of-scope topics: capacitance, inductance, magnetism,
   transistors, op-amps, Thévenin/Norton, sequential logic, AC circuit theory. They may appear only in a box
   labelled **"Background — not tested."**
2. **Respect the math ceiling (R3.e).** No trig, calculus, matrices or complex numbers. At most 2 simultaneous
   equations. Binary is whole numbers and addition only.
3. **Verify every number.** No numeric answer, worked example or truth table is committed unless it was
   recomputed by a script (`tools/`, or an inline `python3 -I -c '…'`). Record the check next to the answer.
   A wrong key is worse than no key.
4. **Cite sources.** Facts about rules, dates, history or hardware cite a URL, a rule number, or a file in
   `resources/`. If you can't verify something, mark it `⚠️ unverified` instead of guessing.
5. **`resources/` is read-only.** Never edit downloaded files. Put derived text in a `text/` subfolder with a
   header naming its source, and rerun `scripts/resource-manifest.sh` after adding a resource.
6. **Follow the formats.** Notes: [`notes/README.md`](notes/README.md). Questions:
   [`question-bank/README.md`](question-bank/README.md). Hands-on: [`hands-on/README.md`](hands-on/README.md).
   Logs: [`practice-log/README.md`](practice-log/README.md).
7. **Repo visibility is the owner's choice.** The repo may be public or private; the owner decides. Note that
   `resources/` may contain copyrighted tests and rules shared for team study — do not paste copyrighted material
   from `resources/` into other public places.
8. **Don't bypass site protections.** scioly.org blocks bots. Leave it for humans.
9. **Update the board.** When you start or finish a workstream (or a slice of one), update its status in
   `docs/06-agent-workstreams.md` in the same commit.

## Saving work to GitHub (automatic, pre-approved)

Remote: **https://github.com/robosalvy1/circuit-lab** (private). Everything you produce must end up there.

- **Claude Code agents:** a project `Stop` hook (`.claude/settings.json`) runs `scripts/autosave.sh` at the end of
  every turn. It commits all changes and pushes. Git add/commit/push are pre-approved in the project permissions,
  so you never need to ask.
- **Any other agent (Codex, etc.):** run `scripts/autosave.sh <your-agent-name>` when you finish a task, and
  after any large chunk of work.
- **Backstop:** a systemd user timer runs the same script every 10 minutes on this machine
  (`scripts/install-autosave-timer.sh`).
- Prefer **meaningful commits** when you finish a logical unit: `git add <files> && git commit -m "WS-3: add 40
  DIG questions (M8)"`. Autosave catches whatever is left over. Commit-message prefix = workstream ID.
- **Never force-push** (it's denied in settings). If autosave reports a divergence, check `.git/autosave.log` and
  resolve with a normal rebase or merge.
- Default branch is `main`. Agents in a worktree push their own branch, and the coordinating agent or human
  merges it into `main`.
- Files over 45 MB are refused by autosave (GitHub limit). Add them to `.gitignore` and to
  `scripts/fetch-large-resources.sh` instead.

## Environment facts (checked 2026-12-10)

- Linux, bash, **Python 3.14 standard library only**. `pip` and `venv` are unavailable (`ensurepip` missing), so
  don't plan on numpy, sympy, pypdf, etc. Write stdlib code and run it with `python3 -I`.
- PDF text: `scripts/pdf-to-text.sh` (Ghostscript; lossy). The Read tool can render PDF pages directly, so use
  that for diagrams and equations.
- `.pptx` and `.xlsx` are ZIP+XML, readable with `zipfile` and regex. Legacy `.ppt` has no converter here.
- `gh` is authenticated as `robosalvy1` with `repo` scope.

## Repository map

```
AGENTS.md / CLAUDE.md     agent instructions (this file; CLAUDE.md imports it)
README.md                 human overview
docs/                     brief, rules, rule diff, syllabus, hands-on guide, plan, workstreams
resources/                downloaded sources (read-only) + README index + MANIFEST.tsv
notes/                    study notes per module (WS-2)
question-bank/            practice questions per module code (WS-3)
practice-tests/           mock exams we write (WS-4)   [created by WS-4]
hands-on/                 lab procedures and kit list (WS-5)
binder/                   competition binder (WS-6)   [created by WS-6]
tools/                    stdlib Python verification tools + tests (WS-7)   [created by WS-7]
practice-log/             student session logs and score trend
scripts/                  autosave, timer installer, resource fetch/manifest, pdf-to-text
```

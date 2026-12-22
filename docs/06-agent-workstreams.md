# Agent Workstreams — the backlog

This is the **task board for agents**. Each workstream is a self-contained brief: an agent can be handed
"Do WS-3 for module M8" and have everything needed. Read [`AGENTS.md`](../AGENTS.md) first; its conventions are
mandatory.

**Status legend:** ⬜ not started · 🟨 in progress · ✅ done. When you start or finish a workstream (or a slice of
one), update its status line here in the same commit as the work.

## Dependency order

```
WS-7 tools ─┐
WS-1 audit ─┼─► WS-3 question bank ─► WS-4 mocks ─┐
WS-2 notes ─┘                                      ├─► WS-6 binder
WS-5 hands-on labs ────────────────────────────────┘
WS-8 slide extraction ─► feeds WS-2
WS-9 monitoring (weekly, independent)
```

**Run in parallel first:** WS-1, WS-2 (M4, M5, M8), WS-5, WS-7. These have no dependencies on each other.

**Study priorities (2026-12-22):** before writing any study material, read "Study priorities" in
[`05-training-plan.md`](05-training-plan.md). Effort goes where the binder can't help: series/parallel
recognition, Ohm's law/power fluency, hands-on, then logic/binary. History and KVL are lowest priority. Write for
a 13-year-old beginner and always pair explanation with practice and step-by-step answers.

---

## WS-1 · Scope audit of the 2026 practice tests  ⬜

- **Why:** the three official 2026 practice tests were written to the old rules (magnetism, capacitance). We need to
  know exactly which questions are still usable.
- **Inputs:** `resources/practice-tests/2026/*.pdf` (authoritative; use the Read tool's PDF pages),
  `resources/practice-tests/text/*.txt` (lossy text for search), `docs/02-rule-changes-2026-to-2027.md`,
  `docs/03-syllabus.md`.
- **Output:** `docs/analysis/2026-practice-test-scope-audit.md`. One table per test with columns: Q#, points,
  topic summary, module (M0–M10), verdict (`in` / `out` / `partial`), reason (cite the rule), answer-key notes.
  End with per-test totals (in-scope points / total points) and a module histogram of what 2026 tests emphasized.
- **Then:** copy every `in` and `partial`-but-fixable question into the question bank (WS-3 format) with
  `source: 2026 <tournament> Q<n>` and `origin: adapted` or `verbatim`.
- **Done when:** all 3 tests are audited question by question, the numbers add up to each test's stated total,
  and every in-scope question is in the bank.

## WS-2 · Study notes, one file per module  🟨 (2026-12-22: M4, M5, M8 in progress)

- **Why:** these are the canonical explanations students learn from, and they become binder pages.
- **Inputs:** `docs/03-syllabus.md` (the scope and boundary for each module), the official slides
  (`resources/official/training-slides/`; scope labels in `resources/README.md`), reputable free texts
  (OpenStax *College Physics 2e*, *Lessons in Electric Circuits*), and WS-8 output.
- **Output:** `notes/M<n>-<slug>.md` per module, following the template in [`notes/README.md`](../notes/README.md).
- **Standards:** Division B reading level (grades 6–9) without dumbing down. Every formula has units and a worked
  example. Every module ends with "Common mistakes" and "Out of scope (don't study)". Cite rule numbers. No
  content past the module's boundary unless clearly boxed as "Background — not tested."
- **Done when:** all 11 modules (M0–M10) exist, each covers every bullet in its syllabus section, and each has
  ≥ 3 worked examples verified with WS-7 tools.
- **Suggested order:** M4 → M5 → M8 → M7 → M6 → M3 → M2 → M1 → M9 → M0 → M10.

## WS-3 · Question bank  🟨 (2026-12-22: first practice sets for UNI, DCC, DIG, BIN in progress)

- **Why:** practice volume. The new 2027 topics (M7, M8 and the Hertz/Boole part of M1) have almost no existing
  practice material anywhere, so original questions are the edge.
- **Inputs:** syllabus, notes, WS-1 extractions.
- **Output:** `question-bank/<module-code>.md` in the exact format in
  [`question-bank/README.md`](../question-bank/README.md).
- **Targets (minimum):** M4 40 · M5 80 · M8 80 (incl. ≥ 20 binary) · M7 40 · M6 30 · M3 30 · M2 30 · M1 30 ·
  M9 30 · M0 20. Mix of multiple choice, short answer, calculation and diagram questions. Difficulty spread
  ~30% easy / 50% medium / 20% hard.
- **Quality gate:** every numeric answer is recomputed with a WS-7 tool (or an inline `python3 -I -c` check) and
  marked `verified: yes`. Every truth table is generated programmatically. No question may violate the R3.e math
  ceiling.
- **Done when:** targets are met and a reviewer agent spot-checks 10% of each file with no errors found.

## WS-4 · Mock exams  ⬜

- **Why:** competition-format rehearsal with timing.
- **Inputs:** the question bank; the 2026 tests (for format and length calibration); the hands-on guide.
- **Output:** `practice-tests/mock-<n>/` containing `test.md`, `answer-key.md`, `answer-sheet.md`,
  `hands-on-station.md`, and `README.md` (target level, time, point split, module coverage table).
- **Rules:** each mock covers **all 9 written areas** (R3.c guarantees ≥ 1 each), puts 25–40% of the points in
  hands-on, and is doable in 50 minutes by a strong pair. Include 2–3 marked tiebreaker questions. Mocks #1–2 are
  regional level; #3–4 are state level and include M9. Mocks must not reuse questions from each other.
- **Done when:** 4 mocks exist with keys, and each has been "test-solved" by a separate agent who scores it blind
  against the key and reports any ambiguous question.

## WS-5 · Hands-on lab manual  ⬜

- **Inputs:** [`docs/04-hands-on-guide.md`](04-hands-on-guide.md).
- **Output:** `hands-on/task-<n>-<slug>.md` for each of the 8 listed tasks plus `hands-on/variants.md`, and a
  priced `hands-on/kit-list.md` (with links to in-stock items from a mainstream retailer; note prices and date).
- **Each procedure contains:** goal and rule ref, parts, wiring description (and an ASCII or SVG schematic),
  step-by-step method, a blank data table, a worked example with realistic numbers, scoring tips, common faults.
- **Done when:** all 8 procedures exist and each has been dry-run by a human at least once (record the date in the
  file).

## WS-6 · Competition binder  ✅ (v1 built 2026-12-10; v2 plain-words boxes 2026-12-11; v3 study-card design + auto page splitting 2026-12-16, 130 pages; question finder pp. 2–3 (bold trigger words); one sentence per line; scope audit vs 2027 rules (removed 2 not-tested boxes); inline practice-test refs moved to source footers, densest cells split; grouped index, no blank note boxes/quiz; test-day strategy moved to docs/07-test-day-plan.md; human print + lookup test pending)

- **Why:** unlimited notes are allowed (R2.c), so a fast, well-indexed binder is worth points.
- **Inputs:** WS-2 notes, WS-3 hardest questions as worked examples, lookup tables.
- **Output:** `binder/` with `00-index.md`, `01-formula-sheet.md` (1–2 pages: every formula with units),
  quick-reference tables (SI prefixes, resistor color code, E12 values, LED V_f by color, gate truth tables and
  symbols, NAND/NOR conversions, binary 0–255 table, history one-pager, wire/fuse/hazard thresholds), then
  tabbed sections M0–M10. A print-ready export (HTML or PDF) built by a script in `tools/`.
- **Done when:** a human can find any listed fact in under 10 seconds (tested and logged), and v1 is printed by
  2027-01-20.
- **Status (2026-12-10):** v1 = 58 pages in `binder/build/binder.pdf`, built by `tools/binder_build.py` from
  `binder/*.md`. 81 worked examples and every Boolean law are machine-checked (`tools/binder_checks.py`), and all tables
  are generated. Built directly from the syllabus because WS-2/WS-3 didn't exist yet: fold their best material in later.
  **v1.1 (2026-12-10):** resolved all but 3 justified ⚠️ with cited sources; added a second example or common mistake
  plus a ruled notes box to the LAB cards; HUSO event list not yet published (see the brief). Still 58 pages.
  **Remaining (human):** print, tab and assemble per `binder/README.md`, run the 40-item lookup test, and log it in
  `practice-log/`.
- **Spin-off (2026-12-16):** `study/blooket/` = 211-question Blooket drill set built from the binder
  (what to know cold + where to look), generated and number-checked by `study/blooket/build_blooket.py`.

## WS-7 · Verification tools  ⬜

- **Why:** wrong answer keys are worse than none. Every numeric answer must be machine-checked.
- **Constraint:** Python 3.14 **standard library only**. There is no pip or venv on this machine (`ensurepip` is
  missing). Run with `python3 -I`.
- **Output:** `tools/` containing at least:
  - `circuit.py`: series/parallel reduction from a nested expression (e.g. `s(100, p(220, 330))`), divider
    calculations, and a 2-unknown linear solver for KVL/KCL.
  - `logic.py`: truth-table generator from a Boolean expression, expression equivalence checker (proves De Morgan
    rewrites), minterm/SOP extraction.
  - `binary.py`: decimal ↔ binary, binary addition with the carry trace shown.
  - `units.py`: SI prefix formatting and sig-fig rounding.
  - `tests/` with stdlib `unittest` coverage for all of the above.
- **Done when:** `python3 -I -m unittest discover tools/tests` passes, and `tools/README.md` documents each
  command with an example.

## WS-8 · Official slide extraction  ⬜

- **Why:** 15 official slide decks hold vetted content but aren't searchable.
- **How:** `.pptx` files are ZIP+XML, so extract slide text with Python's `zipfile` and a regex on `<a:t>` tags.
  Legacy `.ppt` (decks 01–10) are binary OLE files with no converter installed. Extract readable strings
  best-effort or flag them for a human to export.
- **Output:** `resources/official/training-slides/text/<deck>.md` (slide-numbered text), plus a short "what's
  useful for 2027" summary at the top of each, using the scope labels in `resources/README.md`.
- **Done when:** all 5 `.pptx` decks are extracted, and the `.ppt` decks are extracted or documented as needing
  manual export.

## WS-9 · Rules and tournament monitoring (weekly, recurring)  ⬜

- Re-check <https://www.soinc.org/division_b_events> (Circuit Lab section),
  <https://www.soinc.org/events/rules-corrections>, the [HUSO Div B page](https://harvardundergraduatescienceolympiad.org/divb),
  and [HUSO Scilympiad](https://scilympiad.com/sciolyharvard).
- Append anything new to the clarifications table in `docs/01-rules-2027-circuit-lab-b.md`, and update the open
  questions in `docs/00-event-brief.md`. Log each check (date + "no change" or the change) in
  `docs/monitoring-log.md`.
- scioly.org (wiki and test exchange) blocks automated access. **Do not try to bypass it.** List it for a human to
  browse instead.

---

## Human-only tasks (agents: list these for the user; don't attempt them)

- Confirm the HUSO Div B event list includes Circuit Lab, and the team's registration.
- Buy the practice kit (WS-5 provides the priced list).
- Browse the [scioly.org test exchange](https://scioly.org/tests) and wiki for additional Circuit Lab tests
  (2024–2026 Div B/C) and download them into `resources/practice-tests/<year>/`. Then ask an agent to scope-audit
  them like WS-1.
- Consider buying the official **Circuit Lab Starter Pack 26-27** and the **2027 National Test Packet** from the
  [SO store](https://store.soinc.org) (links in `resources/README.md`).
- Dry-run each hands-on procedure and take the timed mocks.

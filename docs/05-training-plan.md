# Training Plan — 2026-12-10 → HUSO, Sunday 2027-02-07 (59 days)

Weeks run Thursday → Wednesday. Each week has a **student focus** (what the two competitors study and practice)
and **agent deliverables** (what must exist in this repo *before* the students need it). The agent deliverables
reference the workstream IDs in [`06-agent-workstreams.md`](06-agent-workstreams.md).

Principles:
- **New 2027 topics early.** Digital logic, binary and PN junctions are where the field is weakest and where our
  biggest advantage is.
- **Hands-on every week**, starting in week 2. It's 25–50% of the score and can't be crammed.
- **Timed full mocks** from week 5 on, logged in [`practice-log/`](../practice-log/) so we can see the trend.
- **Binder grows continuously.** Freeze v1 in week 6, print the final version in week 8.

| Week | Dates | Student focus | Agent deliverables due by week start |
|---|---|---|---|
| 1 | Thu Dec 10 – Wed Dec 16 | Read the event brief and syllabus. **Diagnostic:** take the in-scope questions of one 2026 test, untimed, and log the score by module. Order the practice kit. M0 units/sig figs, M4 quantities. | Repo set up ✅. **WS-1** scope audit of 2026 tests. **WS-7** verification tools. |
| 2 | Thu Dec 17 – Wed Dec 23 | M5 DC circuits (series, parallel, combination, open/short), M1 history. **Hands-on:** multimeter and breadboard basics; tasks 1, 2, 8. | **WS-2** notes M0, M1, M4, M5. **WS-5** lab procedures for tasks 1, 2, 8. Question bank M4/M5 ≥ 60 Qs. |
| 3 | Thu Dec 24 – Wed Dec 30 *(holidays — lighter)* | **M8 digital logic and binary** (gates, truth tables, Boolean algebra, De Morgan, universal gates). **Hands-on:** gates on the breadboard (task 5). | **WS-2** notes M8. **WS-3** M8 question bank ≥ 60 Qs. **WS-5** procedure for task 5. |
| 4 | Thu Dec 31 – Wed Jan 6 | **M7 PN junctions/diodes/LEDs**, M6 control devices, M3 AC/DC and safety, M2 static and Coulomb. **Hands-on:** tasks 3, 7; diode-test mode. | **WS-2** notes M2, M3, M6, M7. **WS-3** question banks for those modules. **WS-5** procedures for tasks 3, 4, 7. |
| 5 | Thu Jan 7 – Wed Jan 13 | M8 combinational circuits (half and full adders, MUX). **M9 KVL/KCL.** **Mock #1** (regional level, 50 min, full hands-on). | **WS-2** notes M9 and M8 combinational. **WS-4** Mock #1 + key. **WS-5** procedure for task 6 (troubleshooting). |
| 6 | Thu Jan 14 – Wed Jan 20 | Weak-module repair from the mock #1 log. All 8 hands-on stations under time pressure. **Mock #2.** **Binder v1 frozen.** | **WS-4** Mock #2. **WS-6** binder v1 (print-ready). |
| 7 | Thu Jan 21 – Wed Jan 27 | **Mock #3 (state difficulty, includes KVL)**. Speed drills. Binder tab and index refinement. | **WS-4** Mock #3. **WS-6** binder v2 from mock feedback. |
| 8 | Thu Jan 28 – Wed Feb 3 | **Mock #4** (hardest). Final weak spots. **Print, tab and test the binder** (the 10-second-lookup test). | **WS-6** final binder PDF. **WS-9** final rules/clarifications check. |
| Taper | Thu Feb 4 – Sat Feb 6 | Light review of formula sheet and history. Pack: calculators ×2 (fresh batteries), multimeter, pencils, binder. | Packing checklist, last clarifications check. |
| **Comp** | **Sun Feb 7** | **HUSO Division B** | — |

## Study priorities — how to spend limited time (added 2026-12-22)

The binder (130 pages, `binder/build/binder.pdf`) is allowed in the event and covers **facts** well. Study time
goes to the things a binder **can't** do for you. Agents adjusting this plan or writing study material follow
this order:

| Priority | Skill | Why it can't be looked up | Modules |
|---|---|---|---|
| 1 | **Spot series vs parallel** in a schematic and reduce it to R_eq | Almost every calculation depends on it; it's pattern recognition | M5 |
| 2 | **Ohm's law and power cold** (V = IR, P = VI = I²R = V²/R, E = Pt, cost) | Looking these up costs ~30 s each time; 50 minutes runs out | M4 |
| 3 | **Hands-on with real parts** (multimeter V/I/R modes, probe placement, breadboard wiring) | Needs hands, not pages; 25–50% of the score | M10, LAB |
| 4 | **Logic gates, truth tables, binary addition** | Fast, reliable points once practiced; new for 2027 so the field is weak | M8 |
| 5 | **Using the binder fast** (question finder pp. 2–3, index, tabs) | Only practice makes lookups take < 15 s | all |
| 6 | Diodes/LEDs (M7), control devices (M6), AC/DC and safety (M3), static/Coulomb (M2) | Mostly lookup + one or two formulas | M2, M3, M6, M7 |
| Lookup only | History (M1), unit trivia (M0) | Binder answers these in seconds; don't memorize | M0, M1 |
| Last | KVL/KCL (M9) | States/Nationals topic (R3.c.ix); may not appear at an invitational | M9 |

Rules of thumb:
- **Learn by doing problems, not reading.** Every study session ends with questions answered *without* looking,
  then checked.
- **Practice tests are always taken with the binder and timed.** Every slow lookup (> 15 s) gets a sticky tab
  and is logged in `practice-log/` so an agent can fix that binder page.
- Material for students is written for a **13-year-old beginner**: one idea at a time, a worked example before
  every practice set, answers with the steps shown.

### Compressed plan — if a student has only ~1 week

| Days | Focus |
|---|---|
| 1–2 | M4 + M5: Ohm's law, power, series/parallel. Do worked examples by hand, cover the answers, redo them. |
| 3 | M8: gates, truth tables, binary addition. |
| 4 | Hands-on: multimeter + breadboard, following the binder LAB tab. |
| 5–6 | One timed practice test **with the binder**; tab every slow lookup; review misses. |
| 7 | One more timed practice test, then rest. |

Expectation: a solid, respectable score. First place needs the full plan above (fast calculations and a clean
hands-on).

### Status check 2026-12-22 (week 2)

WS-2 notes and WS-3 question banks are behind (week 2 deliverables not yet written); the binder is ahead.
Catch-up order for agents: **notes + practice sets for M4, M5, M8 first** (priorities 1, 2, 4), then a hands-on
practice guide (priority 3), then the remaining modules.

## Weekly rhythm (suggested)

- **2 study sessions** on the week's modules: read notes, then the question bank.
- **1 hands-on session** (60–90 min) on the week's tasks.
- **1 timed set** (20–25 min) of mixed questions from earlier modules, for spaced review.
- Log every timed set or mock in [`practice-log/`](../practice-log/) using the template there.

## Partner roles

- **Partner A, written lead:** owns M1–M5 and M9 speed. Final say on the written test.
- **Partner B, hands-on lead:** owns M6–M8 and M10. Builds circuits while A works the written test.
- **Both** must be able to do every hands-on task alone, in case the format has one shared bench.

The team should agree on roles in week 1 and write them in `practice-log/README.md`.

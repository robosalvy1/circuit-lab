# Blooket study set (built from the binder)

We **have the binder during the test** (R2.c), so this set doesn't make you memorize tables. It drills what the
binder can't do for you in the moment:

1. **Where to look:** which tab answers which kind of question.
2. **Instant-recall ideas:** series vs parallel, meter placement, gate rules, De Morgan, the history hooks.
3. **Traps and sanity checks:** "parallel R_eq must be smaller than the smallest", "mAh is charge, not energy".
4. **Quick mental math:** ratio questions ("V doubles → P ×4"), small binary, common colour codes. Doing these in
   your head beats flipping pages.

Long tables (full colour chart, binary 0–255, R_eq tables, pinout drawings) stay in the binder on purpose.

## Live set

Imported 2026-12-16 into Blooket account **robosalvy** as "Circuit Lab B — HUSO 2027 (binder drill)" (267 questions, **private**):
https://dashboard.blooket.com/set/6b22ee54c886cf345b59a1c9. Blooket's own **CSV Upload** option accepted `circuit-lab-blooket-ALL.csv` as is.
If you change questions, rebuild, then re-upload into that set (or a new one).

## Files

| File | What |
|---|---|
| `circuit-lab-blooket-ALL.csv` | All 211 questions (lookup-only facts removed), in Blooket's spreadsheet-import layout |
| `sets/NN Topic.csv` | The same questions split into 16 topic sets, for drilling weak spots |
| `answer-key.md` | Printable list: question, answer, and **binder location** for each |
| `build_blooket.py` | Source of truth. Edit questions here, then run `python3 -I study/blooket/build_blooket.py` |

Every numeric answer is recomputed by the script (`num()` checks), so the build fails if an answer is wrong.

## Import into Blooket

1. Blooket → **Create** a set → title it (for example "Circuit Lab B — HUSO 2027").
2. Choose **Spreadsheet Import** (Blooket help: https://help.blooket.com/hc/en-us/articles/16002377931543).
3. Open Blooket's template in Google Sheets (**Make a copy**), then **File → Import →** upload one of the CSVs →
   **Replace current sheet**. The first two rows match Blooket's template headers.
4. Download it back as CSV (or paste the rows) and upload in Blooket. Check that the correct answers are marked.

⚠️ unverified: Blooket's exact template headers were taken from its standard import template layout. If the
import complains, paste rows 3+ into Blooket's own copied template instead.

Suggested play: **Gold Quest** or **Tower Defense** with the topic sets during the week, and the ALL set as a
"Classic" race before the tournament. Anything you miss twice, find it in the binder by its listed location.

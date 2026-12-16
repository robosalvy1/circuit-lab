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

**Current:** "Circuit Lab B — HUSO 2027 (must-know)", 211 questions, **private**, Blooket account **robosalvy**:
https://dashboard.blooket.com/set/6b22f1eb644b22d1ec350614 (uploaded 2026-12-16 with Blooket's **CSV Upload**; correct
answers checked against the key after import).

Superseded: the first 267-question version, "Circuit Lab B — HUSO 2027 (binder drill)",
https://dashboard.blooket.com/set/6b22ee54c886cf345b59a1c9. It still has the 56 lookup-only questions.

If you change questions, rebuild, then upload into a fresh set (CSV import adds to a set; it doesn't replace it).

## What got cut and why

56 questions were pure table look-ups (colour-code digits, IC part numbers, battery chemistries, wire colours,
Boolean law table, history dates and nationalities…). Memorizing them is wasted effort because the binder answers
them in seconds. They're now at the bottom of `answer-key.md` as **binder look-up drills**: practice finding each
one in under 10 seconds. To move a question between the two lists, edit `LOOKUP_PREFIXES` in `build_blooket.py`.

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

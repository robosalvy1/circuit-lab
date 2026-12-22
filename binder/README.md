# binder/ — Circuit Lab B competition binder (WS-6)

A tabbed, print-ready binder for the 50-minute event at **HUSO, Sun Feb 7, 2027**. Rule R2.c allows unlimited paper
notes, so this binder is built for one thing: **find any fact in under 10 seconds.**

- **Print this:** [`build/binder.pdf`](build/binder.pdf) (130 Letter pages). Or open [`build/binder.html`](build/binder.html)
  in a browser.
- **v3 design (2026-12-16):** a "study card" look based on dyslexia/ADHD-friendly print guidance: 11.5 pt
  **Atkinson Hyperlegible** (Braille Institute font where 0/O and 1/l/I can't be confused; OFL, in `tools/fonts/`),
  1.5 line spacing, dark-grey text, bold instead of italics, a colour header band per tab, and **three card types that
  always look the same**: yellow bulb = "In plain words" (read first), blue pencil = worked example (answers
  highlighted), orange triangle = trap. The build **splits overfull pages automatically** (a "(cont.)" page; split
  points are measured in Firefox and saved in `build/splits.json`), so text is never shrunk to fit. Index page numbers
  point to where a topic **starts**. The index groups related terms under one bold headword (e.g. **battery** →
  capacity, hazards, runtime) with page numbers right-aligned; LAB cards have no blank note boxes (it's a reference).
  Pages 2–3 are a **question finder** (topic → page). Its page numbers come from `{{p:Page title}}` refs filled in
  at build time, and the build fails if any content page is missing from it. Trigger words are **bold** so
  you can match them to words in the question. Long paragraphs print **one sentence per line**. 130 pages. The test-day plan (roles, time plan, checklists) is not in the binder:
  it is in [`docs/07-test-day-plan.md`](../docs/07-test-day-plan.md), so the binder holds only look-up material.
- **Scope:** 2027 rules only (see [`docs/03-syllabus.md`](../docs/03-syllabus.md)). Out-of-scope topics appear only in
  "Background — not tested" boxes.

## Contents (v3, 130 pages)

| Tab | Pages | Section | Rule |
|---|---|---|---|
| (front, no tab) | 1–3 | Cover (4 ways to find anything, card colours, scope) + **Question finder**: "the question asks about…" → page, covering every page | R2.c, R3.d |
| **INDEX** | 4–13 | A–Z master index, ~740 terms grouped under bold headwords | — |
| **FORM** | 14–17 | Formula sheet (every formula, variables, SI units, when to use) | R3.c.ii–ix |
| **M0** | 18–27 | SI prefixes & conversions, constants & units, sig figs, algebra (2 equations, ratios, directions) | R3.b, R3.e |
| **M1** | 28–33 | History one-pager (7 scientists) + distractors & clue → scientist lookup | R3.c.i |
| **M2** | 34–42 | Charge, triboelectric series, Coulomb's law & field (6 worked examples), static hazards | R3.c.ii |
| **M3** | 43–51 | DC vs AC, RMS/peak, transmission loss, batteries & chemistries, shock thresholds, house wiring | R3.c.iii |
| **M4** | 52–58 | Q, I, V, R, resistivity, power, energy, kWh cost, battery Wh/runtime, ratio questions | R3.c.iv |
| **M5** | 59–72 | Symbol chart, series/parallel, worked combination circuits, R_eq tables, colour code + E12/E24, open/short, meters, Wheatstone | R3.c.v |
| **M6** | 73–79 | Switch types, 3-way/4-way wiring, fuse vs breaker vs GFCI vs AFCI, relays | R3.c.vi |
| **M7** | 80–87 | PN junction, I–V curve, diode types & calculations, LED V_f + resistor table | R3.c.vii |
| **M8** | 88–102 | Gates & truth tables, Boolean laws & De Morgan, NAND/NOR-only, SOP/K-map, adders, MUX/decoder, binary 0–255, binary addition | R3.c.viii, R3.e.iii–iv |
| **M9** | 103–106 | KVL/KCL rules & signs, two-source circuit solved by node and mesh methods | R3.c.ix |
| **M10** | 107–114 | Multimeter how-to, breadboard wiring, 7400-series pinouts (00/02/04/08/32/86) | R-II.b |
| **LAB** | 115–130 | One card per official hands-on task (formula, steps, data table, worked example, traps) | R-II.c.i–viii |

Page numbers are printed in the **boxed number at the top right** of every page. `build/page-map.json` lists them all.

## How it is built

```
binder/*.md  ──►  tools/binder_build.py  ──►  binder/build/binder.html  (+ binder.pdf, page-map.json)
                     │  uses tools/binder_gen.py     (computed tables + SVG diagrams)
                     │  uses tools/binder_checks.py  (recomputes every worked example)
                     └─ writes binder/00-master-index.md (generated — do not edit)
```

```bash
python3 -I tools/binder_build.py          # HTML only (~1 s)
python3 -I tools/binder_build.py --pdf    # HTML + PDF via headless Firefox (~10 s)
python3 -I tools/binder_checks.py         # just the worked-example checks
python3 -I tools/binder_gen.py            # generator self-test
```

Standard library only (Python 3.14). The PDF uses **Firefox + geckodriver** (installed on this machine as snaps)
through WebDriver's print command. Chromium/Chrome are not installed. With no geckodriver, the script prints a note and
you can **open `build/binder.html` in any browser → Print → Letter, margins Default, scale 100 %, "Print
backgrounds" ON → Save as PDF.**

The build **fails** if:
- any `{{check:ID}}` example's recomputed answer string is missing from its page, or a check is missing or unused;
- (with `--pdf`) any page is taller than one Letter sheet (it lists the overfull pages), or the PDF sheet count
  differs from the page count. That keeps every page number in the index correct.

### Verification (what was machine-checked)
- **81 worked examples** (M0–M10, LAB): `tools/binder_checks.py` recomputes each one from its givens (with assertions
  such as KVL/KCL and power balance) and requires the printed answer strings to be on the page.
- **Every Boolean law, De Morgan rewrite and simplification** on the M8 pages is **parsed from its printed text** and
  checked over all input combinations. The same goes for the SOP/K-map example, the word problem, the 16-function lookup
  on LAB 5, and the 7400 pin plan (checked against the pinout data).
- **Generated, never typed:** colour-code table, E12/E24, LED resistor table, R₁‖R₂ grid, identical-resistor networks
  (exact fractions), all truth tables (gates, 3-input, half/full adder with sum = A+B+C asserted, MUX, decoder), every
  NAND/NOR construction (truth-table proven), binary 0–255 table, powers of 2.
- **Not machine-checkable:** facts (history, hazards, battery chemistry, wiring colours, pinouts). Each page cites its
  sources in the footer. Only **3 ⚠️ remain**, each on purpose: the middle of the triboelectric series (M2: published
  lists disagree, so use the test's own list), LED V_f (M7: measure your own LEDs, blanks provided), and your meter's
  specs (M10: fill-in box). All other former ⚠️ items were confirmed against a source (NIOSH, OSHA, NEC, NWS, USB-IF,
  Battery University, TI, Cree/Kingbright, OpenStax, US DOE) and cited, or reworded.

### Editing
- A page starts with `<!-- page: Title | rule: R3.c.v | index: term; term; … -->`. **Every lookup term belongs in
  `index:`**, and the master index rebuilds itself.
- `{{gen:NAME}}` inserts a generated table/diagram (list in `binder_gen.FUNCS`).
- `:::cols2 … :::` makes two columns (also `grid2`, `box`, `warn`, `bg` for "Background — not tested", `ex`).
- New worked example → add `{{check:ID}}` on the page **and** a function `@check("ID")` in `tools/binder_checks.py`
  that recomputes it and returns the answer strings. Then rebuild with `--pdf` and fix any overfull page.

## Printing & assembling the physical binder

1. **Print `build/binder.pdf` single-sided**, Letter, **scale 100 % ("actual size", not "fit")**. Colour is best (thumb
   tabs and header bands are colour-coded). **Black-and-white works too**: every page also shows its tab code in the
   header, and the thumb block on the right edge sits at a **different height for each section**, so the edge of the
   closed binder shows a staircase of dark marks.
2. **3-hole punch**, 1.5-inch D-ring binder.
3. **14 tab dividers** in this order. Write the code on each tab, and use the colour if your tab pack has it:

   | # | Tab label | Colour | Goes before page |
   |---|---|---|---|
   | 1 | INDEX | black/grey | 4 |
   | 2 | FORM | red | 14 |
   | 3 | M0 Math | brown | 18 |
   | 4 | M1 History | pink | 28 |
   | 5 | M2 Static | purple | 34 |
   | 6 | M3 AC/DC | indigo/navy | 43 |
   | 7 | M4 I V R P | blue | 52 |
   | 8 | M5 DC circuits | teal | 59 |
   | 9 | M6 Switches | green | 73 |
   | 10 | M7 Diodes | yellow/gold | 80 |
   | 11 | M8 Logic | orange | 88 |
   | 12 | M9 KVL | red-orange | 103 |
   | 13 | M10 Meters | dark brown | 107 |
   | 14 | LAB | dark green | 115 |

   Stagger the tabs top-to-bottom in this order (same order as the printed thumb marks).
4. **Sheet protectors** for the most-handled pages: **14–17** formula sheet (or keep them loose at the front: R2.c lets you
   take pages out), **4–13** index, **2–3** question finder, **66** colour code, **86** LED table, **88** gates, **100** binary table,
   **113** IC pinouts, **59** symbols, and all **LAB cards 115–130** (they go to the bench).
5. Put pages 1–3 (cover, question finder) in front of the INDEX tab. Put a **pencil pouch** in the rings (pencils, spare
   calculator batteries).
6. **Rebuild and reprint** after any change. Page numbers can shift, and the index is only right for the build it came
   with. Print date target for v1: **by 2027-01-20** (WS-6).

## 10-second lookup test (run before every tournament)

**How:** Partner 1 reads a prompt aloud and starts a stopwatch. Partner 2 starts with the binder **closed** and stops the
clock when their finger is on the answer. Swap halves. Log the results in `practice-log/` (`YYYY-MM-DD-lookup-test.md`,
using the template). **Pass = every item ≤ 10 s.** For any miss, add the words you looked for to that page's `index:` tag
and rebuild.

| # | Prompt | Answer to find | Where |
|---|---|---|---|
| 1 | How many joules in 1 kWh? | 3.6×10⁶ J | M0 prefixes / constants; FORM 1 |
| 2 | What does the prefix µ mean? | 10⁻⁶ (micro) | M0 SI prefixes |
| 3 | How many sig figs in 0.0250 A? | 3 | M0 sig figs |
| 4 | Formula for solving 2 equations in x, y | x = (c₁b₂ − c₂b₁)/(a₁b₂ − a₂b₁) … | FORM 2; M0 algebra |
| 5 | Year of the voltaic pile? | 1800 | M1 history |
| 6 | Who wrote *The Laws of Thought*, and when? | Boole, 1854 | M1 |
| 7 | Who first produced and detected radio waves? | Hertz (1886–89) | M1 |
| 8 | KCL is based on conservation of what? | charge (KVL: energy) | M9 rules |
| 9 | Value of Coulomb's constant k | 8.99×10⁹ N·m²/C² | FORM 2; M0 constants |
| 10 | Glass rubbed with silk: sign of glass? | + (loses electrons) | M2 triboelectric |
| 11 | Charging by induction gives which sign? | opposite to the rod | M2 charging methods |
| 12 | Why is a Van de Graaff shock not deadly? | tiny charge/current | M2 static devices |
| 13 | Peak voltage of a 120 V US outlet | ≈ 170 V | M3 DC vs AC |
| 14 | Current range for "can't let go" | 6–30 mA | M3 hazards |
| 15 | Colour of the hot wire (US) | black (or red) | M3 hazards |
| 16 | Nominal voltage of a Li-ion cell | 3.6–3.7 V | M3 batteries |
| 17 | Which electrode is oxidation? | anode (− terminal of a battery) | M3 batteries |
| 18 | Resistivity of copper | 1.72×10⁻⁸ Ω·m | M4 resistivity |
| 19 | Wire diameter doubles: resistance? | ÷4 | M4 wire table |
| 20 | Cost of 100 W for 24 h at $0.15/kWh | $0.36 | M4 power & energy |
| 21 | V doubled and R halved: power? | ×8 | M4 ratio table |
| 22 | Colour bands for 4.7 kΩ ±5 % | yellow violet red gold | M5 colour code |
| 23 | 220 Ω ‖ 330 Ω | 132 Ω | M5 R_eq tables |
| 24 | All R_eq values from 3 identical resistors | R/3, 2R/3, 3R/2, 3R | M5 R_eq tables |
| 25 | Wires cross **with** a dot means? | connected | M5 symbols |
| 26 | Internal resistance formula | r = (ε − V_t)/I | FORM 1; M5 meters |
| 27 | Where does an ammeter go, and what is its ideal R? | series, 0 Ω | M5 meters; M10 |
| 28 | GFCI trip current | 4–6 mA (~5 mA), ~1/40 s | M6 protection |
| 29 | How many terminals on a DPDT switch? | 6 | M6 switch types |
| 30 | 3-way switch: what do the travelers connect? | the throws of SW1 to the throws of SW2 | M6 3-way; LAB 7 |
| 31 | Forward drop of a Si diode | ≈ 0.7 V | FORM 2; M7 |
| 32 | Dopant that makes p-type silicon | boron (group 13) | M7 PN junction |
| 33 | Resistor for a red LED on 9 V at 20 mA | 350 Ω → use 390 Ω | M7 LED table |
| 34 | Which LED leg is the cathode? | short leg / flat side | M7 LEDs |
| 35 | How many NANDs to build XOR? | 4 | M8 universal gates |
| 36 | De Morgan: (A + B)′ = ? | A′·B′ | FORM 2; M8 laws |
| 37 | Full adder carry-out | A·B + C_in·(A ⊕ B) | M8 adders |
| 38 | Binary for 156 | 1001 1100 | M8 binary table |
| 39 | What is on pin 1 of a 7402? | 1Y (an output!) | M10 IC pinouts |
| 40 | Power at the 20 V⎓3.25 A USB-PD level | 65 W | LAB 4 |

Coverage: M0 (1–4), M1 (5–7), M9 (8), M2 (9–12), M3 (13–17), M4 (18–21), M5 (22–27), M6 (28–30), M7 (31–34),
M8 (35–38), M10 (27, 39), LAB (30, 40). Make a second list with different items for the next run, so the test checks
the binder and not memory.

<!-- page: Circuit Lab B binder | cover: yes | rule: R2.c | index: how to use this binder; card colours, meaning -->

# Circuit Lab — Division B — 2027
**Team binder · HUSO Invitational · Sunday Feb 7, 2027** · Rules allow unlimited paper notes (R2.c).

:::box How to find anything in under 10 seconds
1. **Know the term?** → **INDEX** tab (A–Z). Page numbers in **bold** are where the topic starts.
2. **Need a formula?** → **FORM** tab (red). Every formula, its units, and when to use it.
3. **Know the topic?** → the coloured thumb-tab on the right edge (M0–M10 = the rule's topic list).
4. **At the bench?** → **LAB** tab: one card per official hands-on task.

The page number is the **number in the white circle**, top right of every page.
:::

:::plain How every page works
Every page starts with this **yellow box**. It explains the idea in plain words. **Read it first.**
:::

### Ex · Worked example
Blue boxes are **worked examples**, step by step. The **answer** is highlighted like **this**.

### Trap: common mistakes
Orange boxes are **traps**: the mistakes tests are designed to catch.

<!-- page: Tab map & what is tested | rule: R2.c, R3.d | index: tab map; binder, how to use; scope, what is not tested -->

| Tab | Thumb | What is in it | Rule |
|---|---|---|---|
| **INDEX** | black | A–Z index of every term, formula, table and constant | — |
| **FORM** | red | Formula sheet (2 pages) | R3.c.iv–v, ix |
| **M0** | brown | SI prefixes, constants, units, sig figs, algebra, 2-equation solving, vector directions | R3.b, R3.e |
| **M1** | pink | History one-pager: Ampère, Coulomb, Kirchhoff, Volta, Ohm, Hertz, Boole | R3.c.i |
| **M2** | purple | Charge, triboelectric series, charging methods, Coulomb's law, E-field, static hazards | R3.c.ii |
| **M3** | indigo | DC vs AC, batteries, mains facts, shock thresholds, house wiring, safety | R3.c.iii |
| **M4** | blue | Q, I, V, R, P, energy, resistivity, kWh cost, battery capacity, ratio questions | R3.c.iv |
| **M5** | teal | Schematic symbols, series/parallel, dividers, R_eq tables, colour code, open/short, meters | R3.c.v |
| **M6** | green | Switch types, 3-way/4-way, relays, fuses, breakers, GFCI/AFCI | R3.c.vi |
| **M7** | gold | PN junction, diodes, Zener, LEDs, LED resistor table | R3.c.vii |
| **M8** | orange | Gates, truth tables, Boolean laws, De Morgan, NAND/NOR, SOP, adders, MUX, binary 0–255 | R3.c.viii, R3.e.iii–iv |
| **M9** | red-orange | KVL, KCL, 2-loop and node examples | R3.c.ix |
| **M10** | dark brown | Multimeter, breadboard, 7400-series pinouts | R-II.b |
| **LAB** | dark green | 8 hands-on task cards + data tables | R-II.c |

:::warn Scope (2027 rules R3.d, R3.e)
**NOT tested:** capacitance, inductance, magnetism (incl. field around a wire — clarification 10/28/2026), transistors, op-amps, Thévenin/Norton, sequential logic/flip-flops/clocks, AC circuit theory, frequency analysis, 3-phase, oscilloscopes, trig, calculus, matrices, negative binary. Max **2** simultaneous equations. If a question seems to need these, re-read it — there is a simpler way.
:::

**Conventions in this binder:** 💡 **In plain words** (blue box at the top of each page) = the simple explanation, so read it first. ✔ verified ID = the worked example was recomputed by `tools/binder_checks.py` when the binder was built. ⚠️ = could not be fully verified; trust the measurement or the question's given data over the binder. Sources are listed at the bottom of pages.

<!-- page: Test-day strategy | rule: R2, R3.b, R4 | index: strategy, test-day; partner roles; time plan; answer checklist; units checklist; sig figs checklist; tiebreakers -->

## Before the clock starts
- **HUSO 2027 Div B event list and schedule: not published as of 2026-12-10.** Before the day, look up Circuit Lab's **time block and room** on scilympiad.com/sciolyharvard, and write them here: ______________________
- **Supplies:** 2 Class III calculators (R2.b) with fresh batteries · pencils + eraser · this binder · own basic multimeter (R2.e, ES decides) · watch.
- Put the binder **open to INDEX** between you. Pull out the **FORM** sheets and lay them flat (R2.c allows removing pages).

## Partner roles
| | **Partner A — "Writer"** | **Partner B — "Builder"** |
|---|---|---|
| Owns | Written test, questions in order | Hands-on task(s) first, then helps written |
| Binder | Formula sheet + M0–M9 | LAB cards + M10 (meter, breadboard, ICs) |
| Last 5 min | Re-checks B's hands-on math | Re-checks A's calculations (units, sig figs) |

If there is **only a written test**, split by section: A takes calculations (M4, M5, M9), B takes concepts and logic (M1–M3, M6–M8), then swap to check.

## Time plan (50 min)
| Minute | Do |
|---|---|
| 0–2 | Both skim the **whole** test + hands-on sheet. Mark point values. Ask the ES about breadboard rails (R-II.b). |
| 2–35 | Work in parallel. **Easy points first.** Skip any question taking > 2 min; circle it. |
| 35–45 | Circled questions. Partial credit: write the formula + substitution even if unfinished. |
| 45–50 | Swap and check. **Never leave a blank** — guess on multiple choice. Tiebreak questions (R4.d) often marked: do them carefully. |

## Answer checklist (every answer)
- [ ] **Units** written (metric/SI unless told otherwise — R3.b). mA vs A? kΩ vs Ω?
- [ ] **Sig figs** = fewest sig figs in the data (× ÷). Keep extra digits until the end (M0 tab).
- [ ] **Formula → numbers → answer** shown (partial credit).
- [ ] **Sanity:** parallel R_eq < smallest branch; series R_eq > largest; diode drop ≈ 0.7 V; LED 1.8–3.4 V; currents through bodies in mA.
- [ ] Read the question **again**: "total" vs "each", "power supplied" vs "dissipated", "energy" (J) vs "power" (W).

## Hands-on checklist (R-II)
1. Read every task first. Test the meter on the battery. Check IC notch/pin 1, Vcc pin 14, GND pin 7.
2. Record **every** measurement with units and all meter digits (R4.b points for measurements).
3. Show formula, substitution, answer with units. Draw the circuit you built.
4. Get ES sign-off if the task has one. Leave 2 min to re-verify.

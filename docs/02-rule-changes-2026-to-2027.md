# Rule Changes: 2026 → 2027 (Circuit Lab B)

*Produced by diffing the Circuit Lab B section of the
[2026 Div B Rules Manual](../resources/official/rules/2026-div-b-rules-manual.pdf) against the
[2027 Div B Rules Manual](../resources/official/rules/2027-div-b-rules-manual.pdf) on 2026-12-10.*

**Why this matters:** every practice test in [`resources/practice-tests/2026/`](../resources/practice-tests/2026/)
was written for the 2026 rules. Before we use any question from an older test, check it against this table.

## Theme

| 2026 | 2027 |
|---|---|
| "electricity **and magnetism**" | "electricity **and electronics**" |

## Written-test topics

| Topic | 2026 | 2027 | Action |
|---|---|---|---|
| History: Ampère, Coulomb, Kirchhoff, Volta, Ohm | ✅ | ✅ | Keep |
| History: **Tesla, Faraday** | ✅ | ❌ removed | Drop (Tesla/Faraday questions are out of scope) |
| History: **Hertz, Boole** | ❌ | ✅ **new** | Learn from scratch |
| Charges, fields, static electricity, Coulomb's law | ✅ | ✅ | Keep |
| **Capacitance** | ✅ (with charges) | ❌ explicitly excluded (R3.d) | Drop |
| DC characteristics, sources, uses, hazards | ✅ | ✅ | Keep |
| AC characteristics, sources, uses, hazards | ✅ | ✅ | Keep |
| **Common household AC components** | ✅ | ❌ removed | Drop as its own topic. AC *hazards* stay |
| Current, voltage, resistance, power, energy | ✅ concepts and units | ✅ concepts, **calculations** and units | Keep, with more calculation |
| **Magnetic poles/fields, electromagnets, transformers, motors/generators, right-hand rule** | ✅ | ❌ removed (and clarified: no magnetic field around wires) | Drop |
| DC circuit calculations, series/parallel, schematics | ✅ "simple" | ✅ adds **open and short circuits** | Keep and extend |
| Control devices (switches, relays, fuses, GFCI, breakers) | ✅ | ✅ | Keep |
| **PN junctions, diodes, LEDs** | LED only, states/nationals only | ✅ **all levels**, adds PN-junction physics and diodes | Learn, high priority |
| **Digital logic: gates, truth tables, universal gates, Boolean algebra, De Morgan, MUX, adders** | ❌ | ✅ **new** | Learn from scratch, highest priority |
| Kirchhoff's laws (KVL/KCL) | States/nationals only, "simple" | States/nationals only | Keep (see brief) |

## Newly explicit exclusions (R3.d)

2026 excluded AC circuit theory, frequency analysis, inductance, calculus/differential equations, non-linear
devices, 3-phase power and oscilloscopes.

2027 **adds** these exclusions: **capacitance**, **Norton/Thevenin equivalents**, **sequential logic** (flip-flops,
latches, counters), **digital clock signals**, and semiconductors beyond PN junctions (so **no transistors**).

## New math ceiling (R3.e, entirely new in 2027)

- Algebra, with systems of **at most 2 equations**. This caps KVL problems at 2 unknowns.
- 2D vector direction with points, parallel and perpendicular lines, and angles in degrees. This applies to
  Coulomb's-law force and field directions.
- **Binary:** whole numbers only, and **addition only**. No negatives, two's complement, floating point,
  subtraction or multiplication.
- Boolean expressions, De Morgan's law, and truth tables.
- **No** trigonometry, complex numbers, matrices or calculus.

## Hands-on example tasks

| Task | 2026 | 2027 |
|---|---|---|
| Mystery resistor using only voltage measurements | ✅ | ✅ |
| Power supplied to a circuit | ✅ | ✅ |
| 2 LEDs equally bright | ✅ | ✅ |
| **Build an electromagnet** | ✅ | ❌ removed |
| USB charger label → power levels and charge time | ✅ | ✅ |
| **Logic circuit from a truth table** | ❌ | ✅ new |
| **Troubleshoot a faulty circuit** | ❌ | ✅ new |
| **3-way switch with SPDT switches** | ❌ | ✅ new |
| **Build a specified equivalent resistance** | ❌ | ✅ new |
| Safety: no soldering, high power or AC | (implied) | ✅ explicit (R-II.d) |

## Parameters and scoring

- Notes rule now explicitly allows **books**. Otherwise unchanged: unlimited paper notes, 2× Class III calculators,
  optional personal multimeter.
- Scoring split unchanged: written 50–75%, hands-on 25–50%.
- Tiebreak wording simplified to "preselected questions."

## What this means for the official training materials

See the scope column in [`resources/README.md`](../resources/README.md). In short:
- **Slide decks 05, 06, 07, 08 and 13** are mostly or fully out of scope (magnetism, capacitors, motors, RC
  circuits).
- **Deck 15 (Digital Logic)** was labelled "*Not a topic in 2026*" on soinc.org. It is now core material.
- **Homework Generator** levels *Magnetism*, *Dependent Source*, *Superposition* and *Norton-Thevenin* are out of
  scope. *Multi-Source* and *Wheatstone* need KVL/KCL (states level).

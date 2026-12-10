# Hands-On Guide (Part II) — tasks, methods, practice kit

Hands-on is **25–50% of the score** (R4.c). Event supervisors supply every part (R2.d), but we can bring our own
basic multimeter if the ES allows it (R2.e). The official example tasks are R-II.c.i–viii. The list "may include but
is not limited to" those, so practice variants too.

## Method cards for the 8 listed tasks

Each card below is a starting point. The hands-on workstream (see
[`06-agent-workstreams.md`](06-agent-workstreams.md)) must turn each into a full lab procedure in
[`hands-on/`](../hands-on/) with a worked example and a data table.

| # | Task (rule) | Core method | Common traps |
|---|---|---|---|
| 1 | Mystery resistor, **voltage measurements only** (R-II.c.i) | Put R_x in series with a known R_k. Same current gives **R_x = R_k·V_x / V_k**. Alternatively measure V_source and V_k, then V_x = V_s − V_k. | Using the ohmmeter (not allowed); forgetting the tolerance of R_k; meter loading with MΩ resistors |
| 2 | Power supplied to a circuit (R-II.c.ii) | Measure V across the source and I, either directly (ammeter in series) or as V_R/R across a known resistor. **P = V·I**. Cross-check with the sum of I²R. | Using the battery's label voltage instead of the measured terminal voltage; ammeter in parallel blows its fuse |
| 3 | Two LEDs equally bright (R-II.c.iii) | Brightness follows current. **Put both LEDs in series** with one resistor (identical current). Or give each its own resistor sized for the same I_f. Check polarity. | Parallel LEDs sharing one resistor (unequal V_f means unequal current); supply too low for V_f1 + V_f2 + resistor drop |
| 4 | USB charger label → power and charge time (R-II.c.iv) | Read each output line (e.g. 5 V⎓3 A, 9 V⎓2 A, 15 V⎓3 A, 20 V⎓3.25 A). **P = V·I** for each. Battery energy **Wh = V_nominal × Ah** (e.g. 5000 mAh × 3.7 V = 18.5 Wh). **t ≈ Wh / W** (state any efficiency assumption). | mAh at 3.7 V vs. at 5 V; confusing the input rating (100–240 V~) with the output; units of hours vs. minutes |
| 5 | Logic circuit from a truth table (R-II.c.v) | Truth table → sum-of-products → simplify → map to the available gates (often only NAND or one IC type) → wire on the breadboard: Vcc/GND to pins 14/7, inputs from switches or jumpers, output to an LED plus resistor. Verify every row. | Floating inputs; IC orientation (notch); wrong pin map; forgetting IC power |
| 6 | Troubleshoot a faulty circuit (R-II.c.vi) | Systematic: inspect (polarity, seating, split rails) → check the source voltage → trace node voltages from + to − → continuity-test suspect wires with power **off** → swap suspect parts. Write down each fault found. | Measuring resistance in a live circuit; assuming jumper wires are good; reversed LED or diode |
| 7 | 3-way switch with SPDT switches (R-II.c.vii) | Supply → common of SW1. SW1's two throws → the two travelers → SW2's two throws. Common of SW2 → load → back to supply. Toggling either switch changes the lamp. | Wiring the commons as travelers (lamp only works in some positions) |
| 8 | Build a specified R_eq (R-II.c.viii) | Search series/parallel combos (keep a lookup table in the binder). Confirm with the ohmmeter. Note the tolerance. | Measuring with the network still powered; not accounting for tolerance when choosing combos |

**Likely variants to also practice:** measure I in several branches and verify KCL; build a voltage divider to
hit a target voltage; identify an unknown diode/LED with diode-test mode; build a half adder from gates or NAND only;
read resistor color codes under time pressure; predict and then measure brightness changes when a bulb is removed.

## Station-day protocol (draft — refine in practice)

1. Read every task before touching parts, and ask the ES about breadboard rail continuity (R-II.b).
2. Check that the meter works: measure the battery first.
3. Record **every measurement with units and the meter's resolution**. Partial credit goes to data.
4. Show the formula, the substitution, and the answer with units and sig figs.
5. Leave 2 minutes to re-verify the final circuit or answer.

## Practice kit (shopping list)

Bought once, this covers every listed task. Part numbers are generic; any reputable brand works. The hands-on
workstream should price this and confirm availability.

| Item | Qty | Why |
|---|---|---|
| Basic digital multimeter (V, A, Ω, continuity, diode test; fused 10 A and mA jacks) | 1–2 | All tasks. Pick one that's allowed to be brought (R2.e) |
| Full-size solderless breadboard (830 tie points) + half-size | 2 | All tasks |
| Jumper wire kit (solid-core, assorted lengths and colors) | 1 | All tasks |
| Resistor assortment, 1/4 W, E12 values 10 Ω–1 MΩ | 1 kit | Tasks 1, 2, 3, 8 |
| 5 mm LEDs, assorted colors (red/green/yellow/blue/white) | 20+ | Tasks 3, 5 |
| 1N4148 or 1N4001 diodes | 10 | M7 diode labs |
| AA battery holders (2×, 3×, 4×) and 9 V snap connectors + batteries | several | Power sources (low voltage only) |
| 5 V breadboard power module (USB-powered) | 1 | Clean 5 V for logic ICs |
| SPDT slide or toggle switches (breadboard-friendly) | 4 | Task 7, logic inputs |
| Tactile push buttons and a DIP switch block | 4 + 1 | Logic inputs |
| 74HC00, 74HC02, 74HC04, 74HC08, 74HC32, 74HC86 logic ICs | 2 each | Task 5, adders, MUX builds |
| Small incandescent bulbs (e.g., 2.5 V/3.8 V) with holders | 4 | Brightness/series-parallel demos |
| Fuses (low-current glass fuses) and holder | a few | Seeing a fuse in action at low voltage |
| USB chargers with printed output labels (already in the house) | 2–3 | Task 4 |

**Safety:** never practice on mains AC. Use batteries or the 5 V module only, and watch for short-circuited
batteries heating up (R-II.d).

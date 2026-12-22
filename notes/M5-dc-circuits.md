# M5 — DC Circuits and Components

Binder: tab M5

> **Rule:** R3.c.v · **Priority:** ★★★ (top priority skill) · **Level:** regional
> **Scope boundary:** No capacitors or RC circuits, inductors, Thévenin/Norton, dependent sources, or anything needing more than 2 simultaneous equations. (KVL/KCL equation-solving is M9, a states/nationals topic.)

**The #1 skill in this event is looking at a circuit and *seeing* which parts are in series and which are in parallel.**
Almost every calculation starts there. This is pattern recognition, so you practise it; you cannot look it up.

## Key ideas

### 1. Circuit parts you must name
- **Cell** = one source (one long plate and one short plate). **Battery** = several cells (several pairs). The **long plate is +**.
- **Resistor** (zigzag in US diagrams, a box in IEC diagrams), **variable resistor / rheostat / potentiometer**, **lamp** (circle with an X), **switch**, **fuse**, **LED**, **diode**, **ground**, **ammeter** (circle with A), **voltmeter** (circle with V).
- **Wire junction vs crossing:** a **dot** means the wires are connected. Crossing lines with **no dot** are **not** connected.
- All points joined by plain wire are the **same node** (same voltage).

### 2. Series: one path
Parts are in **series** if the current has **only one way through** them, one after another, with **no junction** between them.
Like cars on a one-lane road: same traffic through every car.

- **Current is the same** through every part: I_total = I₁ = I₂ = …
- **Voltages add up:** V_source = V₁ + V₂ + …
- **Resistances add:  R_eq = R₁ + R₂ + R₃ + …** (R_eq is *bigger* than every single resistor.)
- The **bigger resistor gets the bigger share of the voltage** (and the bigger power).
- If **one part breaks open, everything stops.**

### 3. Parallel: side-by-side paths
Parts are in **parallel** if **both ends** of each part connect to the **same two nodes**. Like lanes on a highway: every lane starts and ends at the same two places.

- **Voltage is the same** across each branch.
- **Currents add up:** I_total = I₁ + I₂ + …
- **Resistance:  1/R_eq = 1/R₁ + 1/R₂ + …**
  - Two resistors: **R_eq = (R₁ × R₂) / (R₁ + R₂)** ("product over sum").
  - n *equal* resistors R: **R_eq = R / n**.
  - **R_eq is always smaller than the smallest branch.** Adding another branch *lowers* R_eq.
- The **smaller resistor takes more current** (and more power).
- If one branch breaks, **the others keep working** (house outlets).

### 4. HOW TO SPOT series vs parallel (the checklist)
1. **Label the nodes.** Give each point that is joined by plain wire one letter. Rewrite each resistor as "R2: between node X and node Y".
2. **Parallel test:** do two resistors connect between **the same pair of nodes**? Then they are in parallel.
3. **Series test:** is there a node where **exactly two** parts meet and **nothing else** connects (no third wire, no battery)? Then those two are in series.
4. **Start at the far end** (farthest from the battery) and collapse the simplest group first.
5. **Redraw** after each step, until one resistor is left.

Beware of traps:
- A resistor in series with a **battery** is still in series with what is on the other side, *if* nothing else joins at the node.
- A **plain wire** (or closed switch) across a part **shorts it out**: that part has 0 V and no current.
- An **open switch** or a gap means no current in that branch, so ignore it (but it can hold the full source voltage across it).

### 5. Reducing a combination circuit (4 steps)
1. **Reduce:** collapse series pairs (add) and parallel pairs (product over sum) until one R_eq remains.
2. **Total current:** I_total = V_source / R_eq.
3. **Expand back:** a series part carries the full current → V = I·R. A parallel group has the *same* voltage across each branch → I = V/R.
4. **Check:** sum of resistor powers = V_source × I_total, and currents add at each split.

### 6. Dividers (shortcuts)
- **Voltage divider (series):** V_x = V_source × R_x / (R₁ + R₂ + …). A resistor's share of the voltage equals its share of the total resistance.
- **Current divider (two parallel branches):** I₁ = I_total × R₂ / (R₁ + R₂). Note the *other* resistor goes on top, because more current takes the easier (smaller) path.

### 7. Open circuits, short circuits, and bulbs
- **Open circuit:** a break. **No current** anywhere in that path, and the full source voltage appears across the gap. (A voltmeter across an open switch reads the battery voltage.)
- **Short circuit:** a low-resistance path around a part. **~0 V across the short**, a large current, and the bypassed parts go dark. It can overheat batteries and wires. That is why we use fuses.
- **Bulb brightness follows power.** In **series**, the *larger-R* bulb is brighter. In **parallel**, the *smaller-R* bulb is brighter. Two **identical** bulbs: in series each gets half the voltage, so each is **¼ as bright** as one bulb alone on the same source.

### 8. Batteries, meters, resistors
- **Cells in series:** voltages **add** (3 × 1.5 V = 4.5 V). **Cells in parallel:** same voltage, capacity (Ah) **adds**.
- **Internal resistance r:** V_terminal = EMF − I·r. The terminal voltage drops when more current is drawn.
- **Voltmeter** goes **in parallel** (across a part), ideal R = ∞. **Ammeter** goes **in series** (breaking the circuit), ideal R = 0. An ammeter placed across a source is a short circuit.
- **Resistor colour code:** digit, digit, multiplier (number of zeros), tolerance. (Full table in the binder.) Choose a **power rating** at least as big as the I²R it must handle.
- **Balanced Wheatstone bridge:** if R₁/R₂ = R₃/R₄, no current flows through the bridge's middle wire, so it can be ignored.

## Formulas

| Quantity | Formula | Units | When to use |
|---|---|---|---|
| Series resistance | R_eq = R₁ + R₂ + … | Ω | one path |
| Parallel resistance | 1/R_eq = 1/R₁ + 1/R₂ + … | Ω | same two nodes |
| Two in parallel | R_eq = R₁R₂ / (R₁ + R₂) | Ω | fastest for 2 |
| n equal in parallel | R_eq = R / n | Ω | equal resistors |
| Total current | I = V_source / R_eq | A | after reducing |
| Ohm's law | V = I·R | V | each part |
| Voltage divider | V_x = V_s · R_x / R_total | V | series string |
| Current divider (2 branches) | I₁ = I_t · R₂ / (R₁ + R₂) | A | parallel pair |
| Power | P = I·V = I²R = V²/R | W | each part |
| Terminal voltage | V = EMF − I·r | V | real battery |

## Worked examples

### Example 1 — Series string
**Problem.** Three resistors of 10 Ω, 20 Ω and 30 Ω are in series with a 12 V battery. Find R_eq, the current, each voltage and each power.

**Solution.**
R_eq = 10 + 20 + 30 = **60 Ω**. I = 12 V / 60 Ω = **0.20 A** (same everywhere).
V₁ = 0.20 × 10 = **2.0 V**, V₂ = 0.20 × 20 = **4.0 V**, V₃ = 0.20 × 30 = **6.0 V** (sum 12 V ✔).
P₁ = I²R = 0.04 × 10 = **0.40 W**, P₂ = **0.80 W**, P₃ = **1.2 W**; total 2.4 W = 12 V × 0.20 A ✔.

**Check.** `python3 -I -c 'R=[10,20,30];Rt=sum(R);I=12/Rt;print(Rt,I,[I*r for r in R],[I*I*r for r in R],12*I)'`

### Example 2 — Parallel pair
**Problem.** 12 Ω and 4.0 Ω are in parallel across 12 V. Find R_eq and every current.

**Solution.**
R_eq = (12 × 4.0) / (12 + 4.0) = 48/16 = **3.0 Ω** (less than 4.0 ✔).
Same 12 V across each: I₁ = 12/12 = **1.0 A**, I₂ = 12/4.0 = **3.0 A**. I_total = 4.0 A = 12 V / 3.0 Ω ✔.
(The smaller resistor takes the bigger current.)

**Check.** `python3 -I -c 'Re=12*4/(12+4);print(Re,12/12,12/4,12/Re)'`

### Example 3 — SPOT IT: described circuit, series + parallel
**Problem.** An 18 V battery has its + terminal joined to one end of R1 = 6.0 Ω. The other end of R1 is node **X**. R2 = 12 Ω and R3 = 4.0 Ω each connect from node X to the battery's − terminal. Find the current from the battery and the current in each resistor.

**Solution.**
*Spot:* R2 and R3 both go between **X and −**, the same two nodes, so **R2 ‖ R3** (parallel). R1 is alone between + and X, with only the wire to the battery on one side and the junction on the other, so **R1 is in series with the (R2 ‖ R3) group**.
*Reduce:* R2 ‖ R3 = (12 × 4.0)/(12 + 4.0) = **3.0 Ω**. R_eq = 6.0 + 3.0 = **9.0 Ω**.
*Total current:* I = 18/9.0 = **2.0 A**, which is also I₁ (series part).
*Expand:* V₁ = 2.0 × 6.0 = 12 V, so the parallel group has 18 − 12 = **6.0 V**. I₂ = 6.0/12 = **0.50 A**, I₃ = 6.0/4.0 = **1.5 A** (0.50 + 1.5 = 2.0 A ✔).
*Power check:* P₁ = 24 W, P₂ = 3.0 W, P₃ = 9.0 W, total **36 W** = 18 V × 2.0 A ✔.

**Check.** `python3 -I -c 'Rp=12*4/(12+4);Re=6+Rp;I=18/Re;Vp=18-I*6;print(Rp,Re,I,Vp,Vp/12,Vp/4,I*I*6+Vp*Vp/12+Vp*Vp/4,18*I)'`

### Example 4 — Two-level network
**Problem.** A 24 V source feeds R1 = 10 Ω in series with this group: R2 = 30 Ω in parallel with a branch that holds R3 = 20 Ω in series with R4 = 10 Ω. Find R_eq, I_total, and the voltage and current in every resistor.

**Solution.**
*Spot:* R3 and R4 are in a single branch (one path), so they are **series**. That 30 Ω branch is then **parallel** with R2. Then R1 is in series with all of that.
*Reduce (inside out):* R3 + R4 = 30 Ω. R2 ‖ (R3+R4) = 30 ‖ 30 = **15 Ω**. R_eq = 10 + 15 = **25 Ω**.
*Total current:* I = 24/25 = **0.96 A** = I₁. V₁ = 0.96 × 10 = **9.6 V**.
*Parallel group voltage:* 24 − 9.6 = **14.4 V** across R2 and across the (R3+R4) branch.
I₂ = 14.4/30 = **0.48 A**. Branch current = 14.4/30 = **0.48 A**, so I₃ = I₄ = 0.48 A (0.48 + 0.48 = 0.96 ✔).
V₃ = 0.48 × 20 = **9.6 V**, V₄ = 0.48 × 10 = **4.8 V** (9.6 + 4.8 = 14.4 ✔).
Total power = 24 × 0.96 = **23.04 W** (about 23 W).

**Check.** `python3 -I -c 'Rb=20+10;Rp=30*Rb/(30+Rb);Re=10+Rp;I=24/Re;Vp=24-I*10;print(Rb,Rp,Re,I,I*10,Vp,Vp/30,Vp/Rb,Vp/Rb*20,Vp/Rb*10,24*I)'`

### Example 5 — Trap: a wire across a resistor
**Problem.** A 12 V battery drives R1 = 6.0 Ω in series with R2 = 6.0 Ω. (a) Current? (b) A plain wire is then connected across R2. New current, and what happens to R2?

**Solution.**
(a) R_eq = 12 Ω; I = 12/12 = **1.0 A** (each resistor has 6.0 V).
(b) The wire is a path of ~0 Ω in parallel with R2, so almost all the current takes the wire. R2 is **shorted out**: **0 V across R2**, no current, no heat. Only R1 is left: I = 12/6.0 = **2.0 A** (the current *doubled*). The same thing happens in a bulb circuit: the shorted bulb goes dark and the others get brighter.

**Check.** `python3 -I -c 'print(12/(6+6), 12/6)'` prints `1.0 2.0`.

### Example 6 — Bulb brightness
**Problem.** Two identical 12 Ω bulbs are on a 6.0 V supply. Compare each bulb's power when they are wired (a) in series, (b) in parallel.

**Solution.**
(a) Series: R_eq = 24 Ω, I = 6.0/24 = 0.25 A, each bulb has 3.0 V. P = I²R = 0.0625 × 12 = **0.75 W** each.
(b) Parallel: each bulb has the full 6.0 V. P = V²/R = 36/12 = **3.0 W** each.
Parallel bulbs are **4 times brighter**, and if one burns out the other stays lit.

**Check.** `python3 -I -c 'I=6/24;print(I,I*I*12,6**2/12,(6**2/12)/(I*I*12))'` prints `0.25 0.75 3.0 4.0`.

### Example 7 — Voltage divider
**Problem.** 9.0 V is applied across 6.0 kΩ in series with 3.0 kΩ. What voltage is across the 3.0 kΩ resistor, and what is the current?

**Solution.**
V₃ = 9.0 × 3.0 / (6.0 + 3.0) = 9.0 × ⅓ = **3.0 V** (and 6.0 V across the 6.0 kΩ).
I = 9.0 / 9000 Ω = **0.0010 A = 1.0 mA**.

**Check.** `python3 -I -c 'print(9*3/(6+3), 9/9000)'` prints `3.0 0.001`.

### Example 8 — Choosing the smallest resistance
**Problem.** You have 10 Ω, 20 Ω and 60 Ω resistors and must use all three. What are the smallest and largest R_eq you can make?

**Solution.**
Largest: all in series = 10 + 20 + 60 = **90 Ω**.
Smallest: all in parallel: 1/R = 1/10 + 1/20 + 1/60 = (6 + 3 + 1)/60 = 10/60, so R = **6.0 Ω** (smaller than 10 ✔).

**Check.** `python3 -I -c 'print(10+20+60, 1/(1/10+1/20+1/60))'` (second value is 6.0 to rounding).

## Try it
(Cover the answers, work each one on paper, then check.)

1. 15 Ω and 10 Ω are in series on 5.0 V. Current?
2. 30 Ω ‖ 60 Ω. What is R_eq?
3. A 20 Ω resistor is in series with (30 Ω ‖ 60 Ω), all on 20 V. What current leaves the battery?
4. Four identical 100 Ω resistors are all in parallel. R_eq?
5. A 6.0 V battery powers two bulbs in parallel, 12 Ω and 6.0 Ω. Which is brighter, and what is the total current?

**Answers.**
1. R_eq = 25 Ω; I = 5.0/25 = **0.20 A**.
2. (30 × 60)/(30 + 60) = 1800/90 = **20 Ω**.
3. 30 ‖ 60 = 20 Ω; R_eq = 40 Ω; I = 20/40 = **0.50 A**.
4. 100/4 = **25 Ω**.
5. Brighter: the **6.0 Ω** bulb (P = V²/R is bigger: 6.0 W vs 3.0 W). I = 6/12 + 6/6 = 0.50 + 1.0 = **1.5 A**.

Check: `python3 -I -c 'print(5/25, 30*60/90, 20/(20+30*60/90), 100/4, 6/12+6/6, 36/6, 36/12)'`

## Quick reference

| | Series | Parallel |
|---|---|---|
| Same | current | voltage |
| Adds | voltage | current |
| R_eq | R₁ + R₂ | R₁R₂/(R₁+R₂) |
| Bigger resistor | more V, more P | less I, less P |
| One breaks | all stop | others work |

Shortcuts: R ‖ R = R/2 · R ‖ 2R = 2R/3 · R ‖ (very big) ≈ R · R ‖ 0 wire = 0.

## Common mistakes
- Treating two resistors as parallel just because they are *drawn* side by side. They must share **both** nodes.
- Adding resistors in parallel (they must be reciprocal-added, or product over sum).
- Forgetting the last step: after "1/R" you must **flip** it to get R_eq. Quick sanity: parallel R_eq must be **smaller than the smallest** branch.
- Using the *total* voltage on a part that only has a share. After a series resistor takes some voltage, the rest of the circuit has less.
- Using the full current on a branch. Current splits in parallel.
- Mixing mA/A and kΩ/Ω in the same equation.
- Putting the ammeter **across** a part (it becomes a short) or the voltmeter **in the path**.

## Out of scope — do not study
- Capacitors, inductors, RC timing; Thévenin/Norton; superposition; dependent sources.
- More than 2 simultaneous equations. (Kirchhoff loop equations are M9, not in this module.)

## Sources
- Rule R3.c.v (`docs/01-rules-2027-circuit-lab-b.md`); syllabus M5 (`docs/03-syllabus.md`).
- OpenStax *College Physics 2e* §21.1 (resistors in series and parallel); *Lessons in Electric Circuits* Vol. I ch. 5 to 7.
- Binder pages for M5 (`binder/M5-dc-circuits.md`). All numbers re-computed by the inline Python checks above.

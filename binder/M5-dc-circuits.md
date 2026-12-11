<!-- page: Schematic symbol chart | rule: R3.c.v | index: schematic symbols; symbols, circuit; circuit diagram; resistor symbol; battery symbol; cell symbol; lamp symbol; fuse symbol; switch symbol; diode symbol; LED symbol; Zener symbol; ground symbol; voltmeter symbol; ammeter symbol; potentiometer symbol; rheostat; relay symbol; thermistor symbol; LDR symbol; wires crossing vs joined; junction dot -->

:::plain In plain words
A **schematic** is a map of a circuit drawn with symbols instead of pictures. Lines are wires.

- A **dot** where lines meet → they're **connected**.
- Lines that cross with **no dot** → **not** connected.
- The test can ask you to name any symbol on this page.
:::

{{gen:svg_symbols}}

### Reading schematics
- A **dot** = wires are **connected** (junction/node). Wires that **cross without a dot** are **not** connected (PHI 2026 Q26). Some drawings use a little "hop" for a crossing.
- **Cell vs battery:** one long/short pair = 1 cell; several = battery. **Long plate = +**.
- All points joined by plain wire are the **same node** (same voltage). Redraw the circuit by **colouring each node** to spot series/parallel.
- Arrow **through** a resistor = **variable** (rheostat). Arrow **pointing at** the resistor body = **potentiometer** wiper (3 terminals) (PHI 2026 Q21).
- **Diode arrow** = direction of conventional current; bar = **cathode**. LED arrows point **out** (emits light), photodiode arrows point **in**.
- US resistor = **zigzag**; IEC/European = **rectangle**. Lamp = circle with **X** (or loop).

<div class="src">Sources: IEEE Std 315 / IEC 60617 graphical symbols; <i>Lessons in Electric Circuits</i> Vol. I ch. 1 & 5; BullSO 2026 Part II Q1 (name the component).</div>

<!-- page: Series & parallel rules, dividers | rule: R3.c.v | index: series circuit; parallel circuit; equivalent resistance; R_eq; product over sum; voltage divider; current divider; series rules; parallel rules; combination circuit, procedure; voltage divider design; Christmas lights -->

:::plain In plain words
**Series** = one path, like a one-lane road. The **same current** goes through everything, and the voltage gets **shared**.

**Parallel** = paths side by side, like lanes on a highway. Every lane gets the **same voltage**, and the current **splits**.

- Adding a parallel path always makes the total resistance **smaller**: more lanes, easier traffic.
:::

| | **SERIES** (one path) | **PARALLEL** (several paths, same two nodes) |
|---|---|---|
| Same for all | **current I** | **voltage V** |
| Adds up | **voltages**: V = V₁ + V₂ + … | **currents**: I = I₁ + I₂ + … |
| R_eq | **R₁ + R₂ + …** (bigger than the largest) | **1/R_eq = 1/R₁ + 1/R₂ + …** (smaller than the smallest) |
| 2 resistors | R₁ + R₂ | **R₁R₂/(R₁ + R₂)** |
| n equal R | **n·R** | **R/n** |
| Bigger R gets | **more voltage, more power** | **less current, less power** |
| One part breaks open | **everything stops** (old holiday lights, PHI Q22) | others keep working (house outlets) |
| Add another resistor | R_eq ↑, I ↓ | R_eq ↓, total I ↑ |

:::cols2
### Voltage divider (series)
**V_x = V_s · R_x / (R₁ + R₂ + …)**
Example: 15 V across 1 kΩ + 4 kΩ → V(4 kΩ) = 15 × 4/5 = 12 V.
**Design** V_out from V_in: V_out = V_in · R₂/(R₁+R₂) → **R₂/R₁ = V_out/(V_in − V_out)**.

### Current divider (two parallel branches)
**I₁ = I_total · R₂/(R₁ + R₂)** — the **other** resistor on top. More current through the **smaller** resistor.
Check: I₁R₁ = I₂R₂ (same V).
:::

### Combination circuits — procedure
1. **Label** every resistor and node. Find the innermost group that is clearly series or parallel.
2. **Reduce** it to one resistor; redraw. Repeat until one R_eq.
3. I_total = V_s / R_eq.
4. **Expand back**: series parts share I_total → V = IR; parallel parts share V → I = V/R.
5. **Check:** voltages around each loop add to V_s (KVL); currents into each node = currents out (KCL); ΣP = V_s·I_total.

### Ex M5-1 · Divider {{check:M5-1}}
1.0 kΩ and 4.0 kΩ in series on 15 V (PHI 2026 Q6): I = 15/5000 = **3.0 mA**; V(4 kΩ) = 15 × 4.0/5.0 = **12 V**; V(1 kΩ) = **3.0 V**.

### Ex M5-2 · Parallel {{check:M5-2}}
220 Ω ‖ 330 Ω on 6.0 V: R_eq = 220·330/550 = **132 Ω**; I_total = 6.0/132 = **45 mA**; I₂₂₀ = 6.0/220 = **27 mA**, I₃₃₀ = 6.0/330 = **18 mA** (27 + 18 = 45 ✔).

### Ex M5-3 · Divider design {{check:M5-3}}
Make 3.0 V from 9.0 V: R₂/R₁ = 3.0/6.0 = ½ → **R₁ = 2.0 kΩ (top), R₂ = 1.0 kΩ (bottom)**: 9.0 × 1.0/3.0 = **3.0 V** ✔ (unloaded).

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §21.1 "Resistors in Series and Parallel"; <i>Lessons in Electric Circuits</i> Vol. I ch. 5–7 (series, parallel, divider circuits).</div>

<!-- page: Worked combination circuits (full V, I, P tables) | rule: R3.c.v | index: combination circuit, worked example; series-parallel example; V I P table; power in each resistor; total power check -->

:::plain In plain words
Big circuits are just small series and parallel pieces.

1. **Squash** them into one resistor, step by step.
2. Find the total current.
3. **Un-squash** to find each part.

**Check:** the voltages around any loop add up to the battery.
:::

### Ex M5-4 · Series + parallel (PHI 2026 Q1–3) {{check:M5-4}}
```
  +12 V ──[ A 4 Ω ]──┬──[ B 6 Ω ]──┬── back to −
                     └──[ C 3 Ω ]──┘
```
- B ‖ C = 6·3/9 = **2.0 Ω**; R_eq = 4 + 2.0 = **6.0 Ω**; I_total = 12/6.0 = **2.0 A**.
- V_A = 2.0 × 4 = **8.0 V**; V_B = V_C = 2.0 × 2.0 = **4.0 V**.
- I_B = 4.0/6 = **0.67 A**; I_C = 4.0/3 = **1.3 A** (sum 2.0 A ✔).
- P_A = **16 W**, P_B = **2.7 W**, P_C = 4.0²/3 = **5.3 W**; total **24 W** = 12 V × 2.0 A ✔.

### Ex M5-5 · Two-level network {{check:M5-5}}
```
  +12 V ──[ R1 100 Ω ]──┬───[ R2 200 Ω ]────────────┬── −
                        └──[ R3 150 Ω ]──[ R4 50 Ω ]┘
```
| Step | Work | Result |
|---|---|---|
| R3 + R4 | 150 + 50 | 200 Ω |
| R2 ‖ (R3+R4) | 200 ‖ 200 | 100 Ω |
| R_eq | 100 + 100 | **200 Ω** |
| I_total = I₁ | 12 / 200 | **60 mA** |

| | R1 | R2 | R3 | R4 | Total |
|---|---|---|---|---|---|
| V | **6.0 V** | **6.0 V** | **4.5 V** | **1.5 V** | 12 V |
| I | 60 mA | **30 mA** | 30 mA | 30 mA | 60 mA |
| P | **0.36 W** | **0.18 W** | **0.135 W** | **0.045 W** | **0.72 W** |
Checks: KVL 6.0 + 6.0 = 12 ✔ and 6.0 + 4.5 + 1.5 = 12 ✔; KCL 30 + 30 = 60 mA ✔; ΣP = 12 V × 0.060 A = 0.72 W ✔.

### Ex M5-6 · Smallest / largest R from a set (Berkeley 2026 Q27) {{check:M5-6}}
Resistors 1, 2, 3, 4, 5 Ω; use exactly 3. **Minimum** = the 3 smallest all in **parallel**: 1 ‖ 2 ‖ 3 = 6/11 = **0.55 Ω**. **Maximum** = the 3 largest in **series**: 3 + 4 + 5 = **12 Ω**.

### Ex M5-7 · Find the unknown {{check:M5-7}}
4 identical resistors: two in series, that pair in parallel with the other two in series (two branches of 2R) → R_eq = 2R ‖ 2R = R. For R_eq = 45 Ω → **R = 45 Ω**. If instead all 4 are in parallel: R/4 = 45 → **R = 180 Ω**. (Always write R_eq in terms of R, then solve.)

<div class="src">Sources: PHI 2026 Q1–3 & key; Berkeley 2026 Q27; arithmetic recomputed by tools/binder_checks.py.</div>

<!-- page: Equivalent-resistance lookup tables | rule: R3.c.v, R-II.c.viii | index: equivalent resistance table; parallel resistance table; R1 parallel R2 table; identical resistors, all combinations; combinations of equal resistors; building a resistance; quick R_eq shortcuts -->

:::plain In plain words
Don't calculate if you can **look it up**. Find your two resistors as a row and a column. The box where they meet is the value of the two in parallel.
:::

### R₁ ‖ R₂ (Ω; k = ×1000) — row ‖ column
{{gen:parallel}}

:::cols2
### All series-parallel R_eq from n IDENTICAL resistors R
{{gen:networks}}
Example: three 1 kΩ → 333 Ω, 667 Ω, 1.5 kΩ, 3 kΩ. Four 100 Ω can make 25, 40, 60, 75, 100, 133, 167, 250, 400 Ω.

### Shortcuts
- R ‖ R = **R/2**; R ‖ 2R = **2R/3**; R ‖ 3R = **3R/4**; R ‖ (huge) ≈ R; R ‖ 0 (short) = 0.
- Parallel R_eq is **always less than the smallest** branch; adding a branch **always lowers** R_eq.
- **Product over sum** for two; for more, pair them up or use 1/(1/a+1/b+1/c).
- Values that are 10× apart: 1 k ‖ 10 k = 909 Ω (≈ 0.9 of the smaller).
- To get a value **between** two stock values: series for sums (e.g. 220 + 100 = 320), parallel for "between half and the smaller".
:::

<div class="src">Tables generated and checked by tools/binder_gen.py (exact fractions for identical-resistor networks; 3 sig figs for the grid).</div>

<!-- page: Resistor colour code, E-series, markings | rule: R3.c.v | index: resistor color code; colour code; 4-band resistor; 5-band resistor; tolerance; tolerance band; resistor mnemonic; reading resistor bands -->

:::plain In plain words
The stripes are a **number code**. Each colour is a digit: black 0, brown 1, red 2 … white 9.

- **First stripes** = the digits. **Next stripe** = how many zeros. **Last stripe** (gold/silver) = how accurate.
- **Example:** yellow-violet-red = 4, 7, then 2 zeros = **4700 Ω**.
:::

{{gen:colorcode}}

### How to read
- Hold the **tolerance band (gold/silver, often spaced apart) on the RIGHT**. Read left → right.
- **4-band:** digit, digit, **multiplier**, tolerance.
- **5-band:** digit, digit, digit, **multiplier**, tolerance (precision, usually brown ±1 %).
- 6-band = 5-band + temperature coefficient band.
- R = (digits) × 10^(multiplier). Gold multiplier ×0.1, silver ×0.01.
- **Mnemonic** (0→9): **B**ig **B**rown **R**abbits **O**ften **Y**ield **G**reat **B**ig **V**ocal **G**roans **W**hen **G**ingerly **S**lapped (… gold, silver).
- **Confirm with the ohmmeter** in the hands-on (power off, out of circuit).

### Ex M5-8 · Colour codes {{check:M5-8}}
| Bands | Read | Value | Allowed range |
|---|---|---|---|
| yellow violet red gold | 4 7 ×100 ±5 % | **4.7 kΩ** | 4465 – 4935 Ω |
| brown black orange gold | 1 0 ×1000 ±5 % | **10 kΩ** | 9500 – 10 500 Ω |
| red red brown gold | 2 2 ×10 ±5 % | **220 Ω** | 209 – 231 Ω |
| brown black black brown brown | 1 0 0 ×10 ±1 % | **1.00 kΩ** | 990 – 1010 Ω |
| orange orange black black brown | 3 3 0 ×1 ±1 % | **330 Ω** | 326.7 – 333.3 Ω |
| green blue gold gold | 5 6 ×0.1 ±5 % | **5.6 Ω** | 5.32 – 5.88 Ω |
| To make **680 Ω** (4-band, 5 %) | 6 8 ×10 | **blue grey brown gold** | |

<!-- page: Standard values & resistor markings | rule: R3.c.v | index: E12 values; E24 values; standard resistor values; SMD resistor code; 4R7 notation; power rating, resistor -->

:::plain In plain words
Resistors only come in **certain values** (10, 12, 15, 18, 22…). If a task asks for 300 Ω, pick the closest one you have, or combine two.
:::

### Standard values
{{gen:eseries}}
E12 is what kits contain (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82 Ω and ×10ⁿ). **SMD 3-digit code:** "472" = 47 × 10² = 4.7 kΩ; "100" = 10 Ω; "4R7" = 4.7 Ω (R = decimal point); "1K5" = 1.5 kΩ.
**Power rating** (size): 1/8 W, **1/4 W** (most common), 1/2 W, 1 W … Choose a rating **≥ 2 × I²R** for safety.

<div class="src">Sources: IEC 60062:2016 (colour code, letter-code "4R7"); IEC 60063 (E-series values); <i>Lessons in Electric Circuits</i> Vol. V ch. 2 "Resistor colour codes".</div>

<!-- page: Open & short circuits, bulb brightness | rule: R3.c.v | index: open circuit; short circuit; bulb brightness; bulb burns out; switch closing effects; predicting brightness; dead battery short; fuse and short circuit; continuity -->

:::plain In plain words
- **Open** = a **gap** in the path, like a broken bridge. **No current** gets through.
- **Short** = a **shortcut** with almost no resistance. Current rushes through it and **skips** the parts it bypasses. That can overheat things.
- A bulb's brightness = its **power**. More current through it → brighter.
:::

:::cols2
### Open circuit (a break)
- **No current** flows in that path (I = 0, R = ∞).
- The **full source voltage appears across the gap** (no current → no drop in the other series parts).
- Causes: open switch, blown fuse, broken wire, burned-out filament, loose breadboard wire.
- Meter: continuity **no beep**; ohmmeter **"OL"**.
- In **series**: everything goes dark. In **parallel**: only that branch stops; others unchanged (ideal source).

### Short circuit (a bypass)
- A near-**0 Ω** path → **≈ 0 V** across it, and the parts it bypasses get **no current** (go dark).
- Total R drops → **current rises** → heat, fire, blown fuse, dead/hot battery.
- Short across the **source** = I_sc = ε/r → **dangerous** (battery fire).
- Meter: ohmmeter reads **~0 Ω** (e.g. 0.1 Ω → shorted, PHI 2026 Q24); continuity **beeps**.
- An **ammeter connected across a source** is a short → blows the meter fuse.

### Brightness reasoning
1. Brightness ∝ **power**. 2. Find what happens to R_eq → I_total. 3. Bulbs in the **main line** follow I_total. 4. Bulbs **in parallel** with a changed branch follow the voltage left over.
- **Adding** a parallel bulb: total I ↑ → series bulb **brighter**, parallel partners **dimmer** (less voltage left).
- **Removing** a parallel bulb: series bulb **dimmer**, remaining partner **brighter**.
- Closing a switch that **shorts** a bulb: that bulb **off**, others **brighter**.
:::

### Ex M5-9 · Three identical bulbs: A in series with (B ‖ C) {{check:M5-9}}
Let each bulb be R on a source V (P₀ = V²/R = one bulb alone on V).
| Situation | R_eq | P_A | P_B | P_C |
|---|---|---|---|---|
| All working | 1.5R | **0.44 P₀** | **0.11 P₀** | 0.11 P₀ |
| C removed (open) | 2R | **0.25 P₀** (dimmer) | **0.25 P₀** (brighter) | 0 |
| B‖C shorted by a wire | R | **1.00 P₀** (much brighter) | 0 | 0 |
| A removed (open) | ∞ | 0 | 0 | 0 (all off) |

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §21.1 (series/parallel bulbs), §20.6 (short circuits); PHI 2026 Q22, Q24.</div>

<!-- page: Internal resistance, meters, Wheatstone bridge | rule: R3.c.v | index: internal resistance; terminal voltage; EMF and internal resistance; short-circuit current; ideal voltmeter; ideal ammeter; meter loading; voltmeter loading; ammeter placement -->

:::plain In plain words
A real battery has a small **hidden resistor inside** it. When you pull current, some voltage gets used up inside, so the terminals show **less** than the label.

- **Voltmeters** go **across** a part, like a side-bridge, and take almost no current.
- **Ammeters** go **in line**: the current must pass through them.
:::

:::cols2
### Internal resistance
Real source = ideal EMF **ε** + series **r**.
- **V_terminal = ε − I·r**; I = ε/(R + r).
- **r = (ε − V_t) / I**, with I = V_t / R_load.
- More load current → lower terminal voltage. Dead batteries have high r.
- Short-circuit current **I_sc = ε / r**.

### Ex M5-10 · Internal resistance (PHI 2026 Q4) {{check:M5-10}}
ε = 9.0 V; with a 10 Ω load, V_t = 8.5 V. I = 8.5/10 = **0.85 A**; r = (9.0 − 8.5)/0.85 = **0.59 Ω**.

### Meters
| | Ideal R | Connect | If wired wrong |
|---|---|---|---|
| **Voltmeter** | **∞** (very high, 10 MΩ DMM) | **parallel** (across) | in series → reads ≈ source V, circuit stops |
| **Ammeter** | **0** (very low) | **series** (break the circuit) | in parallel/across a source → **short**, blows meter fuse |
| **Ohmmeter** | — | across part, **power OFF**, part isolated | live circuit → wrong reading or damage |

**Loading:** a voltmeter with low resistance in parallel with a big resistor **lowers** that resistance → reads **lower** than the true voltage (PHI 2026 Q27).
:::

### Ex M5-11 · Voltmeter loading {{check:M5-11}}
9.0 V across two 1.0 MΩ resistors in series. True voltage across one = **4.5 V**. A 10 MΩ meter across one: 1.0 MΩ ‖ 10 MΩ = 0.909 MΩ → reads 9.0 × 0.909/1.909 = **4.3 V** (lower).

<!-- page: Wheatstone bridge & resistor types | rule: R3.c.v | index: Wheatstone bridge; balanced bridge; resistor types; thermistor; LDR; photoresistor; varistor; potentiometer; rheostat; passive components; active components -->

:::plain In plain words
A **Wheatstone bridge** is two voltage dividers side by side. When their ratios match, the meter in the middle reads **zero**. Then one fraction gives you the unknown resistor.
:::

:::cols2
### Balanced Wheatstone bridge
```
         ┌──[R1]──●──[R2]──┐
   + ────┤        G        ├──── −
         └──[R3]──●──[Rx]──┘
```
Galvanometer G reads **0** when **R1/R2 = R3/Rx** → **Rx = R2·R3/R1**. Balanced → no bridge current; remove G and solve as two series branches in parallel.
**Ex M5-12** {{check:M5-12}} R1 = 100 Ω, R2 = 200 Ω, R3 = 150 Ω → **Rx = 300 Ω**.

### Resistor types
| Type | Behaviour | Use |
|---|---|---|
| **Potentiometer** | 3 terminals, adjustable divider | volume knob |
| **Rheostat** | 2-terminal variable R | dimmer, motor speed |
| **Thermistor** (NTC) | R **drops** as temp rises (PTC: rises) | thermometers |
| **LDR / photoresistor** | R **drops** in light | night lights |
| **Varistor (MOV)** | R drops at high V | surge protectors |
| Fusible resistor | opens on overload | protection |

**Passive** parts (resistor, capacitor, inductor) can't amplify; **active** parts (transistor, op-amp, ICs) need power to control/amplify. **Diodes:** textbooks disagree, but SO tests treat them as **not passive** (semiconductor) — BullSO 2026 Q7 key: transistor **and** diode are the non-passive parts.
:::

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §21.2 (EMF, internal resistance), §21.4 (voltmeters, ammeters), §21.5 (null measurements, Wheatstone bridge); <i>Lessons in Electric Circuits</i> Vol. I ch. 8.</div>

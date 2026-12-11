<!-- page: LAB 1 · Mystery resistor (voltage only) | rule: R-II.c.i | index: mystery resistor; unknown resistor; voltage-only measurement; LAB 1; series reference resistor; ratio method, resistor -->

:::plain In plain words
Two resistors in series carry the **same current**, so the **bigger resistor gets the bigger share of the voltage**. Measure both voltages. The mystery resistor = the known one × the voltage ratio.
:::

**Task:** find R_x using **only voltage measurements** (no ohmmeter, no ammeter).

:::cols2
### Principle
Put R_x **in series** with a **known** R_k. Same current flows through both → I = V_k/R_k = V_x/R_x →
**R_x = R_k · V_x / V_k**
If you can't measure V_x directly: **V_x = V_s − V_k** (KVL).

### Steps
1. Read R_k's colour code (note tolerance). Pick R_k **close in size** to R_x if you have a choice (both voltages ≈ half of V_s → best precision).
2. Build: V_s + → R_k → R_x → V_s −.
3. Meter on **V⎓**, best range. Measure **V_s**, **V_k**, **V_x** (all digits + units).
4. Check KVL: V_k + V_x ≈ V_s.
5. Compute R_x; round to sig figs of the meter readings; state the likely standard value.
6. Repeat with a different R_k or supply if time allows → average.

### Traps
- Using the ohmmeter when told not to (lost points).
- Meter loading with MΩ resistors → readings low (M5). Use R_k ≤ 100 kΩ if possible.
- Forgetting R_k's tolerance → state ± (e.g. ±5 %).
:::

### Data table
| Quantity | Reading | Unit | Range |
|---|---|---|---|
| R_k (colour / given) | 1.00 k (brown black red gold) | Ω | ±5 % |
| V_s | 9.02 | V | 20 V |
| V_k | 4.12 | V | 20 V |
| V_x | 4.90 | V | 20 V |

### Worked example {{check:LAB-1}}
R_x = 1000 Ω × 4.90 V / 4.12 V = **1190 Ω = 1.19 kΩ** (likely a 1.2 kΩ E12 part, −0.9 %). KVL check: 4.12 + 4.90 = **9.02 V** = V_s ✔. With R_k ±5 %: R_x is between **1130 Ω and 1250 Ω**. Current: I = 4.12/1000 = **4.12 mA**.

### Second example: only V_s and V_k can be measured {{check:LAB-1b}}
R_k = 470 Ω, V_s = 5.00 V, V_k = 1.62 V → V_x = 5.00 − 1.62 = **3.38 V** → R_x = 470 × 3.38 / 1.62 = **981 Ω** (probably a 1.0 kΩ part).
**Common mistake:** putting V_s in place of V_x: 470 × 5.00 / 1.62 = **1451 Ω** — wrong by about **48 %**.

:::ruled Measured values / notes
:::

<!-- page: LAB 2 · Power supplied to a circuit | rule: R-II.c.ii | index: power supplied; measuring power; LAB 2; sense resistor; ammeter method; power check -->

:::plain In plain words
**Power = voltage × current.** Measure the battery's real voltage and the total current, then multiply. **Check:** the parts' powers should add up to the same number.
:::

**Task:** find the power the source delivers to a circuit.

:::cols2
### Principle
**P = V_s · I_total** (V_s = **measured** terminal voltage, not the label). Cross-check: **ΣP = Σ I²R = Σ V²/R** of the parts.

### Getting I_total (pick one)
- **Ammeter:** break the main line, meter in **series** (red lead in mA jack, dial mA⎓). Move the lead back afterwards!
- **Voltage only:** measure V across a **known series resistor** in the main line: I = V_R / R.

### Steps
1. Measure V_s across the source **while connected** (loaded).
2. Measure I_total (ammeter or V_R/R).
3. P = V_s × I; give mW or W with sig figs.
4. Cross-check with each part's I²R or V²/R; they should add up (within a few %).

### Traps
- Battery label (9 V) ≠ measured terminal voltage (8.6 V under load).
- Ammeter across the battery = short (blows the fuse, hot battery).
- mA → A before multiplying.
:::

### Data table & worked example {{check:LAB-2}}
Circuit: battery → 220 Ω → 330 Ω → battery.
| Measurement | Value |
|---|---|
| V_s (loaded) | 5.98 V |
| V across 220 Ω | 2.40 V |
| V across 330 Ω | 3.58 V |
I = 2.40 V / 220 Ω = **10.9 mA**. **P = 5.98 × 0.01091 = 65.2 mW**.
Check: P₂₂₀ = 2.40²/220 = **26.2 mW**, P₃₃₀ = 3.58²/330 = **38.8 mW**, sum **65.0 mW** ✔ (within 0.3 %).

### Second example: ammeter method {{check:LAB-2b}}
Measured V_s = 8.74 V (label says 9 V) and I = 23.6 mA (meter in series): **P = 8.74 × 0.0236 = 0.206 W (206 mW)**.
**Common mistake:** using the label voltage: 9 × 0.0236 = **212 mW** — about **3 %** too high.

:::ruled Measured values / notes
:::

<!-- page: LAB 3 · Two LEDs equally bright | rule: R-II.c.iii | index: LEDs equally bright; equal brightness; LAB 3; LEDs in series; LED current sharing -->

:::plain In plain words
LED brightness depends on **current**. Put both LEDs **in a line (series)**. With only one path, they must get the **same current**, so they glow the same.
:::

**Task:** with wires, batteries, resistors and 2 LEDs, make the LEDs **equally bright**.

:::cols2
### Principle
**Brightness depends on current.** Equal current → equal brightness (identical LEDs).
- **Best: LEDs in SERIES** with one resistor — the **same current** must flow through both.
  **R = (V_s − V_f1 − V_f2) / I**.
- **Alternative:** two parallel branches, **each LED with its own resistor** sized for the same current: R₁ = (V_s − V_f1)/I, R₂ = (V_s − V_f2)/I.
- **Never** two LEDs in parallel on one shared resistor (unequal V_f → one hogs the current).

### Steps
1. Identify anode (long leg) / cathode (flat side). Measure each V_f in diode mode if allowed.
2. Check V_s > V_f1 + V_f2 + ~1 V for the series method; otherwise use separate branches.
3. Choose R from the formula; round **up** to an available value.
4. Build, then **measure the current** (or V across each resistor) to show they are equal.
5. Report: circuit diagram, R used, I through each LED.

### Traps
- Reversed LED (no light). No resistor → burnt LED.
- Different colours: the same current gives **equal current**, but the eye is most sensitive to green-yellow light (CIE photopic curve peaks at 555 nm), so green can *look* brighter at the same current — state "equal current = equal brightness for identical LEDs".
:::

### Worked example {{check:LAB-3}}
9.0 V battery, two red LEDs (V_f ≈ 2.0 V), resistors 220 Ω, 330 Ω, 470 Ω available.
- Series: needed R = (9.0 − 4.0)/0.020 = **250 Ω** → 220 Ω gives **23 mA** (above 20 mA) → choose **330 Ω** → I = 5.0/330 = **15 mA** in both LEDs ✔ equal.
- Separate branches with 330 Ω each: I = (9.0 − 2.0)/330 = **21 mA** each (also equal; uses more current: **42 mA** total).

### Second example: different colours → separate resistors {{check:LAB-3b}}
5.0 V supply, red (V_f 2.0 V) and green (V_f 3.2 V), 15 mA each: R_red = (5.0 − 2.0)/0.015 = **200 Ω**, R_green = (5.0 − 3.2)/0.015 = **120 Ω**. In series they would need 2.0 + 3.2 = **5.2 V** > 5.0 V — impossible, so use two branches.

:::ruled Measured values / notes
:::

<!-- page: LAB 4 · USB charger label & charge time | rule: R-II.c.iv | index: USB charger; charger label; USB power delivery; USB-PD; USB output power levels; charge time; LAB 4; power bank; mAh vs Wh; 5V 2A; label symbols input output; charging efficiency -->

:::plain In plain words
The label gives volts and amps. **Watts = volts × amps.** Charge time ≈ how much the battery holds ÷ how fast the charger fills it.
:::

**Task:** read a USB charger label, list its output power levels, calculate a charge time.

:::cols2
### Reading the label
| Text | Meaning |
|---|---|
| **Input: 100–240V~ 50/60Hz 1.5A** | AC from the wall (worldwide); max input current |
| **Output: 5V⎓3A** | **DC** output, 5 V at up to 3 A → **15 W** |
| 9V⎓3A, 15V⎓3A, 20V⎓3.25A | **USB-PD** levels (charger negotiates with the device) |
| PPS 3.3–21V⎓3A | programmable supply (fine steps) |
| "65W max" / "Total 65W" | maximum total output |
| **⎓** = DC, **~** = AC; ⧈/□ in □ = double insulated; CE, UL, FCC marks | |

**P = V × I** for each output line. USB standard levels: USB 2.0 5 V 0.5 A (2.5 W), USB 3.0 5 V 0.9 A (4.5 W), USB-C 5 V 3 A (15 W), USB-PD up to 20 V 5 A = 100 W (SPR); PD 3.1 EPR adds 28/36/48 V → up to 240 W (48 V 5 A) (usb.org).

### Charge time
1. Battery energy **Wh = V_nominal × Ah** (phone Li-ion ≈ 3.7–3.85 V; mAh ÷ 1000 = Ah).
2. **t = Wh / (P_charger × efficiency)**. Use the efficiency the task gives; if none, assume 100 % (ideal) and **write that assumption down**.
3. Convert hours → minutes (× 60).
- **Or** in charge units: t = Ah / A — only valid if the current is at the **battery's** voltage.
- Li-ion charges in a fast **constant-current** stage, then a slower **constant-voltage** stage near full (Battery University BU-409) — so the simple formula is a **minimum** time.

### Traps
- **mAh at 3.7 V ≠ mAh at 5 V.** Convert through **Wh**.
- Input (AC) current ≠ output current.
- Device may accept less power than the charger can give → use the **smaller** of the two.
:::

### Worked example {{check:LAB-4}}
Label: 5V⎓3A · 9V⎓3A · 15V⎓3A · 20V⎓3.25A → **15 W, 27 W, 45 W, 65 W**.
Phone battery 4500 mAh, 3.85 V: E = 3.85 × 4.500 = **17.3 Wh**.
- At 27 W, ideal: t = 17.3/27 = 0.642 h = **38.5 min**. At 85 % efficiency: 17.3/(27 × 0.85) = 0.755 h = **45 min**.
- At 5 V 2 A (10 W), ideal: **1.73 h** (104 min).
- Power bank "10 000 mAh" at 3.7 V = **37 Wh** → at 5 V it can give at most 37/5 = **7.4 Ah (7400 mAh)**.

### Second example: laptop {{check:LAB-4b}}
60 Wh laptop battery on the 65 W level: t = 60/65 = 0.923 h = **55 min** (ideal). At 20 V that power is 65/20 = **3.25 A** — matches the label line.

:::ruled Measured values / notes
:::

<!-- page: LAB 5 · Logic circuit from a truth table | rule: R-II.c.v | index: logic circuit from truth table; building logic circuits; LAB 5; XOR from NAND wiring; 7400 wiring example; testing logic circuits -->

:::plain In plain words
Turn the truth table into gates: find the rows that give 1, build them, then test **every row** with the LED.
:::

**Task:** build a gate circuit that matches a given truth table.

:::cols2
### Steps
1. **Expression:** SOP from the 1-rows (M8 p. "Truth table → expression"). Recognize common ones: 0110 = **XOR**, 1001 = XNOR, 0001 = AND, 0111 = OR, 1110 = NAND, 1000 = NOR.
2. **Simplify** (laws/K-map). Count gates; match to the **ICs provided** (often only 7400 NAND → convert, M8 universal page).
3. **Pin plan on paper**: write gate number and pin for every connection (M10 pinouts).
4. **Power the chip:** pin 14 → +, pin 7 → −. Notch toward the left.
5. **Inputs** from switches/jumpers with pull-downs; **output** → LED + 330 Ω → GND.
6. **Test every row**; fill the "observed" column. Fix any mismatch before calling the ES.

### Traps
Floating inputs; chip backwards; 7402 pin order; forgetting chip power; LED backwards (looks like "always 0").
:::

### Worked example: target = XOR, only a 7400 (4 NAND) {{check:LAB-5}}
| A | B | Y wanted | N = (AB)′ | P = (A·N)′ | Q = (B·N)′ | Y = (P·Q)′ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 | 1 | **0** |
| 0 | 1 | 1 | 1 | 1 | 0 | **1** |
| 1 | 0 | 1 | 1 | 0 | 1 | **1** |
| 1 | 1 | 0 | 0 | 1 | 1 | **0** |
**Pin plan (7400):** A → pins 1 & 4; B → pins 2 & 9; gate 1 output **pin 3 (N)** → pins 5 & 10; gate 2 out **pin 6 (P)** → pin 12; gate 3 out **pin 8 (Q)** → pin 13; **Y = pin 11** → LED. Pin 14 +5 V, pin 7 GND.

<!-- page: LAB 5b · Name any 2-input truth table + observation table | rule: R-II.c.v -->

:::plain In plain words
Read your output column top to bottom (for AB = 00, 01, 10, 11) and find it below to see which gate it is.
:::

### Recognize any 2-input truth table (all 16) {{check:LAB-5T}}
| Y for AB = 00 01 10 11 | Expression | Build |
|---|---|---|
| 0000 | 0 | constant 0 (tie to GND) |
| 0001 | A·B | **AND** |
| 0010 | A·B′ | A and not B |
| 0011 | A | just wire A |
| 0100 | A′·B | B and not A |
| 0101 | B | just wire B |
| 0110 | A ⊕ B | **XOR** (inputs differ) |
| 0111 | A + B | **OR** |
| 1000 | (A + B)′ | **NOR** |
| 1001 | (A ⊕ B)′ | **XNOR** (inputs equal) |
| 1010 | B′ | NOT B |
| 1011 | A + B′ | A or not B |
| 1100 | A′ | NOT A |
| 1101 | A′ + B | not A, or B |
| 1110 | (A·B)′ | **NAND** |
| 1111 | 1 | constant 1 (tie to Vcc) |

### Observation table (fill in)
| A | B | Y expected | Y observed (LED) |
|---|---|---|---|
| 0 | 0 | | |
| 0 | 1 | | |
| 1 | 0 | | |
| 1 | 1 | | |


<!-- page: LAB 6 · Troubleshoot a faulty circuit | rule: R-II.c.vi | index: troubleshooting; faulty circuit; finding faults; LAB 6; open fault; short fault; node voltage tracing; half-splitting -->

:::plain In plain words
Be a detective. Check the obvious stuff first, then measure voltages step by step from + to −.

- **Full voltage** across one part, ~0 across the others → that part is **open** (broken path).
- **Zero** across a part that should have some → that part is **shorted**.
:::

**Task:** find (and usually fix and explain) what's wrong with a circuit.

### Systematic method
1. **Look:** polarity (battery, LEDs, diodes), parts in the right columns, rail splits, IC notch/power, loose or missing jumpers, wrong resistor colours.
2. **Source:** measure the supply **at the board rails** (dead battery? broken lead?).
3. **Trace node voltages** from + to − with black on GND. Voltage should drop **only across parts**.
4. **Interpret** (series circuit, current should flow):
   - Full V_s **across one part**, ~0 across others → that part is **OPEN**.
   - **0 V across a part** that should drop voltage → it is **SHORTED** (or bypassed).
   - Same voltage on both ends of a wire = wire OK; different = **broken wire**.
5. **Power off**, continuity-test suspect wires/switches; ohm-check suspect resistors (out of circuit).
6. **Half-splitting:** test the middle of the chain; the fault is in the half that's wrong.
7. **Fix one thing at a time**, re-test, and **write down each fault + evidence** (points!).

### Fault table
| Symptom | Measure | Fault |
|---|---|---|
| Whole series string dead | V_s across one part | that part **open** |
| One bulb dark, others brighter | ~0 V across dark bulb | dark bulb **shorted** |
| LED dark, V across it = V_s − tiny | LED reversed or open | flip / replace |
| Reading 0 V everywhere | V at rails = 0 | dead battery / rail split / supply not connected |
| Logic output wrong in some rows | input pin voltages | floating input, wrong pin, missing Vcc/GND |
| Meter shows 0 A in every circuit | — | **meter's mA fuse blown** |

### Worked example {{check:LAB-6}}
9.0 V battery with R1 = 1.0 kΩ, R2 = 2.0 kΩ, R3 = 3.0 kΩ in series. **Expected:** I = 1.5 mA, V1 = **1.5 V**, V2 = **3.0 V**, V3 = **4.5 V**.
- **Measured** V1 = 0, V2 = 9.0 V, V3 = 0 → **R2 is open** (no current, all voltage across the gap).
- **Measured** V1 = 2.25 V, V2 = 0, V3 = 6.75 V → **R2 is shorted** (I = 9.0/4000 = **2.25 mA**).

### Second example: parallel branches {{check:LAB-6b}}
9.0 V across two 1.0 kΩ resistors in parallel. Expected total current = 9.0/500 = **18 mA**; measured **9.0 mA** → only one branch conducts → the other branch is **open** (check its jumpers/legs).

:::ruled Measured values / notes
:::

<!-- page: LAB 7 · 3-way switch with SPDT switches | rule: R-II.c.vii | index: 3-way switch, building; wiring SPDT switches; LAB 7; identify SPDT common pin; travelers, wiring -->

:::plain In plain words
Two switches, one light, like on a staircase.

1. Find each switch's middle (**COM**) pin first.
2. Battery + → COM of switch 1.
3. Wire switch 1's two outer pins to switch 2's two outer pins.
4. COM of switch 2 → LED → resistor → battery −.
:::

**Task:** wire a lamp/LED so **either of two SPDT switches** turns it on or off. (Diagram: M6 "3-way & 4-way" page.)

:::cols2
### Steps
1. **Find each switch's COM pin** (power off, continuity mode): COM beeps to one outer pin in one position and to the **other** outer pin in the other position. Outer pins never connect to each other. (Usually COM = middle pin.)
2. Battery **+ → COM of SW1**.
3. SW1 outer pin X → **traveler 1** → SW2 outer pin X; SW1 outer pin Y → **traveler 2** → SW2 outer pin Y.
4. **COM of SW2 → LED anode → resistor → battery −** (LED needs its resistor: e.g. 330 Ω at 5–9 V).
5. **Test all 4 combinations** and record.

### Traps
- Using an **outer pin as COM** → lamp only works for some positions.
- Forgetting the LED resistor.
- Breadboard switch pins in the **same column** (shorted).
:::

### Test table (fill in) {{check:LAB-7}}
| SW1 | SW2 | Expected | Observed |
|---|---|---|---|
| up | up | ON | |
| up | down | OFF | |
| down | up | OFF | |
| down | down | ON | |
Flip **either** switch from any state → LED changes. (If your "ON" rows are the other two, it's the same circuit with one switch mounted the other way — still correct.) Explain: lamp = S1 **XNOR** S2.

### Common mistake
Wiring the battery to an **outer** pin of SW1: the lamp then works only with SW1 in one position. Fix: re-check COM with continuity (step 1).

:::ruled Measured values / notes
:::

<!-- page: LAB 8 · Build a specified equivalent resistance | rule: R-II.c.viii | index: build an equivalent resistance; specified resistance; LAB 8; resistor network design; using all resistors; target resistance; R_eq search -->

:::plain In plain words
A puzzle: combine resistors to hit a target.

- **Series** adds up (bigger).
- **Parallel** gives less than the smallest.
- Try combinations on paper, then **measure** with the ohmmeter to prove it.
:::

**Task:** connect given resistors so the network between two terminals equals a target R.

:::cols2
### Method
1. Measure (or read) **every** resistor; write the values.
2. Quick bounds: **all series = maximum**, **all parallel = minimum**. Target must be between.
3. Try patterns (n = number of resistors):
   - A + B; A ‖ B; A + (B ‖ C); A ‖ (B + C); (A + B) ‖ (C + D); A + B + (C ‖ D); A ‖ (B + C + D) …
   - Use the **R₁ ‖ R₂ table** and the identical-resistor table (M5).
4. Look for "**a ‖ a = a/2**" and "**target × 2 in parallel with itself**" tricks.
5. Build; **ohmmeter across the two terminals, power OFF**; record. Compare with % error; allow for tolerance.
6. Draw the network clearly with values and show the step-by-step R_eq math.

### Traps
Measuring with the battery still connected; leaving a resistor unused when told "use all"; two leads in one column (shorted); tolerance (±5 % parts can't hit a target exactly).
:::

### Worked example (Berkeley 2026 lab) {{check:LAB-8}}
Given 100 Ω, 200 Ω, 50 Ω, 50 Ω; target **100 Ω**, use all four, at least one parallel and one series part.
- 100 + 50 + 50 = **200 Ω** (series) → in **parallel with 200 Ω**: 200 ‖ 200 = **100 Ω** ✔.
- Other targets from the same set: 50 ‖ 50 = **25 Ω**; 100 ‖ 200 = **66.7 Ω**; 100 + 50 ‖ 50 = **125 Ω**; all in series = **400 Ω**; all in parallel = **18.2 Ω**.
- From identical 100 Ω parts: **150 Ω** = 100 + (100 ‖ 100); **75 Ω** = 100 ‖ (100 + 100 + 100); **66.7 Ω** = 100 ‖ 200 (2 in series).

### Second example {{check:LAB-8b}}
Target **150 Ω** from 100, 220, 330, 470 Ω (any number): **220 ‖ 470 = 150 Ω** (149.9). Or 100 + (100 ‖ 100) if two 100 Ω parts are given.

:::ruled Measured values / notes
:::


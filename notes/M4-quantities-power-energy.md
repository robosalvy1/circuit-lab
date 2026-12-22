# M4 — Current, Voltage, Resistance, Power, Energy

Binder: tab M4

> **Rule:** R3.c.iv · **Priority:** ★★★ · **Level:** regional
> **Scope boundary:** Ohm's law is linear (ohmic) only; diodes/LEDs are in M7. No temperature coefficients with numbers, no AC power (power factor, RMS), no capacitor or inductor energy.

**Why this module matters.** Almost every question in M5 (circuits) ends with "…and what is the power?" If you
know Ohm's law and the three power formulas cold, you save about 30 seconds every time you would have looked them up.
Fifty minutes goes fast.

## Key ideas

### 1. The water-pipe picture
Think of a circuit as water in a closed loop of pipes.

- **Voltage** is the *push* (water pressure). A battery is the pump.
- **Current** is *how much water flows past a point each second*.
- **Resistance** is *how narrow the pipe is*. A narrower pipe lets less water through for the same push.

### 2. Charge and current
- **Charge (Q)** is the "amount of electricity". Unit: **coulomb (C)**.
- **Current (I)** is charge moving past a point per second: **I = Q / t**. Unit: **ampere (A)**, and 1 A = 1 C every second.
- Small currents use **mA** (milliamp): 1 mA = 0.001 A. So 250 mA = 0.250 A.

**Which way does it go?** Long ago, scientists *decided* current flows from the **+** side of a battery to the **−** side.
That is **conventional current**, and every formula and diode arrow uses it. In a copper wire the things that actually move are
**electrons**, and they go the **opposite way** (− to +). Both pictures give the same math. If a test asks
"do electrons move in the same direction as conventional current?" the answer is **no**.

### 3. Voltage
**Voltage (V)** is the energy given to each coulomb of charge: **V = E / Q**, so 1 volt = 1 joule per coulomb.
Voltage is always measured **between two points** ("across" a part), so it is also called **potential difference**.

- **EMF** is what a battery would show with *nothing connected*. Once current flows, the voltage at its terminals is a bit lower
  because of the battery's own tiny internal resistance. (Detail in M5.)

### 4. Resistance and Ohm's law
**Resistance (R)** tells how much a part fights the current. Unit: **ohm (Ω)**.

**Ohm's law:  V = I × R**   (volts = amps × ohms). Rearranged: **I = V / R** and **R = V / I**.

- For an **ohmic** part (a normal resistor or a wire), R stays the same, so a graph of current against voltage is a **straight line through the origin**.
  On an **I-vs-V** graph the **slope = 1/R**, so a steeper line means a *smaller* resistance.
- **Non-ohmic** parts (diode, LED, bulb filament, thermistor) give a curve. Their R changes with conditions.
- **Conductance** is G = 1/R, unit **siemens (S)**. High conductance = easy flow.

### 5. What changes a wire's resistance (R = ρ·L/A)
Resistance of a wire depends on its **material (ρ, resistivity)**, its **length L**, and its **cross-section area A**:

- **Longer wire → more R** (a longer pipe). Double the length, double the R.
- **Thicker wire → less R** (a wider pipe). Double the area, half the R. Double the *diameter* means 4× the area, so R is divided by 4.
- **Copper** is a great conductor (low ρ). **Nichrome** has a much higher ρ, which is why heaters use it.
- **Hotter metal → more R** (qualitative only). A **superconductor** has R = 0 below a critical temperature.
- AWG gauge numbers run backwards: **bigger gauge number = thinner wire = more R**.

### 6. Power: how fast energy is used
**Power (P)** is energy used per second. Unit: **watt (W)**, and 1 W = 1 joule per second.

**P = I × V = I² × R = V² / R**

These are the *same* formula wearing three outfits (substitute V = IR to switch). Pick the one whose
two inputs you already know:

| You know | Use | Units |
|---|---|---|
| I and V | P = I·V | A × V = W |
| I and R | P = I²·R | A² × Ω = W |
| V and R | P = V²/R | V² / Ω = W |

A rating such as "60 W, 120 V" means the part uses 60 W when it has 120 V across it. From a rating you can get
**I = P / V** and **R = V² / P**.

**Brightness tracks power.** The part with more power glows brighter.

### 7. Energy and cost
**Energy (E) = Power × time:  E = P·t.**

- With P in **watts** and t in **seconds**, E is in **joules (J)**.
- The electric company uses the **kilowatt-hour (kWh)**: P in kW times t in hours.
- **1 kWh = 1000 W × 3600 s = 3 600 000 J.**
- **Cost = kWh × price per kWh.**

### 8. Batteries: capacity, runtime, efficiency
- **Capacity** is in **Ah** or **mAh** (charge). 1 Ah = 1000 mAh = 3600 C.
- **Battery energy (Wh) = V × Ah** (use the battery's stated voltage).
- **Runtime (h) = capacity (Ah) ÷ current (A)**.
- **Efficiency = useful power out ÷ power in** (× 100 %). The rest is lost as heat.

### 9. "What if it doubles?" (ratio thinking)
Choose the formula that contains the thing that changes and the thing that stays fixed.

| Change | Effect on power |
|---|---|
| Voltage ×2, same R | P = V²/R → **×4** |
| Voltage ×3, same R | **×9** |
| Resistance ×2, same V | P = V²/R → **÷2** |
| Current ×2, same R | P = I²R → **×4** |
| Time ×2 | same power, **energy ×2** |

## Formulas

| Quantity | Formula | Units | When to use |
|---|---|---|---|
| Current | I = Q / t | A = C/s | charge and time known |
| Charge | Q = I·t | C | e.g. battery charge used |
| Voltage | V = E / Q | V = J/C | energy per charge |
| Ohm's law | V = I·R (I = V/R, R = V/I) | V, A, Ω | any resistor |
| Conductance | G = 1 / R | S | "how easily it conducts" |
| Wire resistance | R = ρ·L/A | Ω | compare wires (use ratios) |
| Power | P = I·V = I²·R = V²/R | W | pick by what you know |
| Energy | E = P·t | J (W·s) or kWh (kW·h) | how much used |
| Cost | cost = kWh × rate | $ | bills |
| Battery energy | E(Wh) = V × Ah | Wh | battery size |
| Runtime | t = capacity ÷ current | h | battery life |
| Efficiency | η = P_out / P_in | % | loss as heat |

## Worked examples

### Example 1 — Ohm's law, three ways
**Problem.** (a) A 9.0 V battery drives a 18 Ω resistor. What current flows? (b) What resistance draws 2.0 A from 12 V? (c) What voltage is across a 330 Ω resistor carrying 20 mA?

**Solution.**
(a) I = V / R = 9.0 V / 18 Ω = **0.50 A**.
(b) R = V / I = 12 V / 2.0 A = **6.0 Ω**.
(c) Change 20 mA to 0.020 A first. V = I·R = 0.020 A × 330 Ω = **6.6 V**.

**Check.** `python3 -I -c 'print(9.0/18, 12/2.0, 0.020*330)'` prints `0.5 6.0 6.6000000000000005` (the extra digits are computer rounding noise).

### Example 2 — A bulb's rating
**Problem.** A lamp is marked 60 W, 120 V. Find its current and resistance when it is working normally.

**Solution.**
Current: I = P / V = 60 W / 120 V = **0.50 A**.
Resistance: R = V² / P = (120 V)² / 60 W = 14 400 / 60 = **240 Ω**.
Cross-check with Ohm's law: V / I = 120 / 0.50 = 240 Ω. ✔

**Check.** `python3 -I -c 'print(60/120, 120**2/60, 120/0.5)'` prints `0.5 240.0 240.0`.

### Example 3 — Energy and cost
**Problem.** A 100 W bulb runs for 24 h. Electricity costs $0.15 per kWh. How much energy (kWh) and what cost?

**Solution.**
Change to kW: 100 W = 0.100 kW.
E = P·t = 0.100 kW × 24 h = **2.4 kWh**.
Cost = 2.4 kWh × $0.15/kWh = **$0.36**.
In joules, E = 100 W × (24 × 3600 s) = 8 640 000 J = 2.4 × 3 600 000 J ✔.

**Check.** `python3 -I -c 'print(0.100*24, 0.100*24*0.15, 100*24*3600/3.6e6)'` prints `2.4000000000000004 0.36000000000000004 2.4` (long decimals are just rounding noise).

### Example 4 — Which power formula?
**Problem.** A 4.0 Ω heater element carries 3.0 A. How much power does it use, and how much heat per minute?

**Solution.**
You know I and R, so use P = I²R = (3.0 A)² × 4.0 Ω = 9.0 × 4.0 = **36 W**.
Per minute: E = P·t = 36 W × 60 s = **2160 J** (2.2 kJ to 2 sig figs).
Voltage, if wanted: V = IR = 3.0 × 4.0 = 12 V; then P = IV = 3.0 × 12 = 36 W ✔.

**Check.** `python3 -I -c 'print(3.0**2*4.0, 36*60, 3.0*12)'` prints `36.0 2160 36.0`.

### Example 5 — What if the voltage doubles?
**Problem.** A resistor uses 5.0 W. (a) The voltage across it is tripled. (b) Instead, the resistance is halved at the same voltage. New power in each case?

**Solution.**
(a) P = V²/R, and V is ×3, so P is ×3² = ×9 → 5.0 × 9 = **45 W**.
(b) R is ×½, so P = V²/R is ×2 → **10 W**.

**Check.** `python3 -I -c 'print(5.0*3**2, 5.0/0.5)'` prints `45.0 10.0`.

### Example 6 — Battery energy and runtime
**Problem.** A 2000 mAh, 3.7 V battery powers a device drawing a steady 250 mA. (a) Stored energy in Wh? (b) Runtime? (c) A charger draws 12 W and delivers 10 W. Efficiency?

**Solution.**
(a) 2000 mAh = 2.000 Ah. E = V × Ah = 3.7 × 2.000 = **7.4 Wh**.
(b) Runtime = capacity / current = 2000 mAh / 250 mA = **8.0 h**.
(c) η = 10 / 12 = 0.833 → **83 %**; the missing 2 W is heat.

**Check.** `python3 -I -c 'print(3.7*2.0, 2000/250, round(10/12*100,1))'` prints `7.4 8.0 83.3`.

### Example 7 — Wire ratios (no calculator)
**Problem.** A wire has resistance R. What is the resistance of a wire of the same metal that is 3 times as long and has half the cross-section area?

**Solution.** R = ρL/A. L ×3 makes R ×3. A ×½ makes R ×2 (dividing by ½). Together: **6R**.

**Check.** `python3 -I -c 'print(3/0.5)'` prints `6.0`.

## Try it
(Cover the answers, work each one on paper, then check.)

1. A 5.0 Ω resistor has 15 V across it. Current?
2. A 1200 W hair dryer runs on 120 V. Current drawn?
3. Energy in kWh and cost if a 2000 W heater runs 3.0 h at $0.20/kWh?
4. A resistor with 0.50 A through it dissipates 12 W. What is its resistance?
5. The current through a fixed resistor is doubled. By what factor does its power change?

**Answers.**
1. I = 15 / 5.0 = **3.0 A**.
2. I = P / V = 1200 / 120 = **10 A**.
3. E = 2.0 kW × 3.0 h = **6.0 kWh**; cost = 6.0 × 0.20 = **$1.20**.
4. P = I²R → R = P / I² = 12 / 0.25 = **48 Ω**.
5. P = I²R, so **×4**.

Check: `python3 -I -c 'print(15/5.0, 1200/120, 2.0*3.0, 2.0*3.0*0.20, 12/0.5**2, 2**2)'` prints `3.0 10.0 6.0 1.2000000000000002 48.0 4`.

## Quick reference

| Prefix | Meaning | Example |
|---|---|---|
| k (kilo) | ×1000 | 4.7 kΩ = 4700 Ω |
| m (milli) | ÷1000 | 250 mA = 0.250 A |
| µ (micro) | ÷1 000 000 | 50 µA = 0.000050 A |

| Water pipe | Electricity | Unit |
|---|---|---|
| pressure | voltage | volt (V) |
| flow rate | current | ampere (A) |
| narrowness | resistance | ohm (Ω) |
| work done per second | power | watt (W) |

## Common mistakes
- Forgetting to convert **mA to A** (or kW to W) before multiplying. Convert first.
- Using P = V·I when you only know R and I (fine, but P = I²R is one step). Pick the formula that uses what you have.
- **Squaring** wrong: P = I²R means (I)² × R, not (I × R)².
- Mixing **kWh and joules**. 1 kWh = 3 600 000 J.
- Saying electrons flow the *same* way as conventional current. They flow the **opposite** way.
- Thinking doubling the voltage doubles the power. It **quadruples** it (same R).
- For wires: doubling the *diameter* divides R by **4**, not 2.

## Out of scope — do not study
- AC power, RMS, power factor (not in M4; see M3 for the AC/DC basics only).
- Capacitor or inductor energy, magnetism, transistors.
- Numerical temperature coefficients; the Shockley diode equation (M7, qualitative only).

## Sources
- Rule R3.c.iv (`docs/01-rules-2027-circuit-lab-b.md`); syllabus M4 (`docs/03-syllabus.md`).
- OpenStax *College Physics 2e* §20.1 to §20.4 (current, Ohm's law, resistivity, power and energy).
- Binder pages for M4 (`binder/M4-quantities.md`). All numbers re-computed by the inline Python checks above.

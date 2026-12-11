<!-- page: SI prefixes & unit conversions | rule: R3.b | index: SI prefixes; prefixes, SI; giga (G); mega (M); kilo (k); milli (m); micro (µ); nano (n); pico (p); unit conversions; conversions, unit; mA to A; kΩ to Ω; kWh to J; mAh to Ah; scientific notation; engineering notation; minutes to seconds -->

:::plain In plain words
A **prefix** is a little word in front of a unit that means "multiply by this."

- **kilo (k)** = 1000. A kilometer is 1000 meters, so **1 kΩ = 1000 Ω**.
- **milli (m)** = one-thousandth. **1 mA = 0.001 A**, a thousandth of an amp.
- **Test tip:** turn everything into plain units (A, V, Ω, s) **before** you use a formula. Bigger unit → smaller number.
:::

| Prefix | Symbol | × | Power | Example | Say it |
|---|---|---|---|---|---|
| **giga** | G | 1 000 000 000 | 10⁹ | 1 GW power plant | billion |
| **mega** | M | 1 000 000 | 10⁶ | 1 MΩ resistor = 1 000 000 Ω | million |
| **kilo** | k | 1 000 | 10³ | 4.7 kΩ = 4700 Ω | thousand |
| (none) | — | 1 | 10⁰ | 1 Ω, 1 A, 1 V | |
| **centi** | c | 0.01 | 10⁻² | 1 cm = 0.01 m (wire length) | hundredth |
| **milli** | m | 0.001 | 10⁻³ | 20 mA = 0.020 A | thousandth |
| **micro** | µ (u) | 0.000 001 | 10⁻⁶ | 3.3 µA = 3.3×10⁻⁶ A | millionth |
| **nano** | n | 0.000 000 001 | 10⁻⁹ | 5 ns | billionth |
| **pico** | p | 10⁻¹² | 10⁻¹² | 1 ps = 10⁻¹² s (rare in this event) | trillionth |

:::box Converting in 2 steps
**To base unit:** multiply by the prefix value. 250 mA = 250 × 10⁻³ A = **0.250 A**.
**From base unit:** divide by the prefix value. 0.0047 A = 0.0047 / 10⁻³ mA = **4.7 mA**.
Moving **down** the table (k → base → m) → number gets **bigger** ×1000 per step. Moving **up** → ÷1000 per step.
:::

| Quick conversions | | |
|---|---|---|
| 1 A = 1000 mA = 10⁶ µA | 1 kΩ = 1000 Ω | 1 MΩ = 1000 kΩ = 10⁶ Ω |
| 1 V = 1000 mV | 1 kV = 1000 V | 1 W = 1000 mW; 1 kW = 1000 W |
| 1 h = 60 min = **3600 s** | 1 min = 60 s | 1 day = 86 400 s |
| 1 Ah = 1000 mAh = **3600 C** | 1 mAh = 3.6 C | 1 Wh = **3600 J** |
| 1 kWh = **3.6×10⁶ J** = 3.6 MJ | 1 J = 1 W·s | 1 eV = 1.602×10⁻¹⁹ J |
| 1 m = 100 cm = 1000 mm | 1 mm² = 10⁻⁶ m² | 1 cm² = 10⁻⁴ m² |

### Ex M0-1 · Conversions {{check:M0-1}}
- 4.7 kΩ → Ω: 4.7 × 1000 = **4700 Ω**
- 250 mA → A: 250 ÷ 1000 = **0.250 A**
- 1.5 kWh → J: 1.5 × 3.6×10⁶ = **5.4×10⁶ J**
- 2000 mAh → C: 2.000 Ah × 3600 s/h = **7200 C**
- 0.000 33 A → µA: 0.000 33 × 10⁶ = **330 µA**

**Calculator:** type 10⁻³ as `E-3` (TI: `2nd ,` = `ᴇ`). 4.7 kΩ = `4.7E3`. Use ENG mode to see answers with prefixes.

<div class="src">Sources: NIST SP 811 / SI Brochure (BIPM) prefixes; 1 kWh = 3.6 MJ by definition (1 W·s = 1 J).</div>

<!-- page: Physical constants | rule: R3.c.iv, R3.b | index: constants; elementary charge e; Coulomb constant k; permittivity of free space ε₀; electron mass; proton mass; electrons per coulomb; eV, electron-volt -->

:::plain In plain words
**Constants** are numbers that never change. Look them up here, don't memorize them.

**Units** are the labels on numbers, and each one has a meaning:

- **volt** = energy each coulomb of charge carries (J/C). **amp** = coulombs flowing past each second (C/s).
- **watt** = energy used each second (J/s).
- **Test tip:** if your answer has the wrong unit, the answer is wrong.
:::

### Physical constants
| Constant | Symbol | Value (use 3–4 sig figs) | Notes |
|---|---|---|---|
| **Elementary charge** | e | **1.602×10⁻¹⁹ C** | proton +e, electron −e |
| **Electrons in 1 C** | 1/e | **6.242×10¹⁸** electrons | 1 C = 6.24×10¹⁸ e |
| **Coulomb constant** | k | **8.99×10⁹ N·m²/C²** | tests often allow 9.0×10⁹ — use what the test gives |
| Permittivity of free space | ε₀ | 8.854×10⁻¹² C²/(N·m²) | k = 1/(4πε₀) |
| Electron mass | mₑ | 9.109×10⁻³¹ kg | |
| Proton mass | mₚ | 1.673×10⁻²⁷ kg | ≈ 1836 mₑ |
| Electron-volt | eV | 1.602×10⁻¹⁹ J | energy of e through 1 V |
| Si diode drop | V_D | ≈ 0.7 V (0.6–0.7) | M7 |
| US mains | | 120 V rms, 60 Hz | EU 230 V, 50 Hz |

<!-- page: Units of every quantity | rule: R3.c.iv, R3.b | index: units table; derived units; ampere (A); volt (V); ohm (Ω); watt (W); joule (J); coulomb (C); siemens (S); hertz (Hz); ampere-hour (Ah); kilowatt-hour (kWh); newton (N); N/C -->

:::plain In plain words
Every quantity has a unit, and most units are named after a scientist from M1. If you know what a unit **means** (volt = joules per coulomb), you can often work out a formula you forgot.
:::

### Every quantity, its unit, and what the unit means
| Quantity | Symbol | SI unit | = in base units | Named after |
|---|---|---|---|---|
| Charge | Q, q | **coulomb (C)** | A·s | Coulomb |
| Current | I | **ampere (A)** | C/s (SI base unit) | Ampère |
| Voltage / potential difference / EMF | V, ε | **volt (V)** | J/C = W/A | Volta |
| Resistance | R | **ohm (Ω)** | V/A | Ohm |
| Conductance | G | **siemens (S)** (old: mho ℧) | A/V = 1/Ω | W. von Siemens |
| Resistivity | ρ | **Ω·m** | | |
| Power | P | **watt (W)** | J/s = V·A | J. Watt |
| Energy / work | E, W | **joule (J)** | W·s = N·m | J. P. Joule |
| Energy (utility) | | **kWh** | 3.6×10⁶ J | |
| Battery capacity (charge) | | **Ah, mAh** | 1 Ah = 3600 C | |
| Battery energy | | **Wh** | 3600 J | |
| Force | F | **newton (N)** | kg·m/s² | Newton |
| Electric field | E | **N/C** = V/m | | |
| Frequency | f | **hertz (Hz)** | 1/s (cycles per second) | Hertz |
| Time | t | second (s) | SI base unit | |

:::box Unit traps
- **mAh is charge, not energy.** Convert to Wh with the battery's voltage: Wh = V × Ah.
- **kW is power, kWh is energy.** "kilowatts per hour" is wrong.
- **V (italic) = voltage** symbol, **V (upright) = volt** unit. "W" can mean watt (unit) or work (quantity).
- Current is measured **through**, voltage **across**.
:::

<div class="src">Sources: 2018 CODATA/NIST values (physics.nist.gov/constants); SI Brochure 9th ed. Units named after Ampère, Coulomb, Volta, Ohm, Hertz: see M1.</div>

<!-- page: Significant figures & rounding | rule: R3.b | index: significant figures; sig figs; rounding; leading zeros; trailing zeros; sig figs, multiplying; sig figs, adding; meter readings, sig figs; exact numbers; percent error -->

:::plain In plain words
**Sig figs** are the digits you actually trust.

- If you measured **12 V** (2 digits), your answer can't be more exact than 2 digits, even if the calculator shows 10.
- **× or ÷:** round to the fewest sig figs of anything you used.
- Zeros in **front** (0.002) don't count. Zeros **between** digits (105) do.
:::

### Counting sig figs
| Rule | Example | # sig figs |
|---|---|---|
| Non-zero digits always count | 4.7 kΩ | 2 |
| Zeros **between** non-zeros count | 1.05 V | 3 |
| **Leading** zeros never count | 0.0250 A | 3 (2, 5, 0) |
| **Trailing zeros after a decimal point** count | 2.50 V, 12.0 V | 3, 3 |
| Trailing zeros with **no** decimal point: ambiguous | 1200 Ω | 2 (assume) — write 1.20×10³ for 3 |
| Scientific notation: all shown digits count | 1.602×10⁻¹⁹ | 4 |
| **Exact** numbers (counts, defined values) have ∞ sig figs | 3 resistors, 1000 mA/A, 3600 s/h | ∞ |

### Calculating
| Operation | Rule | Example |
|---|---|---|
| **× and ÷** | answer has the **fewest sig figs** of the inputs | 12 V ÷ 470 Ω = 0.02553… → **0.026 A** (2 s.f.) |
| **+ and −** | answer has the **fewest decimal places** | 1.20 V + 0.043 V = 1.243 → **1.24 V** |
| Multi-step | keep all digits in the calculator; round **once** at the end | |
| Rounding | ≥ 5 round up, < 5 round down | 0.02553 → 0.026 |

### Ex M0-2 · Sig figs {{check:M0-2}}
- 12 V ÷ 470 Ω = 0.025531… A → 12 has 2 s.f. → **0.026 A** (= 26 mA).
- 9.00 V ÷ 330 Ω = 0.027272… A → 330 has 2 s.f. (no decimal point) → **0.027 A**. (If written 330. Ω or 3.30×10² Ω → 3 s.f. → 0.0273 A.)
- P = (0.150 A)² × 220 Ω = 4.95 W → 3 s.f. (0.150) and 220 → 2 s.f. → **5.0 W**.

### Meter readings
A DMM reading's sig figs = **all displayed digits** (leading zeros excepted): "4.73 V" = 3 s.f.; "0.982 mA" = 3 s.f. Record **every** digit shown, plus the unit and range. "OL" = over limit (out of range / open) → change range.

### Percent error / percent difference
- **% error = |measured − expected| / expected × 100 %**   (e.g., resistor tolerance check)
- A 1.0 kΩ ±5 % (gold) resistor may measure **950 Ω – 1050 Ω** and still be "good".

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §1.3 "Accuracy, Precision, and Significant Figures"; rule R3.b requires metric units with appropriate sig figs.</div>

<!-- page: Algebra toolkit: rearranging, 2 equations, ratios, directions | rule: R3.e.i–ii | index: rearranging formulas; simultaneous equations; 2 equations, solving; substitution method; elimination method; ratio reasoning; proportional reasoning; "if doubled" questions; direction, 2D; quadrants; vectors, adding at right angles; Pythagorean theorem; calculator tips; parallel resistance on calculator -->

:::plain In plain words
Most problems are "one formula, find the missing piece." **Cover the letter you want** in the triangle and it shows you multiply or divide.

- **"If doubled…" questions:** don't plug in numbers. Ask "if this gets 2× bigger, what happens to the formula?"
- **Two equations** show up in two-loop circuits. Follow the recipe below, then **plug back in** to check.
:::

:::cols2
### Rearranging (cover-up triangles)
```
   V            P            Q            E
 ─────        ─────        ─────        ─────
 I │ R        I │ V        I │ t        P │ t
```
Cover the one you want: V = I·R, I = V/R, R = V/I.  Same for P = I·V, Q = I·t, E = P·t.

### Ratio ("if doubled…") method
1. Write the formula with only what changes. 2. Plug in the factors. 3. Multiply.
- P = V²/R; V ×2 and R ×½ → P × (2²)/(½) = **×8**
- F = kq₁q₂/r²; r ×3 → F × 1/3² = **÷9**
- R = ρL/A; L ×3, A ×½ → R × 3/(½) = **×6**
- P = I²R; I ×2 → **×4**

### Directions (no trig needed — R3.e.ii, v)
- Axes: +x right/east, +y up/north. Quadrant I (+,+), II (−,+), III (−,−), IV (+,−).
- Forces at **90°**: add x parts and y parts; magnitude **√(Fx² + Fy²)**.
- Forces on the **same line**: add with signs (+ right, − left).
- Perpendicular lines: slopes multiply to −1 (rare).

### Calculator tips (Class III)
- Parallel: `1/(1/220+1/330)` or `(220⁻¹+330⁻¹)⁻¹` = 132.
- Store answers: TI `STO→ A`; recall `ALPHA A`. Use `ANS` to chain.
- ENG mode (TI MODE → ENG) shows 2.2E3 style answers.
- TI-84: `PROGRAM` "PAR": `Input A`, `Input B`, `Disp AB/(A+B)`.
:::

### Ex M0-3 · Two equations, two unknowns (elimination formula) {{check:M0-3}}
Solve 10·I₁ + 5·I₂ = 20 and 5·I₁ + 20·I₂ = 15.
- a₁=10, b₁=5, c₁=20; a₂=5, b₂=20, c₂=15. Denominator D = a₁b₂ − a₂b₁ = 200 − 25 = **175**
- I₁ = (c₁b₂ − c₂b₁)/D = (400 − 75)/175 → **I₁ = 1.86 A**
- I₂ = (a₁c₂ − a₂c₁)/D = (150 − 100)/175 → **I₂ = 0.286 A**
- **Check:** 10(1.857) + 5(0.2857) = 20.0 ✔. *Substitution also works:* solve one equation for I₁, plug into the other.

### Ex M0-4 · Forces at right angles {{check:M0-4}}
A charge feels 3.0 N to the east (+x) and 4.0 N to the north (+y). Net force = √(3.0² + 4.0²) = **5.0 N**, pointing into quadrant I (north-east, closer to north because 4 > 3).

<div class="src">Math ceiling: rule R3.e (functions, algebra, ≤ 2 equations, 2D geometry with degrees, binary addition, Boolean logic; no trig, complex numbers, matrices or calculus).</div>

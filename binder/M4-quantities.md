<!-- page: Charge, current, voltage, resistance, resistivity | rule: R3.c.iv | index: current, definition; voltage, definition; resistance, definition; conventional current; electron flow; EMF; potential difference; Ohm's law; ohmic vs non-ohmic; I–V graph; drift of electrons; conductance -->

:::plain In plain words
Think of a circuit like **water in pipes**:

- **Voltage** = the push (water pressure).
- **Current** = how much flows past each second.
- **Resistance** = how narrow the pipe is.

**Ohm's law V = I × R** ties them together. More push → more flow. Narrower pipe → less flow.
:::

:::cols2
### Definitions
- **Charge Q** (C): amount of electricity. Q = I·t.
- **Current I** (A): rate of charge flow, **I = Q/t**. 1 A = 1 C/s. Measured **through** (in series).
- **Voltage V** (V): energy per charge, **V = E/Q**; 1 V = 1 J/C. "Electrical pressure" that pushes current. Measured **across** (in parallel). Also: **potential difference**.
- **EMF ε**: voltage a source produces with **no** current (open circuit). Terminal voltage is less under load.
- **Resistance R** (Ω): opposition to current. **R = V/I**.
- **Conductance G** = 1/R (S).

### Current direction
- **Conventional current**: + → − through the external circuit (direction a + charge would move). Used in all formulas and diode arrows.
- **Electron flow**: − → + (opposite). In a copper wire the carriers are **electrons**, so electrons move **opposite** to conventional current (PHI 2026 Q8: "same direction" = **False**).
- Electrons drift slowly (mm/s), but the **signal/field** travels near light speed → the light turns on instantly.

### Ohm's law
**V = I·R**. For an **ohmic** device (resistor, wire at constant temp.), R is constant: the **I–V graph is a straight line through the origin**.
- I vs V graph: **slope = 1/R** (steeper = smaller R).
- V vs I graph: **slope = R**.
- **Non-ohmic:** diode/LED (no current until ~0.7 V / V_f, M7); **light-bulb filament** (R rises as it heats → curve bends); thermistor; LDR.
:::

<!-- page: Resistivity & wire resistance | rule: R3.c.iv | index: resistivity; resistivity table; wire resistance; wire length and area; wire gauge; temperature and resistance; superconductor -->

:::plain In plain words
Some materials let current through easily (copper), others barely (rubber). That is **resistivity**.

- A **longer** wire has more resistance: a longer pipe.
- A **thicker** wire has less: a wider pipe.
:::

### Resistivity: **R = ρ·L/A**
| Material (20 °C) | ρ (Ω·m) | | Material | ρ (Ω·m) |
|---|---|---|---|---|
| **Silver** (best conductor) | 1.59×10⁻⁸ | | Iron | 9.71×10⁻⁸ |
| **Copper** (wiring) | 1.72×10⁻⁸ | | **Nichrome** (heater wire) | 1.00×10⁻⁶ |
| Gold (won't corrode) | 2.44×10⁻⁸ | | Carbon (graphite) | 3.5×10⁻⁵ |
| **Aluminum** (power lines) | 2.65×10⁻⁸ | | Silicon (pure) | 2.3×10³ |
| Tungsten (bulb filament) | 5.6×10⁻⁸ | | Glass / rubber | 10⁹–10¹⁵ (insulators) |

| Wire change | Effect on R | Why |
|---|---|---|
| **Longer** (L ×2) | **×2** | more length to push through |
| **Thicker** (area ×2) | **÷2** | more paths side by side |
| **Diameter ×2** | **÷4** (area ∝ d²) | A = πd²/4 |
| Hotter (metal) | **increases** | atoms vibrate more |
| Hotter (semiconductor, NTC thermistor) | decreases | more free carriers |
| Superconductor below critical temperature | **R = 0** | |
| **Higher AWG gauge number** | **thinner wire, more R** | 12 AWG is thicker than 22 AWG |

### Ex M4-1 · Wire resistance {{check:M4-1}}
10.0 m of copper wire, diameter 1.0 mm (r = 0.50 mm = 5.0×10⁻⁴ m).
A = π(5.0×10⁻⁴)² = 7.85×10⁻⁷ m²; R = ρL/A = 1.72×10⁻⁸ × 10.0 / 7.85×10⁻⁷ = **0.22 Ω**.

### Ex M4-2 · Wire ratio {{check:M4-2}}
Length ×3, area ×½ → R × 3 ÷ ½ = **6R** (BullSO 2026 Q9). Same wire, diameter doubled → **R/4**.

### Ex M4-3 · Charge and electrons {{check:M4-3}}
30 mA for 2.0 min: Q = I·t = 0.030 A × 120 s = **3.6 C** (Berkeley 2026 Q20). Number of electrons = 3.6 / 1.602×10⁻¹⁹ = **2.2×10¹⁹**.

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §20.1 (current, drift), §20.2 (Ohm's law, ohmic vs non-ohmic), §20.3 Table 20.1 (resistivities; other tables give Cu = 1.68×10⁻⁸); <i>Lessons in Electric Circuits</i> Vol. I ch. 2 & 12 (wire gauge, temperature coefficient).</div>

<!-- page: Power, energy, cost, battery capacity | rule: R3.c.iv | index: power; energy; kilowatt-hour; electricity cost; battery capacity; mAh; watt-hours; battery runtime; efficiency; power rating of appliances; heater calculation; bulb resistance from rating; joule heating; power wheel -->

:::plain In plain words
**Power** = how **fast** energy is used, in watts. A 100 W bulb uses energy twice as fast as a 50 W bulb.

- **Energy = power × time.**
- The electric bill counts energy in **kWh**: 1000 W running for 1 hour.
- A battery's **mAh** = how much charge it holds. More mAh → lasts longer.
:::

:::cols2
### Power = rate of energy use
- **P = I·V = I²R = V²/R**  (W = J/s)
- Ratings like "60 W, 120 V" mean: at 120 V it uses 60 W. From that: **I = P/V**, **R = V²/P**.
- Power **supplied** by a source = ε·I (or V_terminal·I to the circuit). Power **dissipated** in a resistor = I²R (becomes heat/light) — **Joule heating**.
- In any circuit: **total power supplied = sum of powers dissipated** (energy conservation).

### Energy
- **E = P·t** → joules if P in W and t in s; **kWh** if P in kW and t in h.
- 1 kWh = 1000 W × 3600 s = **3.6×10⁶ J**.
- **Cost = energy (kWh) × price ($/kWh)**.

### Batteries
- **Capacity (Ah or mAh)** = charge it can deliver. 1 Ah = 3600 C.
- **Energy (Wh) = V × Ah** (use the battery's **nominal** voltage).
- **Runtime (h) = capacity (Ah) / current (A)** = Wh / W.
- **Efficiency η = useful P_out / P_in** (or E_out/E_in) × 100 %. Lost energy → heat.
:::

### Ex M4-4 · Bulb from its rating {{check:M4-4}}
60 W bulb at 120 V: I = P/V = 60/120 = **0.50 A**; R = V²/P = 120²/60 = **240 Ω** (Berkeley 2026 Q22).

### Ex M4-5 · Electricity cost {{check:M4-5}}
100 W bulb for 24 h at $0.15/kWh: E = 0.100 kW × 24 h = **2.4 kWh**; cost = 2.4 × 0.15 = **$0.36** (PHI 2026 Q7).

### Ex M4-6 · Heater {{check:M4-6}}
1500 W heater on 120 V: I = 1500/120 = **12.5 A**; R = V²/P = **9.6 Ω**. Running 30 min: E = 1500 W × 1800 s = **2.7×10⁶ J** = **0.75 kWh**.

### Ex M4-7 · Battery energy and runtime {{check:M4-7}}
5000 mAh Li-ion at 3.7 V: E = 3.7 V × 5.000 Ah = **18.5 Wh** = 18.5 × 3600 = **66 600 J**. At a steady 250 mA: t = 5.000 Ah / 0.250 A = **20 h**.

### Ex M4-8 · Efficiency {{check:M4-8}}
A charger draws 12 W from the wall and delivers 10 W to the phone: η = 10/12 = **83 %**; **2 W** is lost as heat.

| Typical power (US DOE list — the nameplate or the question's value always wins) | | | |
|---|---|---|---|
| Clock radio ~10 W | Clothes washer 350–500 W | Coffee maker 900–1200 W | 40-gal water heater 4500–5500 W |

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §20.4 "Electric Power and Energy" (P = IV = I²R = V²/R; kWh cost examples); Battery University BU-402 (capacity, Wh). Typical wattages: US DOE Energy Saver, "Estimating Appliance and Home Electronic Energy Use" (energy.gov) and Virginia Tech Extension BSE-301.</div>

<!-- page: Ratio questions & ranking power | rule: R3.c.iv | index: ratio questions, power; doubling voltage; halving resistance; bulb brightness ranking; ranking power; which formula to use; proportional reasoning, circuits; I–V graph, reading slope -->

:::plain In plain words
"What if it doubles?" questions:

1. Pick the formula with the thing that **changes** and the thing that **stays the same**.
2. Multiply by the change.

**Brightness = power.** In **series**, the **bigger** resistor glows brighter. In **parallel**, the **smaller** one does.
:::

### "What happens if…" — the fast table (resistance constant unless stated)
| Change | I | P | Reason |
|---|---|---|---|
| V ×2 (same R) | ×2 | **×4** | P = V²/R |
| R ×2 (same V) | ÷2 | **÷2** | P = V²/R |
| I ×2 (same R) | — | **×4** | P = I²R |
| **V ×2 and R ×½** | ×4 | **×8** | P = V²/R → 2²/(½) (PHI 2026 Q32) |
| V ×½ (same R) | ÷2 | **÷4** | |
| Time ×2 | — | same P, **energy ×2** | E = Pt |
| Two identical bulbs in **series** on the same source (vs one bulb) | ÷2 | each **÷4**, total ÷2 | each gets V/2 |
| Two identical bulbs in **parallel** (vs one bulb) | total ×2 | each **same**, total ×2 | each still gets V |

### Ex M4-9 · Ratio {{check:M4-9}}
A resistor dissipates 5.0 W. The voltage is tripled (R fixed): P = 5.0 × 3² = **45 W**. Instead, resistance halved at the same voltage: P = 5.0 × 2 = **10 W**.

:::cols2
### Which formula?
| You know | Use |
|---|---|
| V and R | I = V/R, P = V²/R |
| I and R | V = IR, P = I²R |
| P and V | I = P/V, R = V²/P |
| P and I | V = P/I, R = P/I² |
| P and R | I = √(P/R), V = √(PR) |
| Q and t | I = Q/t |
| P and t | E = Pt |

### Brightness ranking
**Brightness ∝ power.**
- **Series** (same I): **bigger R → brighter** (P = I²R).
- **Parallel** (same V): **smaller R → brighter** (P = V²/R).
- A 100 W (120 V) bulb has **less** R (144 Ω) than a 40 W bulb (360 Ω). In **series** the **40 W** bulb glows brighter!
:::

### Ex M4-10 · Read an I–V graph {{check:M4-10}}
A straight-line I–V graph passes through (0 V, 0 A) and (2.0 V, 10 mA). R = V/I = 2.0 / 0.010 = **200 Ω**. At 5.0 V it will carry **25 mA** (ohmic). If the line curves to be **less steep** at high V (light bulb), R is **increasing** as it heats.

### Ex M4-11 · Two bulbs in series {{check:M4-11}}
A 100 W/120 V bulb (R = 144 Ω) and a 40 W/120 V bulb (R = 360 Ω) in series on 120 V: I = 120/504 = **0.238 A**. P₁₀₀ = I²(144) = **8.2 W**, P₄₀ = I²(360) = **20 W** → the "40 W" bulb is brighter.

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §20.4, §21.1 (series bulbs); PHI 2026 Q32 (ratio). Bulb resistances assume R stays constant; a real filament's R rises a lot as it heats (non-ohmic, see p. "Charge, current…").</div>

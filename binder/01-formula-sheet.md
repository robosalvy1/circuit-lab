<!-- page: Formula sheet 1/2 — quantities, circuits | rule: R3.c.iv–v | index: formula sheet; Ohm's law, formula; power formulas; energy formula; charge, Q = It; resistivity formula; series resistance formula; parallel resistance formula; voltage divider formula; current divider formula; internal resistance formula; kWh cost formula; battery runtime formula; efficiency formula; Wh from mAh; conductance; product over sum; power wheel -->

:::cols2
### Basic quantities
| Formula | Variables (SI unit) | Use when |
|---|---|---|
| **Q = I·t** | Q charge (C), I current (A), t time (s) | charge through a wire |
| **I = Q/t** | 1 A = 1 C/s | current from charge flow |
| **V = W/Q** | V voltage (V = J/C), W energy (J) | energy per charge |
| **Q = n·e** | n = # electrons, e = 1.602×10⁻¹⁹ C | count electrons |
| **V = I·R** | R resistance (Ω = V/A) | **Ohm's law** — any resistor |
| **I = V/R**, **R = V/I** | | rearranged |
| **G = 1/R** | G conductance (S, siemens) | rarely; "mho" = S |
| **R = ρ·L/A** | ρ resistivity (Ω·m), L length (m), A area (m²) | wire size questions |
| **A = π·r² = π·d²/4** | r radius, d diameter (m) | round wire |

### Power and energy
| Formula | Variables | Use when |
|---|---|---|
| **P = I·V** | P power (W = J/s) | know I and V |
| **P = I²·R** | | know I and R (series) |
| **P = V²/R** | | know V and R (parallel) |
| **E = P·t** | E energy (J), t (s) | joules |
| **E(kWh) = P(kW)·t(h)** | 1 kWh = 3.6×10⁶ J | electric bill |
| **cost = kWh × rate** | rate ($/kWh) | money |
| **Wh = V·Ah** | 1 Ah = 1000 mAh | battery energy |
| **t = capacity / I** | h = Ah / A | battery runtime |
| **t = Wh / W** | h | charge or run time |
| **η = P_out / P_in** | ×100 % | efficiency |
| **P_loss = I²·R_line** | | why AC is sent at high V |

**Power "wheel":** P = IV = I²R = V²/R · V = IR = P/I = √(PR) · I = V/R = P/V = √(P/R) · R = V/I = V²/P = P/I²

### Series (same I)
- **R_eq = R₁ + R₂ + R₃ + …** (bigger than largest)
- **V_total = V₁ + V₂ + …**; V's split ∝ R
- **Divider: V_x = V_s · R_x / R_total**
- n equal R: R_eq = n·R

### Parallel (same V)
- **1/R_eq = 1/R₁ + 1/R₂ + …** (smaller than smallest)
- **Two: R_eq = R₁R₂/(R₁+R₂)** ("product over sum")
- n equal R: R_eq = R/n
- **I_total = I₁ + I₂ + …**; I's split ∝ 1/R
- **Current divider (2 branches): I₁ = I_total · R₂/(R₁+R₂)** (note: the OTHER resistor on top)
- Calculator: `1/(1/R1+1/R2+1/R3)`

### Sources and meters
- Cells in **series**: V adds, same mAh. In **parallel**: same V, mAh adds.
- **Terminal voltage V_t = ε − I·r** (ε EMF, r internal Ω); **r = (ε − V_t)/I**, I = V_t/R_load
- **Short-circuit current I_sc = ε / r**
- Ideal **voltmeter**: R = ∞, in **parallel**. Ideal **ammeter**: R = 0, in **series**.

### Mystery resistor (voltages only, LAB 1)
**R_x = R_known · V_x / V_known** (same current in series)

### Wheatstone bridge (balanced)
**R₁/R₂ = R₃/R₄** → no current through bridge; R_x = R₃·R₂/R₁ (match the diagram!)
:::

<!-- page: Formula sheet 2/2 — static, AC, diodes, logic, binary, Kirchhoff | rule: R3.c.ii–ix | index: Coulomb's law formula; electric field formula; Coulomb constant k; elementary charge e; RMS and peak; period and frequency; LED resistor formula; diode drop; De Morgan formulas; half adder formula; full adder formula; multiplexer formula; binary place values; largest n-bit number; KVL formula; KCL formula; Pythagorean theorem; 2 equations, solving formula -->

:::cols2
### Static / Coulomb (M2)
| Formula | Variables | Use |
|---|---|---|
| **F = k·\|q₁q₂\|/r²** | F (N), q (C), r (m) | force between 2 charges |
| **k = 8.99×10⁹ N·m²/C²** | (= 1/(4πε₀); tests often use 9×10⁹) | |
| **E = F/q** | E field (N/C = V/m) | field from force |
| **E = k·\|q\|/r²** | | field of point charge |
| **F = q·E** | | force on charge in a field |
| **Ratios:** F ∝ q₁q₂, F ∝ 1/r² | r ×2 → F ÷4; r ×3 → F ÷9; r ÷2 → F ×4 | |
| **Net force (90°):** F = √(Fx² + Fy²) | Pythagorean; no trig needed | |

Like charges **repel**, unlike **attract**. Field points **away from +**, **toward −**. Force on − charge is opposite to E.

### AC / DC (M3)
- **T = 1/f**, f = 1/T (Hz = 1/s). US: 120 V, 60 Hz. EU: 230 V, 50 Hz.
- **V_peak = √2 · V_rms ≈ 1.414 · V_rms** (120 V rms → 170 V peak); **V_rms = V_peak / √2**
- **V_pp = 2·V_peak**. Power uses RMS: P = V_rms·I_rms.

### Diodes / LEDs (M7)
- Si diode on: **V_D ≈ 0.7 V** (0.6–0.7); Ge ≈ 0.3 V; Schottky ≈ 0.2–0.4 V
- **LED resistor: R = (V_s − V_f) / I_f**   (I_f ≈ 20 mA = 0.020 A)
- n LEDs in series: R = (V_s − n·V_f)/I_f · **P_R = I²R**
- Body current: **I = V / R_body**

### Logic (M8)
- **De Morgan:** (A·B)′ = A′ + B′ ; (A+B)′ = A′·B′
- **Half adder:** S = A⊕B, C = A·B
- **Full adder:** S = A⊕B⊕C_in ; C_out = A·B + C_in·(A⊕B)
- **2:1 MUX:** Y = S′·I₀ + S·I₁
- **A⊕B = A′B + AB′** ; XNOR = A′B′ + AB
- n inputs → **2ⁿ** truth-table rows

### Binary (M8)
- Place values: 128 64 32 16 8 4 2 1
- n bits hold 0 … **2ⁿ − 1** (8 bits → 255)
- 0+0=0 · 0+1=1 · 1+1=**10** (write 0 carry 1) · 1+1+1=**11** (write 1 carry 1)

### Kirchhoff (M9)
- **KCL:** Σ I_in = Σ I_out (charge conserved)
- **KVL:** Σ ΔV around any loop = 0 (energy conserved)
- Resistor walked **with** the current: −IR; **against**: +IR. Battery − → +: +ε.
- Negative answer = current flows the other way.

### Algebra (M0)
- **2 equations:** a₁x + b₁y = c₁, a₂x + b₂y = c₂ →
  **x = (c₁b₂ − c₂b₁)/(a₁b₂ − a₂b₁)**, **y = (a₁c₂ − a₂c₁)/(a₁b₂ − a₂b₁)**
- **Pythagorean:** c = √(a² + b²)
- **% error = |measured − accepted| / accepted × 100 %**
:::

:::box Which power formula?
Series circuit (same I) → **P = I²R**: bigger R = more power = brighter bulb. · Parallel circuit (same V) → **P = V²/R**: smaller R = more power = brighter bulb.
:::

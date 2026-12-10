# Circuit Lab B 2027 — Syllabus (what we have to learn)

This is the **master topic list** for the project. Every note, question, mock test and binder page maps back to a
module ID here. The modules follow the official rule areas one-to-one, so coverage can be checked against the rules.

- **Rule refs:** `R3.c.i` … `R3.c.ix` = written-test areas; `R-II.c.*` = hands-on examples. See
  [`01-rules-2027-circuit-lab-b.md`](01-rules-2027-circuit-lab-b.md).
- **Priority:** ★★★ = heavy points or new in 2027 (most competitors weak), ★★ = guaranteed questions,
  ★ = small but guaranteed.
- **Level:** "R" = regional/invitational, "S" = states/nationals only.
- **Boundary:** each module lists what is **out of scope**. Agents must not drift past it (R3.d, R3.e).

| ID | Module | Rule | Priority | Code (for question IDs) |
|---|---|---|---|---|
| M0 | Math toolkit, units, sig figs | R3.b, R3.e | ★★ | `MTH` |
| M1 | History of electricity | R3.c.i | ★ | `HIS` |
| M2 | Charges, fields, static, Coulomb's law | R3.c.ii | ★★ | `STA` |
| M3 | DC vs AC: characteristics, sources, uses, hazards | R3.c.iii | ★★ | `ACDC` |
| M4 | Current, voltage, resistance, power, energy | R3.c.iv | ★★★ | `UNI` |
| M5 | DC circuits and components | R3.c.v | ★★★ | `DCC` |
| M6 | Electrical control devices | R3.c.vi | ★★ | `CTL` |
| M7 | PN junctions, diodes, LEDs | R3.c.vii | ★★★ (new) | `PNJ` |
| M8 | Digital logic and binary | R3.c.viii, R3.e.iii–iv | ★★★ (new) | `DIG` / `BIN` |
| M9 | Kirchhoff's laws | R3.c.ix (S) | ★★ | `KIR` |
| M10 | Instruments, breadboards, hands-on skills | R-II | ★★★ | `LAB` |

---

## M0 — Math toolkit, units, significant figures  (R3.b, R3.e)

**Must know**
- SI prefixes from pico to giga, and converting fluently (mA↔A, kΩ↔Ω, µA, MΩ, mW, kWh).
- Significant-figure rules for × ÷ (fewest sig figs) and + − (fewest decimal places). Scientific notation.
- Rearranging formulas, and solving a linear system of **two** equations by substitution or elimination.
- 2D direction: points, axes, parallel and perpendicular lines, angles in degrees (for force and field directions).
  The Pythagorean theorem is fine (it's algebra). Trig is **not** allowed.
- Calculator fluency: store and recall values, fractions, and the parallel-resistance pattern `1/(1/a+1/b)`. One
  partner should know how to program a simple parallel-resistance routine on their Class III calculator.

**Out of scope:** trigonometry, complex numbers, matrices, calculus (R3.e.v).

## M1 — History  (R3.c.i)  — exactly these 7 people

| Person | Lived | Nationality | Know them for | Unit |
|---|---|---|---|---|
| André-Marie Ampère | 1775–1836 | French | Founder of electrodynamics; force between current-carrying wires (1820) | ampere (A) |
| Charles-Augustin de Coulomb | 1736–1806 | French | Torsion balance; inverse-square law of electric force (1785) | coulomb (C) |
| Gustav Kirchhoff | 1824–1887 | German (Prussian) | Circuit laws KVL/KCL (1845, as a student); also spectroscopy and blackbody radiation | — |
| Alessandro Volta | 1745–1827 | Italian | Voltaic pile (1800), the first chemical battery; disputed "animal electricity" with Galvani | volt (V) |
| Georg Simon Ohm | 1789–1854 | German (Bavarian) | Ohm's law, published 1827 (*Die galvanische Kette*) | ohm (Ω) |
| Heinrich Hertz | 1857–1894 | German | First generated and detected radio (EM) waves (1886–89), confirming Maxwell; observed the photoelectric effect (1887) | hertz (Hz) |
| George Boole | 1815–1864 | English (worked in Cork, Ireland) | Boolean algebra (*The Laws of Thought*, 1854). Basis of digital logic; Claude Shannon applied it to switching circuits in 1937 | — |

Question styles: match person to discovery, unit or date order; "who coined…"; "which law…".
**Out of scope:** Tesla, Faraday, Edison, Franklin, Maxwell etc. as *tested subjects*. They may still appear as
wrong answer choices.

## M2 — Charges, fields, static electricity, Coulomb's law  (R3.c.ii)

**Must know**
- Charge: two signs; like charges repel and unlike attract; charge is conserved and quantized
  (e = 1.602×10⁻¹⁹ C; electron −e, proton +e).
- Conductors vs. insulators. Charging by friction (triboelectric series), conduction (contact) and induction.
  Grounding. Polarization (why a charged balloon sticks to a neutral wall). The electroscope.
- **Coulomb's law:** F = k·|q₁q₂|/r², with k = 8.99×10⁹ N·m²/C². Ratio reasoning: doubling r gives ¼ the force.
  Net force from multiple charges **along axes or at right angles** (superposition, Pythagorean magnitude, direction
  by quadrant). Newton's 3rd law pairs.
- **Electric field:** E = F/q (N/C), and E = kq/r² for a point charge. Field lines point away from + and toward −.
  They never cross, and denser lines mean a stronger field. Direction of force on + vs − test charges.
- **Static hazards and sources:** walking on carpet, clothing, plastics; lightning. Hazards include ESD damage to
  electronics, sparks igniting fuel vapor or dust (gas stations, grain elevators, flour mills), and shocks.
  Mitigation: grounding, bonding, humidity, antistatic wrist straps and mats, conductive footwear, ionizers,
  lightning rods.
- The Van de Graaff generator and photocopier/laser-printer principle (application level).

**Out of scope:** capacitance and capacitors (R3.d), electric potential energy calculus, Gauss's law.

## M3 — DC and AC: characteristics, sources, uses, hazards  (R3.c.iii)

**Must know**
- **DC:** current flows one way at (ideally) constant voltage. **Sources:** batteries (primary: alkaline 1.5 V,
  lithium coin 3 V; secondary/rechargeable: NiMH 1.2 V, Li-ion 3.6–3.7 V nominal, lead-acid 2 V/cell or 12 V),
  solar cells, fuel cells, DC power supplies and adapters, USB (5 V; USB-PD up to 9/15/20 V). **Uses:** electronics,
  vehicles, portable devices, data centers, HVDC links.
- **AC:** periodically reverses direction. US mains is 120 V at 60 Hz; Europe is 230 V at 50 Hz. RMS vs. peak:
  120 V RMS ≈ 170 V peak (V_peak = √2·V_rms; arithmetic only). **Sources:** generators in power plants, inverters.
  **Uses:** the grid and household power. It's transmitted at high voltage because P_loss = I²R, so for the same
  power, higher voltage means lower current and much lower loss.
- **War of the currents:** Edison (DC) vs. Westinghouse/Tesla (AC). Context only, since Tesla isn't a tested
  history figure.
- **Electrical hazards:** current, not voltage, does the damage. Approximate body effects at 60 Hz: about 1 mA
  perception; about 5 mA GFCI trip level; 10–20 mA "can't let go"; 50–100 mA+ ventricular fibrillation possible.
  Body resistance is roughly 100 kΩ dry skin vs. about 1 kΩ wet or broken skin. The current's path matters
  (hand-to-hand crosses the heart). Other hazards: burns, arc flash, fires from overloads or damaged insulation. AC
  at 50/60 Hz is especially likely to cause fibrillation and muscle lock. Safety practice: insulation, grounding,
  GFCIs, one-hand rule, lockout.
- Reading device labels: `⎓` = DC, `~` = AC, "100–240 V~ 50/60 Hz" input.

**Out of scope:** AC circuit theory (impedance, phasors, reactance), frequency analysis, 3-phase power,
oscilloscopes, transformer/inductor physics (R3.d plus the 10/28/2026 clarification).

## M4 — Current, voltage, resistance, power, energy  (R3.c.iv)  ★★★

**Must know (definitions and units)**
- Charge Q (C); current I = Q/t (A = C/s); conventional current direction (+ to −) vs. electron flow.
- Voltage V (V = J/C) as energy per charge; EMF vs. terminal voltage.
- Resistance R = V/I (Ω); conductance G = 1/R (S). Resistivity: R = ρL/A. Longer wire → more R; thicker → less;
  copper vs. nichrome. Temperature effect, qualitatively.
- Power: P = IV = I²R = V²/R (W). Energy: E = P·t (J); 1 kWh = 3.6×10⁶ J. Electricity cost = kWh × rate.
- Battery capacity: mAh and Ah; energy (Wh) = V × Ah. Runtime = capacity / load current. Efficiency =
  P_out/P_in.
- Ohm's law as a *linear* relationship (I–V graph slope = 1/R) vs. non-ohmic devices (the diode, in M7).

**Typical questions:** unit conversions; "a 100 W bulb runs 24 h at $0.15/kWh, cost?"; "what resistance draws 2 A
from 12 V?"; ranking power in resistors; which formula to use when.

## M5 — DC circuits and components  (R3.c.v)  ★★★

**Must know**
- **Schematic symbols:** cell vs. battery, resistor (US zigzag and IEC box), variable resistor or potentiometer,
  lamp, LED, diode, switch types, fuse, ground, voltmeter, ammeter, wire junction vs. crossing.
- **Series:** same current; R_eq = ΣR; voltages divide in proportion to R (voltage divider
  V_x = V·R_x/R_total).
- **Parallel:** same voltage; 1/R_eq = Σ1/R; two resistors → R₁R₂/(R₁+R₂); n equal resistors → R/n; currents
  divide inversely to R (current divider). R_eq is always less than the smallest branch.
- **Combination circuits:** reduce step by step, then expand back to find every V, I and P.
- **Open circuit:** no current, and the full source voltage appears across the gap. **Short circuit:** ~0 V across
  the short, large current, the bypassed parts go dark, and it's dangerous for batteries (fire). Predict which bulbs
  light, brighten or dim when a switch opens or closes or a bulb burns out.
- **Batteries:** in series, voltages add; in parallel, voltage stays the same and capacity adds. Internal
  resistance: V_terminal = EMF − I·r.
- **Resistors:** 4- and 5-band color codes, tolerance, E-series values, power rating (choose W rating ≥ I²R).
- **Meter loading:** an ideal voltmeter has R → ∞ and goes in parallel; an ideal ammeter has R → 0 and goes in
  series. Know what happens when they're wired wrong (an ammeter across a source makes a short and blows the fuse).
- **Balanced Wheatstone bridge:** R₁/R₂ = R₃/R₄ gives zero bridge current. Solvable by ratio at regional level.
- Bulb-brightness reasoning (brightness tracks power).

**Out of scope:** capacitors and RC circuits, inductors, Thevenin/Norton equivalents, dependent sources,
superposition-only methods, anything needing more than 2 simultaneous equations.

## M6 — Electrical control devices  (R3.c.vi)

**Must know**
- **Switches:** poles and throws (SPST, SPDT, DPST, DPDT). Momentary push-button NO vs. NC; toggle, slide,
  rocker, DIP. Contact ratings.
- **3-way switching:** two SPDT switches; the commons go to the source and the load, and two "travelers" link the
  throws. Either switch toggles the light, so the light state is the XOR/XNOR of the two switch positions. **4-way:**
  a DPDT wired as a crossover between two 3-ways.
- **Relays:** an electrically controlled switch. A small control current through the coil moves the contacts
  (COM/NO/NC). Isolates a low-power control circuit from a high-power load. A diode across the coil protects the
  driver (know *that* it's done and *why*, a voltage spike, at a qualitative level). Solid-state relays exist.
- **Fuses:** a one-time sacrificial link that melts when current exceeds its rating. Fast-blow vs. slow-blow (time
  delay). Always placed on the hot/supply side. Choose a rating above normal current and below the wire's
  capacity.
- **Circuit breakers:** resettable. Thermal (bimetal strip, for overloads) and magnetic (for fast short-circuit
  trips) types. Breaker vs. fuse trade-offs.
- **GFCI (ground fault circuit interrupter):** compares current in the hot and neutral wires. A difference of about
  4–6 mA means current is leaking to ground (possibly through a person), and it trips within about 1/40 s. Required
  near water (kitchens, bathrooms, outdoors). TEST/RESET buttons. A **GFCI protects people**, while a
  **fuse/breaker protects wires and equipment**. A GFCI does *not* trip on a normal hot-to-neutral overload. AFCI
  (arc-fault) is good to know.

**Out of scope:** the electromagnet physics *inside* relays and breakers. Describe function, not field theory.

## M7 — PN junctions, diodes, LEDs  (R3.c.vii)  ★★★ new at regional level

**Must know**
- **Silicon doping:** n-type (group-15 donors such as phosphorus or arsenic; extra electrons are the majority
  carriers) and p-type (group-13 acceptors such as boron; holes are the majority carriers). Both are electrically
  neutral overall.
- **The junction:** diffusion creates a **depletion region** with a built-in potential (about 0.7 V for Si).
- **Forward bias** (p/anode at higher voltage than n/cathode): it conducts once V ≳ 0.6–0.7 V (Si). **Reverse
  bias:** only a tiny leakage current until **breakdown**. The I–V curve is exponential-looking, so the diode is
  non-ohmic.
- **Diode models:** ideal (switch), constant-drop (0.7 V Si), real curve. Use the constant-drop model in calculations.
- **Uses:** rectification (half-wave, conceptually), reverse-polarity protection, steering/OR-ing power sources,
  flyback protection, voltage reference with a **Zener diode** (a single junction used in reverse breakdown),
  photodiodes and solar cells (a PN junction producing current from light).
- **Identification:** cathode = the band on a diode, the shorter leg or flat edge on an LED. Arrow in the symbol =
  conventional current direction.
- **LEDs:** they emit light when forward-biased. Forward voltage depends on color (approx. IR 1.2–1.5 V, red
  1.8–2.2 V, yellow/green 2.0–2.4 V, blue/white 2.8–3.4 V). Typical current is 10–20 mA. **Series resistor:
  R = (V_s − V_f)/I_f.** Without one, the LED burns out. LEDs in series share the same current (equal brightness
  for identical LEDs). Different colors in parallel without individual resistors do not share current equally.
- Multimeter **diode-test mode** reads forward voltage (about 0.5–0.7 V for Si, higher for LEDs; "OL" in reverse).

**Out of scope:** transistors (BJT/FET, 2+ junctions), op-amps, other semiconductors and non-linear devices beyond
diodes and LEDs (R3.d), quantitative Shockley equation (exponentials, calculus).

## M8 — Digital logic and binary  (R3.c.viii, R3.e.iii–iv)  ★★★ new

**Must know**
- **Gates:** NOT, AND, OR, NAND, NOR, XOR, XNOR. Distinctive-shape symbols, inversion bubbles, truth tables,
  Boolean notation (A·B or AB, A+B, A′ or Ā, A⊕B).
- **Boolean algebra laws:** identity, null/domination, idempotent, complement, involution (double negation),
  commutative, associative, distributive, absorption.
- **De Morgan's law:** (A·B)′ = A′ + B′ and (A + B)′ = A′·B′. Bubble-pushing on diagrams. A NAND is equivalent to an
  OR with inverted inputs.
- **Universal gate sets:** build NOT, AND, OR (and XOR) from **only NAND** and from **only NOR**. Count the minimum
  number of gates.
- **Truth table ↔ expression ↔ circuit:** sum-of-products (minterms) from a truth table, product-of-sums, and
  simplification with algebra or a 2–4-variable Karnaugh map (useful but not required by name).
- **Combinational circuits:**
  - **Half adder:** S = A⊕B, C = A·B.
  - **Full adder:** S = A⊕B⊕Cᵢₙ, Cₒᵤₜ = A·B + Cᵢₙ·(A⊕B).
  - **Ripple-carry adder:** n-bit addition built from full adders.
  - **Multiplexer:** 2:1 gives Y = S′·I₀ + S·I₁; a 4:1 has 2 select lines. A MUX can implement any truth table.
  - **Decoder/demultiplexer, encoder, comparator** (equality via XNOR).
- **Binary (R3.e.iii):** place values (1, 2, 4, 8, …), decimal ↔ binary for whole numbers, binary addition with
  carries, bits and bytes, the largest value in n bits (2ⁿ − 1), and overflow. **Only addition, only non-negative
  whole numbers.**
- **Real logic ICs** (for hands-on): 7400 series in 14-pin DIP. 74xx00 quad NAND, 02 quad NOR, 04 hex NOT, 08 quad
  AND, 32 quad OR, 86 quad XOR. Usually pin 14 is Vcc and pin 7 is GND; pin 1 is next to the notch or dot. Logic HIGH
  and LOW. Don't leave inputs floating. Show outputs with an LED plus a resistor.

**Out of scope:** sequential logic (flip-flops, latches, registers, counters), clock signals, negative binary
(two's complement), binary subtraction or multiplication, floating point (R3.d, R3.e.iii).

## M9 — Kirchhoff's laws  (R3.c.ix — states/nationals only; learn anyway)

**Must know**
- **KCL:** the sum of currents into a node equals the sum out (conservation of charge).
- **KVL:** the sum of voltage rises and drops around any closed loop is 0 (conservation of energy).
- Sign conventions, choosing loop directions, and interpreting a negative result (the current actually flows the
  other way).
- Solving 2-loop / 2-unknown circuits with **two** sources (R3.e.i caps it at 2 equations). Node-voltage method with
  one unknown node.
- Use KVL/KCL to *check* any combination-circuit answer.

**Out of scope:** 3+ simultaneous equations, matrices, Thevenin/Norton, superposition as a required method.

## M10 — Instruments, breadboards, hands-on skills  (R-II)  ★★★

**Must know**
- **Digital multimeter:** V-DC (in parallel), A-DC (in series, moving the red lead to the A or mA jack, internal
  fuse), Ω (power **off**, component isolated), continuity (beep), diode test. Range selection vs. autorange,
  reading resolution and sig figs, "OL", probe placement, and the danger of measuring voltage in amps mode.
- **Breadboard:** two halves of 5-hole vertical terminal strips (a–e, f–j) connected in columns, a center channel
  for DIP chips, and power rails along the edges. **On long boards the rails may be split in the middle.** You may
  ask the ES about internal wiring (R-II.b). Keep wiring neat and color-coded (red +, black −).
- Read resistor bands, then confirm with an ohmmeter.
- All 8 listed tasks plus the variants in [`04-hands-on-guide.md`](04-hands-on-guide.md).
- Safety: no soldering, no AC, low voltage only (R-II.d).

---

## Coverage checklist (every agent output should map to one of these)

- [ ] M0 math and units  - [ ] M1 history  - [ ] M2 static/Coulomb  - [ ] M3 AC/DC  - [ ] M4 quantities
- [ ] M5 DC circuits  - [ ] M6 control devices  - [ ] M7 PN junctions  - [ ] M8 digital logic and binary
- [ ] M9 Kirchhoff  - [ ] M10 hands-on

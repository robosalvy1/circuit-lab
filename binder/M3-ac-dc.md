<!-- page: DC vs AC comparison, mains, RMS, transmission | rule: R3.c.iii | index: AC vs DC; direct current (DC); alternating current (AC); mains voltage; 120 V 60 Hz; 230 V 50 Hz; RMS voltage; peak voltage; peak-to-peak; period; frequency; inverter; rectifier; power transmission, high voltage; war of the currents; HVDC; DC symbol ⎓; AC symbol ~ -->

:::plain In plain words
**DC** = current flows **one way**, steady, like a river. Batteries make DC.

**AC** = current **sloshes back and forth**, 60 times a second in the US. Wall outlets give AC.

- AC won the power grid because its voltage is **easy to raise and lower**.
- **High voltage** on power lines → **less current** → less energy wasted as heat.
:::

| | **DC — direct current** | **AC — alternating current** |
|---|---|---|
| Direction | **one way** only (+ → − in the external circuit, conventional) | **reverses** periodically (back and forth) |
| Voltage vs time | flat line (ideally constant) | wave (sine), + and − halves |
| Label symbol | **⎓** (solid line over dashed), "DC", "VDC" | **~**, "AC", "VAC", "Hz" |
| **Sources** | **batteries**, **solar cells**, fuel cells, thermocouples, DC generators, **rectified** AC (power adapters, USB 5 V) | **generators/alternators** in power plants (spinning turbines: steam, hydro, wind), **inverters** (DC → AC, e.g. solar panels, UPS) |
| **Uses** | electronics, phones, laptops, **logic ICs**, cars (12 V), LEDs, electroplating, flashlights, HVDC links, data centers | **power grid**, homes, wall outlets, motors, heaters, lighting |
| Why chosen | stable for electronics; stores in batteries | voltage easily **stepped up/down** (transformers) for efficient long-distance transmission |
| Convert | **AC → DC: rectifier** (diodes, M7) + filter/regulator | **DC → AC: inverter** |
| Shock | single contraction (may throw you off) | **60 Hz → muscles lock ("can't let go")** and **ventricular fibrillation** is more likely → **more dangerous** at same voltage |

:::cols2
### Mains facts
- **USA/Canada:** **120 V rms, 60 Hz** (outlets); 240 V for dryers/ovens (split-phase).
- **Europe/most of world:** **230 V, 50 Hz**. Japan: 100 V, 50/60 Hz.
- "rms" = effective value: **a 120 V rms AC supply heats a resistor exactly like 120 V DC**.
- **V_peak = √2 × V_rms**; V_pp = 2 × V_peak.
- **T = 1/f**: 60 Hz → T = 16.7 ms; 50 Hz → 20 ms.
- A charger marked **"Input 100–240 V~ 50/60 Hz"** works worldwide; output "5 V⎓2 A" is DC.

### War of the Currents (1880s–1890s)
**Edison** promoted **DC** (Pearl Street Station, 1882; short distances). **Westinghouse + Tesla** promoted **AC** (transformers → high-voltage transmission). AC won the grid (Niagara Falls 1895). Today **HVDC** is used for very long lines and undersea cables.

### Why transmit at high voltage?
Same power P = V·I → higher V means **lower I** → line loss **P_loss = I²R** drops with the **square** of current. **10× the voltage → 1/10 the current → 1/100 the loss.**
:::

<!-- page: AC & DC worked examples: RMS, period, transmission | rule: R3.c.iii | index: transmission line loss -->

:::plain In plain words
**RMS** is the "fair" voltage of AC: 120 V AC heats a toaster the same as 120 V DC would. The wave actually swings higher (its **peak**, ≈ 1.4 × bigger) and lower.
:::

### Ex M3-1 · RMS, peak, period {{check:M3-1}}
- US outlet: V_peak = √2 × 120 V = **170 V** (169.7). Europe: √2 × 230 V = **325 V**.
- DC voltage giving the same power as a sine wave with **100 V peak**: V_rms = 100/√2 = **70.7 V** (BullSO 2026 Q22).
- 20 Hz: T = 1/20 = 0.050 s, so 10 cycles take **0.50 s** (Berkeley 2026 Q21). 60 Hz: T = **16.7 ms**.

### Ex M3-2 · Transmission loss {{check:M3-2}}
Send 100 kW through lines with total R = 2.0 Ω.
- At 1000 V: I = P/V = 100 A → P_loss = I²R = 100² × 2.0 = **20 000 W** (20 % lost!).
- At 10 000 V: I = 10 A → P_loss = 10² × 2.0 = **200 W** (0.2 %). 10× voltage → **1/100** the loss.

:::bg Background — not tested in 2027
Transformers (turns ratios), inductance, impedance, phase and 3-phase power are excluded (R3.d; 2026 → 2027 removed household AC components and magnetism). Know only that transformers change AC voltage, so AC is easy to step up for transmission.
:::

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §20.5 "Alternating Current versus Direct Current" (rms = peak/√2, 120 V 60 Hz) and §20.4 (power); <i>Lessons in Electric Circuits</i> Vol. II ch. 1; US Dept. of Energy "The War of the Currents: AC vs. DC Power" (energy.gov, 2014).</div>

<!-- page: Batteries & DC sources | rule: R3.c.iii, R3.c.iv | index: batteries; battery chemistries; cell voltage table; alkaline battery; lithium-ion battery; NiMH battery; lead-acid battery; coin cell CR2032; 9 V battery; primary vs secondary cells; rechargeable batteries; anode, oxidation; cathode, reduction; electrochemical cell; solar cell voltage; fuel cell; thermocouple; battery capacity -->

:::plain In plain words
A battery turns **chemical energy into electrical energy**.

- Its voltage depends on the **chemistry** (alkaline = 1.5 V), **not its size**. A D cell has the same voltage as an AA; it just lasts longer.
- **Series** (end to end): voltages **add**.
- **Parallel** (side by side): same voltage, but **lasts longer**.
:::

### Common cells and batteries (nominal voltages)
| Type | Chemistry | Nominal V per cell | Rechargeable? | Typical use / notes |
|---|---|---|---|---|
| **Alkaline** AA, AAA, C, D | zinc / manganese dioxide | **1.5 V** | no (primary) | size changes **capacity**, not voltage |
| Zinc-carbon ("heavy duty") | zinc / MnO₂, acidic | 1.5 V | no | cheap, low capacity |
| **9 V** "PP3" | 6 small alkaline cells in series | **9 V** (6 × 1.5) | no | smoke detectors |
| Lithium AA (Li-FeS₂) | lithium / iron disulfide | 1.5 V | no | light, cold-tolerant |
| **Lithium coin (CR2032)** | lithium / MnO₂ | **3.0 V** | no | watches, calculators |
| Silver-oxide button | Zn / Ag₂O | 1.55 V | no | watches |
| **NiMH** | nickel–metal hydride | **1.2 V** | yes | rechargeable AA |
| NiCd | nickel–cadmium | 1.2 V | yes | older, toxic Cd |
| **Li-ion / Li-polymer** | lithium cobalt etc. | **3.6–3.7 V** nominal (4.2 V full, ~3.0 V empty) | yes | phones, laptops, power banks |
| LiFePO₄ | lithium iron phosphate | 3.2 V | yes | safer Li type |
| **Lead-acid** | Pb / PbO₂ / sulfuric acid | **2.0 V** per cell; **12 V = 6 cells** | yes | cars, UPS |
| Silicon **solar cell** | PN junction (M7) | ≈ 0.5–0.6 V (light-dependent) | — | panels = many cells in series |

:::cols2
### How a cell works (electrochemistry)
- Chemical energy → electrical energy (Volta's pile, M1).
- **Anode = oxidation** (loses electrons) = the **negative (−) terminal** while discharging. **Cathode = reduction** (gains electrons) = the **positive (+)** terminal. Memory: **"AN OX, RED CAT."**
- Electrons flow through the **external wire** from − to +; **conventional current** flows from + to − outside the cell.
- **Electrolyte** carries **ions** inside the cell. Primary = single use; secondary = rechargeable.
- **Internal resistance r**: terminal voltage drops under load (V_t = ε − Ir, M5).

### Combining cells
| | Voltage | Capacity (mAh) | Use |
|---|---|---|---|
| **Series** (+ to −) | **adds** | same | more voltage (4×AA = 6.0 V) |
| **Parallel** (+ to +) | same | **adds** | longer runtime |
| One cell **reversed** in series | subtracts 2 cells' worth (e.g. 3 cells → 1.5 V) | | common trick question |
:::

<!-- page: Battery packs & battery hazards | rule: R3.c.iii, R3.c.iv | index: battery hazards; batteries in series; batteries in parallel -->

:::plain In plain words
Count the cells and add the voltages. A cell put in **backwards** subtracts instead of adds.
:::

### Ex M3-3 · Battery packs {{check:M3-3}}
- 4 AA alkaline in series: 4 × 1.5 V = **6.0 V**, still ≈ 2000–2500 mAh (one cell's capacity).
- 2 AA in parallel: **1.5 V**, capacity doubles.
- 3 AA in series with one put in backwards: 1.5 + 1.5 − 1.5 = **1.5 V**.
- 12 V car battery: 12 V ÷ 2.0 V per cell = **6 cells** in series.

:::box Battery hazards
**Short circuits** → huge current → heat, fire, explosion (never carry loose cells with coins/keys). **Li-ion thermal runaway** (puncture, overcharge, crushing) → fire. Don't mix old/new cells or chemistries; don't recharge primary cells. Lead-acid gives off **hydrogen** while charging (sparks!) and contains acid. Recycle — Cd, Pb, Hg are toxic.
:::

<div class="src">Sources: Battery University (batteryuniversity.com) BU-106 "Primary Batteries", BU-204 "How do Lithium Batteries Work?", BU-201 "How does the Lead Acid Battery Work?"; Energizer/Duracell product datasheets (nominal V); OpenStax <i>College Physics 2e</i> §21.2 "Electromotive Force". Capacity depends on load current (Energizer E91 datasheet: ~2500 mAh at low drain, less at high drain).</div>

<!-- page: Electrical hazards & shock safety | rule: R3.c.iii | index: electric shock; shock current thresholds; let-go current; ventricular fibrillation; body resistance; current path through body; arc flash; electrical fires; overloaded circuits; why AC is more dangerous -->

:::plain In plain words
**Current** is what hurts you, not voltage. Voltage is just the push that drives current through your body.

- Skin resists current. **Dry skin resists a lot**, **wet skin very little**. The same outlet can give a tiny tingle or a deadly shock.
- Current through the **heart** is the most dangerous.
:::

### Effects of current through the body — **current, not voltage, does the damage**
{{gen:shock}}
Many textbooks quote **~100 mA through the heart** as enough for fibrillation; the exact number depends on path, time and person. The voltage matters because it **drives** the current: **I = V / R_body**.

:::cols2
### Body resistance
| Condition | R_body (approx.) |
|---|---|
| **Dry** skin | ~100 000 Ω (100 kΩ) or more |
| **Wet / sweaty / broken** skin | ~1000 Ω (1 kΩ) |

NIOSH 98-131 values; individuals vary. **Path matters:** hand-to-hand or hand-to-foot crosses the **heart**. 60 Hz AC is the most dangerous frequency range for fibrillation and "can't let go".

### What makes a shock worse
Wet skin, standing in water or on a grounded surface, long contact time, path through the chest, higher voltage, AC at 50/60 Hz.

### Other electrical hazards
- **Burns** (Joule heating, P = I²R inside tissue); **arc flash/blast** (explosive arcs, very high temperature).
- **Fires:** overloaded circuits/extension cords, loose connections, damaged insulation (→ fuses/breakers, AFCI, M6).
- **Falls** after a startle shock. **Static sparks** igniting fuel (M2).
:::

### Ex M3-4 · Shock current {{check:M3-4}}
120 V across **wet** hands (1000 Ω): I = 120/1000 = **0.12 A = 120 mA** → fibrillation range (deadly). Across **dry** skin (100 kΩ): I = 120/100 000 = **1.2 mA** → just felt. Same voltage, 100× different danger.

<!-- page: House wiring & safety rules | rule: R3.c.iii | index: house wiring colors; hot wire; neutral wire; ground wire; polarized plug; three-prong plug; grounding, safety; one-hand rule; lockout/tagout; electrical safety rules -->

:::plain In plain words
Wall wiring has 3 wires:

- **Hot** (black): carries the danger.
- **Neutral** (white): the return path.
- **Ground** (green or bare): a safety escape route. If something leaks, current takes the ground wire and trips the breaker **instead of going through you**.
:::

:::cols2
### US house wiring (NEC)
| Wire | Insulation colour | Job |
|---|---|---|
| **Hot (line)** | **black** (or **red**) | carries voltage (120 V) — **dangerous** |
| **Neutral** | **white** (or gray) | return path, near 0 V |
| **Ground (earth)** | **green** or **bare copper** | safety path, normally no current |

**Outlet:** **short (narrow) slot = hot**, **long (wide) slot = neutral**, **round hole = ground**.
- **Polarized plug** (one wide blade): keeps the switch and fuse on the **hot** side, so a switched-off lamp's socket is not live.
- **3-prong plug**: grounds a **metal case**; if hot touches the case, current flows to ground and trips the breaker instead of through you.
- **Double-insulated** tools (□ inside □ symbol) need no ground pin.

### Safety rules
- Treat every circuit as **live**; turn off power at the breaker and **lockout/tagout**.
- **One-hand rule** (keep one hand in your pocket) on high voltage → avoids hand-to-hand path through heart.
- Keep electricity away from **water**; use **GFCI** outlets near water (M6).
- Don't overload outlets or daisy-chain power strips; replace damaged cords.
- **Never** pull a shocked person off with bare hands — cut the power first.
- In competition: **no AC, no soldering, low voltage only** (R-II.d).
:::

<div class="src">Sources: OSHA 3075 <i>Controlling Electrical Hazards</i> (current-effect table, 60 Hz); NIOSH Pub. 98-131 "Worker Deaths by Electrocution"; UL 943 (GFCI Class A trips at 4–6 mA); NEC (NFPA 70) §200.6 (white/gray neutral), §250.119 (green/bare ground); OpenStax <i>College Physics 2e</i> §20.6 "Electric Hazards and the Human Body". Body resistance: NIOSH 98-131 (dry ≈ 100 kΩ, wet ≈ 1 kΩ; 120 V → ≈ 1 mA vs ≈ 120 mA).</div>

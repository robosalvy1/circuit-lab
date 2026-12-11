<!-- page: PN junction physics | rule: R3.c.vii | index: PN junction; semiconductor; silicon; doping; n-type; p-type; donor atoms; acceptor atoms; phosphorus; boron; arsenic; holes; majority carriers; minority carriers; depletion region; built-in potential; barrier voltage; I–V curve, diode; germanium -->

:::plain In plain words
**Silicon** alone barely conducts. We add a pinch of other atoms (**doping**):

- **n-type** gets extra electrons.
- **p-type** gets "holes" (missing electrons).

Join p to n and you get a **PN junction**, a **one-way door** for current.

- **Forward** (+ on the p side) with about **0.7 V** or more → current flows.
- **Reverse** → almost nothing flows.
:::

:::grid2
{{gen:svg_pn}}
{{gen:svg_ivcurve}}
:::

:::cols2
### Doping silicon (Si has 4 valence electrons, group 14)
| | **n-type** | **p-type** |
|---|---|---|
| Add | **donor**: group **15** (5 valence e⁻) — **phosphorus**, arsenic, antimony | **acceptor**: group **13** (3 valence e⁻) — **boron**, gallium, aluminum, indium |
| Majority carriers | **electrons** (negative) | **holes** (positive "missing electron") |
| Minority carriers | holes | electrons |
| Net charge of the crystal | **neutral** | **neutral** |
Pure (intrinsic) Si is a poor conductor; doping adds free carriers → conducts much better. Higher temperature → more carriers.

### The junction
- Electrons from n **diffuse** into p and fill holes near the boundary → a **depletion region** with **no free carriers**: fixed **+ ions on the n side**, **− ions on the p side**.
- These ions make a **built-in electric field / barrier potential ≈ 0.7 V (Si)**, ≈ 0.3 V (Ge), that stops further diffusion.
- **p side = anode (A)**, **n side = cathode (K)**.

:::

<!-- page: Forward & reverse bias, diode models | rule: R3.c.vii | index: forward bias; reverse bias; breakdown; leakage current; diode models; ideal diode; constant-drop model; knee voltage; non-ohmic device -->

:::plain In plain words
**Forward bias** = the door is pushed open: + on the p side, about 0.7 V used up, and current flows. **Reverse bias** = the door is pushed shut: almost no current flows, until it breaks down at a big voltage.
:::

:::cols2
### Bias
- **Forward bias:** anode **higher** than cathode (+ to p). Depletion region **narrows**; once V ≳ **0.6–0.7 V** (Si) current rises steeply. Voltage across a conducting Si diode stays ≈ 0.7 V. (PHI 2026 Q17: anode at a **higher** potential.)
- **Reverse bias:** cathode higher. Depletion region **widens**; only a tiny **leakage current** (nA–µA) flows → acts like an **open switch**.
- **Breakdown:** large enough reverse voltage (PIV / V_BR) → sudden large reverse current. Destroys ordinary diodes; **Zener diodes** are designed to work there.
- The diode is **non-ohmic**: R is not constant (curve, not a line).

### Diode models (use in calculations)
| Model | Forward | Reverse | Use |
|---|---|---|---|
| **Ideal** | short (0 V) | open | which way current goes |
| **Constant-drop** | **0.7 V** (Si) | open | **default for numbers** |
| Real curve | ~0.6–0.8 V, rises with I | tiny leakage | lab measurements |
:::

<div class="src">Sources: <i>Lessons in Electric Circuits</i> Vol. III ch. 2 "Solid-state device theory" (doping, PN junction, depletion region) and ch. 3 "Diodes and Rectifiers"; soinc.org training deck 14 "PN junctions" (resources/official/training-slides/14-pn-junctions.pptx); OpenStax <i>Physics</i> / <i>University Physics Vol. 3</i> §9.6–9.7 "Semiconductors and Doping", "Semiconductor Devices".</div>

<!-- page: Diode types, uses & circuit calculations | rule: R3.c.vii | index: diode; rectifier diode; 1N4001; 1N4148; Zener diode; Schottky diode; photodiode; solar cell; rectification; half-wave rectifier; full-wave rectifier, bridge; reverse-polarity protection; diode OR; steering diodes; flyback diode; voltage reference; diode identification; cathode band; diode test mode -->

:::plain In plain words
Every diode is a **one-way valve** for current, tuned for a different job:

- **Rectifiers** turn AC into DC.
- **Zeners** hold a steady voltage when used backwards.
- **LEDs** make light.
- **Solar cells** make electricity from light.

The **stripe** on the body marks the **cathode**, the side current comes out of.
:::

| Device (single PN junction) | Works in | Key fact | Uses |
|---|---|---|---|
| **Rectifier diode** (1N4001–1N4007, Si) | forward | ~0.7 V drop; 1 A; PIV 50–1000 V | **AC → DC rectifiers**, polarity protection |
| **Signal / switching diode** (1N4148) | forward | ~0.6–0.7 V, fast, small current | logic, steering |
| **Zener diode** | **reverse breakdown** | holds a fixed **V_Z** (e.g. 3.3, 5.1, 12 V) | **voltage reference/regulator**, overvoltage clamp |
| **Schottky diode** | forward | **low drop ~0.2–0.4 V**, very fast (metal–semiconductor junction) | power supplies, solar |
| **Germanium diode** | forward | ~0.3 V | old radios |
| **LED** | forward | emits light; **V_f 1.2–3.4 V by colour** | indicators, lighting (next page) |
| **Photodiode** | reverse (or zero) bias | light → current | light sensors, remote-control receivers |
| **Solar (PV) cell** | no bias — **generates** | light → ~0.5–0.6 V per Si cell | power (cells in series → panel) |

:::cols2
### Uses to know
- **Rectification:** passes only one direction. **Half-wave** = 1 diode keeps only + halves; **full-wave bridge** = 4 diodes flip the − halves up (output drop ≈ 2 × 0.7 V). Produces pulsing DC → smoothed in a power adapter.
- **Reverse-polarity protection:** series diode — if the battery is put in backwards, no current flows (costs 0.7 V).
- **Diode OR / steering:** two sources each through a diode feed one load; the higher one supplies it; no back-feeding. A diode OR gate = early logic.
- **Flyback (freewheeling) diode** across a relay coil/motor, reverse-biased in normal use, clamps the turn-off spike (M6).
- **Zener regulator:** series resistor + Zener (reversed) → output stays ≈ V_Z.

### Identifying
- **Band** on the body = **cathode** (K). Symbol: triangle = anode side, **bar = cathode**. "**A**rrow points to **K**athode bar."
- Multimeter **diode-test** mode: red probe on anode → Si reads **≈ 0.5–0.7 V** (the forward drop, shown in V); reversed → **OL**. Both directions OL = open (bad); both ≈ 0 = shorted (bad).
:::

<!-- page: Diode circuit calculations | rule: R3.c.vii | index: diode calculations -->

:::plain In plain words
A conducting silicon diode "eats" about **0.7 V**. Take that off the battery first, then use Ohm's law on what's left: **I = (V − 0.7) ÷ R**.
:::

### Ex M7-1 · Diode + resistor {{check:M7-1}}
9.0 V battery, Si diode (forward) and 1.0 kΩ in series: I = (9.0 − 0.7)/1000 = **8.3 mA**; V_R = **8.3 V**. Diode **reversed**: I ≈ **0**, V_R ≈ 0, and the diode has the **full 9.0 V** across it.

### Ex M7-2 · Two diodes in series {{check:M7-2}}
5.0 V, two Si diodes forward, 470 Ω: I = (5.0 − 2 × 0.7)/470 = 3.6/470 = **7.7 mA**.

### Ex M7-3 · Zener reference {{check:M7-3}}
12 V supply, 330 Ω series resistor, 5.1 V Zener (reverse-biased), no load: V_out = **5.1 V**; I = (12 − 5.1)/330 = **21 mA**; Zener power = 5.1 × 0.0209 = **0.11 W**.

### Ex M7-4 · Germanium vs silicon {{check:M7-4}}
3.0 V source, 100 Ω, one diode: Si → I = (3.0 − 0.7)/100 = **23 mA**; Ge → (3.0 − 0.3)/100 = **27 mA**; ideal → **30 mA**.

<div class="src">Sources: <i>Lessons in Electric Circuits</i> Vol. III ch. 3 (rectifiers, Zener, Schottky, photodiodes, LEDs, diode meter check); onsemi 1N4001–1N4007 and 1N4148 datasheets (ratings); syllabus M7.</div>

<!-- page: LEDs: polarity, V_f, resistor | rule: R3.c.vii, R-II.c.iii | index: LED; light-emitting diode; LED polarity; LED long leg; LED flat edge; LED forward voltage; LED current; LED colour and wavelength; LED colour and energy; blue LED; white LED -->

:::plain In plain words
An **LED** is a diode that **glows**.

- It only lights when it's the right way round: **long leg to +**.
- It **needs a resistor** in series, or too much current flows and it burns out.
- Colours need different voltages: red ≈ 2 V, blue/white ≈ 3 V.
:::

:::grid2
{{gen:svg_led}}
:::box LED facts
- Forward-biased PN junction; electrons drop across the **band gap** and release **light** (colour set by the semiconductor material, not the plastic).
- **Must have a series resistor** — without one, current is limited only by the source → LED burns out.
- Typical **I_f = 10–20 mA** (max ≈ 20–30 mA for 5 mm LEDs). Brightness ∝ **current**.
- Reverse voltage limit only ~**5 V** → LEDs are bad rectifiers.
- **Shorter wavelength → higher V_f**: V_f ≈ **1240 / λ(nm)**: red 630 nm → **1.97 V**; blue 470 nm → **2.64 V** (real blue LEDs need 3.2–4.0 V at 20 mA — Cree C503B datasheet — because of extra internal losses). {{check:M7-7}}
- White = blue LED + yellow phosphor. Blue (InGaN): **2014 Nobel Prize**.
:::
:::

<!-- page: LED resistor table & two-LED circuits | rule: R3.c.vii, R-II.c.iii | index: LED forward voltage by colour; LED resistor; current-limiting resistor; LED resistor table; LEDs in series; LEDs in parallel; equal brightness LEDs -->

:::plain In plain words
**Resistor recipe:** R = (battery V − LED V) ÷ current. Then pick the next **bigger** standard resistor, so the LED stays safe.
:::

### Forward voltage & resistor (I_f = 20 mA → nearest **E12 at or above** the exact value)
{{gen:led}}
⚠️ **Measure with your kit:** V_f above are planning values (datasheets: Kingbright WP7113 red 1.85 V typ; Cree C503B blue/green 3.2–4.0 V at 20 mA). Measure yours in diode mode or across the lit LED → red ____ V · yellow ____ V · green ____ V · blue ____ V · white ____ V.

:::cols2
### Formula
**R = (V_s − V_f) / I_f**  (n LEDs in series: V_s − n·V_f)
- Round **up** to a standard value → current slightly less than target (safe).
- Resistor power **P = I²R** (1/4 W fine for one LED). Actual I = (V_s − V_f)/R_chosen.

### Two LEDs equally bright (LAB 3)
- **Best:** put them **in series** → same current → equal brightness (identical LEDs). Needs V_s > 2V_f + resistor drop.
- **Or:** each LED gets **its own resistor**, sized for the same I_f.
- **Wrong:** two LEDs **in parallel on one resistor** — they don't share current equally. A red (2.0 V) and a blue (3.2 V) in parallel: the red **clamps** the voltage at ≈ 2.0 V → **blue never lights**.
:::

### Ex M7-5 · Single red LED from 9 V {{check:M7-5}}
R = (9.0 − 2.0)/0.020 = **350 Ω** → use **390 Ω** (E12). Actual I = 7.0/390 = **18 mA**; P_R = I²R = **0.13 W** (1/4 W OK).

### Ex M7-6 · Two red LEDs in series from 9 V {{check:M7-6}}
R = (9.0 − 2 × 2.0)/0.020 = **250 Ω** → use **270 Ω**; actual I = 5.0/270 = **19 mA** through both (equal brightness).

<div class="src">Sources: <i>Lessons in Electric Circuits</i> Vol. III ch. 3.11 "Light-emitting diodes"; Kingbright WP7113 5 mm LED datasheets (V_f, I_f max); Cree C503B-BCN/GCN datasheet (blue/green V_f 3.2–4.0 V at 20 mA); Nobel Prize in Physics 2014 (nobelprize.org); hc ≈ 1240 eV·nm. Resistor table generated by tools/binder_gen.py.</div>

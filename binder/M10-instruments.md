<!-- page: Multimeter how-to | rule: R-II.b, R2.e | index: multimeter; DMM; digital multimeter; measuring voltage; measuring current; measuring resistance; continuity test; diode test mode; COM jack; mA jack; 10 A jack; negative reading; DC voltage V⎓; ammeter in series; voltmeter in parallel -->

:::plain In plain words
A **multimeter** is 3 tools in one: a voltmeter, an ammeter and an ohmmeter. Turn the dial to what you want.

- **Voltage:** probes **across** the part, circuit **on**.
- **Current:** **break** the circuit and put the meter **in the gap**.
- **Resistance:** circuit **off**, part taken out.
:::

| Measure | Dial | Red lead jack | Connect | Circuit | Notes |
|---|---|---|---|---|---|
| **DC voltage** | **V⎓** (V with straight line) | **VΩ** | **across** the part (parallel) | **ON** | black on the lower-voltage side; "−" sign = leads reversed (still correct size) |
| **DC current** | **A⎓ / mA / µA** | **mA** (≤ 200–400 mA, fused) or **10 A / 20 A** | **in series** — break the circuit, meter fills the gap | **ON** | **never across a source** (short → blows fuse). Start on the 10 A jack if current unknown |
| **Resistance** | **Ω** | VΩ | across the part | **OFF**, part **removed / one leg lifted** | parallel paths & your fingers change the reading |
| **Continuity** | **)))** / buzzer | VΩ | across wire/switch | **OFF** | **beep** = connected (below the meter's threshold — test yours, box below); silent = open |
| **Diode test** | **→⊢** | VΩ | red on **anode** | **OFF** | shows forward drop: Si **≈ 0.5–0.7 V**, LED 1.6–3 V (may glow); reversed → **OL** |
| AC voltage | V~ | VΩ | across | ON | not used in competition (no AC, R-II.d) |

<!-- page: Meter readings, ranges & your meter | rule: R-II.b | index: OL reading; over limit; range selection; autorange; meter resolution; meter accuracy; meter fuse -->

:::plain In plain words
**OL** means "too big for this setting": switch to a bigger range. Always write down **every digit** and the **unit**.
:::

:::cols2
### Reading the display
- **OL / "1."** = **over limit**: value bigger than the range (or open circuit on Ω). → switch to a **higher range**. On Ω with nothing connected, OL is normal.
- **Ranges (manual meter):** choose the **smallest range larger than the expected value** — most digits. 9 V battery → **20 V** range, not 200 V.
- **Resolution** = the last digit's place value (20 V range → 0.01 V). Record **all** digits + unit + range.
- **Accuracy** is printed in the manual as ±(x % + n digits) — fill in yours below.
- **Battery icon** on display = meter battery low → readings wrong.
- Leads: **black always in COM**. After measuring current, **move red back to VΩ** (else the next voltage measurement shorts the circuit through the meter).

### Meter effects
- DMM voltmeter ≈ **10 MΩ** → loads high-value circuits (M5 loading example).
- Ammeter adds a small **burden voltage** (shunt resistance) → current slightly lower.
- A **blown mA fuse** → current always reads 0 (but voltage still works). Check before the event!
:::

:::box ⚠️ Your meter — measure with your kit and fill in (specs differ by model)
| Item | How to find it | Your meter |
|---|---|---|
| Continuity beep threshold | put 10, 22, 47, 100 Ω resistors across the probes; largest that beeps | |
| DC-V accuracy | manual: ±(x % + n digits) | |
| mA-jack fuse rating, fuse OK? | manual; measure a known current | |
| Diode-test voltage — lights a blue LED? | manual; try one | |
:::

### Ex M10-1 · Range & sig figs {{check:M10-1}}
A 9 V battery on a manual meter with ranges 2 V / 20 V / 200 V: the **20 V** range reads "9.12" → record **9.12 V** (3 s.f., resolution 0.01 V). On 200 V it would read only "9.1". On 2 V it reads **OL**.

<div class="src">Sources: Fluke "How to use a digital multimeter" (fluke.com, Basics); <i>Lessons in Electric Circuits</i> Vol. I ch. 1.3 &amp; Vol. VI ch. 2 "Basic tools and test equipment: using a multimeter"; rules R-II.b (must know breadboards and multimeters), R2.e (own basic multimeter at ES discretion).</div>

<!-- page: Breadboard internal wiring | rule: R-II.b | index: breadboard; solderless breadboard; breadboard internal connections; terminal strips; power rails; split rails; center channel; DIP chip placement; jumper wires; tie points -->

:::plain In plain words
A breadboard has **hidden metal strips** inside.

- Each **short column of 5 holes** is connected, so anything in the same column is touching.
- The long **rails** along the edges are for + and −.
- Chips sit **across the middle gap**.
:::

{{gen:svg_breadboard}}

:::cols2
### Rules
- Each **column of 5 holes** (a–e, and separately f–j) is **one node**. Parts must go in **different columns** or they are shorted.
- The **center channel** separates a–e from f–j. **DIP ICs straddle it** so each pin gets its own column.
- **Power rails** (long rows at top/bottom, red +, blue −) run along the board; **often split in the middle** on full-size (830-point) boards → bridge with a jumper or ask the ES (**R-II.b**: you may ask about internal wiring). Top and bottom rails are **not** connected to each other.
- A resistor lying **along** one column is shorted (both legs in the same node).
- Columns are **numbered**, rows **lettered**: "C12" = row c, column 12.

### Good practice
- **Red = +, black = −** jumpers; short, flat wires; build left → right in schematic order.
- Put the battery/supply on the rails **last**, after checking.
- Mark node names on the schematic and **check each column** against it.
- LED: long leg to the higher-voltage column.
- Continuity mode (power OFF) proves which holes connect.
:::

<!-- page: Breadboard faults | rule: R-II.b | index: breadboard troubleshooting -->

:::plain In plain words
If something doesn't work, it's almost always a **wire in the wrong hole**, a **backwards part**, or **no power** reaching it. Find your symptom below.
:::

### Common breadboard faults
| Symptom | Likely cause |
|---|---|
| Nothing works | rail split; supply not on rail; dead battery; wire in wrong row |
| One part dead, others fine | both legs in the same column (shorted); leg not pushed in; bent lead |
| LED never lights | reversed LED; no resistor (burned out); V too low for V_f |
| IC does nothing | Vcc/GND not wired (pins 14/7); chip backwards (notch); bent pin under chip |
| Logic output random | **floating input** (unconnected) — tie every input to Vcc or GND |
| Hot part / battery | short across supply |

<div class="src">Sources: soinc.org "2019 Circuit/Bread Board Resistors" reference (resources/official/tools/breadboard-resistors-reference-2019.pdf); SparkFun tutorial "How to Use a Breadboard" (learn.sparkfun.com); rule R-II.b.</div>

<!-- page: 7400-series logic IC pinouts | rule: R3.c.viii, R-II.c.v | index: 7400 series; IC pinouts; 7400 NAND pinout; 7402 NOR pinout; 7404 inverter pinout; 7408 AND pinout; 7432 OR pinout; 7486 XOR pinout; DIP-14; pin 1 notch; Vcc pin 14; GND pin 7; 74HC vs 74LS; floating inputs; pull-down resistor; logic input switch; LED on logic output; wiring a logic circuit -->

:::plain In plain words
A logic chip holds several gates.

- Find **pin 1** by the **notch or dot**, then count **counter-clockwise**.
- Every chip here needs power: **pin 14 to +**, **pin 7 to −**.
- **Never leave an input unplugged.** It acts randomly.
:::

{{gen:svg_ics}}

:::cols2
### Reading a DIP chip
- **Notch or dot = pin 1 end.** Looking from the **top**, notch up: pins **1–7 down the left**, **8–14 up the right** (counter-clockwise).
- **Pin 14 = Vcc (+5 V), pin 7 = GND** on all six chips above.
- **7402 is different:** outputs come **first** (1Y on pin 1). Always check the pinout!
- "74**HC**00" (CMOS): works on **2–6 V** (a 4.5 V 3×AA pack is fine). "74**LS**00" (TTL): needs **5 V ± 5 %**. Same pinouts.
- Part number middle letters = family; last digits = function (00 = NAND …).

### Wiring a logic circuit (LAB 5)
1. Chip across the center channel, notch left (or up). Pin 14 → + rail, pin 7 → − rail.
2. **Inputs**: switch or jumper to + (1) / − (0). Use a **10 kΩ pull-down** to GND so an open switch reads 0 — **never leave an input floating** (CMOS floats randomly).
3. **Unused inputs** on the chip: tie to GND or Vcc.
4. **Output** → LED (long leg) → **330 Ω–1 kΩ** → GND. LED on = 1.
5. Test **every** row of the truth table; write the result.
:::

<div class="src">Sources: Texas Instruments datasheets SN74HC00, SN74HC02, SN74HC04, SN74HC08, SN74HC32, SN74HC86 (pin-configuration diagrams, 14-pin D/N packages; recommended V_CC 2–6 V) and SN74LS00 (4.75–5.25 V). Pin lists transcribed into tools/binder_gen.py → PINOUTS.</div>

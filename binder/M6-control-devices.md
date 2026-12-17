<!-- page: Switch types: poles, throws, NO/NC | rule: R3.c.vi | index: switches; switch types; SPST; SPDT; DPST; DPDT; poles and throws; normally open (NO); normally closed (NC); momentary switch; maintained switch; push button; toggle switch; slide switch; rocker switch; DIP switch; rotary switch; limit switch; reed switch; break-before-make; contact rating; COM terminal -->

:::plain In plain words
A switch opens or closes a path.

- **Poles** = how many separate circuits it controls.
- **Throws** = how many places each one can connect to.
- **SPST** = simple on/off. **SPDT** = one input, choose between two outputs, like a railroad track switch.
:::

{{gen:svg_switches}}

:::cols2
### Poles and throws
- **Pole** = number of **separate circuits** the switch controls (independent moving contacts, all moved by one lever).
- **Throw** = number of **positions/outputs each pole can connect to** (ON positions).
- **Terminals:** SPST 2 · SPDT 3 · DPST 4 · DPDT 6.
- **SPDT** = changeover: **COM** (common) connects to one of two outputs. "Switch off red LED and turn on green LED with one push" = **SPDT** (Berkeley 2026 Q24).
- **DPDT** = two SPDTs ganged: reverse a motor's direction, **4-way switch** (crossover), switch both wires of a circuit.
- Some SPDT have a **center-off** position (ON-OFF-ON).

### Momentary vs maintained
- **Maintained** (latching): stays where you put it — toggle, slide, rocker, DIP.
- **Momentary**: returns when released — push buttons, keyboard keys, doorbell.
- **NO = normally open**: circuit **closed only while pressed** (doorbell, keyboard). **NC = normally closed**: circuit **opens while pressed** (emergency stop, fridge-door light switch).
- Relays are also NO/NC (next page).
:::

| Switch | Pole/throw | Typical use |
|---|---|---|
| Light switch (single location) | SPST | ON/OFF one lamp |
| Hallway / stairway "3-way" | **SPDT** (×2) | control a lamp from 2 places (PHI 2026 Q25) |
| "4-way" (middle locations) | **DPDT** wired as crossover | 3+ locations |
| DIP switch block | several SPST | logic inputs on a breadboard, settings |
| Limit / micro switch | SPDT momentary | doors, 3-D printers, safety interlocks |
| Reed switch | SPST (magnet-operated) | door/window alarms |
| Rotary switch | 1 pole, many throws | multimeter range dial |

**Ratings:** a switch is rated for max **current** and **voltage** (e.g. 3 A 125 VAC); exceeding them causes arcing, welding, fire. **Break-before-make** (most SPDT) disconnects one contact before making the other.

<div class="src">Sources: <i>Lessons in Electric Circuits</i> Vol. IV ch. 4 "Switches" (switch types, contact normal state, make/break sequence); IEEE Std 315 symbols; Berkeley 2026 Q24–25, PHI 2026 Q25.</div>

<!-- page: 3-way & 4-way switch wiring | rule: R3.c.vi, R-II.c.vii | index: 3-way switch; three-way switch; 4-way switch; four-way switch; travelers; staircase switch; hallway light; 3-way switch logic, XOR; 3-way switch truth table; control light from two places -->

:::plain In plain words
A **3-way** setup lets **two switches** control **one light**, like at the top and bottom of the stairs.

- Flipping **either** switch always changes the light.
- The light is on when both switches point to the **same** traveler wire.
:::

{{gen:svg_threeway}}

:::cols2
### Wiring rule (memorize)
1. Source **+** → **COM** of SW1.
2. SW1's two outer terminals → **two travelers** → SW2's two outer terminals.
3. **COM** of SW2 → lamp → back to source **−**.
- The **commons** go to source and lamp; the **travelers** link the throws. Wiring a common as a traveler = lamp only works in some positions (classic mistake).
- On a real SPDT the **COM is usually the middle pin** — confirm with continuity (beep) in both positions.

### 3-way truth table {{check:M6-1}}
| SW1 → | SW2 → | Lamp |
|---|---|---|
| traveler 1 | traveler 1 | **ON** |
| traveler 1 | traveler 2 | OFF |
| traveler 2 | traveler 1 | OFF |
| traveler 2 | traveler 2 | **ON** |
Write SW position as 0/1: Lamp = **(S1 XNOR S2)**. Flipping **either** switch always changes the lamp — exactly like **XOR/XNOR** (M8). "Either switch toggles the light" (Berkeley 2026 Q25: on only when both connect to the **same traveler**).
:::

### 4-way (3 or more locations)
{{gen:svg_fourway}}
Each 4-way (DPDT) is wired between the travelers. Position 1 passes them straight; position 2 **crosses** them. Lamp state = XOR of all switch positions (odd number of flips → toggled).

<div class="src">Sources: <i>Lessons in Electric Circuits</i> Vol. IV ch. 4 & Vol. I ch. 5; rule R-II.c.vii (wire a 3-way switch using SPDT switches); truth table checked by tools/binder_checks.py (circuit path simulation).</div>

<!-- page: Relays, fuses, breakers, GFCI, AFCI | rule: R3.c.vi | index: relay; relay contacts COM NO NC; flyback diode; solid-state relay; fuse; fast-blow fuse; slow-blow fuse; time-delay fuse; fuse rating; circuit breaker; thermal breaker; magnetic breaker; GFCI; ground fault circuit interrupter; ground fault; AFCI; arc fault; surge protector; fuse vs breaker vs GFCI; overcurrent protection; wire gauge ampacity; tripping -->

:::plain In plain words
- **Fuses and breakers** protect the **wires** from too much current, which could start a fire. A fuse melts once; a breaker can be reset.
- A **GFCI** protects **people**: it trips when even a tiny bit of current leaks where it shouldn't, like through you.
- A **relay** is a switch flipped by an electromagnet, so a small current can control a big one.
:::

### Fuse vs breaker vs GFCI vs AFCI
| | **Fuse** | **Circuit breaker** | **GFCI** | **AFCI** |
|---|---|---|---|---|
| Protects | **wires & equipment** (fire) | **wires & equipment** (fire) | **PEOPLE** (shock) | wires/home (**fire from arcs**) |
| Detects | **overcurrent** (too much current) | **overcurrent**: overload + short | **ground fault**: current leaking to ground — **hot ≠ neutral** current | **arcing** (sparking) patterns |
| Trips at | above its rating (e.g. 5 A) | above its rating (15 A, 20 A) | difference of **4–6 mA (~5 mA)** | arc signature |
| Speed | fast-blow or slow-blow | thermal = slow (overload); magnetic = instant (short) | within ~**1/40 s** (25 ms) | fast |
| After trip | **replace** (one-time, melts) | **reset** (reusable) | press **RESET** (TEST button checks it) | reset |
| How | metal link **melts** (Joule heating) | **bimetal strip** bends (heat) / electromagnet pulls latch | compares hot & neutral currents | electronics sense arcs |
| Where | appliances, cars, multimeter, plugs | household panel | **near water**: bathrooms, kitchens, outdoors, garages, pools | bedrooms, living areas |

:::cols2
### Key facts
- Fuses and breakers go on the **hot** (supply) side, in **series** with the load.
- **Fuse rating:** above normal operating current but **below the wire's capacity**. A fuse **carries** its rated current; it blows when current goes **above** it (and slowly for small overloads).
- **Slow-blow (time-delay)** fuses tolerate brief surges (motor start); **fast-blow** protect sensitive electronics.
- **Replace a fuse only with the same rating.** Bigger fuse → wire can overheat → fire.
- A **GFCI does NOT trip on an overload** or on a person touching hot *and* neutral while insulated from ground (current balanced). A breaker does **not** protect a person from a 100 mA shock (far below 15 A).
- Household wire: **14 AWG → 15 A** breaker, **12 AWG → 20 A** (NEC).
- **Surge protector**: MOV diverts voltage spikes (not overcurrent).

### Relays
- An **electrically operated switch**: small current through the **coil** pulls the contacts (**COM, NO, NC**).
- **Why:** a **low-power** control circuit (logic, 5 V, a small switch) safely switches a **high-power** load; the two circuits are **electrically isolated**.
- Coil off → COM–**NC** connected. Coil on → COM–**NO** connected.
- **Flyback diode** across the coil (reverse-biased) absorbs the **voltage spike** when the coil is switched off, protecting the driver (M7).
- **Solid-state relay** (SSR): no moving parts, silent, fast.
- Relays were the first digital logic (Shannon 1937, M1).
:::

<!-- page: Fuse & breaker calculations | rule: R3.c.vi | index: fuse, will it blow?; breaker, will it trip?; fuse rating, choosing; maximum power on a circuit -->

:::plain In plain words
**Will it blow?** Find the current with **I = P ÷ V** and compare it to the rating. Only **more than** the rating trips it.
:::

### Ex M6-2 · Will the fuse blow? (PHI 2026 Q29) {{check:M6-2}}
600 W device on 120 V with a 5 A fuse: I = P/V = 600/120 = **5.0 A** = the rating → **No**, it doesn't blow (fuses blow **above** rating) — but there is no safety margin.

### Ex M6-3 · Will the breaker trip? {{check:M6-3}}
1500 W hair dryer + 1200 W heater on one 120 V, 15 A circuit: I = 1500/120 + 1200/120 = 12.5 + 10.0 = **22.5 A** > 15 A → **trips**. Max power on the circuit: 120 × 15 = **1800 W**.

### Ex M6-4 · Choosing a fuse {{check:M6-4}}
A 12 V car amplifier draws 2.0 A normally. ~125 % margin → 2.5 A → choose the next standard size, **3 A** (5 A would also work if the wire is rated for it; never above the wire rating).

<div class="src">Sources: UL 943 (GFCI Class A, trips at 4–6 mA; "about 1/40 s": OSHA Construction eTool, Ground-Fault Circuit Interrupters); NEC (NFPA 70) §210.8 (GFCI locations), §210.12 (AFCI), §240.4(D) (14 AWG 15 A, 12 AWG 20 A); <i>Lessons in Electric Circuits</i> Vol. I ch. 12 "Fuses", Vol. IV ch. 5 "Electromechanical relays"; PHI 2026 Q29 & key. Fuse margin: NEC §210.20(A) requires overcurrent devices rated ≥ 125 % of a continuous load — follow the question if it gives its own rule.</div>

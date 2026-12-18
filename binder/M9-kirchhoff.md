<!-- page: KVL & KCL: rules, signs, procedure | rule: R3.c.ix (States/Nationals), R3.e.i | index: Kirchhoff's laws; KCL; Kirchhoff's current law; junction rule; node rule; KVL; Kirchhoff's voltage law; loop rule; sign conventions, KVL; conservation of charge; conservation of energy; negative current answer; mesh analysis; loop currents; nodal analysis; node voltage method; branch current method; opposing batteries -->

:::plain In plain words
**Rule note:** Kirchhoff analysis is a **States/Nationals** topic (R3.c.ix). Invitationals may or may not include it, so it is here just in case.

Two rules that are really just common sense:

- **KCL (junctions):** current that flows **in** must flow **out**, like cars at an intersection. None disappear.
- **KVL (loops):** all the way around a loop, the voltage **ups** (batteries) equal the **downs** (resistors). It's like walking up and down hills and ending where you started.
:::

:::cols2
### KCL — current law (junction/node rule)
**Σ I_in = Σ I_out** at every node. Based on **conservation of charge** (PHI 2026 Q31, Berkeley Q17).

### KVL — voltage law (loop rule)
**Σ ΔV = 0** around any closed loop: rises = drops. Based on **conservation of energy** (Berkeley Q18).

### Signs when walking a loop
| Walk across… | ΔV |
|---|---|
| Battery **− → +** (short plate to long) | **+ε** (rise) |
| Battery + → − | −ε |
| Resistor **in the same direction** as its assumed current | **−I·R** (drop) |
| Resistor **against** its assumed current | +I·R |

- **Guess** current directions; if an answer comes out **negative**, the current really flows the **other way** (magnitude is right).
- A battery with current flowing **into its + terminal** is being **charged** (absorbing power).
- R3.e.i: never more than **2 equations** — choose the method that gives ≤ 2 unknowns.

### Method A — Branch currents
1. Label branch currents I₁, I₂, I₃ with arrows. 2. KCL at one node (I₃ = I₁ + I₂) → substitute to leave **2 unknowns**. 3. KVL around 2 loops. 4. Solve (M0 elimination formula).

### Method B — Mesh (loop) currents
One current per window (both clockwise). A resistor shared by two meshes carries **(I_a − I_b)**. 2 windows → 2 equations.

### Method C — Node voltage (often fastest: 1 unknown!)
Ground the bottom node (0 V). Call the top node V. KCL: Σ (V_source − V)/R = V/R_load … → **one** equation in V.
:::

### Ex M9-1 · KCL (Berkeley 2026 Q19) {{check:M9-1}}
Two wires carry current into a node, one with 4 A; one wire carries 7 A out. 4 + I = 7 → **I = 3 A** in.

### Ex M9-2 · One loop, opposing batteries {{check:M9-2}}
12 V and 3.0 V batteries face each other (+ to +) in a loop with 100 Ω and 200 Ω. Net EMF = 12 − 3.0 = 9.0 V; I = 9.0/300 = **30 mA**, flowing the way the **12 V** battery pushes. The 3.0 V battery is being **charged**. V(200 Ω) = **6.0 V**.

### Ex M9-3 · Find an unknown voltage {{check:M9-3}}
A loop has a 9.0 V battery and three resistors. Two measured drops are 2.5 V and 4.0 V. KVL: 9.0 − 2.5 − 4.0 − V_x = 0 → **V_x = 2.5 V**.

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §21.3 "Kirchhoff's Rules" (sign conventions, procedure); <i>Lessons in Electric Circuits</i> Vol. I ch. 6.6–6.7 (KVL, KCL) and ch. 10 (branch current, mesh, node voltage). Rule R3.c.ix: KVL/KCL tested at States/Nationals; learned anyway (docs/00-event-brief.md).</div>

<!-- page: Two-source circuit solved three ways | rule: R3.c.ix, R3.e.i | index: two-loop circuit; two-source circuit; KVL worked example; mesh current example; node voltage example; charging battery; 2 equations, circuit; multi-source circuit -->

:::plain In plain words
The same circuit, solved three ways, to show they all give the same answer. Use **node voltage** when you can: it has only **one** unknown.
:::

```
              R1 = 4.0 Ω       node X        R2 = 2.0 Ω
       ┌────────/\/\/────────────●────────────/\/\/────────┐
       │ +                       │                       + │
      ═══  E1 = 12 V          R3 = 6.0 Ω          E2 = 6.0 V ═══
       │ −                       │                       − │
       └─────────────────────────●─────────────────────────┘
                              ground (0 V)
```
Unknowns: I₁ (from E1 through R1 to X), I₂ (from E2 through R2 to X), I₃ (down through R3).

:::cols2
### Method C — node voltage (1 equation) {{check:M9-4}}
KCL at X: (12 − V)/4.0 + (6.0 − V)/2.0 = V/6.0
× 12: 3(12 − V) + 6(6.0 − V) = 2V → 72 = 11V → **V_X = 6.55 V**
- I₁ = (12 − 6.545)/4.0 = **1.36 A**
- I₂ = (6.0 − 6.545)/2.0 = **−0.273 A** → negative: really **0.273 A flows from X into E2's + terminal** (E2 is being **charged**).
- I₃ = 6.545/6.0 = **1.09 A**
- KCL check: 1.364 + (−0.273) = 1.091 ✔

### Method B — mesh currents (2 equations) {{check:M9-5}}
I_a = left window, I_b = right window, both **clockwise**. R3 carries (I_a − I_b) downward.
- Left loop: 12 − 4.0·I_a − 6.0(I_a − I_b) = 0 → **10·I_a − 6·I_b = 12**
- Right loop: −6.0(I_b − I_a) − 2.0·I_b − 6.0 = 0 → **6·I_a − 8·I_b = 6**
- D = 10(−8) − 6(−6) = **−44**; I_a = (12·(−8) − 6·(−6))/(−44) = **1.36 A**; I_b = (10·6 − 6·12)/(−44) = **0.273 A**
- Same answers: I₁ = I_a, I₃ = I_a − I_b = **1.09 A**, I_b = 0.273 A clockwise = into E2's +.
:::

### Power check {{check:M9-6}}
E1 supplies 12 × 1.364 = **16.4 W**. E2 **absorbs** 6.0 × 0.273 = **1.64 W** (charging). Resistors: I₁²R1 = **7.44 W**, I₂²R2 = **0.149 W**, I₃²R3 = **7.14 W**. Supplied 16.4 W = 1.64 + 7.44 + 0.149 + 7.14 ✔ (energy conserved).

:::box Exam tips
Write the KCL equation first — it often removes a variable. Always state your assumed directions on the diagram. Use the node method when all sources share one node with ground. Check with KCL at the other node and with power balance. Never set up more than **2** equations (R3.e.i).
:::

<div class="src">Sources: OpenStax <i>College Physics 2e</i> §21.3 (worked Kirchhoff examples); Berkeley 2026 Part II Q5–8 and BullSO 2026 Part II Q5–8 (nodal and mesh questions). All values recomputed by tools/binder_checks.py.</div>

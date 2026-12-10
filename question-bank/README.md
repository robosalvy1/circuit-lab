# question-bank/ — practice questions

One Markdown file per module code: `MTH.md`, `HIS.md`, `STA.md`, `ACDC.md`, `UNI.md`, `DCC.md`, `CTL.md`,
`PNJ.md`, `DIG.md`, `BIN.md`, `KIR.md`, `LAB.md` (codes defined in
[`docs/03-syllabus.md`](../docs/03-syllabus.md)). Workstream **WS-3** fills it, and WS-4 builds mocks from it.

## Question format (mandatory, so tools and other agents can parse it)

Each question is a level-3 heading with a unique ID, a metadata list, the question, and a collapsible answer:

````markdown
### DCC-0001
- module: M5
- rule: R3.c.v
- level: regional            # regional | state
- difficulty: 2              # 1 easy · 2 medium · 3 hard
- type: calc                 # mc | short | calc | diagram | truth-table | ranking
- origin: original           # original | adapted | verbatim
- source: —                  # e.g. "2026 BullSO Q14" when adapted/verbatim
- verified: yes              # yes = answer recomputed by a tool; give the command below
- points: 3

A 12.0 V battery is connected to a 4.0 Ω resistor in series with a parallel pair of 6.0 Ω and 3.0 Ω resistors.
What current leaves the battery?

<details><summary>Answer</summary>

**2.0 A**

R_parallel = (6.0·3.0)/(6.0+3.0) = 2.0 Ω; R_eq = 4.0 + 2.0 = 6.0 Ω; I = 12.0/6.0 = 2.0 A.

Check: `python3 -I tools/circuit.py "s(4, p(6, 3))" --volts 12`
</details>
````

Multiple choice: list options as `A.` … `D.` lines under the question. The answer block gives the letter **and**
the value.

## Rules

- IDs are `<CODE>-<4 digits>`, sequential per file, and never reused or renumbered. Deleted questions keep their
  heading with `~~retired~~`.
- Every question must respect the R3.e math ceiling: no trig, calculus, matrices or complex numbers, no system of
  more than 2 equations, and binary is whole numbers with addition only.
- `level: state` for anything needing KVL/KCL (M9) or comparable difficulty.
- Diagrams: describe circuits unambiguously in text (node lists) or include an SVG in `question-bank/figures/`
  named `<ID>.svg`.
- Questions taken from copyrighted tests (`origin: verbatim/adapted`) stay in this **private** repo for team study
  only.

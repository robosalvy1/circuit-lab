# notes/ — study notes, one file per syllabus module

These notes are what the competitors learn from, and later the source for binder pages. Workstream **WS-2** in
[`docs/06-agent-workstreams.md`](../docs/06-agent-workstreams.md) creates them.

## File names

`M<n>-<slug>.md`, exactly these 11:

```
M0-math-units-sigfigs.md        M6-control-devices.md
M1-history.md                   M7-pn-junctions-diodes-leds.md
M2-charges-fields-coulomb.md    M8-digital-logic-binary.md
M3-ac-dc.md                     M9-kirchhoff.md
M4-quantities-power-energy.md   M10-instruments-hands-on.md
M5-dc-circuits.md
```

## Template (every module file follows this structure)

```markdown
# M<n> — <Title>

> **Rule:** R3.c.<x> · **Priority:** ★★★ · **Level:** regional (or "states only")
> **Scope boundary:** <copy the module's out-of-scope line from docs/03-syllabus.md>

## Key ideas
<short paragraphs; define every term the first time it appears>

## Formulas
| Quantity | Formula | Units | When to use |

## Worked examples
### Example 1 — <title>
**Problem.** …
**Solution.** step by step, with units at every step and sig figs at the end
**Check.** verified with `python3 -I tools/<tool>.py …` (or the inline check you used)

## Quick reference
<tables a student would want in the binder>

## Common mistakes
- …

## Out of scope — do not study
- …

## Sources
- <rule manual page / OpenStax section / slide deck number> 
```

## Standards

- Division B audience (grades 6–9). Precise, but plain-spoken.
- SI units everywhere, and sig figs on every final answer (R3.b).
- Every numeric example is verified by a tool or an inline Python check, and the check is written down.
- Anything beyond the syllabus boundary goes in a clearly labelled "Background — not tested" box, or is left out.

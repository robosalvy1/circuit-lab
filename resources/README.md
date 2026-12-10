# resources/ — downloaded source material (read-only)

Everything here was downloaded on **2026-12-10** from the sources listed below. **Treat this folder as read-only
reference.** Don't edit these files. Derived work (notes, extracted text, analysis) goes elsewhere, or into a
`text/` subfolder with a header naming its source. Checksums are in [`MANIFEST.tsv`](MANIFEST.tsv) (regenerate
with `scripts/resource-manifest.sh`).

> **Copyright:** the rules manuals, slide decks and practice tests are © Science Olympiad, Inc. or the respective
> tournament authors. They are freely published for team study. This repository must stay **private**; don't
> redistribute them.

## Scope labels (vs. the 2027 rules)

- 🟢 **in scope**: use freely.
- 🟡 **mixed**: parts are out of scope; check [`docs/02-rule-changes-2026-to-2027.md`](../docs/02-rule-changes-2026-to-2027.md).
- 🔴 **out of scope**: background only; don't study for points.

## official/rules/

| File | What | Source |
|---|---|---|
| `2027-div-b-rules-manual.pdf` | **The 2027 Division B Rules Manual.** Circuit Lab is on pp. B12–B13; calculator classes on p. B70. Authoritative. | [soinc.org](https://www.soinc.org/sites/default/files/uploaded_files/Science_Olympiad_Div_B_Rules_2027_for_Web_Secured.pdf) |
| `2026-div-b-rules-manual.pdf` | 2026 manual, kept only to diff against (old rules) | [soinc.org](https://www.soinc.org/sites/default/files/uploaded_files/Science_Olympiad_Div_B_Rules_2026_for_Web_Secured.pdf) |
| `2027-event-slate.pdf` | 2027 national event list, Div B and C | [soinc.org](https://soinc.org/sites/default/files/uploaded_files/Div_B_C_27_Slate.pdf) |
| `2027-national-conflict-blocks.pdf` | 2027 nationals scheduling blocks (Circuit Lab B is in block 4 with Roller Coaster and Scrambler) | [soinc.org](https://www.soinc.org/sites/default/files/uploaded_files/SO_Conflict_Blocks_2027_.pdf) |

The transcription is [`docs/01-rules-2027-circuit-lab-b.md`](../docs/01-rules-2027-circuit-lab-b.md).

## official/training-slides/

Practice slide decks by the physics national event supervisors, from the
[Circuit Lab B event page](https://www.soinc.org/circuit-lab-b). They were written for earlier seasons, so the scope
labels matter.

| # | File | Topics (per soinc.org) | 2027 scope |
|---|---|---|---|
| 01 | `01-introduction-terms-ohms-law.ppt` † | Introduction, terms, Ohm's law | 🟢 |
| 02 | `02-static-electricity-conductors-measurements.ppt` † | Static electricity, conductors, inductors, making measurements | 🟡 inductors out |
| 03 | `03-kitchen-batteries-series-parallel.ppt` | Kitchen batteries, series and parallel circuits | 🟢 |
| 04 | `04-advanced-series-parallel.ppt` | More advanced series and parallel circuits | 🟢 |
| 05 | `05-magnets-voltage-current-dividers.ppt` | Magnets, voltage dividers, current dividers | 🟡 magnets out, dividers in |
| 06 | `06-electric-charge-fields-capacitors.ppt` | Electric charge, fields, capacitors | 🟡 capacitors out |
| 07 | `07-electromagnets-motors.ppt` | Electromagnets and motors | 🔴 |
| 08 | `08-motors-sample-competition.ppt` | Motors and sample competition | 🔴 (the sample-competition format is still informative) |
| 09 | `09-multiple-sources-notation-resistor-codes.ppt` | Multiple sources, special notation, resistor marking | 🟢 (multi-source needs KVL, states) |
| 10 | `10-kirchhoff-wheatstone-thevenin-norton.ppt` | KVL/KCL, Wheatstone bridges, Thévenin, Norton | 🟡 Thévenin/Norton out |
| 11 | `11-specialty-devices-superposition-troubleshooting.pptx` | Specialty devices, dependent sources, superposition, troubleshooting | 🟡 troubleshooting in; dependent sources and superposition out |
| 12 | `12-leds-diodes-op-amps.pptx` | LEDs, diodes, operational amplifiers | 🟡 op-amps out |
| 13 | `13-rc-circuits.pptx` | RC circuits | 🔴 (capacitance excluded) |
| 14 | `14-pn-junctions.pptx` | PN junctions | 🟢 **new core topic** |
| 15 | `15-digital-logic.pptx` | Digital logic ("Not a topic in 2026") | 🟢 **new core topic** |

† Over 45 MB, so not stored in git. Run `scripts/fetch-large-resources.sh` after cloning.
`.ppt` = legacy binary PowerPoint (no converter on this machine); `.pptx` = ZIP/XML (text extractable with Python
stdlib; see WS-8).

## official/tools/

| File | What | Scope |
|---|---|---|
| `circuit-lab-homework-generator-v13.xlsx` | Official "2027 Circuit Lab Homework Generator": randomized worksheets with answers. Sheets: Material Datasheets, L1 VIR, L1 Magnetism, L2 Parallel, L3–L6, L8 Combination, L7 Multi-Source, L9 Switches, L10 Resistors, L11 Wheatstone, L12 Dependent Source, L13 Superposition, L14 Norton-Thevenin, LED Datasheet, L15 Diode | 🟢 VIR, Parallel, Combination, Switches, Resistors, LED, Diode · 🟡 Multi-Source and Wheatstone (KVL, states) · 🔴 Magnetism, Dependent Source, Superposition, Norton-Thevenin |
| `breadboard-resistors-reference-2019.pdf` | "2019 Circuit/Bread Board Resistors" reference sheet | 🟢 |

Source: [soinc.org Circuit Lab B page](https://www.soinc.org/circuit-lab-b).

## practice-tests/2026/

Official practice tests linked from the Circuit Lab B event page ("Practice Problems & Tests — Previous Seasons").
**All written to the 2026 rules.** Scope audit is WS-1.

| Tournament | Date | Files | Notes |
|---|---|---|---|
| Pembroke Hill Invitational (PHI) | 2025-12-06 | `2026-pembroke-hill-invitational_{test,key,answer-sheet}.pdf` | Short-answer test, items worth 1–2 pts; shortest of the three |
| BullSO (Univ. of South Florida) | 2026-01-24 | `2026-bullso-invitational_{test,key}.pdf` | 100 pts; Part I multiple choice (41 pts) + more |
| Science Olympiad @ Berkeley | 2026-02-28 | `2026-berkeley-invitational_{test,key,answer-sheet}.pdf` | 160 pts incl. a 40-pt hands-on task; 4 sections; probably the hardest |

Sources: Google Drive folders linked from soinc.org:
[Pembroke Hill](https://drive.google.com/drive/folders/18_JSo5INjEBEKjrAcYtpdyQOgxTrPj3E),
[Berkeley](https://drive.google.com/drive/folders/1MaQqY2djJaWI1ZJc_B2hxEJ7Dd-6PcYe),
[BullSO](https://drive.google.com/drive/folders/1O1duR0PqVUilIS5VwtgkbmHq8Oo0fqv4).

`practice-tests/text/` holds Ghostscript text extractions of the tests and keys, for **search only**. Equations,
diagrams and spacing are damaged (the Berkeley text lost its word spacing). Always confirm against the PDF.

## Not downloaded (links only)

| Resource | Why not | Link |
|---|---|---|
| scioly.org wiki and test exchange | Site blocks automated access (Anubis). **A human should browse it.** | <https://scioly.org/wiki/index.php/Circuit_Lab>, <https://scioly.org/tests> |
| Circuit Lab Starter Pack 26-27 | Paid (SO Store) | [store.soinc.org](https://store.soinc.org/us/starter-packs/c/3405/circuit-lab-starter-pack-26-27/p/208726) |
| 2027 National Test Packet (Div B) | Paid (SO Store) | [store.soinc.org](https://store.soinc.org/us/digital-test-packets/c/2723/test-packet-2027-division-b/p/208677) |
| Ward's Science Circuit Lab kit | Paid kit | [wardsci.com](https://www.wardsci.com/us/en/curriculum/science-olympiad/events) |
| "Shocking Insights" Circuit Lab webinar | Video | [YouTube](https://youtu.be/ZhS-WAcnFtw) |
| Event Logistics Resource Sheet | Generic tournament-planning sheet for all events; nothing Circuit-Lab-specific beyond "supply list + requested supplies per team" | [Google Drive](https://drive.google.com/file/d/1hEm1Edn2m_0c5-hAFRr8PufZR1N6PDGr/view) |
| *Lessons in Electric Circuits* (free textbook) | Large; read online | <http://www.ibiblio.org/kuphaldt/electricCircuits/> |
| OpenStax *College Physics 2e* (free textbook; ch. 18–21) | Large; read online | <https://openstax.org/details/books/college-physics-2e> |
| PhET simulations (circuit construction kit, etc.) | Interactive | <https://phet.colorado.edu/en/simulations/filter?subjects=physics&type=html> |
| TryEngineering / Teach Engineering lessons | Web | [TryEngineering](https://tryengineering.org/search/?q=Circuit%20Lab), [Teach Engineering](https://www.teachengineering.org/lessons/cub_housing_lesson02) |

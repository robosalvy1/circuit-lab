<img src="assets/icon.svg" width="64" height="64" alt="">

# Circuit Lab — Science Olympiad Division B, 2027 season

**Goal:** 1st place in Circuit Lab at the **Harvard Undergraduate Science Olympiad (HUSO) Invitational,
Division B: Sunday, February 7, 2027**, Harvard College, Cambridge, MA.

Circuit Lab is a 50-minute event for teams of up to 2: a **written test (50–75%)** on electricity and electronics
plus **hands-on tasks (25–50%)** with breadboards and multimeters. Bring unlimited paper notes, 2 graphing
calculators, and optionally your own multimeter.

> ⚠️ **The 2027 rules changed a lot.** Magnetism and capacitors are out. **Digital logic, binary, and PN
> junctions/diodes/LEDs** are in. Older tests and notes are only partly usable. See
> [`docs/02-rule-changes-2026-to-2027.md`](docs/02-rule-changes-2026-to-2027.md).

> 📘 **Finished binder (PDF, 83 pages, easy-focus design with "In plain words" boxes; print single-sided at 100 %):**
> [**Circuit-Lab-B-Binder-HUSO-2027.pdf**](Circuit-Lab-B-Binder-HUSO-2027.pdf) ·
> [direct download](https://github.com/robosalvy1/circuit-lab/raw/main/Circuit-Lab-B-Binder-HUSO-2027.pdf) ·
> how to print, tab and test it: [`binder/README.md`](binder/README.md)

## Start here

| If you are… | Read |
|---|---|
| A competitor or coach | [Event brief](docs/00-event-brief.md) → [Syllabus](docs/03-syllabus.md) → [Training plan](docs/05-training-plan.md) → [Hands-on guide](docs/04-hands-on-guide.md) |
| An AI agent | [`AGENTS.md`](AGENTS.md), then the [workstream backlog](docs/06-agent-workstreams.md) |
| Looking for a source file | [`resources/README.md`](resources/README.md) |

## Layout

| Folder | Contents |
|---|---|
| `docs/` | Event brief, official rules transcription, 2026→2027 rule diff, syllabus, hands-on guide, training plan, agent workstreams |
| `resources/` | Downloaded official material: 2027 and 2026 rules manuals, 15 training slide decks, homework generator, three 2026 practice tests with keys |
| `notes/` | Study notes, one per syllabus module |
| `question-bank/` | Practice questions in a strict, machine-checkable format |
| `hands-on/` | Lab procedures for each hands-on task, plus the practice kit list |
| `practice-log/` | Log of every timed set and mock, plus the score trend |
| `scripts/` | Autosave to GitHub, timer installer, resource fetch/manifest, PDF-to-text |

## Saving to GitHub

This repo saves itself to **github.com/robosalvy1/circuit-lab** (private):
- after every Claude Code agent turn (project Stop hook),
- every 10 minutes via a systemd user timer (`systemctl --user list-timers circuit-lab-autosave.timer`),
- or on demand: `scripts/autosave.sh`.

Log: `.git/autosave.log`. To turn the timer off: `systemctl --user disable --now circuit-lab-autosave.timer`.

**After cloning on a new machine:** run `scripts/fetch-large-resources.sh` (two slide decks are too large for
GitHub). Optionally run `scripts/install-autosave-timer.sh`.

## Private repository

The rules manuals, slide decks and practice tests are © Science Olympiad, Inc. and the tournament authors. They're
kept here for team study only. **Keep this repository private.**

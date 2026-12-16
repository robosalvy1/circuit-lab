#!/usr/bin/env python3
"""Build the Circuit Lab Blooket study set from the competition binder.

Run:  python3 -I study/blooket/build_blooket.py
Out:  study/blooket/circuit-lab-blooket-ALL.csv   (every question, Blooket import template)
      study/blooket/sets/<topic>.csv               (one smaller set per topic)
      study/blooket/answer-key.md                  (printable list with binder locations)

Design rule: we HAVE the binder in the room (R2.c), so these questions drill
  1. where to look in the binder (speed),
  2. ideas you must recognize instantly (they're slow to look up mid-question),
  3. traps and sanity checks, and
  4. quick mental math that's faster than flipping pages.
Long tables (colour-code chart, binary 0-255, R_eq tables, pinout drawings) stay in the binder.

Every numeric answer goes through num(), which recomputes it and stops the build
if the shown answer is more than 1 % off (AGENTS.md hard rule 3).
"""
import csv
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent


def num(computed, shown, text=None, tol=0.01):
    """Assert the displayed number matches the recomputed value; return the answer text."""
    if shown == 0:
        assert abs(computed) < 1e-9, (computed, shown)
    else:
        assert abs(computed - shown) / abs(shown) <= tol, f"check failed: computed {computed}, shown {shown}"
    return text if text is not None else f"{shown:g}"


def b2d(s):
    return int(s.replace(" ", ""), 2)


def par(*rs):
    return 1 / sum(1 / r for r in rs)


def color(*bands):
    d = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4, "green": 5,
         "blue": 6, "violet": 7, "grey": 8, "white": 9}
    *digits, mult = bands
    return int("".join(str(d[b]) for b in digits)) * 10 ** d[mult]


Q = []       # in Blooket: (topic, binder location, question, correct, [wrong...], seconds)
LOOKUP = []  # binder-only: same shape, NOT in Blooket, listed in the answer key as look-up drills

# Pure table look-ups. Memorizing these is wasted effort because the binder answers them in seconds,
# so they stay out of the Blooket. A question is matched if its text starts with one of these.
LOOKUP_PREFIXES = (
    # units & constants
    "Unit of conductance", "Electric field units", "Charge of one electron", "About how many electrons make 1 coulomb",
    # history details (M1 one-pager has them in one table)
    "Which scientist was Italian", "Which three were German", "Which discovery came FIRST",
    "Who showed in 1937", "Who named the + and", "Galvani's frog-leg", "Which TWO tested scientists",
    # static: specific materials (triboelectric table)
    "Glass rubbed with silk", "Balloon rubbed on hair",
    # AC/DC, batteries, wiring tables
    "Europe's mains", "Rechargeable NiMH", "Li-ion phone cell", "How many 2.0 V cells",
    "About how much current can you just barely FEEL", "US house wiring: hot", "US house wiring: ground",
    "On a US outlet, the SHORT",
    # wire gauge
    "Which is the THICKER wire",
    # resistor colour code (chart is in M5)
    "Colour → digit", "Gold tolerance band", "Silver tolerance band", "Yellow-violet-red-gold",
    "Brown-black-orange-gold", "Red-red-brown-gold", "Brown-black-red-gold", "Bands for 680",
    "SMD code", "\"4R7\"",
    # switches & protection tables
    "How many terminals does an SPDT", "How many terminals does a DPDT", "Where are GFCI outlets",
    # diode/PN tables
    "Germanium diode forward drop", "Which diode has the LOWEST", "Doping silicon with phosphorus",
    "Doping silicon with boron", "Majority carriers in p-type", "The FLAT edge on an LED",
    # Boolean law table & formula sheet
    "A + A·B = (absorption)", "A + 1 =", "A ⊕ 1 =", "Full adder Sum", "How many select lines",
    "Majority of 3", "How many bits in a byte",
    # IC part numbers (M10 pinout page)
    "7400 =", "7404 =", "7486 =", "7408 =", "7432 =",
)


def q(topic, where, text, correct, wrong, sec=20):
    assert 2 <= len(wrong) + 1 <= 4, text
    assert correct not in wrong, text
    row = (topic, where, text, correct, wrong, sec)
    (LOOKUP if text.startswith(LOOKUP_PREFIXES) else Q).append(row)


# ---------------------------------------------------------------- 1. Binder & test-day strategy
T = "binder-strategy"
q(T, "START p.1", "You see a word on the test and don't know where it is in the binder. Where do you go FIRST?",
  "INDEX tab (A–Z)", ["Flip through M0–M10", "FORM tab", "LAB tab"])
q(T, "START p.1", "You need a formula FAST (LED resistor, KVL, De Morgan…). Which tab?",
  "FORM (red, 2 pages)", ["INDEX", "M0", "LAB"])
q(T, "START p.1", "The hands-on task cards (mystery resistor, 3-way switch, etc.) are in which tab?",
  "LAB (dark green)", ["M10", "FORM", "M5"])
q(T, "M8 · Binary 0–255 table", "Convert 173 to 8-bit binary in the fastest way with the binder:",
  "Look it up in the M8 Binary 0–255 table", ["Divide by 2 eight times", "Use the FORM sheet", "Skip it"])
q(T, "M5 · R_eq lookup tables", "You need 470 Ω ‖ 680 Ω quickly. Fastest binder move?",
  "M5 R_eq lookup table (row × column)", ["M9 Kirchhoff page", "FORM Coulomb section", "M10 breadboard page"])
q(T, "M10 · 7400 pinouts", "Need to know which pins are the inputs of a 7486 chip. Which tab?",
  "M10 (7400-series pinouts)", ["M7", "M6", "M3"])
q(T, "START · Partner roles", "In our plan, Partner B (\"Builder\") does what first?",
  "The hands-on task(s), using LAB + M10", ["Written test in order", "Only checks answers", "History questions"])
q(T, "START · Time plan", "How long before you skip a written question and circle it?",
  "About 2 minutes", ["30 seconds", "5 minutes", "Never skip"])
q(T, "START · Time plan", "What do you do in the last 5 minutes (45–50)?",
  "Swap and check each other's work", ["Start the hands-on", "Re-read the binder", "Erase guesses"])
q(T, "START · Time plan", "A multiple-choice question you can't solve with 1 minute left. What do you do?",
  "Guess — never leave a blank", ["Leave it blank", "Write 'skip'", "Pick all answers"])
q(T, "START · Before the clock", "Rule R2.c lets you remove binder pages. Which pages should you pull out and lay flat?",
  "The 2 FORM (formula) sheets", ["The INDEX", "The LAB cards", "None — not allowed"])
q(T, "START · Time plan", "What should you ask the event supervisor about in the first 2 minutes (R-II.b)?",
  "Breadboard internal wiring / rails", ["The answer key", "Extra time", "Which partner to use"])
q(T, "START · Answer checklist", "Partial credit tip: on a calc you can't finish, what should you still write?",
  "Formula + substituted numbers", ["Nothing", "Just a guess number", "'I don't know'"])
q(T, "START · Supplies", "How many Class III calculators can our team bring (R2.b)?",
  "2", ["1", "0", "Unlimited"])

# ---------------------------------------------------------------- 2. Scope (what is NOT tested)
T = "scope"
q(T, "START · Scope box", "Which topic is NOT tested in 2027 Circuit Lab B?",
  "Capacitance", ["Ohm's law", "Binary addition", "Kirchhoff's laws"])
q(T, "START · Scope box", "Which topic is NOT tested in 2027?",
  "Transistors & op-amps", ["LEDs", "Logic gates", "Fuses & breakers"])
q(T, "START · Scope box", "Which logic topic is OUT of scope?",
  "Flip-flops / sequential logic", ["De Morgan's law", "Half adders", "NAND-only circuits"])
q(T, "START · Scope box", "Is the magnetic field around a current-carrying wire tested in 2027?",
  "No (clarification 10/28/2026)", ["Yes, always", "Only at States", "Only in hands-on"])
q(T, "START · Scope box", "Max number of simultaneous equations you'll ever need (R3.e)?",
  "2", ["3", "4", "As many as loops"])
q(T, "START · Scope box", "What binary math is tested?",
  "Whole numbers, addition only", ["Negative numbers", "Subtraction & division", "Hexadecimal"])
q(T, "START · Scope box", "A question seems to need trig or calculus. What does that tell you?",
  "Re-read it — there's a simpler way", ["Use your calculator's sin key", "Skip it always", "It's a tiebreaker"])

# ---------------------------------------------------------------- 3. Units & prefixes (mental math)
T = "units"
q(T, "M0 · SI prefixes", "4.7 kΩ = ?", num(4.7e3, 4700, "4700 Ω"), ["470 Ω", "47 Ω", "0.0047 Ω"])
q(T, "M0 · SI prefixes", "250 mA = ?", num(250e-3, 0.25, "0.250 A"), ["2.50 A", "25.0 A", "0.0250 A"])
q(T, "M0 · SI prefixes", "0.00033 A = ?", num(0.00033e6, 330, "330 µA"), ["33 µA", "3.3 mA", "330 mA"])
q(T, "M0 · Quick conversions", "1 kWh = how many joules?", num(1000 * 3600, 3.6e6, "3.6 × 10⁶ J"),
  ["1000 J", "3600 J", "6.0 × 10⁴ J"])
q(T, "M0 · Quick conversions", "1 Ah = how many coulombs?", num(1 * 3600, 3600, "3600 C"), ["1000 C", "60 C", "1 C"])
q(T, "M0 · Units table", "1 volt is the same as 1 …", "joule per coulomb (J/C)", ["coulomb per second", "joule per second", "ohm per amp"])
q(T, "M0 · Units table", "1 amp is the same as 1 …", "coulomb per second (C/s)", ["joule per coulomb", "volt per second", "watt per volt"])
q(T, "M0 · Units table", "1 watt is the same as 1 …", "joule per second (J/s)", ["joule per coulomb", "coulomb per second", "volt per amp"])
q(T, "M0 · Unit traps", "\"mAh\" on a battery measures…", "Charge", ["Energy", "Power", "Voltage"])
q(T, "M0 · Unit traps", "\"kWh\" on an electric bill measures…", "Energy", ["Power", "Current", "Charge"])
q(T, "M0 · Units table", "Unit of conductance (G = 1/R)?", "siemens (S)", ["henry (H)", "tesla (T)", "farad (F)"])
q(T, "M0 · Units table", "Electric field units?", "N/C (= V/m)", ["N·m", "C/N", "J/s"])
q(T, "M0 · Sig figs", "How many sig figs in 0.0250 A?", "3", ["2", "4", "5"])
q(T, "M0 · Sig figs", "12 V ÷ 470 Ω, written with correct sig figs:", num(float(f"{12 / 470:.2g}"), 0.026, "0.026 A"),
  ["0.02553 A", "0.0255 A", "0.03 A"])
q(T, "M0 · Sig figs", "Adding 1.20 V + 0.043 V. The answer is rounded to…", "Fewest decimal places: 1.24 V",
  ["Fewest sig figs: 1.2 V", "All digits: 1.243 V", "Nearest volt: 1 V"])
q(T, "M0 · Physical constants", "Charge of one electron (magnitude)?", "1.602 × 10⁻¹⁹ C",
  ["6.24 × 10¹⁸ C", "8.99 × 10⁹ C", "9.11 × 10⁻³¹ C"])
q(T, "M0 · Physical constants", "About how many electrons make 1 coulomb?", num(1 / 1.602e-19, 6.24e18, "6.24 × 10¹⁸"),
  ["1.6 × 10⁻¹⁹", "8.99 × 10⁹", "1000"])

# ---------------------------------------------------------------- 4. History (fastest to memorize)
T = "history"
q(T, "M1 · History one-pager", "Who built the first battery (the voltaic pile, 1800)?", "Volta", ["Galvani", "Franklin", "Ampère"])
q(T, "M1 · History one-pager", "Called \"the Newton of electricity\" (by Maxwell)?", "Ampère", ["Coulomb", "Ohm", "Faraday"])
q(T, "M1 · History one-pager", "Used a torsion balance to find the inverse-square law of electric force (1785)?",
  "Coulomb", ["Volta", "Ohm", "Hertz"])
q(T, "M1 · History one-pager", "Published V = IR in *Die galvanische Kette* (1827)?", "Ohm", ["Kirchhoff", "Ampère", "Volta"])
q(T, "M1 · History one-pager", "First to make and detect radio (EM) waves?", "Hertz", ["Tesla", "Edison", "Maxwell"])
q(T, "M1 · History one-pager", "Wrote *The Laws of Thought* — algebra with 0 and 1?", "Boole", ["Shannon", "Kirchhoff", "Ohm"])
q(T, "M1 · History one-pager", "Wrote the junction and loop laws while still a student (1845)?", "Kirchhoff", ["Ohm", "Boole", "Hertz"])
q(T, "M1 · Nationality box", "Which TWO tested scientists have NO unit named after them?",
  "Kirchhoff and Boole", ["Ohm and Hertz", "Volta and Coulomb", "Ampère and Boole"])
q(T, "M1 · Nationality box", "Which scientist was Italian?", "Volta", ["Ohm", "Ampère", "Hertz"])
q(T, "M1 · Nationality box", "Which three were German?", "Ohm, Kirchhoff, Hertz", ["Coulomb, Ampère, Volta", "Ohm, Boole, Volta", "Hertz, Coulomb, Boole"])
q(T, "M1 · Order by date", "Which discovery came FIRST?", "Coulomb's law (1785)", ["Voltaic pile (1800)", "Ohm's law (1827)", "Kirchhoff's laws (1845)"])
q(T, "M1 · Distractors", "Who showed in 1937 that Boole's logic works with switch circuits?", "Claude Shannon", ["Hertz", "Edison", "Tesla"])
q(T, "M1 · Distractors", "Who named the + and − charges (kite experiment)?", "Benjamin Franklin", ["Coulomb", "Volta", "Ampère"])
q(T, "M1 · Distractors", "Galvani's frog-leg \"animal electricity\" was argued against by…", "Volta", ["Ohm", "Hertz", "Boole"])
q(T, "M1 · Distractors", "Faraday and Tesla are on the 2027 list. True or false?",
  "False — they're trap answers", ["True", "Only Faraday", "Only Tesla"])

# ---------------------------------------------------------------- 5. Static electricity (M2)
T = "static"
q(T, "M2 · Charge basics", "An object GAINS electrons. Its charge becomes…", "Negative", ["Positive", "Neutral", "It gains protons"])
q(T, "M2 · Charge basics", "Charging by CONDUCTION (touching) gives the object…", "The SAME sign as the charger",
  ["The opposite sign", "No charge", "A random sign"])
q(T, "M2 · Charge basics", "Charging by INDUCTION (with grounding) gives the object…", "The OPPOSITE sign of the rod",
  ["The same sign", "No charge", "Double the charge"])
q(T, "M2 · Triboelectric", "Glass rubbed with silk: the glass becomes…", "Positive (loses electrons)",
  ["Negative (gains electrons)", "Neutral", "Positive (gains protons)"])
q(T, "M2 · Triboelectric", "Balloon rubbed on hair: the balloon becomes…", "Negative", ["Positive", "Neutral", "Magnetic"])
q(T, "M2 · Charge basics", "A charged balloon sticks to a neutral wall because of…", "Polarization", ["Conduction", "Magnetism", "Gravity"])
q(T, "M2 · Coulomb's law", "Distance between two charges doubles. The force becomes…", num((1 / 2) ** 2, 0.25, "¼ as big"),
  ["½ as big", "2× bigger", "4× bigger"])
q(T, "M2 · Coulomb's law", "Distance is cut in half. The force becomes…", num(1 / 0.5 ** 2, 4, "4× bigger"), ["2× bigger", "½ as big", "¼ as big"])
q(T, "M2 · Coulomb's law", "One charge doubles AND the distance triples. Force becomes…", num(2 / 3 ** 2, 2 / 9, "2/9 of F"),
  ["2/3 of F", "6 × F", "4/9 of F"])
q(T, "M2 · Coulomb's law", "A big charge and a small charge push on each other. Which feels the bigger force?",
  "Same size (Newton's 3rd law)", ["The small one", "The big one", "Depends on mass"])
q(T, "M2 · Electric field", "Electric field lines point…", "Away from +, toward −", ["Toward +, away from −", "Clockwise", "Along the wire only"])
q(T, "M2 · Electric field", "An electron in a field E feels a force…", "Opposite to E", ["Along E", "At 90° to E", "Zero"])
q(T, "M2 · Electric field", "Closer-together field lines mean…", "A stronger field", ["A weaker field", "Zero field", "Lines are crossing"])
q(T, "M2 · Conductors", "Inside a closed metal shell (Faraday cage), the electric field is…", "Zero", ["Doubled", "Strongest", "Pointing inward"])
q(T, "M2 · Hazards", "Best everyday way to REDUCE static buildup?", "Raise humidity / ground it", ["Dry the air", "Wear rubber soles", "Rub with wool"])
q(T, "M2 · Useful devices", "Why doesn't a Van de Graaff's huge voltage hurt badly?", "Very tiny current/charge",
  ["Voltage is fake", "It's AC", "Your hair absorbs it"])
q(T, "M2 · Coulomb's law", "Two forces on a charge: 3.0 N east and 4.0 N north. Net force?", num(math.hypot(3, 4), 5.0, "5.0 N"),
  ["7.0 N", "1.0 N", "12 N"], 30)

# ---------------------------------------------------------------- 6. AC/DC, batteries, safety (M3)
T = "ac-dc-safety"
q(T, "M3 · Mains facts", "US wall outlet voltage and frequency?", "120 V, 60 Hz", ["230 V, 50 Hz", "120 V, 50 Hz", "240 V, 60 Hz"])
q(T, "M3 · Mains facts", "Europe's mains?", "230 V, 50 Hz", ["120 V, 60 Hz", "110 V, 50 Hz", "300 V, 60 Hz"])
q(T, "M3 · RMS", "Peak voltage of a 120 V rms US outlet?", num(math.sqrt(2) * 120, 170, "≈170 V"), ["120 V", "85 V", "240 V"], 30)
q(T, "M3 · RMS", "Period of 60 Hz AC?", num(1000 / 60, 16.7, "16.7 ms"), ["60 ms", "0.6 s", "1.67 ms"], 30)
q(T, "M3 · DC vs AC", "Why did AC win the power grid?", "Transformers easily step voltage up/down",
  ["AC is safer to touch", "Batteries make AC", "AC has no losses"])
q(T, "M3 · Transmission", "Power lines use 10× the voltage. Line loss becomes…", num((1 / 10) ** 2, 0.01, "1/100"),
  ["1/10", "10×", "the same"])
q(T, "M3 · DC vs AC", "A device that turns AC into DC is a…", "Rectifier", ["Inverter", "Transformer", "Relay"])
q(T, "M3 · DC vs AC", "A device that turns DC into AC is an…", "Inverter", ["Rectifier", "Diode", "Fuse"])
q(T, "M3 · Batteries", "Voltage of an alkaline AA vs an alkaline D cell?", "Both 1.5 V (D just lasts longer)",
  ["D is higher", "AA is higher", "D is 9 V"])
q(T, "M3 · Batteries", "Rechargeable NiMH cell voltage?", "1.2 V", ["1.5 V", "3.7 V", "2.0 V"])
q(T, "M3 · Batteries", "Li-ion phone cell nominal voltage?", "3.6–3.7 V", ["1.5 V", "1.2 V", "9 V"])
q(T, "M3 · Battery packs", "4 alkaline AA cells in series give…", num(4 * 1.5, 6.0, "6.0 V"), ["1.5 V", "3.0 V", "4.5 V"])
q(T, "M3 · Battery packs", "3 AA in series, but one is put in BACKWARDS:", num(1.5 + 1.5 - 1.5, 1.5, "1.5 V"), ["4.5 V", "3.0 V", "0 V"], 30)
q(T, "M3 · Battery packs", "Cells in PARALLEL (+ to +): what adds up?", "Capacity (mAh); voltage stays the same",
  ["Voltage", "Both voltage and capacity", "Nothing"])
q(T, "M3 · Battery packs", "How many 2.0 V cells in a 12 V car battery?", num(12 / 2.0, 6, "6"), ["3", "12", "8"])
q(T, "M3 · Shock", "What actually does the damage in an electric shock?", "Current through the body", ["Voltage alone", "Resistance", "Frequency"])
q(T, "M3 · Shock", "120 V across WET skin (≈1000 Ω): current?", num(120 / 1000, 0.12, "120 mA — deadly range"),
  ["1.2 mA — tingle", "12 mA — painful", "1.2 A"], 30)
q(T, "M3 · Shock", "About how much current can you just barely FEEL?", "≈1 mA", ["≈100 mA", "≈1 A", "≈10 A"])
q(T, "M3 · House wiring", "US house wiring: hot wire colour?", "Black (or red)", ["White", "Green", "Bare copper"])
q(T, "M3 · House wiring", "US house wiring: ground wire colour?", "Green or bare copper", ["White", "Black", "Red"])
q(T, "M3 · House wiring", "On a US outlet, the SHORT (narrow) slot is…", "Hot", ["Neutral", "Ground", "Unused"])
q(T, "M3 · Safety rules", "Why the \"one-hand rule\" around high voltage?", "Avoids a hand-to-hand path through the heart",
  ["Faster work", "Keeps the meter steady", "Reduces static"])

# ---------------------------------------------------------------- 7. Quantities, power, ratios (M4)
T = "power-ratios"
q(T, "M4 · Definitions", "Conventional current flows…", "+ to − (outside the battery)", ["− to + outside the battery", "Both ways", "Only in AC"])
q(T, "M4 · Definitions", "In a copper wire, electrons move…", "Opposite to conventional current", ["Same way as conventional current", "Not at all", "Only in AC"])
q(T, "M4 · Ohm's law", "On an I–V graph (I up, V across), a STEEPER line means…", "Smaller resistance", ["Bigger resistance", "More power", "Non-ohmic"])
q(T, "M4 · Ohm's law", "A light-bulb filament's resistance as it heats up…", "Increases", ["Decreases", "Stays the same", "Drops to zero"])
q(T, "M4 · Resistivity", "Wire length triples and area halves. New resistance?", num(3 / 0.5, 6, "6R"), ["1.5R", "3R", "R/6"], 30)
q(T, "M4 · Resistivity", "Same wire, diameter doubled. Resistance becomes…", num(1 / 2 ** 2, 0.25, "R/4"), ["R/2", "2R", "4R"], 30)
q(T, "M4 · Resistivity", "Which is the THICKER wire?", "12 AWG", ["22 AWG", "They're equal", "30 AWG"])
q(T, "M4 · Ratio table", "Voltage doubles, same resistor. Power becomes…", num(2 ** 2, 4, "4×"), ["2×", "½×", "the same"])
q(T, "M4 · Ratio table", "Voltage ×2 AND resistance ×½. Power becomes…", num(2 ** 2 / 0.5, 8, "8×"), ["4×", "2×", "1×"], 30)
q(T, "M4 · Ratio table", "Current doubles through the same resistor. Power becomes…", num(2 ** 2, 4, "4×"), ["2×", "8×", "the same"])
q(T, "M4 · Ratio example", "A resistor uses 5.0 W. Voltage is tripled. New power?", num(5 * 3 ** 2, 45, "45 W"), ["15 W", "25 W", "10 W"], 30)
q(T, "M4 · Bulb from rating", "A 60 W, 120 V bulb draws what current?", num(60 / 120, 0.5, "0.50 A"), ["2.0 A", "7200 A", "0.20 A"], 30)
q(T, "M4 · Bulb from rating", "Resistance of a 60 W, 120 V bulb?", num(120 ** 2 / 60, 240, "240 Ω"), ["2 Ω", "0.5 Ω", "7200 Ω"], 30)
q(T, "M4 · Brightness", "100 W and 40 W (120 V) bulbs are wired in SERIES. Which glows brighter?",
  "The 40 W bulb", ["The 100 W bulb", "Equal", "Neither lights"], 30)
q(T, "M4 · Brightness", "In a SERIES circuit, which resistor gets the most power?", "The biggest R", ["The smallest R", "All equal", "The first one"])
q(T, "M4 · Brightness", "In a PARALLEL circuit, which resistor gets the most power?", "The smallest R", ["The biggest R", "All equal", "The last one"])
q(T, "M4 · Cost", "100 W bulb on for 24 h at $0.15/kWh. Cost?", num(0.1 * 24 * 0.15, 0.36, "$0.36"), ["$3.60", "$360", "$0.04"], 40)
q(T, "M4 · Charge", "30 mA flows for 2.0 minutes. Charge?", num(0.030 * 120, 3.6, "3.6 C"), ["60 C", "0.06 C", "3600 C"], 40)
q(T, "M4 · Battery energy", "5000 mAh Li-ion at 3.7 V holds how much energy?", num(5.0 * 3.7, 18.5, "18.5 Wh"), ["5000 Wh", "1.35 Wh", "18 500 Wh"], 40)
q(T, "M4 · Battery runtime", "2000 mAh battery, steady 250 mA load. Runtime?", num(2.0 / 0.25, 8, "8 h"), ["0.125 h", "80 h", "500 h"], 30)

# ---------------------------------------------------------------- 8. DC circuits (M5)
T = "dc-circuits"
q(T, "M5 · Series & parallel", "In SERIES, what is the same for every part?", "Current", ["Voltage", "Power", "Resistance"])
q(T, "M5 · Series & parallel", "In PARALLEL, what is the same for every branch?", "Voltage", ["Current", "Power", "Resistance"])
q(T, "M5 · Series & parallel", "R_eq of resistors in parallel is always…", "Smaller than the smallest one",
  ["Bigger than the biggest", "The average", "Equal to the biggest"])
q(T, "M5 · Series & parallel", "You ADD another resistor in parallel. Total current from the battery…", "Goes up", ["Goes down", "Stays the same", "Drops to zero"])
q(T, "M5 · Shortcuts", "Two equal resistors R in parallel =", "R/2", ["2R", "R", "R²"])
q(T, "M5 · Shortcuts", "Four equal 100 Ω resistors all in parallel =", num(par(100, 100, 100, 100), 25, "25 Ω"), ["400 Ω", "100 Ω", "50 Ω"])
q(T, "M5 · Ex M5-2", "220 Ω ‖ 330 Ω (product over sum) =", num(par(220, 330), 132, "132 Ω"), ["550 Ω", "275 Ω", "110 Ω"], 40)
q(T, "M5 · Shortcuts", "1 kΩ ‖ 10 kΩ ≈", num(par(1000, 10000), 909, "909 Ω"), ["11 kΩ", "5.5 kΩ", "1.1 kΩ"], 30)
q(T, "M5 · Divider", "1 kΩ and 4 kΩ in series on 15 V. Voltage across the 4 kΩ?", num(15 * 4 / 5, 12, "12 V"), ["3 V", "15 V", "7.5 V"], 40)
q(T, "M5 · Current divider", "Two parallel branches: which carries MORE current?", "The smaller resistor", ["The bigger resistor", "Always equal", "The one drawn on top"])
q(T, "M5 · Ex M5-4", "12 V source, 4 Ω in series with (6 Ω ‖ 3 Ω). Total current?",
  num(12 / (4 + par(6, 3)), 2.0, "2.0 A"), ["0.92 A", "3.0 A", "1.2 A"], 60)
q(T, "M5 · Ex M5-6", "Using 3 of {1,2,3,4,5 Ω}, the LARGEST R_eq possible?", num(3 + 4 + 5, 12, "12 Ω (3+4+5 in series)"),
  ["15 Ω", "6 Ω", "9 Ω"], 30)
q(T, "M5 · Open & short", "An OPEN in a series circuit. Voltage across the gap?", "The full source voltage", ["0 V", "Half the source", "Can't tell"])
q(T, "M5 · Open & short", "A wire SHORTS one bulb in a series string. That bulb… the others…", "Goes out; others get brighter",
  ["Gets brighter; others go out", "All go out", "Nothing changes"])
q(T, "M5 · Open & short", "Ohmmeter on a part reads ~0.1 Ω. The part is…", "Shorted", ["Open", "Fine", "A diode"])
q(T, "M5 · Meters", "An ammeter is connected…", "In SERIES (ideal R = 0)", ["In parallel (ideal R = ∞)", "Across the battery", "Either way"])
q(T, "M5 · Meters", "A voltmeter is connected…", "In PARALLEL / across (ideal R = ∞)", ["In series (ideal R = 0)", "Only to ground", "Through the battery"])
q(T, "M5 · Meters", "What happens if you put an ammeter directly across a battery?", "Short circuit — meter fuse blows",
  ["Reads the voltage", "Reads zero safely", "Battery charges"])
q(T, "M5 · Meters", "A low-resistance voltmeter across a big resistor reads…", "Lower than the true voltage", ["Higher than true", "Exactly true", "Zero"])
q(T, "M5 · Internal resistance", "A battery under load shows LESS than its label voltage because of…", "Internal resistance",
  ["Static", "Conventional current", "The meter's fuse"])
q(T, "M5 · Ex M5-10", "EMF 9.0 V; with a 10 Ω load the terminal voltage is 8.5 V. Internal resistance?",
  num((9.0 - 8.5) / (8.5 / 10), 0.59, "0.59 Ω"), ["0.50 Ω", "0.05 Ω", "5.9 Ω"], 60)
q(T, "M5 · Wheatstone", "A balanced Wheatstone bridge's middle meter reads…", "Zero", ["Maximum", "The source voltage", "OL"])
q(T, "M5 · Schematics", "Two wires CROSS on a schematic with NO dot. They are…", "Not connected", ["Connected", "Shorted", "Grounded"])
q(T, "M5 · Schematics", "On a battery symbol, the LONG plate is…", "Positive (+)", ["Negative (−)", "Ground", "The cathode"])
q(T, "M5 · Resistor types", "An NTC thermistor's resistance when it gets hotter…", "Drops", ["Rises", "Stays the same", "Becomes infinite"])
q(T, "M5 · Resistor types", "An LDR (photoresistor) in bright light has…", "Low resistance", ["High resistance", "Zero current", "Negative resistance"])

# ---------------------------------------------------------------- 9. Resistor colour code (M5)
T = "color-code"
q(T, "M5 · Colour code", "Colour → digit: ORANGE =", "3", ["2", "4", "5"])
q(T, "M5 · Colour code", "Colour → digit: VIOLET =", "7", ["6", "8", "9"])
q(T, "M5 · Colour code", "Colour → digit: GREEN =", "5", ["4", "6", "3"])
q(T, "M5 · Colour code", "Colour → digit: GREY =", "8", ["7", "9", "0"])
q(T, "M5 · Colour code", "Gold tolerance band means…", "±5 %", ["±10 %", "±1 %", "±20 %"])
q(T, "M5 · Colour code", "Silver tolerance band means…", "±10 %", ["±5 %", "±1 %", "±2 %"])
q(T, "M5 · Colour code", "When reading bands, hold the gold/silver band on the…", "Right", ["Left", "Top", "Doesn't matter"])
q(T, "M5 · Colour code", "Yellow-violet-red-gold =", num(color("yellow", "violet", "red"), 4700, "4.7 kΩ ±5 %"),
  ["472 Ω ±5 %", "47 kΩ ±5 %", "470 Ω ±5 %"], 30)
q(T, "M5 · Colour code", "Brown-black-orange-gold =", num(color("brown", "black", "orange"), 10000, "10 kΩ"),
  ["103 Ω", "1 kΩ", "100 kΩ"], 30)
q(T, "M5 · Colour code", "Red-red-brown-gold =", num(color("red", "red", "brown"), 220, "220 Ω"), ["221 Ω", "22 Ω", "2.2 kΩ"], 30)
q(T, "M5 · Colour code", "Brown-black-red-gold =", num(color("brown", "black", "red"), 1000, "1 kΩ"), ["102 Ω", "100 Ω", "10 kΩ"], 30)
q(T, "M5 · Colour code", "Bands for 680 Ω (4-band):", "Blue-grey-brown", ["Blue-grey-black", "Green-grey-brown", "Blue-violet-brown"], 30)
q(T, "M5 · Markings", "SMD code \"472\" =", num(47 * 10 ** 2, 4700, "4.7 kΩ"), ["472 Ω", "47 Ω", "47 kΩ"], 30)
q(T, "M5 · Markings", "\"4R7\" printed on a resistor =", "4.7 Ω", ["47 Ω", "4.7 kΩ", "470 Ω"])
q(T, "M5 · Colour code", "A 1.0 kΩ gold-band resistor measures 1030 Ω. Is it in tolerance?",
  num(1000 * 1.05, 1050, "Yes (950–1050 Ω OK)"), ["No, too high", "No, needs to be exact", "Can't tell"], 30)

# ---------------------------------------------------------------- 10. Switches, fuses, relays (M6)
T = "switches-protection"
q(T, "M6 · Switch types", "How many terminals does an SPDT switch have?", "3", ["2", "4", "6"])
q(T, "M6 · Switch types", "How many terminals does a DPDT switch have?", "6", ["4", "3", "8"])
q(T, "M6 · Switch types", "\"Turn off the red LED and turn on the green LED with one flip\" needs a…", "SPDT", ["SPST", "Fuse", "Push button NC"])
q(T, "M6 · Switch types", "A normally-open (NO) push button conducts…", "Only while pressed", ["Only when released", "Always", "Never"])
q(T, "M6 · 3-way wiring", "A hallway light controlled from 2 places uses two…", "SPDT switches", ["SPST switches", "DPDT switches", "Relays"])
q(T, "M6 · 3-way wiring", "In 3-way wiring, which terminal goes to the source / lamp?", "The COMMON (usually middle pin)",
  ["An outer pin", "Either outer pin", "None — use a jumper"])
q(T, "M6 · 3-way wiring", "A 3-way switch circuit behaves like which logic gate?", "XOR / XNOR", ["AND", "OR", "NAND"])
q(T, "M6 · Fuse vs breaker", "A fuse or breaker mainly protects…", "The wires (prevents fires)", ["People from shock", "The battery chemistry", "Logic chips"])
q(T, "M6 · Fuse vs breaker", "A GFCI mainly protects…", "People (trips at ~5 mA leakage)", ["Wires from overload", "Against lightning", "Motors"])
q(T, "M6 · Fuse vs breaker", "Where are GFCI outlets required?", "Near water (kitchen, bath, outdoors)", ["Bedrooms only", "Attics", "Nowhere"])
q(T, "M6 · Key facts", "A fuse blows. Replace it with…", "The same rating", ["A bigger rating", "A wire", "A smaller rating always"])
q(T, "M6 · Ex M6-2", "600 W device on 120 V with a 5 A fuse. Does the fuse blow?", num(600 / 120, 5, "No — exactly 5 A (blows only ABOVE)"),
  ["Yes — 5 A is too much", "Yes — 50 A", "No — only 0.2 A"], 40)
q(T, "M6 · Ex M6-3", "Max power on a 120 V, 15 A circuit?", num(120 * 15, 1800, "1800 W"), ["135 W", "8 W", "15 000 W"], 30)
q(T, "M6 · Relays", "Why use a relay?", "Small current safely switches a big load", ["To store charge", "To make AC from DC", "To measure current"])
q(T, "M6 · Relays", "Relay coil OFF: COM is connected to…", "NC (normally closed)", ["NO (normally open)", "Nothing", "The coil"])

# ---------------------------------------------------------------- 11. Diodes & LEDs (M7)
T = "diodes-leds"
q(T, "M7 · Identifying", "The stripe/band on a diode marks the…", "Cathode (−)", ["Anode (+)", "Positive end", "Middle"])
q(T, "M7 · LEDs", "Which LED leg goes toward + (anode)?", "The LONG leg", ["The short leg", "The flat-edge side", "Either"])
q(T, "M7 · LEDs", "The FLAT edge on an LED's rim marks the…", "Cathode", ["Anode", "Colour", "Brightest side"])
q(T, "M7 · Diode drop", "Forward voltage drop of a silicon diode?", "≈0.7 V", ["≈0.3 V", "≈2.0 V", "≈5 V"])
q(T, "M7 · Diode drop", "Germanium diode forward drop?", "≈0.3 V", ["≈0.7 V", "≈1.5 V", "≈3.2 V"])
q(T, "M7 · Diode types", "Which diode has the LOWEST forward drop (~0.2–0.4 V)?", "Schottky", ["Zener", "LED", "Silicon rectifier"])
q(T, "M7 · Diode types", "A Zener diode is designed to work in…", "Reverse breakdown (holds a fixed voltage)", ["Forward bias only", "AC only", "Light"])
q(T, "M7 · PN junction", "Doping silicon with phosphorus (5 valence e⁻) makes…", "n-type", ["p-type", "an insulator", "a Zener"])
q(T, "M7 · PN junction", "Doping silicon with boron (3 valence e⁻) makes…", "p-type", ["n-type", "a conductor", "an LED"])
q(T, "M7 · PN junction", "Majority carriers in p-type silicon?", "Holes", ["Electrons", "Protons", "Neutrons"])
q(T, "M7 · Bias", "Forward bias means…", "Anode at higher voltage than cathode", ["Cathode higher than anode", "No voltage", "AC on the diode"])
q(T, "M7 · Bias", "A reverse-biased diode acts like…", "An open switch", ["A short wire", "A battery", "A resistor of 1 Ω"])
q(T, "M7 · LEDs", "Which LED needs the MOST forward voltage?", "Blue/white (~3.2 V)", ["Red (~2.0 V)", "Infrared (~1.2 V)", "Yellow (~2.1 V)"])
q(T, "M7 · LEDs", "Why must an LED have a series resistor?", "Limit current so it doesn't burn out", ["Make it brighter", "Change its colour", "Make it AC"])
q(T, "M7 · Ex M7-5", "Red LED (2.0 V) on 9.0 V at 20 mA. Exact resistor?", num((9 - 2) / 0.020, 350, "350 Ω"),
  ["450 Ω", "100 Ω", "550 Ω"], 40)
q(T, "M7 · LED formula", "Calculated LED resistor is 350 Ω. Pick a standard value…", "Next one UP (390 Ω)", ["Next one down (330 Ω)", "Exactly 350 Ω only", "0 Ω"])
q(T, "M7 · Ex M7-1", "9.0 V, a forward Si diode, and 1.0 kΩ in series. Current?", num((9 - 0.7) / 1000 * 1000, 8.3, "8.3 mA"),
  ["9.0 mA", "0.83 mA", "7.0 mA"], 40)
q(T, "M7 · Two LEDs", "A red and a blue LED in PARALLEL on one resistor. What happens?", "Red lights, blue stays dark",
  ["Both equally bright", "Blue lights, red dark", "Both off"], 30)
q(T, "M7 · Two LEDs", "Easiest way to make two identical LEDs equally bright?", "Put them in series", ["Parallel on one resistor", "One with no resistor", "Different resistors at random"])
q(T, "M7 · Identifying", "Diode-test mode on a good Si diode, red probe on anode, reads…", "≈0.5–0.7 V", ["OL", "0.00", "9 V"])

# ---------------------------------------------------------------- 12. Logic gates (M8)
T = "logic"
q(T, "M8 · Gates in words", "AND output is 1 when…", "ALL inputs are 1", ["Any input is 1", "Inputs differ", "All inputs are 0"])
q(T, "M8 · Gates in words", "OR output is 1 when…", "At least one input is 1", ["All inputs are 1", "Inputs differ", "All inputs are 0"])
q(T, "M8 · Gates in words", "NAND output is 0 only when…", "ALL inputs are 1", ["All inputs are 0", "Inputs differ", "Any input is 1"])
q(T, "M8 · Gates in words", "NOR output is 1 only when…", "ALL inputs are 0", ["All inputs are 1", "Inputs differ", "Any input is 1"])
q(T, "M8 · Gates in words", "XOR output is 1 when…", "Inputs DIFFER (odd number of 1s)", ["Inputs are equal", "All are 1", "All are 0"])
q(T, "M8 · Gates in words", "XNOR output is 1 when…", "Inputs are EQUAL", ["Inputs differ", "Any is 1", "All are 0"])
q(T, "M8 · Gates in words", "A small circle (bubble) on a gate symbol means…", "NOT (invert)", ["Power", "Ground", "Clock"])
q(T, "M8 · Universal gates", "Which gates are \"universal\" (can build any circuit alone)?", "NAND and NOR", ["AND and OR", "XOR and XNOR", "NOT only"])
q(T, "M8 · Universal gates", "Make a NOT gate from a NAND by…", "Tying both inputs together", ["Grounding the output", "Adding a resistor", "It can't be done"])
q(T, "M8 · De Morgan", "(A·B)′ =", "A′ + B′", ["A′·B′", "A + B", "(A + B)′"])
q(T, "M8 · De Morgan", "(A + B)′ =", "A′·B′", ["A′ + B′", "A·B", "A ⊕ B"])
q(T, "M8 · De Morgan", "De Morgan in 4 words:", "Break the bar, change the sign", ["Flip all the ones", "Add then invert", "Cross out the bar"])
q(T, "M8 · Boolean laws", "A + A′ =", "1", ["0", "A", "A′"])
q(T, "M8 · Boolean laws", "A · A′ =", "0", ["1", "A", "A′"])
q(T, "M8 · Boolean laws", "A + A·B = (absorption)", "A", ["A·B", "B", "1"])
q(T, "M8 · Boolean laws", "A + 1 =", "1", ["A", "0", "A′"])
q(T, "M8 · Boolean laws", "A ⊕ 1 =", "A′", ["A", "1", "0"])
q(T, "M8 · Notation", "Order of operations in Boolean expressions:", "Parentheses → NOT → AND → OR", ["OR → AND → NOT", "Left to right", "AND → OR → NOT"])
q(T, "M8 · Truth tables", "How many rows in a truth table with 3 inputs?", num(2 ** 3, 8, "8"), ["6", "3", "9"])
q(T, "M8 · Truth tables", "How many rows with 4 inputs?", num(2 ** 4, 16, "16"), ["8", "12", "4"])
q(T, "M8 · Ex M8-5", "Y = (A·B + C)′ with A=1, B=0, C=1. Y =", num(1 - ((1 & 0) | 1), 0, "0"), ["1", "Undefined", "2"], 30)
q(T, "M8 · Ex M8-5", "Y = A ⊕ B ⊕ C with A=B=C=1. Y =", num(1 ^ 1 ^ 1, 1, "1"), ["0", "3", "Undefined"], 30)
q(T, "M8 · Adders", "Half adder: Sum = ? and Carry = ?", "Sum = A⊕B (XOR), Carry = A·B (AND)",
  ["Sum = A·B, Carry = A⊕B", "Sum = A+B, Carry = A·B", "Sum = A⊕B, Carry = A+B"])
q(T, "M8 · Adders", "Full adder Sum =", "A ⊕ B ⊕ C_in", ["A·B·C_in", "A + B + C_in", "(A ⊕ B)·C_in"])
q(T, "M8 · MUX", "How many select lines does a 4:1 multiplexer need?", "2", ["4", "1", "3"])
q(T, "M8 · SOP", "Truth table → circuit recipe: use the rows where the output is…", "1 (AND each row, then OR them)", ["0 only", "Every row", "The last row"])
q(T, "M8 · K-map", "Majority of 3 (output 1 when 2+ inputs are 1) simplifies to…", "AB + AC + BC", ["A + B + C", "ABC", "A ⊕ B ⊕ C"])

# ---------------------------------------------------------------- 13. Binary (M8)
T = "binary"
q(T, "M8 · Binary", "Binary place values for 8 bits (left → right):", "128 64 32 16 8 4 2 1", ["1 2 4 8 16 32 64 128", "100 50 25…", "8 7 6 5 4 3 2 1"])
q(T, "M8 · Binary", "1011₂ = ?", num(b2d("1011"), 11, "11"), ["13", "9", "1011"])
q(T, "M8 · Binary", "13 in binary =", num(b2d("1101"), 13, "1101"), ["1011", "1110", "1001"], 30)
q(T, "M8 · Binary", "Largest number in 8 bits?", num(2 ** 8 - 1, 255, "255"), ["256", "128", "8"])
q(T, "M8 · Binary", "Largest number in 6 bits?", num(2 ** 6 - 1, 63, "63"), ["64", "32", "36"])
q(T, "M8 · Binary", "1 + 1 in binary =", "10 (write 0, carry 1)", ["2", "11", "1"])
q(T, "M8 · Binary", "1 + 1 + 1 (with a carry) =", "11 (write 1, carry 1)", ["3", "10", "111"])
q(T, "M8 · Binary", "101 + 11 =", num(b2d("101") + b2d("11"), b2d("1000"), "1000"), ["112", "110", "1100"], 30)
q(T, "M8 · Binary", "1111 + 1 =", num(b2d("1111") + 1, b2d("10000"), "10000"), ["1112", "11111", "1110"], 30)
q(T, "M8 · Binary", "An ODD number in binary always ends in…", "1", ["0", "11", "Depends"])
q(T, "M8 · Binary", "1000 0000₂ =", num(b2d("10000000"), 128, "128"), ["8", "256", "64"])
q(T, "M8 · Binary", "How many bits in a byte? In a nibble?", "8 and 4", ["4 and 8", "10 and 5", "16 and 8"])

# ---------------------------------------------------------------- 14. Kirchhoff (M9)
T = "kirchhoff"
q(T, "M9 · KCL", "KCL (junction rule) is based on conservation of…", "Charge", ["Energy", "Momentum", "Mass"])
q(T, "M9 · KVL", "KVL (loop rule) is based on conservation of…", "Energy", ["Charge", "Momentum", "Current"])
q(T, "M9 · Ex M9-1", "4 A and I flow INTO a node; 7 A flows out. I =", num(7 - 4, 3, "3 A"), ["11 A", "−3 A", "28 A"], 30)
q(T, "M9 · Ex M9-3", "9.0 V battery loop; two resistor drops are 2.5 V and 4.0 V. Third drop?", num(9 - 2.5 - 4.0, 2.5, "2.5 V"),
  ["6.5 V", "15.5 V", "0 V"], 30)
q(T, "M9 · Signs", "Your KVL answer for a current comes out NEGATIVE. That means…", "It flows the other way (size is right)",
  ["You made an error", "Current is zero", "The battery is dead"])
q(T, "M9 · Signs", "Walking a loop across a resistor WITH its current, ΔV =", "−IR (a drop)", ["+IR", "0", "+ε"])
q(T, "M9 · Signs", "Current flows INTO a battery's + terminal. The battery is…", "Being charged", ["Discharging", "Shorted", "Open"])
q(T, "M9 · Methods", "Fastest method when one node joins all sources to ground?", "Node voltage (1 unknown)", ["Mesh with 3 loops", "Guess and check", "Thévenin"])

# ---------------------------------------------------------------- 15. Hands-on: meter, breadboard, ICs (M10 + LAB)
T = "hands-on"
q(T, "M10 · Breadboard", "On a breadboard, which holes are connected inside?", "Each short column of 5 (a–e, f–j)",
  ["Each whole row across", "Nothing — use jumpers", "All holes"])
q(T, "M10 · Breadboard", "A resistor with both legs in the SAME 5-hole column is…", "Shorted (does nothing)", ["Fine", "Doubled", "Open"])
q(T, "M10 · Breadboard", "Why do DIP chips straddle the center channel?", "So each pin gets its own column", ["To keep them cool", "For looks", "To ground them"])
q(T, "M10 · Breadboard", "Long power rails on full-size boards are often…", "Split in the middle", ["Connected to columns", "Always joined", "AC only"])
q(T, "M10 · 7400 pinouts", "On 7400-series chips (7400/02/04/08/32/86), Vcc (+) is pin…", "14", ["7", "1", "8"])
q(T, "M10 · 7400 pinouts", "…and GND (−) is pin…", "7", ["14", "1", "8"])
q(T, "M10 · 7400 pinouts", "How do you find pin 1 on a DIP chip?", "By the notch/dot; count counter-clockwise", ["Biggest pin", "Bottom right", "Count clockwise"])
q(T, "M10 · 7400 pinouts", "Which chip has a DIFFERENT pin order (outputs first)?", "7402 (NOR)", ["7400 (NAND)", "7408 (AND)", "7432 (OR)"])
q(T, "M10 · 7400 pinouts", "7400 =", "Quad 2-input NAND", ["Quad NOR", "Hex inverter", "Quad AND"])
q(T, "M10 · 7400 pinouts", "7404 =", "Hex inverter (NOT)", ["Quad NAND", "Quad XOR", "Quad OR"])
q(T, "M10 · 7400 pinouts", "7486 =", "Quad XOR", ["Quad AND", "Quad NOR", "Hex inverter"])
q(T, "M10 · 7400 pinouts", "7408 =", "Quad AND", ["Quad OR", "Quad NAND", "Quad XOR"])
q(T, "M10 · 7400 pinouts", "7432 =", "Quad OR", ["Quad AND", "Quad NOR", "Hex inverter"])
q(T, "M10 · Breadboard faults", "Logic output acts random. Most likely cause?", "A floating (unconnected) input", ["Too much voltage", "LED backwards", "Chip is new"])
q(T, "M10 · Breadboard faults", "IC does nothing at all. Check first:", "Pins 14/7 powered, notch direction", ["LED colour", "Resistor tolerance", "Meter range"])
q(T, "M10 · Multimeter", "Black lead always goes in which jack?", "COM", ["VΩ", "mA", "10 A"])
q(T, "M10 · Multimeter", "After measuring current, before measuring voltage you must…", "Move the red lead back to VΩ", ["Change the battery", "Reverse the leads", "Nothing"])
q(T, "M10 · Multimeter", "Measuring resistance: the circuit must be…", "OFF, part removed/isolated", ["ON", "Shorted", "On the 10 A jack"])
q(T, "M10 · Meter readings", "Meter shows \"OL\". You should…", "Switch to a higher range", ["Lower the range", "Replace the part", "Write down 0"])
q(T, "M10 · Meter readings", "Manual meter, measuring a 9 V battery. Best range?", "20 V", ["2 V", "200 V", "200 mV"])
q(T, "M10 · Meter readings", "A DC voltage reading shows a minus sign. It means…", "Leads are reversed (size still right)", ["Battery is dead", "It's AC", "Meter is broken"])
q(T, "M10 · Meter readings", "Meter reads \"4.73 V\". How do you record it?", "4.73 V — every digit + unit", ["4.7", "5 V", "473"])
q(T, "LAB 1 · Mystery resistor", "Mystery resistor in series with known R_k; voltages only. R_x =", "R_k · V_x / V_k",
  ["R_k · V_k / V_x", "V_x · V_k / R_k", "R_k + V_x"], 30)
q(T, "LAB 4 · USB charger", "Charger label \"5V⎓3A\". Output power?", num(5 * 3, 15, "15 W"), ["1.67 W", "8 W", "53 W"])
q(T, "LAB 4 · USB charger", "On a label, \"⎓\" means ___ and \"~\" means ___.", "DC, AC", ["AC, DC", "Ground, fuse", "Input, output"])
q(T, "LAB 4 · USB charger", "Charge-time trap: the phone's mAh is at 3.7 V but the charger is 5 V. Convert through…", "Wh (energy)",
  ["mAh directly", "Ohms", "Coulombs per volt"], 30)
q(T, "LAB 6 · Troubleshoot", "Fastest tool to find a broken wire with power OFF?", "Continuity (beep) mode", ["Ammeter on 10 A", "Voltmeter on AC", "Diode mode only"])

# ---------------------------------------------------------------- sanity / traps
T = "sanity-checks"
q(T, "START · Answer checklist", "You get a parallel R_eq of 500 Ω from 220 Ω and 330 Ω. Verdict?", "Wrong — must be < 220 Ω",
  ["Correct", "Wrong — must be > 550 Ω", "Can't tell"], 30)
q(T, "START · Answer checklist", "You get a series R_eq of 150 Ω from 100 Ω and 220 Ω. Verdict?", "Wrong — must be > 220 Ω",
  ["Correct", "Wrong — must be < 100 Ω", "Can't tell"], 30)
q(T, "START · Answer checklist", "A question asks for ENERGY. Your answer is in watts. Fix?", "Multiply by time → joules (or kWh)",
  ["Divide by volts", "It's fine", "Square it"], 30)
q(T, "START · Answer checklist", "Before plugging into a formula, convert mA, kΩ, µC into…", "Base units (A, Ω, C)", ["Keep prefixes", "Percent", "Milli everything"])
q(T, "START · Answer checklist", "Calc for an LED's forward voltage gives 12 V. Verdict?", "Suspicious — LEDs are 1.8–3.4 V", ["Normal", "Too low", "LEDs have no voltage"])

# ---------------------------------------------------------------- output
TOPIC_NAMES = {
    "binder-strategy": "01 Binder & test strategy", "scope": "02 What's NOT tested", "units": "03 Units & sig figs",
    "history": "04 History", "static": "05 Static electricity", "ac-dc-safety": "06 AC-DC, batteries, safety",
    "power-ratios": "07 Power & ratios", "dc-circuits": "08 DC circuits & meters", "color-code": "09 Resistor colour code",
    "switches-protection": "10 Switches, fuses, relays", "diodes-leds": "11 Diodes & LEDs", "logic": "12 Logic gates",
    "binary": "13 Binary", "kirchhoff": "14 Kirchhoff", "hands-on": "15 Hands-on lab", "sanity-checks": "16 Sanity checks",
}


def write_csv(path, rows):
    rng = random.Random(2027)  # fixed seed → same file every build
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Blooket\nImport Template", "", "", "", "", "", "", ""])
        w.writerow(["Question #", "Question Text", "Answer 1", "Answer 2", "Answer 3\n(Optional)",
                    "Answer 4\n(Optional)", "Time Limit (sec)\n(Max: 300 seconds)",
                    "Correct Answer(s)\n(Only include Answer #)"])
        for i, (topic, where, text, correct, wrong, sec) in enumerate(rows, 1):
            answers = [correct] + list(wrong)
            rng.shuffle(answers)
            answers += [""] * (4 - len(answers))
            w.writerow([i, text, *answers, sec, answers.index(correct) + 1])


def main():
    texts = [x[2] for x in Q + LOOKUP]
    assert len(texts) == len(set(texts)), "duplicate question"
    for pre in LOOKUP_PREFIXES:
        assert any(x[2].startswith(pre) for x in LOOKUP), f"LOOKUP prefix matches nothing: {pre!r}"
    for _, _, text, correct, wrong, _ in Q:
        for a in [correct, *wrong]:
            assert len(a) <= 60, f"answer too long for Blooket tiles: {a!r}"
    (HERE / "sets").mkdir(exist_ok=True)
    write_csv(HERE / "circuit-lab-blooket-ALL.csv", Q)
    for key, name in TOPIC_NAMES.items():
        write_csv(HERE / "sets" / f"{name}.csv", [x for x in Q if x[0] == key])
    assert {x[0] for x in Q} <= set(TOPIC_NAMES)

    lines = ["# Circuit Lab Blooket — answer key",
             "",
             "<!-- GENERATED by study/blooket/build_blooket.py. Edit the .py file instead, then rerun it. -->",
             "",
             f"**{len(Q)} questions in the Blooket** + {len(LOOKUP)} binder look-up drills at the end. Every numeric answer was recomputed by `build_blooket.py` (`num()` checks). "
             "The **Binder** column tells you where to look it up during the test.",
             ""]
    for key, name in TOPIC_NAMES.items():
        rows = [x for x in Q if x[0] == key]
        lines += [f"## {name} ({len(rows)})", "", "| # | Question | Answer | Binder |", "|---|---|---|---|"]
        for i, (_, where, text, correct, _, _) in enumerate(rows, 1):
            lines.append(f"| {i} | {text.replace('|', '‖')} | **{correct.replace('|', '‖')}** | {where} |")
        lines.append("")
    lines += ["## Binder look-up drills (NOT in the Blooket)", "",
              f"**{len(LOOKUP)} facts you don't need to memorize.** Practice *finding* them: cover the answer, "
              "open the binder at the location shown, and time yourself. Goal: under 10 seconds each.", "",
              "| # | Question | Answer | Binder |", "|---|---|---|---|"]
    for i, (_, where, text, correct, _, _) in enumerate(LOOKUP, 1):
        lines.append(f"| {i} | {text.replace('|', '‖')} | **{correct.replace('|', '‖')}** | {where} |")
    lines.append("")
    (HERE / "answer-key.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"OK: {len(Q)} Blooket questions, {len(LOOKUP)} binder-only look-ups, all numeric checks passed")


if __name__ == "__main__":
    main()

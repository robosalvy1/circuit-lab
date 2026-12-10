"""Generated tables and SVG diagrams for the binder (WS-6). Standard library only.

Everything numeric here is computed, never typed by hand, so the printed tables are correct by construction.
Used by tools/binder_build.py through  {{gen:NAME args}}  lines in binder/*.md.
Run directly to self-test:  python3 -I tools/binder_gen.py
"""
from fractions import Fraction
from itertools import product
import html
import math

# ============================================================================ number formatting
PREFIX = [(1e9, "G"), (1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "µ"), (1e-9, "n"), (1e-12, "p")]


def sig(x, n=3):
    """Round to n significant figures and return a string without a trailing '.'."""
    if x == 0:
        return "0"
    d = n - 1 - math.floor(math.log10(abs(x)))
    r = round(x, d)
    if d <= 0:
        return f"{int(round(r))}"
    s = f"{r:.{d}f}"
    return s


def eng(x, unit, n=3):
    """Engineering notation with an SI prefix: eng(1690,'Ω') -> '1.69 kΩ'."""
    if x == 0:
        return f"0 {unit}"
    for f, p in PREFIX:
        if abs(x) >= f * 0.9995:
            return f"{sig(x / f, n)} {p}{unit}"
    return f"{sig(x / 1e-12, n)} p{unit}"


# ============================================================================ data
# IEC 60062 resistor colour code
COLORS = [  # name, digit, multiplier exponent, tolerance %
    ("Black", 0, 0, None), ("Brown", 1, 1, "±1 %"), ("Red", 2, 2, "±2 %"), ("Orange", 3, 3, None),
    ("Yellow", 4, 4, None), ("Green", 5, 5, "±0.5 %"), ("Blue", 6, 6, "±0.25 %"), ("Violet", 7, 7, "±0.1 %"),
    ("Grey", 8, 8, "±0.05 %"), ("White", 9, 9, None), ("Gold", None, -1, "±5 %"), ("Silver", None, -2, "±10 %"),
    ("(none)", None, None, "±20 %"),
]
MNEMONIC = "Black Brown Red Orange Yellow Green Blue Violet Grey White = 0 1 2 3 4 5 6 7 8 9"
E12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2]
E24 = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2,
       6.8, 7.5, 8.2, 9.1]
# Typical LED forward voltage at ~20 mA (datasheet-typical; real parts vary ±0.2–0.3 V — measure in diode mode)
LEDS = [("Infrared (IR)", 1.2), ("Red", 2.0), ("Orange", 2.0), ("Yellow", 2.1), ("Green (old GaP, yellow-green)", 2.2),
        ("Green (bright/true, InGaN)", 3.2), ("Blue", 3.2), ("White", 3.2), ("UV / violet", 3.4)]


def e12_at_or_above(r):
    """Smallest E12 value >= r (safe choice for an LED resistor: current comes out <= target)."""
    dec = 10 ** math.floor(math.log10(r))
    for d in (dec, dec * 10):
        for v in E12:
            if v * d >= r * (1 - 1e-9):
                return v * d
    raise ValueError(r)


# ============================================================================ logic
GATES = {
    "AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "NAND": lambda a, b: 1 - (a & b),
    "NOR": lambda a, b: 1 - (a | b), "XOR": lambda a, b: a ^ b, "XNOR": lambda a, b: 1 - (a ^ b),
}


def nand(a, b):
    return 1 - (a & b)


def nor(a, b):
    return 1 - (a | b)


# universal-gate constructions: name -> (function built ONLY from nand/nor, target function, gate count)
CONSTRUCTIONS = {
    "NOT from NAND": (lambda a, b: nand(a, a), lambda a, b: 1 - a, 1),
    "AND from NAND": (lambda a, b: nand(nand(a, b), nand(a, b)), lambda a, b: a & b, 2),
    "OR from NAND": (lambda a, b: nand(nand(a, a), nand(b, b)), lambda a, b: a | b, 3),
    "NOR from NAND": (lambda a, b: nand(nand(nand(a, a), nand(b, b)), nand(nand(a, a), nand(b, b))),
                      lambda a, b: 1 - (a | b), 4),
    "XOR from NAND": (lambda a, b: nand(nand(a, nand(a, b)), nand(b, nand(a, b))), lambda a, b: a ^ b, 4),
    "XNOR from NAND": (lambda a, b: nand(nand(nand(a, nand(a, b)), nand(b, nand(a, b))),
                                         nand(nand(a, nand(a, b)), nand(b, nand(a, b)))), lambda a, b: 1 - (a ^ b), 5),
    "NOT from NOR": (lambda a, b: nor(a, a), lambda a, b: 1 - a, 1),
    "OR from NOR": (lambda a, b: nor(nor(a, b), nor(a, b)), lambda a, b: a | b, 2),
    "AND from NOR": (lambda a, b: nor(nor(a, a), nor(b, b)), lambda a, b: a & b, 3),
    "NAND from NOR": (lambda a, b: nor(nor(nor(a, a), nor(b, b)), nor(nor(a, a), nor(b, b))),
                      lambda a, b: 1 - (a & b), 4),
    "XNOR from NOR": (lambda a, b: nor(nor(a, nor(a, b)), nor(b, nor(a, b))), lambda a, b: 1 - (a ^ b), 4),
    "XOR from NOR": (lambda a, b: nor(nor(nor(a, nor(a, b)), nor(b, nor(a, b))),
                                      nor(nor(a, nor(a, b)), nor(b, nor(a, b)))), lambda a, b: a ^ b, 5),
}


def construction_ok(name):
    f, t, _ = CONSTRUCTIONS[name]
    return all(f(a, b) == t(a, b) for a, b in product((0, 1), repeat=2))


# ============================================================================ equal-resistor networks
def networks(n):
    """All R_eq (in units of R) from exactly n identical resistors in series-parallel networks."""
    memo = {1: {Fraction(1)}}
    for k in range(2, n + 1):
        s = set()
        for a in range(1, k // 2 + 1):
            for x in memo[a]:
                for y in memo[k - a]:
                    s.add(x + y)
                    s.add(x * y / (x + y))
        memo[k] = s
    return memo


# ============================================================================ HTML tables
def _table(head, rows, cls="gen"):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def t_colorcode():
    rows = []
    for name, d, m, tol in COLORS:
        names = {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1 k", 4: "10 k", 5: "100 k", 6: "1 M",
                 7: "10 M", 8: "100 M", 9: "1 G"}
        if m is not None:
            n = names[m]
            val = float(n.split()[0]) * {"k": 1e3, "M": 1e6, "G": 1e9}.get(n.split()[-1], 1)
            assert abs(val - 10.0 ** m) < 1e-9 * 10.0 ** m, (m, n)
        mult = "" if m is None else ("×1" if m == 0 else f"×10<sup>{m}</sup> = <b>×{n}</b>")
        rows.append([f"<b>{name}</b>", "" if d is None else d, mult, tol or ""])
    return _table(["Colour", "Digit", "Multiplier", "Tolerance"], rows, "gen full")


def t_eseries():
    rows = [["<b>E12</b> (±10 %)", " · ".join(f"{v:.1f}" for v in E12)],
            ["<b>E24</b> (±5 %)", " · ".join(f"{v:.1f}" for v in E24)]]
    return _table(["Series", "Values in every decade (×1, ×10, ×100 … Ω)"], rows, "full")


def t_binary():
    cols, rows_n = 8, 32
    out = ['<table class="bin full"><tbody>']
    for r in range(rows_n):
        out.append("<tr>")
        for c in range(cols):
            n = c * rows_n + r
            b = f"{n:08b}"
            out.append(f'<td class="d">{n}</td><td>{b[:4]} {b[4:]}</td>')
        out.append("</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def t_powers2():
    head = ["n"] + [str(n) for n in range(0, 17)]
    return _table(head, [["2<sup>n</sup>"] + [str(2 ** n) for n in range(0, 17)]], "gen full tiny")


def t_gates():
    rows = []
    for a, b in product((0, 1), repeat=2):
        rows.append([a, b] + [GATES[g](a, b) for g in ("AND", "OR", "NAND", "NOR", "XOR", "XNOR")])
    head = ["A", "B", "AND<br>A·B", "OR<br>A+B", "NAND<br>(A·B)′", "NOR<br>(A+B)′", "XOR<br>A⊕B", "XNOR<br>(A⊕B)′"]
    return _table(head, rows)


def t_not():
    return _table(["A", "NOT A′"], [[0, 1], [1, 0]])


def t_gates3():
    rows = []
    for a, b, c in product((0, 1), repeat=3):
        rows.append([a, b, c, a & b & c, a | b | c, 1 - (a & b & c), 1 - (a | b | c), a ^ b ^ c])
    return _table(["A", "B", "C", "AND", "OR", "NAND", "NOR", "XOR (odd # of 1s)"], rows)


def t_halfadder():
    rows = [[a, b, a & b, a ^ b, f"{a + b:02b}"] for a, b in product((0, 1), repeat=2)]
    return _table(["A", "B", "C (carry)", "S (sum)", "CS = A+B"], rows)


def t_fulladder():
    rows = []
    for a, b, c in product((0, 1), repeat=3):
        s, co = a ^ b ^ c, (a & b) | (c & (a ^ b))
        assert 2 * co + s == a + b + c
        rows.append([a, b, c, co, s, a + b + c])
    return _table(["A", "B", "C<sub>in</sub>", "C<sub>out</sub>", "S", "decimal"], rows)


def t_mux4():
    return _table(["S1", "S0", "Y ="], [[s1, s0, f"I{2 * s1 + s0}"] for s1, s0 in product((0, 1), repeat=2)])


def t_decoder():
    rows = []
    for a1, a0 in product((0, 1), repeat=2):
        k = 2 * a1 + a0
        rows.append([a1, a0] + [1 if i == k else 0 for i in range(4)])
    return _table(["A1", "A0", "Y0", "Y1", "Y2", "Y3"], rows)


def t_constructions():
    rows = []
    for name, (f, t, cnt) in CONSTRUCTIONS.items():
        assert construction_ok(name), name
        outs = "".join(str(f(a, b)) for a, b in product((0, 1), repeat=2))
        rows.append([f"<b>{name}</b>", cnt, outs, "✔"])
    return _table(["Build", "Min. gates", "Out for AB=00,01,10,11", "Truth table checked"], rows)


def t_led():
    supplies = [3.0, 4.5, 5.0, 6.0, 9.0, 12.0]
    head = ["LED colour", "V<sub>f</sub> (typ.)"] + [f"R (Ω) at V<sub>s</sub> = {v:g} V" for v in supplies]
    rows = []
    for name, vf in LEDS:
        r = [f"<b>{name}</b>", f"{vf:.1f} V"]
        for vs in supplies:
            if vs - vf < 0.5:
                r.append("—")
            else:
                exact = (vs - vf) / 0.020
                r.append(f"{eng(exact, '', 3).strip()} → <b>{eng(e12_at_or_above(exact), '', 2).strip()}</b>")
        rows.append(r)
    return _table(head, rows, "gen full small")


def t_parallel():
    vals = [100, 150, 220, 330, 470, 680, 1000, 2200, 4700, 10000]
    head = ["‖"] + [eng(v, "", 2).strip() for v in vals]
    rows = []
    for a in vals:
        rows.append([f"<b>{eng(a, '', 2).strip()}</b>"] + [eng(a * b / (a + b), "", 3).strip() for b in vals])
    return _table(head, rows, "gen full small")


def t_networks():
    memo = networks(4)
    rows = []
    for n in range(1, 5):
        vals = sorted(memo[n])
        rows.append([n, len(vals), ", ".join(str(v) + "R" if v.denominator == 1 else f"{v.numerator}/{v.denominator} R"
                                            for v in vals)])
    return _table(["# identical R", "# values", "All possible R<sub>eq</sub> (series–parallel)"], rows, "full")


def t_shock():
    # Thresholds: OSHA "Controlling Electrical Hazards" (OSHA 3075) table, 60 Hz, hand-to-foot, ~1 s
    rows = [["~1 mA", "Perception — slight tingle"], ["~5 mA", "Slight shock, not painful; GFCI trips at 4–6 mA (UL 943 Class A)"],
            ["6–30 mA", "Painful shock; loss of muscle control — ‘let-go’ limit ~16 mA (men), ~10 mA (women)"],
            ["50–150 mA", "Extreme pain, breathing stops, severe muscle contraction — death possible"],
            ["1–4.3 A", "Ventricular fibrillation (heart stops pumping); nerve damage — death likely"],
            ["10 A +", "Cardiac arrest, severe burns — death probable"]]
    return _table(["Current through body", "Effect (60 Hz AC, ~1 s)"], rows, "full")


# ============================================================================ SVG primitives
SW = 'stroke="#000" stroke-width="1.6" fill="none"'


def svg(w, h, body, scale=1.0, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w * scale:.0f}" height="{h * scale:.0f}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


def L(x1, y1, x2, y2, w=1.6, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="{w}"{d}/>'


def P(d, fill="none", w=1.6):
    return f'<path d="{d}" stroke="#000" stroke-width="{w}" fill="{fill}"/>'


def C(x, y, r, fill="#fff", w=1.6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#000" stroke-width="{w}" fill="{fill}"/>'


def T(x, y, s, size=10, anchor="middle", bold=False, fill="#000"):
    b = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{b}>{html.escape(str(s))}</text>'


def poly(*pts, w=1.6):
    return P("M" + " L".join(f"{x},{y}" for x, y in pts), w=w)


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="2.6" fill="#000"/>'


def zig(x, y, w=40, n=6, a=6):
    step = w / n
    pts = [(x, y)] + [(x + step * (i + 0.5), y + (a if i % 2 else -a)) for i in range(n)] + [(x + w, y)]
    return poly(*pts)


# ---------------------------------------------------------------------------- logic gates
def gate(kind, x, y, inputs=2):
    """Draw a gate with top-left (x,y), body 40x30. Returns (svg, input_pins, output_pin)."""
    base = kind.replace("N", "", 1) if kind in ("NAND", "NOR", "XNOR") else kind
    bub = kind in ("NAND", "NOR", "XNOR", "NOT")
    s = ""
    if kind in ("NOT", "BUF"):
        s += P(f"M{x},{y} L{x + 30},{y + 15} L{x},{y + 30} Z", fill="#fff")
        ox = x + 30
        ins = [(x, y + 15)]
    else:
        if base == "AND":
            s += P(f"M{x},{y} H{x + 20} A15,15 0 0 1 {x + 20},{y + 30} H{x} Z", fill="#fff")
            stub = 0
        else:
            s += P(f"M{x},{y} Q{x + 12},{y + 15} {x},{y + 30} Q{x + 28},{y + 30} {x + 40},{y + 15} "
                   f"Q{x + 28},{y} {x},{y} Z", fill="#fff")
            stub = 4
            if base == "XOR":
                s += P(f"M{x - 6},{y} Q{x + 6},{y + 15} {x - 6},{y + 30}")
        ox = x + 35 if base == "AND" else x + 40
        ys = [y + 15] if inputs == 1 else [y + 8, y + 22] if inputs == 2 else [y + 6, y + 15, y + 24]
        ins = [(x - (6 if base == "XOR" else 0), yy) for yy in ys]
        s = "".join(L(x - 6 if base == "XOR" else x, yy, x + stub, yy) for yy in ys) + s
    if bub:
        s += C(ox + 3.5, y + 15, 3.5)
        ox += 7
    return s, ins, (ox, y + 15)


def wire(*pts):
    return poly(*pts)


def g_gates():
    cells = []
    info = [("BUF", "Buffer", "Y = A"), ("NOT", "NOT (inverter)", "Y = A′"), ("AND", "AND", "Y = A·B"),
            ("OR", "OR", "Y = A + B"), ("NAND", "NAND", "Y = (A·B)′"), ("NOR", "NOR", "Y = (A+B)′"),
            ("XOR", "XOR", "Y = A ⊕ B"), ("XNOR", "XNOR", "Y = (A⊕B)′")]
    for k, (kind, name, eq) in enumerate(info):
        cx, cy = (k % 4) * 150, (k // 4) * 78
        s, ins, out = gate(kind, cx + 40, cy + 14, 1 if kind in ("NOT", "BUF") else 2)
        for (px, py), lab in zip(ins, "AB"):
            s += L(px - 22, py, px, py) + T(px - 27, py + 4, lab, 10)
        s += L(out[0], out[1], out[0] + 18, out[1]) + T(out[0] + 24, out[1] + 4, "Y", 10)
        s += T(cx + 70, cy + 60, name, 11, bold=True) + T(cx + 70, cy + 73, eq, 10)
        cells.append(s)
    return svg(600, 160, "".join(cells), 1.17)


def _label_in(s, pin, lab, length=20):
    x, y = pin
    return s + L(x - length, y, x, y) + T(x - length - 4, y + 4, lab, 10, "end")


def g_universal():
    """NAND-only and NOR-only NOT/AND/OR/XOR diagrams."""
    parts = []
    def block(ox, oy, title, kind, layout):
        s = T(ox + 5, oy + 12, title, 11, "start", True)
        s += layout(ox, oy + 18, kind)
        return s

    def not_(ox, oy, k):
        s, ins, out = gate(k, ox + 40, oy, 2)
        s += P(f"M{ins[0][0] - 10},{ins[0][1]} V{ins[1][1]}") + L(ins[0][0] - 10, ins[1][1], ins[1][0], ins[1][1])
        s += L(ins[0][0] - 10, ins[0][1], ins[0][0], ins[0][1]) + L(ox + 15, oy + 15, ins[0][0] - 10, oy + 15)
        s += dot(ins[0][0] - 10, oy + 15) + T(ox + 10, oy + 19, "A", 10, "end")
        s += L(out[0], out[1], out[0] + 15, out[1]) + T(out[0] + 18, out[1] + 4, "A′", 10, "start")
        return s

    def and_or(ox, oy, k, second_layer_and):
        # two inverters (gates tied) feeding a third gate  -> (A'+B')' etc., or gate followed by inverter
        s = ""
        if second_layer_and:   # X then invert: AND from NAND / OR from NOR
            g1, i1, o1 = gate(k, ox + 30, oy + 10)
            s += g1 + L(ox + 12, i1[0][1], i1[0][0], i1[0][1]) + T(ox + 8, i1[0][1] + 4, "A", 10, "end")
            s += L(ox + 12, i1[1][1], i1[1][0], i1[1][1]) + T(ox + 8, i1[1][1] + 4, "B", 10, "end")
            g2, i2, o2 = gate(k, ox + 110, oy + 10)
            s += g2 + wire(o1, (o1[0] + 12, o1[1]))
            s += wire((o1[0] + 12, i2[0][1]), (o1[0] + 12, i2[1][1]))
            s += L(o1[0] + 12, i2[0][1], i2[0][0], i2[0][1]) + L(o1[0] + 12, i2[1][1], i2[1][0], i2[1][1])
            s += dot(o1[0] + 12, o1[1]) + L(o2[0], o2[1], o2[0] + 12, o2[1])
            return s, o2
        g1, i1, o1 = gate(k, ox + 30, oy)
        g2, i2, o2 = gate(k, ox + 30, oy + 40)
        g3, i3, o3 = gate(k, ox + 110, oy + 20)
        s += g1 + g2 + g3
        for (g_i, lab, yy) in ((i1, "A", oy + 15), (i2, "B", oy + 55)):
            s += P(f"M{g_i[0][0] - 8},{g_i[0][1]} V{g_i[1][1]}")
            s += L(g_i[0][0] - 8, g_i[0][1], g_i[0][0], g_i[0][1]) + L(g_i[1][0] - 8, g_i[1][1], g_i[1][0], g_i[1][1])
            s += L(ox + 12, yy, g_i[0][0] - 8, yy) + dot(g_i[0][0] - 8, yy) + T(ox + 8, yy + 4, lab, 10, "end")
        s += wire(o1, (o1[0] + 10, o1[1]), (o1[0] + 10, i3[0][1]), i3[0])
        s += wire(o2, (o2[0] + 10, o2[1]), (o2[0] + 10, i3[1][1]), i3[1])
        s += L(o3[0], o3[1], o3[0] + 12, o3[1])
        return s, o3

    def xor4(ox, oy):
        s = ""
        g1, i1, o1 = gate("NAND", ox + 40, oy + 35)
        g2, i2, o2 = gate("NAND", ox + 110, oy)
        g3, i3, o3 = gate("NAND", ox + 110, oy + 70)
        g4, i4, o4 = gate("NAND", ox + 185, oy + 35)
        s += g1 + g2 + g3 + g4
        ya, yb = oy + 8, oy + 92
        s += T(ox + 4, ya + 4, "A", 10, "end") + T(ox + 4, yb + 4, "B", 10, "end")
        s += wire((ox + 8, ya), i2[0]) + wire((ox + 20, ya), (ox + 20, i1[0][1]), i1[0]) + dot(ox + 20, ya)
        s += wire((ox + 8, yb), (ox + 30, yb), (ox + 30, i1[1][1]), i1[1])
        s += wire((ox + 30, yb), i3[1]) + dot(ox + 30, yb)
        s += wire(o1, (o1[0] + 10, o1[1]), (o1[0] + 10, i2[1][1]), i2[1])
        s += wire((o1[0] + 10, o1[1]), (o1[0] + 10, i3[0][1]), i3[0]) + dot(o1[0] + 10, o1[1])
        s += wire(o2, (o2[0] + 10, o2[1]), (o2[0] + 10, i4[0][1]), i4[0])
        s += wire(o3, (o3[0] + 10, o3[1]), (o3[0] + 10, i4[1][1]), i4[1])
        s += L(o4[0], o4[1], o4[0] + 12, o4[1]) + T(o4[0] + 15, o4[1] + 4, "A⊕B", 10, "start")
        return s

    s = ""
    # NAND row
    s += T(5, 14, "NAND only", 12, "start", True)
    s += T(5, 32, "NOT = 1 NAND", 10, "start") + not_(0, 40, "NAND")
    a, o = and_or(150, 32, "NAND", True)
    s += T(155, 28, "AND = 2 NAND", 10, "start") + a + T(o[0] + 15, o[1] + 4, "A·B", 10, "start")
    a, o = and_or(340, 20, "NAND", False)
    s += T(345, 16, "OR = 3 NAND (invert inputs)", 10, "start") + a + T(o[0] + 15, o[1] + 4, "A+B", 10, "start")
    s += T(5, 108, "XOR = 4 NAND", 10, "start") + xor4(10, 115)
    # NOR row
    y0 = 235
    s += L(0, y0 - 12, 600, y0 - 12, 0.8, "4 3")
    s += T(5, y0 + 4, "NOR only", 12, "start", True)
    s += T(5, y0 + 22, "NOT = 1 NOR", 10, "start") + not_(0, y0 + 30, "NOR")
    a, o = and_or(150, y0 + 22, "NOR", True)
    s += T(155, y0 + 18, "OR = 2 NOR", 10, "start") + a + T(o[0] + 15, o[1] + 4, "A+B", 10, "start")
    a, o = and_or(340, y0 + 10, "NOR", False)
    s += T(345, y0 + 6, "AND = 3 NOR (invert inputs)", 10, "start") + a + T(o[0] + 15, o[1] + 4, "A·B", 10, "start")
    s += T(300, y0 + 95, "XNOR = 4 NOR (same wiring as the 4-NAND XOR, every gate NOR); XOR = 5 NOR", 10, "middle")
    return svg(600, y0 + 105, s, 1.17)


def g_halfadder():
    s = ""
    g1, i1, o1 = gate("XOR", 90, 10)
    g2, i2, o2 = gate("AND", 90, 60)
    s += g1 + g2
    s += T(10, 22, "A", 11, "start", True) + T(10, 36, "B", 11, "start", True)
    s += wire((22, 18), i1[0]) + wire((40, 18), (40, i2[0][1]), i2[0]) + dot(40, 18)
    s += wire((22, 32), (60, 32), (60, i1[1][1]), i1[1]) + wire((60, 32), (60, i2[1][1]), i2[1]) + dot(60, 32)
    s += L(o1[0], o1[1], 175, o1[1]) + T(180, o1[1] + 4, "S = A⊕B", 11, "start", True)
    s += L(o2[0], o2[1], 175, o2[1]) + T(180, o2[1] + 4, "C = A·B", 11, "start", True)
    return svg(260, 105, s, 1.1)


def g_fulladder():
    s = ""
    gx1, ix1, ox1 = gate("XOR", 80, 10)
    gx2, ix2, ox2 = gate("XOR", 190, 18)
    ga1, ia1, oa1 = gate("AND", 190, 70)
    ga2, ia2, oa2 = gate("AND", 190, 115)
    go, io, oo = gate("OR", 280, 92)
    s += gx1 + gx2 + ga1 + ga2 + go
    yA, yB, yC = 18, 32, 60
    s += T(8, yA + 4, "A", 11, "start", True) + T(8, yB + 4, "B", 11, "start", True) + T(8, yC + 4, "Cin", 11, "start", True)
    s += wire((30, yA), ix1[0]) + wire((30, yB), (50, yB), ix1[1])
    s += wire((40, yA), (40, ia2[0][1]), ia2[0]) + dot(40, yA)
    s += wire((50, yB), (50, ia2[1][1]), ia2[1]) + dot(50, yB)
    # P = A xor B
    s += wire(ox1, (150, ox1[1]), (150, ix2[0][1]), ix2[0])
    s += wire((150, ix2[0][1]), (150, ia1[0][1]), ia1[0]) + dot(150, ix2[0][1]) + T(140, ox1[1] - 4, "P", 9)
    s += wire((30, yC), (165, yC), (165, ix2[1][1]), ix2[1]) + wire((165, yC), (165, ia1[1][1]), ia1[1]) + dot(165, yC)
    s += L(ox2[0], ox2[1], 335, ox2[1]) + T(340, ox2[1] + 4, "S = A⊕B⊕Cin", 11, "start", True)
    s += wire(oa1, (260, oa1[1]), (260, io[0][1]), io[0])
    s += wire(oa2, (260, oa2[1]), (260, io[1][1]), io[1])
    s += L(oo[0], oo[1], 335, oo[1]) + T(340, oo[1] + 4, "Cout", 11, "start", True)
    s += T(235, 162, "Cout = A·B + Cin·(A⊕B)   (P = A⊕B)", 10)
    return svg(430, 170, s, 1.05)


def g_mux2():
    s = ""
    gn, inn, on = gate("NOT", 60, 85)
    ga, ia, oa = gate("AND", 140, 10)
    gb, ib, ob = gate("AND", 140, 70)
    go, io, oo = gate("OR", 225, 40)
    s += gn + ga + gb + go
    s += T(8, 22, "I0", 11, "start", True) + wire((25, 18), ia[0])
    s += T(8, 82, "I1", 11, "start", True) + wire((25, 78), ib[0])
    s += T(8, 104, "S", 11, "start", True) + wire((25, 100), inn[0])
    s += wire((45, 100), (45, 120), (120, 120), (120, ib[1][1]), ib[1]) + dot(45, 100)
    s += wire(on, (110, on[1]), (110, ia[1][1]), ia[1])
    s += wire(oa, (205, oa[1]), (205, io[0][1]), io[0]) + wire(ob, (205, ob[1]), (205, io[1][1]), io[1])
    s += L(oo[0], oo[1], 285, oo[1]) + T(290, oo[1] + 4, "Y", 11, "start", True)
    s += T(160, 138, "Y = S′·I0 + S·I1   (S=0 → I0, S=1 → I1)", 10)
    return svg(330, 145, s, 1.05)


# ---------------------------------------------------------------------------- schematic symbols
def _sym(kind):
    y = 22
    s = ""
    if kind == "junction":
        s = L(10, y, 110, y) + L(60, 4, 60, 40) + dot(60, y)
    elif kind == "crossing":
        s = L(10, y, 110, y) + L(60, 4, 60, 40)
    elif kind == "cell":
        s = L(10, y, 55, y) + L(55, 8, 55, 36, 2) + L(65, 15, 65, 29, 4) + L(65, y, 110, y) + T(48, 12, "+", 11)
    elif kind == "battery":
        s = L(10, y, 42, y) + L(42, 8, 42, 36, 2) + L(50, 15, 50, 29, 4) + L(58, 8, 58, 36, 2) + L(66, 15, 66, 29, 4)
        s += L(66, y, 110, y) + T(36, 12, "+", 11)
    elif kind == "dcsrc":
        s = L(10, y, 45, y) + C(60, y, 15) + L(75, y, 110, y) + T(53, y + 4, "+", 11) + T(68, y + 4, "−", 11)
    elif kind == "acsrc":
        s = L(10, y, 45, y) + C(60, y, 15) + L(75, y, 110, y) + P(f"M50,{y} Q55,{y - 10} 60,{y} T70,{y}")
    elif kind == "res_us":
        s = L(10, y, 40, y) + zig(40, y) + L(80, y, 110, y)
    elif kind == "res_iec":
        s = L(10, y, 40, y) + P(f"M40,{y - 7} h40 v14 h-40 Z") + L(80, y, 110, y)
    elif kind == "pot":
        s = L(10, y, 40, y) + zig(40, y) + L(80, y, 110, y) + L(60, 42, 60, y + 8) + P(f"M56,{y + 13} L60,{y + 7} L64,{y + 13}", "#000")
    elif kind == "varres":
        s = L(10, y, 40, y) + zig(40, y) + L(80, y, 110, y) + L(45, 38, 78, 6) + P("M72,6 L78,6 L77,12", "#000")
    elif kind == "lamp":
        s = L(10, y, 45, y) + C(60, y, 15) + L(49.4, y - 10.6, 70.6, y + 10.6) + L(49.4, y + 10.6, 70.6, y - 10.6) + L(75, y, 110, y)
    elif kind == "fuse":
        s = L(10, y, 40, y) + P(f"M40,{y - 6} h40 v12 h-40 Z") + L(40, y, 80, y) + L(80, y, 110, y)
    elif kind == "spst":
        s = L(10, y, 45, y) + dot(45, y) + L(45, y, 75, y - 14) + dot(78, y) + L(78, y, 110, y)
    elif kind == "spdt":
        s = L(10, y, 45, y) + dot(45, y) + L(45, y, 75, y - 9) + dot(78, y - 12) + dot(78, y + 12)
        s += L(78, y - 12, 110, y - 12) + L(78, y + 12, 110, y + 12)
    elif kind == "pbno":
        s = L(10, 30, 45, 30) + L(75, 30, 110, 30) + dot(45, 30) + dot(75, 30) + L(40, 20, 80, 20) + L(60, 20, 60, 8)
    elif kind == "pbnc":
        s = L(10, 26, 45, 26) + L(75, 26, 110, 26) + dot(45, 26) + dot(75, 26) + L(40, 30, 80, 30) + L(60, 30, 60, 8)
    elif kind in ("diode", "led", "zener", "photodiode"):
        s = L(10, y, 48, y) + P(f"M48,{y - 11} L70,{y} L48,{y + 11} Z", "#fff") + L(70, y, 110, y)
        if kind == "zener":
            s += P(f"M66,{y + 15} L70,{y + 11} L70,{y - 11} L74,{y - 15}")
        else:
            s += L(70, y - 11, 70, y + 11)
        if kind == "led":
            s += L(62, 8, 72, -2) + L(68, 10, 78, 0) + P("M72,-2 l-5,1 l3,3 Z M78,0 l-5,1 l3,3 Z", "#000", 1)
        if kind == "photodiode":
            s += L(72, -2, 62, 8) + L(78, 0, 68, 10) + P("M62,8 l1,-5 l3,3 Z M68,10 l1,-5 l3,3 Z", "#000", 1)
        s += T(40, y - 12, "A", 8) + T(78, y - 12, "K", 8)
    elif kind == "ground":
        s = L(60, 2, 60, 22) + L(44, 22, 76, 22, 2) + L(50, 28, 70, 28, 2) + L(56, 34, 64, 34, 2)
    elif kind in ("voltmeter", "ammeter", "ohmmeter"):
        s = L(10, y, 45, y) + C(60, y, 15) + L(75, y, 110, y) + T(60, y + 5, {"voltmeter": "V", "ammeter": "A", "ohmmeter": "Ω"}[kind], 14, bold=True)
    elif kind == "relay":
        s = P(f"M15,{y - 9} h24 v18 h-24 Z") + L(15, y + 9, 39, y - 9) + L(27, 2, 27, y - 9) + L(27, y + 9, 27, 42)
        s += L(39, y, 70, y, 1, "3 3") + dot(70, y + 10) + L(70, y + 10, 100, y - 2) + dot(102, y + 10)
    elif kind == "thermistor":
        s = L(10, y, 40, y) + P(f"M40,{y - 7} h40 v14 h-40 Z") + L(80, y, 110, y) + poly((36, 40), (46, 40), (78, 4)) + T(86, 40, "T", 9)
    elif kind == "ldr":
        s = L(10, y, 40, y) + P(f"M40,{y - 7} h40 v14 h-40 Z") + L(80, y, 110, y) + L(48, 0, 56, 10) + L(58, 0, 66, 10)
        s += P("M56,10 l-1,-5 l-3,3 Z M66,10 l-1,-5 l-3,3 Z", "#000", 1)
    elif kind == "wire":
        s = L(10, y, 110, y)
    elif kind == "chassis":
        s = L(60, 2, 60, 22) + L(44, 22, 76, 22, 2) + L(44, 22, 38, 32) + L(60, 22, 54, 32) + L(76, 22, 70, 32)
    return s


SYMBOLS = [("wire", "Wire / conductor"), ("junction", "Wires JOINED (dot)"), ("crossing", "Wires cross, NOT joined"),
           ("cell", "Cell (long = +)"), ("battery", "Battery (2+ cells)"), ("dcsrc", "DC voltage source"),
           ("acsrc", "AC source (~)"), ("res_us", "Resistor (US)"), ("res_iec", "Resistor (IEC/EU)"),
           ("pot", "Potentiometer (3 terminals)"), ("varres", "Variable resistor / rheostat"), ("lamp", "Lamp / bulb"),
           ("fuse", "Fuse"), ("spst", "Switch SPST (open)"), ("spdt", "Switch SPDT"), ("pbno", "Push button NO"),
           ("pbnc", "Push button NC"), ("relay", "Relay (coil + contact)"), ("diode", "Diode (A → K)"),
           ("led", "LED (arrows OUT)"), ("zener", "Zener diode"), ("photodiode", "Photodiode (arrows IN)"),
           ("thermistor", "Thermistor"), ("ldr", "LDR / photoresistor"), ("voltmeter", "Voltmeter (parallel)"),
           ("ammeter", "Ammeter (series)"), ("ohmmeter", "Ohmmeter (power OFF)"), ("ground", "Earth / ground"),
           ("chassis", "Chassis ground")]


def g_symbols():
    cols, cw, ch = 5, 122, 70
    s = ""
    for k, (kind, label) in enumerate(SYMBOLS):
        x, y = (k % cols) * cw, (k // cols) * ch
        s += f'<g transform="translate({x},{y + 12})">{_sym(kind)}</g>' + T(x + 61, y + 64, label, 8.2)
        s += f'<rect x="{x + 1}" y="{y + 1}" width="{cw - 2}" height="{ch - 2}" fill="none" stroke="#bbb"/>'
    rows = (len(SYMBOLS) + cols - 1) // cols
    return svg(cols * cw, rows * ch, s, 1.2)


def g_switches():
    s = ""
    def spst(x, y, lab=None):
        return dot(x, y) + L(x, y, x + 28, y - 12) + dot(x + 32, y)
    def spdt(x, y):
        return dot(x, y) + L(x, y, x + 28, y - 9) + dot(x + 32, y - 12) + dot(x + 32, y + 12)
    items = []
    # SPST
    a = L(10, 40, 40, 40) + spst(40, 40) + L(72, 40, 100, 40)
    items.append((a, "SPST", "1 pole, 1 throw: ON/OFF (light switch)"))
    a = L(10, 40, 40, 40) + spdt(40, 40) + L(72, 28, 100, 28) + L(72, 52, 100, 52) + T(8, 36, "COM", 8, "start")
    items.append((a, "SPDT", "1 input → either of 2 outputs (3-way switch)"))
    a = L(10, 28, 40, 28) + spst(40, 28) + L(72, 28, 100, 28) + L(10, 56, 40, 56) + spst(40, 56) + L(72, 56, 100, 56)
    a += L(54, 21, 54, 49, 1, "3 3")
    items.append((a, "DPST", "2 separate circuits, 1 lever, ON/OFF"))
    a = spdt(40, 22) + spdt(40, 62) + L(10, 22, 40, 22) + L(10, 62, 40, 62) + L(54, 17, 54, 57, 1, "3 3")
    for yy in (10, 34, 50, 74):
        a += L(72, yy, 100, yy)
    items.append((a, "DPDT", "2 SPDTs on 1 lever (4-way, motor reversing)"))
    for k, (body, name, desc) in enumerate(items):
        x = k * 150
        s += f'<g transform="translate({x},0)">{body}</g>' + T(x + 55, 98, name, 12, bold=True) + T(x + 55, 112, desc, 8.5)
    return svg(600, 118, s, 1.17)


def g_threeway():
    """Battery + lamp + two SPDT switches with two travelers."""
    s = ""
    # battery on left vertical
    s += L(20, 30, 20, 60) + L(8, 60, 32, 60, 2) + L(13, 67, 27, 67, 4) + L(20, 67, 20, 120) + T(40, 66, "+", 11)
    s += wire((20, 30), (90, 30), (90, 70))  # to COM of SW1
    # SW1 at (90,70) common, throws at (130,58) and (130,82)
    s += dot(90, 70) + L(90, 70, 124, 60) + dot(130, 58) + dot(130, 82)
    s += T(90, 92, "COM", 8) + T(112, 112, "SW1 (SPDT)", 10, bold=True)
    # travelers
    s += wire((130, 58), (280, 58)) + wire((130, 82), (280, 82))
    s += T(205, 52, "traveler 1", 9) + T(205, 96, "traveler 2", 9)
    # SW2 mirrored: throws at (280,58),(280,82), common at (320,70)
    s += dot(280, 58) + dot(280, 82) + L(320, 70, 286, 80) + dot(320, 70)
    s += T(320, 92, "COM", 8) + T(298, 112, "SW2 (SPDT)", 10, bold=True)
    # lamp and return
    s += wire((320, 70), (380, 70), (380, 82))
    s += C(380, 97, 15) + L(369.4, 86.4, 390.6, 107.6) + L(369.4, 107.6, 390.6, 86.4)
    s += wire((380, 112), (380, 130), (20, 130), (20, 120)) + T(410, 100, "lamp", 9)
    s += T(215, 150, "Lamp ON when both levers touch the SAME traveler.", 10, bold=True)
    s += T(215, 165, "Flip either switch → lamp toggles (Lamp = S1 XNOR S2).", 10)
    return svg(430, 172, s, 1.3)


def g_fourway():
    s = ""
    s += T(10, 20, "Source → [3-way SW1] ⇉ travelers ⇉ [4-way (DPDT crossover)] ⇉ travelers ⇉ [3-way SW2] → lamp", 10, "start")
    # 4-way internal: straight vs crossed
    def box(x, title, crossed):
        b = P(f"M{x},35 h90 v60 h-90 Z", w=1)
        b += dot(x, 50) + dot(x, 80) + dot(x + 90, 50) + dot(x + 90, 80)
        if crossed:
            b += L(x, 50, x + 90, 80) + L(x, 80, x + 90, 50)
        else:
            b += L(x, 50, x + 90, 50) + L(x, 80, x + 90, 80)
        return b + T(x + 45, 110, title, 9.5, bold=True)
    s += box(60, "4-way position 1: straight", False) + box(260, "4-way position 2: crossed", True)
    s += T(225, 130, "Any number of 4-ways can sit between the two 3-ways; each one swaps the travelers.", 9.5)
    return svg(450, 138, s, 1.3)


# ---------------------------------------------------------------------------- PN junction + IV curve + LED
def g_pn():
    s = ""
    s += P("M20,20 h120 v60 h-120 Z", "#f2f2f2") + P("M140,20 h40 v60 h-40 Z", "#fff") + P("M180,20 h120 v60 h-120 Z", "#ddd")
    for x in (40, 70, 100):
        for y in (38, 62):
            s += C(x, y, 5, "#fff", 1)  # holes
    for x in (210, 240, 270):
        for y in (38, 62):
            s += f'<circle cx="{x}" cy="{y}" r="3" fill="#000"/>'  # electrons
    for y in (35, 50, 65):
        s += T(150, y + 4, "−", 12, bold=True) + T(170, y + 4, "+", 12, bold=True)
    s += T(80, 15, "P-type (holes ○ majority)", 9.5, bold=True) + T(240, 15, "N-type (electrons ● majority)", 9.5, bold=True)
    s += T(160, 95, "depletion region", 9) + T(160, 106, "(no free carriers; ~0.7 V barrier in Si)", 8.5)
    s += T(80, 95, "ANODE (+ for forward)", 9) + T(240, 95, "CATHODE (− for forward)", 9)
    y = 130
    s += L(40, y, 140, y) + P(f"M140,{y - 12} L165,{y} L140,{y + 12} Z", "#fff") + L(165, y - 12, 165, y + 12) + L(165, y, 280, y)
    s += T(60, y - 6, "anode A", 9) + T(250, y - 6, "cathode K (band)", 9)
    s += T(160, y + 28, "Arrow = conventional current direction when forward biased", 9)
    return svg(320, 165, s, 1.0)


def g_ivcurve():
    s = ""
    ox, oy = 150, 110
    s += L(10, oy, 300, oy, 1.2) + L(ox, 10, ox, 200, 1.2) + T(296, oy - 5, "V", 11, "end", True) + T(ox + 5, 18, "I", 11, "start", True)
    # forward: flat to 0.6 V then steep
    s += P(f"M{ox},{oy} L{ox + 60},{oy - 2} Q{ox + 75},{oy - 6} {ox + 80},{oy - 30} L{ox + 92},{oy - 100}", w=2.2)
    # reverse leakage then breakdown
    s += P(f"M{ox},{oy} L{ox - 95},{oy + 3} Q{ox - 102},{oy + 5} {ox - 104},{oy + 30} L{ox - 108},{oy + 85}", w=2.2)
    s += L(ox + 75, oy, ox + 75, oy + 6, 1) + T(ox + 75, oy + 18, "≈0.7 V (Si)", 9)
    s += T(ox + 100, oy - 60, "forward bias:", 9, "start", True) + T(ox + 100, oy - 48, "conducts above knee", 9, "start")
    s += T(ox - 50, oy - 12, "reverse: tiny leakage", 9) + T(ox - 115, oy + 60, "breakdown", 9, "end", True)
    s += T(ox - 115, oy + 72, "(Zener uses this)", 8.5, "end")
    return svg(310, 205, s, 1.0)


def g_led():
    s = ""
    s += P("M40,20 a25,25 0 0 1 50,0 v40 h-50 Z", "#fff") + L(90, 10, 90, 60, 3)
    s += L(52, 60, 52, 140, 2.5) + L(78, 60, 78, 115, 2.5)
    s += T(52, 155, "long leg", 9) + T(52, 166, "ANODE (+)", 9, bold=True)
    s += T(85, 130, "short leg", 9, "start") + T(85, 141, "CATHODE (−)", 9, "start", True)
    s += T(96, 30, "flat edge", 9, "start") + T(96, 41, "= cathode", 9, "start")
    s += T(65, -2, "LED", 10, bold=True)
    s += P("M180,60 h70", w=1.6) + P("M200,52 h30 v16 h-30 Z", "#fff") + P("M200,52 h-0", w=1) + P("M220,52 v16", w=5)
    s += T(215, 90, "diode: BAND = cathode", 9, bold=True)
    return svg(300, 170, s, 0.8)


# ---------------------------------------------------------------------------- breadboard + ICs
def g_breadboard():
    s = ""
    cols = 16
    x0, dx = 40, 24
    def hole(x, y):
        return f'<rect x="{x - 3}" y="{y - 3}" width="6" height="6" fill="#fff" stroke="#000" stroke-width="1"/>'
    rails_top = (20, 34)
    rails_bot = (252, 266)
    # rails
    for y, lab, col in ((rails_top[0], "+", "#c62828"), (rails_top[1], "−", "#1565c0"),
                        (rails_bot[0], "+", "#c62828"), (rails_bot[1], "−", "#1565c0")):
        s += f'<line x1="{x0 - 6}" y1="{y}" x2="{x0 + (cols - 1) * dx + 6}" y2="{y}" stroke="{col}" stroke-width="5" opacity="0.55"/>'
        s += T(x0 - 18, y + 4, lab, 13, bold=True)
        for c in range(cols):
            if c % 6 != 5:
                s += hole(x0 + c * dx, y)
    # terminal strips
    rows_top = "abcde"
    rows_bot = "fghij"
    for c in range(cols):
        x = x0 + c * dx
        s += f'<line x1="{x}" y1="60" x2="{x}" y2="{60 + 4 * 16}" stroke="#2e7d32" stroke-width="5" opacity="0.5"/>'
        s += f'<line x1="{x}" y1="{164}" x2="{x}" y2="{164 + 4 * 16}" stroke="#2e7d32" stroke-width="5" opacity="0.5"/>'
        for r in range(5):
            s += hole(x, 60 + r * 16) + hole(x, 164 + r * 16)
        s += T(x, 52, c + 1, 8)
    for r in range(5):
        s += T(x0 - 18, 64 + r * 16, rows_top[r], 9) + T(x0 - 18, 168 + r * 16, rows_bot[r], 9)
    s += P(f"M{x0 - 8},140 h{(cols - 1) * dx + 16} v8 h-{(cols - 1) * dx + 16} Z", "#ccc", 1)
    s += T(x0 + (cols - 1) * dx / 2, 147, "center channel (DIP chips straddle this)", 8.5)
    s += T(x0 + (cols - 1) * dx + 20, 100, "a–e in one", 9, "start") + T(x0 + (cols - 1) * dx + 20, 111, "column are", 9, "start")
    s += T(x0 + (cols - 1) * dx + 20, 122, "CONNECTED", 9, "start", True)
    s += T(x0 + (cols - 1) * dx + 20, 27, "rails: whole", 9, "start") + T(x0 + (cols - 1) * dx + 20, 38, "row connected*", 9, "start")
    s += T(220, 290, "* Long boards: rails often SPLIT in the middle — ask the ES (R-II.b) or continuity-test.", 9.5, bold=True)
    return svg(560, 298, s, 1.15)


PINOUTS = {  # pins 1..14 (TI SN74HC00/02/04/08/32/86 datasheets)
    "7400": ("Quad 2-in NAND  Y=(AB)′", ["1A", "1B", "1Y", "2A", "2B", "2Y", "GND", "3Y", "3A", "3B", "4Y", "4A", "4B", "VCC"]),
    "7402": ("Quad 2-in NOR  Y=(A+B)′  ⚠ outputs first!", ["1Y", "1A", "1B", "2Y", "2A", "2B", "GND", "3A", "3B", "3Y", "4A", "4B", "4Y", "VCC"]),
    "7404": ("Hex inverter  Y=A′", ["1A", "1Y", "2A", "2Y", "3A", "3Y", "GND", "4Y", "4A", "5Y", "5A", "6Y", "6A", "VCC"]),
    "7408": ("Quad 2-in AND  Y=AB", ["1A", "1B", "1Y", "2A", "2B", "2Y", "GND", "3Y", "3A", "3B", "4Y", "4A", "4B", "VCC"]),
    "7432": ("Quad 2-in OR  Y=A+B", ["1A", "1B", "1Y", "2A", "2B", "2Y", "GND", "3Y", "3A", "3B", "4Y", "4A", "4B", "VCC"]),
    "7486": ("Quad 2-in XOR  Y=A⊕B", ["1A", "1B", "1Y", "2A", "2B", "2Y", "GND", "3Y", "3A", "3B", "4Y", "4A", "4B", "VCC"]),
}


def _dip(x, y, part):
    title, pins = PINOUTS[part]
    s = P(f"M{x + 40},{y} h80 v150 h-80 Z", "#fff", 1.6) + P(f"M{x + 72},{y} a8,8 0 0 0 16,0", "#fff", 1.4)
    s += (f'<text x="{x + 80}" y="{y + 79}" font-size="13" font-weight="700" text-anchor="middle" '
          f'transform="rotate(-90 {x + 80} {y + 75})">74xx{part[2:]}</text>')
    for i in range(7):
        py = y + 15 + i * 20
        s += L(x + 28, py, x + 40, py, 2.5) + T(x + 24, py + 4, pins[i], 9, "end", pins[i] in ("GND", "VCC"))
        s += T(x + 47, py + 4, str(i + 1), 8, "start")
        pr = 13 - i  # pin 14 at top right
        s += L(x + 120, py, x + 132, py, 2.5) + T(x + 136, py + 4, pins[pr], 9, "start", pins[pr] in ("GND", "VCC"))
        s += T(x + 113, py + 4, str(pr + 1), 8, "end")
    s += T(x + 80, y - 8, title, 8.5, bold=True)
    return s


def g_ics():
    s = ""
    for k, part in enumerate(PINOUTS):
        s += _dip((k % 3) * 200, 20 + (k // 3) * 195, part)
    return svg(600, 410, s, 1.17)


# ============================================================================ dispatcher
FUNCS = {
    "colorcode": t_colorcode, "eseries": t_eseries, "binary": t_binary, "powers2": t_powers2, "gates": t_gates,
    "not": t_not, "gates3": t_gates3, "halfadder": t_halfadder, "fulladder": t_fulladder, "mux4": t_mux4,
    "decoder": t_decoder, "constructions": t_constructions, "led": t_led, "parallel": t_parallel,
    "networks": t_networks, "shock": t_shock,
    "svg_gates": g_gates, "svg_universal": g_universal, "svg_halfadder": g_halfadder, "svg_fulladder": g_fulladder,
    "svg_mux2": g_mux2, "svg_symbols": g_symbols, "svg_switches": g_switches, "svg_threeway": g_threeway,
    "svg_fourway": g_fourway, "svg_pn": g_pn, "svg_ivcurve": g_ivcurve, "svg_led": g_led,
    "svg_breadboard": g_breadboard, "svg_ics": g_ics,
}


def render(name, args):
    if name not in FUNCS:
        raise SystemExit(f"unknown generator {name}")
    return f'<div class="gen-{name}">' + FUNCS[name](*args) + "</div>"


if __name__ == "__main__":
    assert all(construction_ok(n) for n in CONSTRUCTIONS)
    assert eng(1690, "Ω") == "1.69 kΩ" and eng(0.02, "A") == "20.0 mA" and eng(150, "Ω", 2) == "150 Ω"
    assert e12_at_or_above(150) == 150 and e12_at_or_above(151) == 180 and e12_at_or_above(940) == 1000
    assert sorted(networks(3)[3]) == [Fraction(1, 3), Fraction(2, 3), Fraction(3, 2), Fraction(3)]
    for n in FUNCS:
        FUNCS[n]()
    print("binder_gen self-test OK;", {n: len(networks(4)[n]) for n in range(1, 5)})

"""Recompute every worked example in the binder (WS-6). Standard library only.

Each check ID matches a  {{check:ID}}  tag in binder/*.md. A check function
  1. recomputes the example from its givens (asserting anything that must hold), and
  2. returns the exact answer strings that MUST appear on that binder page.
tools/binder_build.py fails the build if a string is missing, so the printed number is the computed one.

    python3 -I tools/binder_checks.py      # run all checks (without the page-text comparison)
"""
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from itertools import product
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import binder_gen as G  # noqa: E402

CHECKS = {}


def check(cid):
    def deco(fn):
        CHECKS[cid] = fn
        return fn
    return deco


# ============================================================================ formatting (half-up, no float surprises)
def sf(x, n):
    """x rounded to n significant figures (half-up), as plain decimal text."""
    if x == 0:
        return "0"
    d = Decimal(repr(float(x)))
    exp = d.adjusted()
    q = Decimal(1).scaleb(exp - n + 1)
    r = d.quantize(q, rounding=ROUND_HALF_UP)
    if r.adjusted() > exp:                     # 9.99 -> 10.0 changes magnitude
        q = Decimal(1).scaleb(exp - n + 2)
        r = d.quantize(q, rounding=ROUND_HALF_UP)
    s = format(r, "f")
    return s


def dp(x, places):
    return format(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP), "f")


SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(x, n):
    """5.4×10⁶ style, n significant figures, half-up."""
    exp = math.floor(math.log10(abs(x)))
    m = Decimal(repr(abs(x))) / Decimal(10) ** exp
    m = m.quantize(Decimal(1).scaleb(-(n - 1)), rounding=ROUND_HALF_UP)
    if m >= 10:
        m /= 10
        exp += 1
        m = m.quantize(Decimal(1).scaleb(-(n - 1)), rounding=ROUND_HALF_UP)
    sign = "−" if x < 0 else ""
    return f"{sign}{m}×10{str(exp).translate(SUP)}"


def close(a, b, rel=1e-9):
    return abs(a - b) <= rel * max(1, abs(a), abs(b))


def par(*rs):
    return 1 / sum(1 / r for r in rs)


# ============================================================================ Boolean expression parser
# grammar:  expr := xor ('+' xor)* ; xor := term ('⊕' term)* ; term := factor (['·'] factor)* ;
#           factor := atom '′'* ; atom := VAR | 0 | 1 | '(' expr ')'
class _P:
    def __init__(self, s):
        self.t = [c for c in s if not c.isspace()]
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self, c=None):
        tok = self.peek()
        if c is not None and tok != c:
            raise ValueError(f"expected {c} at {self.i} in {''.join(self.t)}")
        self.i += 1
        return tok

    def expr(self):
        terms = [self.xor()]
        while self.peek() == "+":
            self.take()
            terms.append(self.xor())
        return lambda e: int(any(t(e) for t in terms))

    def xor(self):
        terms = [self.term()]
        while self.peek() == "⊕":
            self.take()
            terms.append(self.term())
        return lambda e: sum(t(e) for t in terms) % 2

    def term(self):
        fs = [self.factor()]
        while self.peek() is not None and (self.peek() == "·" or self.peek() == "(" or self.peek().isalnum()):
            if self.peek() == "·":
                self.take()
            fs.append(self.factor())
        return lambda e: int(all(f(e) for f in fs))

    def factor(self):
        a = self.atom()
        while self.peek() == "′":
            self.take()
            a = (lambda g: (lambda e: 1 - g(e)))(a)
        return a

    def atom(self):
        c = self.take()
        if c == "(":
            v = self.expr()
            self.take(")")
            return v
        if c in ("0", "1"):
            return (lambda k: (lambda e: k))(int(c))
        if c.isalpha():
            return lambda e: e[c]
        raise ValueError(f"bad token {c!r}")


def bexpr(s):
    p = _P(s)
    f = p.expr()
    if p.peek() is not None:
        raise ValueError(f"trailing input in {s!r}")
    return f


def bvars(*ss):
    return sorted({c for s in ss for c in s if c.isalpha()})


def equivalent(*exprs):
    vs = bvars(*exprs)
    fs = [bexpr(x) for x in exprs]
    for bits in product((0, 1), repeat=len(vs)):
        env = dict(zip(vs, bits))
        vals = {f(env) for f in fs}
        if len(vals) != 1:
            return False
    return True


def chain_ok(s):
    """'X = Y = Z' : every part equivalent."""
    return equivalent(*[p.strip() for p in s.split("=")])


# ============================================================================ M0
@check("M0-1")
def _():
    assert close(4.7 * 1000, 4700) and close(250 / 1000, 0.25) and close(2.000 * 3600, 7200)
    return ["4700 Ω", "0.250 A", sci(1.5 * 3.6e6, 2) + " J", "7200 C", f"{0.00033 * 1e6:.0f} µA"]


@check("M0-2")
def _():
    return [sf(12 / 470, 2) + " A", sf(9.00 / 330, 2) + " A", sf(9.00 / 330, 3) + " A",
            sf(0.150 ** 2 * 220, 2) + " W", "0.02553", dp(1.20 + 0.043, 2) + " V"]


def solve2(a1, b1, c1, a2, b2, c2):
    D = a1 * b2 - a2 * b1
    return (c1 * b2 - c2 * b1) / D, (a1 * c2 - a2 * c1) / D, D


@check("M0-3")
def _():
    x, y, D = solve2(10, 5, 20, 5, 20, 15)
    assert close(10 * x + 5 * y, 20) and close(5 * x + 20 * y, 15)
    return [f"= {D}", f"I₁ = {sf(x, 3)} A", f"I₂ = {sf(y, 3)} A"]


@check("M0-4")
def _():
    return [sf(math.hypot(3.0, 4.0), 2) + " N"]


# ============================================================================ M2
K = 8.99e9
E = 1.602e-19


@check("M2-1")
def _():
    return [sci(-5.0e12 * E, 2) + " C"]


@check("M2-2")
def _():
    f = K * 6e-6 * 7e-6 / 0.5 ** 2
    return [sf(f, 3) + " N", sf(9e9 * 6e-6 * 7e-6 / 0.25, 4) + " N"]


@check("M2-3")
def _():
    ratio = Fraction(2, 3 ** 2)
    assert ratio == Fraction(2, 9)
    return ["(2/9) F", sf(18 * float(ratio), 2) + " N"]


@check("M2-4")
def _():
    e_field = K * 2.0e-6 / 0.30 ** 2
    return [sci(e_field, 2) + " N/C", sci(E * e_field, 2) + " N"]


@check("M2-5")
def _():
    f1, f2 = K * 4e-6 * 1e-6 / 0.10 ** 2, K * 2e-6 * 1e-6 / 0.20 ** 2
    return [sf(f1, 3) + " N", sf(f2, 2) + " N", "Net = " + sf(f1 + f2, 2) + " N"]


@check("M2-6")
def _():
    f = K * 2e-6 * 1e-6 / 0.30 ** 2
    return [sf(f, 2) + " N", sf(math.hypot(f, f), 2) + " N"]


# ============================================================================ M3
@check("M3-1")
def _():
    return [sf(math.sqrt(2) * 120, 3) + " V", sf(math.sqrt(2) * 230, 3) + " V", sf(100 / math.sqrt(2), 3) + " V",
            sf(10 / 20, 2) + " s", sf(1000 / 60, 3) + " ms", "(169.7)"]


@check("M3-2")
def _():
    l1 = (100e3 / 1000) ** 2 * 2.0
    l2 = (100e3 / 10000) ** 2 * 2.0
    assert close(l1 / l2, 100)
    return [f"{l1:,.0f}".replace(",", " ") + " W", f"{l2:.0f} W"]


@check("M3-3")
def _():
    return [sf(4 * 1.5, 2) + " V", sf(1.5 + 1.5 - 1.5, 2) + " V", f"{12 / 2.0:.0f} cells"]


@check("M3-4")
def _():
    return [f"{120 / 1000 * 1000:.0f} mA", sf(120 / 100000 * 1000, 2) + " mA"]


# ============================================================================ M4
@check("M4-1")
def _():
    a = math.pi * (5.0e-4) ** 2
    return [sci(a, 3) + " m²", sf(1.72e-8 * 10.0 / a, 2) + " Ω"]


@check("M4-2")
def _():
    assert Fraction(3) / Fraction(1, 2) == 6
    return ["6R", "R/4"]


@check("M4-3")
def _():
    q = 0.030 * 120
    return [sf(q, 2) + " C", sci(q / E, 2)]


@check("M4-4")
def _():
    return [sf(60 / 120, 2) + " A", f"{120 ** 2 / 60:.0f} Ω"]


@check("M4-5")
def _():
    kwh = 0.100 * 24
    return [sf(kwh, 2) + " kWh", "$" + dp(kwh * 0.15, 2)]


@check("M4-6")
def _():
    return [sf(1500 / 120, 3) + " A", sf(120 ** 2 / 1500, 2) + " Ω", sci(1500 * 1800, 2) + " J",
            sf(1.5 * 0.5, 2) + " kWh"]


@check("M4-7")
def _():
    wh = 3.7 * 5.000
    return [sf(wh, 3) + " Wh", f"{wh * 3600:,.0f}".replace(",", " ") + " J", f"{5.000 / 0.250:.0f} h"]


@check("M4-8")
def _():
    return [f"{10 / 12 * 100:.0f} %", "2 W"]


@check("M4-9")
def _():
    return [sf(5.0 * 9, 2) + " W", sf(5.0 * 2, 2) + " W"]


@check("M4-10")
def _():
    r = 2.0 / 0.010
    return [f"{r:.0f} Ω", f"{5.0 / r * 1000:.0f} mA"]


@check("M4-11")
def _():
    r1, r2 = 120 ** 2 / 100, 120 ** 2 / 40
    i = 120 / (r1 + r2)
    assert r1 == 144 and r2 == 360
    return [sf(i, 3) + " A", sf(i * i * r1, 2) + " W", sf(i * i * r2, 2) + " W"]


# ============================================================================ M5
@check("M5-1")
def _():
    return [sf(15 / 5000 * 1000, 2) + " mA", f"{15 * 4 / 5:.0f} V", sf(15 * 1 / 5, 2) + " V"]


@check("M5-2")
def _():
    req = par(220, 330)
    return [f"{req:.0f} Ω", f"{6.0 / req * 1000:.0f} mA", f"{6.0 / 220 * 1000:.0f} mA", f"{6.0 / 330 * 1000:.0f} mA"]


@check("M5-3")
def _():
    assert close(9.0 * 1.0 / 3.0, 3.0)
    return ["R₁ = 2.0 kΩ", "R₂ = 1.0 kΩ", sf(9.0 * 1.0 / (2.0 + 1.0), 2) + " V"]


@check("M5-4")
def _():
    pbc = par(6, 3)
    req = 4 + pbc
    i = 12 / req
    vbc = i * pbc
    pa, pb, pc = i * i * 4, vbc ** 2 / 6, vbc ** 2 / 3
    assert close(pa + pb + pc, 12 * i)
    return [sf(pbc, 2) + " Ω", sf(req, 2) + " Ω", sf(i, 2) + " A", sf(i * 4, 2) + " V", sf(vbc, 2) + " V",
            sf(vbc / 6, 2) + " A", sf(vbc / 3, 2) + " A", f"{pa:.0f} W", sf(pb, 2) + " W", sf(pc, 2) + " W",
            f"{pa + pb + pc:.0f} W"]


@check("M5-5")
def _():
    r34 = 150 + 50
    rp = par(200, r34)
    req = 100 + rp
    i = 12 / req
    v1, vp = i * 100, i * rp
    i2, i34 = vp / 200, vp / r34
    v3, v4 = i34 * 150, i34 * 50
    p = [i * i * 100, i2 * i2 * 200, i34 * i34 * 150, i34 * i34 * 50]
    assert close(sum(p), 12 * i) and close(v1 + vp, 12)
    return [f"{req:.0f} Ω", f"{i * 1000:.0f} mA", sf(v1, 2) + " V", sf(v3, 2) + " V", sf(v4, 2) + " V",
            f"{i2 * 1000:.0f} mA", sf(p[0], 2) + " W", sf(p[1], 2) + " W", sf(p[2], 3) + " W", sf(p[3], 2) + " W",
            sf(sum(p), 2) + " W"]


@check("M5-6")
def _():
    from itertools import combinations
    vals = [1, 2, 3, 4, 5]
    mn = min(par(*c) for c in combinations(vals, 3))
    mx = max(sum(c) for c in combinations(vals, 3))
    assert close(mn, 6 / 11)
    return [sf(mn, 2) + " Ω", f"{mx} Ω"]


@check("M5-7")
def _():
    assert close(par(2 * 45, 2 * 45), 45) and close(par(180, 180, 180, 180), 45)
    return ["R = 45 Ω", "R = 180 Ω"]


def color_value(bands):
    names = {c[0].lower(): c for c in G.COLORS}
    digits = [names[b][1] for b in bands[:-2]]
    mult = names[bands[-2]][2]
    tol = names[bands[-1]][3]
    v = int("".join(map(str, digits))) * Decimal(10) ** mult
    return v, tol


@check("M5-8")
def _():
    out = []
    cases = [("yellow violet red gold", "4.7 kΩ"), ("brown black orange gold", "10 kΩ"),
             ("red red brown gold", "220 Ω"), ("brown black black brown brown", "1.00 kΩ"),
             ("orange orange black black brown", "330 Ω"), ("green blue gold gold", "5.6 Ω")]
    for bands, label in cases:
        v, tol = color_value(bands.replace("grey", "grey").split())
        pct = Decimal(tol.strip("±% ").replace(" ", ""))
        lo, hi = v * (1 - pct / 100), v * (1 + pct / 100)
        txt = label.replace(" kΩ", "").replace(" Ω", "")
        assert close(float(v), float(txt) * (1000 if "k" in label else 1)), (bands, v)
        def f(x):
            x = x.normalize()
            s = format(x, "f")
            return s.replace("10500", "10 500")
        out.append(f"{label} | {f(lo)} – {f(hi)} Ω")
    v, _ = color_value(["blue", "grey", "brown", "gold"])
    assert v == 680
    out.append("blue grey brown gold")
    return out


@check("M5-9")
def _():
    V = R = 1.0
    i = V / (R + R / 2)
    pa, pb = i * i * R, (i / 2) ** 2 * R
    i2 = V / (2 * R)
    return [f"{pa:.2f} P₀", f"{pb:.2f} P₀", f"{i2 * i2 * R:.2f} P₀", "1.00 P₀"]


@check("M5-10")
def _():
    i = 8.5 / 10
    return [sf(i, 2) + " A", sf((9.0 - 8.5) / i, 2) + " Ω"]


@check("M5-11")
def _():
    rp = par(1.0e6, 10e6)
    return [sf(4.5, 2) + " V", sf(rp / 1e6, 3) + " MΩ", sf(9.0 * rp / (rp + 1.0e6), 2) + " V"]


@check("M5-12")
def _():
    rx = 200 * 150 / 100
    assert close(100 / 200, 150 / rx)
    return [f"Rx = {rx:.0f} Ω"]


# ============================================================================ M6
@check("M6-1")
def _():
    # simulate: SW1 COM connects to traveler s1, SW2 COM connects to traveler s2; lamp lit iff same traveler.
    for s1, s2 in product((1, 2), repeat=2):
        lit = s1 == s2
        assert lit == (1 - ((s1 - 1) ^ (s2 - 1)) == 1)
    return ["Lamp = (S1 XNOR S2)"]


@check("M6-2")
def _():
    return [sf(600 / 120, 2) + " A"]


@check("M6-3")
def _():
    return [sf(1500 / 120 + 1200 / 120, 3) + " A", f"{120 * 15} W"]


@check("M6-4")
def _():
    return [sf(2.0 * 1.25, 2) + " A", "3 A"]


# ============================================================================ M7
@check("M7-1")
def _():
    return [sf((9.0 - 0.7) / 1000 * 1000, 2) + " mA", sf(9.0 - 0.7, 2) + " V"]


@check("M7-2")
def _():
    return [sf((5.0 - 1.4) / 470 * 1000, 2) + " mA"]


@check("M7-3")
def _():
    i = (12 - 5.1) / 330
    return ["5.1 V", f"{i * 1000:.0f} mA", sf(5.1 * i, 2) + " W"]


@check("M7-4")
def _():
    return [f"{(3.0 - 0.7) / 100 * 1000:.0f} mA", f"{(3.0 - 0.3) / 100 * 1000:.0f} mA", "30 mA"]


@check("M7-5")
def _():
    r = (9.0 - 2.0) / 0.020
    rs = G.e12_at_or_above(r)
    i = 7.0 / rs
    return [f"{r:.0f} Ω", f"{rs:.0f} Ω", f"{i * 1000:.0f} mA", sf(i * i * rs, 2) + " W"]


@check("M7-6")
def _():
    r = (9.0 - 4.0) / 0.020
    rs = G.e12_at_or_above(r)
    return [f"{r:.0f} Ω", f"{rs:.0f} Ω", f"{5.0 / rs * 1000:.0f} mA"]


@check("M7-7")
def _():
    return [sf(1240 / 630, 3) + " V", sf(1240 / 470, 3) + " V"]


# ============================================================================ M8
LAWS = ["A + 0 = A", "A·1 = A", "A + 1 = 1", "A·0 = 0", "A + A = A", "A·A = A", "A + A′ = 1", "A·A′ = 0",
        "(A′)′ = A", "A + B = B + A", "A·B = B·A", "(A + B) + C = A + (B + C)", "(A·B)·C = A·(B·C)",
        "A + B·C = (A + B)·(A + C)", "A·(B + C) = A·B + A·C", "A + A·B = A", "A·(A + B) = A",
        "A + A′·B = A + B", "A·(A′ + B) = A·B", "A·B + A·B′ = A", "(A + B)·(A + B′) = A", "(A + B)′ = A′·B′",
        "(A·B)′ = A′ + B′", "A·B + A′·C + B·C = A·B + A′·C", "A ⊕ B = A′·B + A·B′", "(A ⊕ B)′ = A′·B′ + A·B",
        "A ⊕ 0 = A", "A ⊕ 1 = A′", "A ⊕ A = 0"]


@check("M8-LAWS")
def _():
    for law in LAWS:
        assert chain_ok(law), law
    return LAWS


@check("M8-1")
def _():
    pairs = [("(A + B′)′", "A′·B"), ("(A′·B′)′", "A + B"), ("(A·B·C)′", "A′ + B′ + C′"),
             ("(A·B + C)′", "(A·B)′·C′"), ("(A·B)′·C′", "(A′ + B′)·C′")]
    for a, b in pairs:
        assert equivalent(a, b), (a, b)
    return [f"{a} = {b}" for a, b in pairs[:3]] + ["(A·B + C)′ = (A·B)′·C′ = (A′ + B′)·C′"]


@check("M8-2")
def _():
    chains = ["A·B + A·B′ = A·(B + B′) = A·1 = A", "A + A·B = A",
              "A′·B′ + A′·B + A·B′ = A′·(B′ + B) + A·B′ = A′ + A·B′ = A′ + B′ = (A·B)′",
              "(A + B)·(A + C) = A + B·C"]
    for c in chains:
        assert chain_ok(c), c
    return chains


@check("M8-3")
def _():
    maj = lambda a, b, c: int(a + b + c >= 2)
    rows = [4 * a + 2 * b + c for a, b, c in product((0, 1), repeat=3) if maj(a, b, c)]
    assert rows == [3, 5, 6, 7]
    sop, simp = "A′BC + AB′C + ABC′ + ABC", "AB + AC + BC"
    f = bexpr(simp)
    assert all(f(dict(A=a, B=b, C=c)) == maj(a, b, c) for a, b, c in product((0, 1), repeat=3))
    assert equivalent(sop, simp)
    return ["m(3, 5, 6, 7)", "Y = " + sop, "Y = " + simp]


@check("M8-4")
def _():
    y, nand_form = "L·M′ + T", "((L·M′)′·T′)′"
    f = bexpr(y)
    ones = sum(f(dict(L=l, M=m, T=t)) for l, m, t in product((0, 1), repeat=3))
    assert ones == 5 and equivalent(y, nand_form)
    return ["Y = " + y, f"{ones} turn the pump on", "Y = " + nand_form, "4 NAND"]


@check("M8-5")
def _():
    a = bexpr("(A·B + C)′")(dict(A=1, B=0, C=1))
    b = bexpr("A ⊕ B ⊕ C")(dict(A=1, B=1, C=1))
    return [f"NOT → Y = {a}", f"(odd) → Y = {b}"]


@check("M8-6")
def _():
    a, b = 0b0110, 0b0111
    c, cin, s, cout = 0, [], [], []
    for k in range(4):
        x, y = (a >> k) & 1, (b >> k) & 1
        cin.append(c)
        s.append(x ^ y ^ c)
        c = (x & y) | (c & (x ^ y))
        cout.append(c)
    assert int("".join(map(str, s[::-1])), 2) == a + b == 13
    row = lambda name, v: f"| {name} | " + " | ".join(str(t) for t in v[::-1]) + " |"
    return [row("C_in", cin), row("S", s), row("C_out", cout), "1101 (13)"]


@check("M8-7")
def _():
    mux4 = lambda s1, s0, i: i[2 * s1 + s0]
    xor_in = [a ^ b for a, b in product((0, 1), repeat=2)]
    assert xor_in == [0, 1, 1, 0]
    for a, b in product((0, 1), repeat=2):
        assert mux4(a, b, xor_in) == a ^ b
        assert (b if a else 0) == (a & b)            # 2:1, S=A, I0=0, I1=B
        assert (1 if a else b) == (a | b)            # 2:1, S=A, I0=B, I1=1
    return ["I0 = 0, I1 = 1, I2 = 1, I3 = 0", "I0 = 0, I1 = B", "I0 = B, I1 = 1"]


def b4(n, width=None):
    s = format(n, "b") if width is None else format(n, f"0{width}b")
    pad = (-len(s)) % 4
    s2 = " " * pad + s
    return " ".join(s2[i:i + 4] for i in range(0, len(s2), 4)).strip()


@check("M8-8")
def _():
    assert int("10110101", 2) == 181 and 2 ** 6 - 1 == 63
    return [b4(156) + "₂", "= 181", b4(255) + "₂", "= 256", b4(100) + "₂", "= 63",
            "128 + 32 + 16 + 4 + 1 = 181"]


@check("M8-9")
def _():
    a, b = int("10110110", 2), int("01101011", 2)
    assert (a, b) == (182, 107)
    s = a + b
    carries, c = [], 0
    for k in range(8):
        x, y = (a >> k) & 1, (b >> k) & 1
        c = (x & y) | (c & (x ^ y))
        carries.append(c)          # carry into bit k+1
    cs = "".join(map(str, carries[::-1]))          # into bits 8..1
    line = f"{cs[0]} {cs[1:5]} {cs[5:]}"
    return [line, f"{b4(s)}₂ = {s}", f"{b4(s & 0xFF, 8)} = {s & 0xFF}", "9 bits"]


@check("M8-10")
def _():
    out = []
    for x, y in (("101", "11"), ("1111", "1"), ("1101", "1011")):
        t = int(x, 2) + int(y, 2)
        out.append(f"{x} + {y} = {t:b} ({int(x, 2)} + {int(y, 2)} = {t})")
    return out


# ============================================================================ M9
@check("M9-1")
def _():
    return [f"I = {7 - 4} A"]


@check("M9-2")
def _():
    i = (12 - 3.0) / 300
    return [f"{i * 1000:.0f} mA", sf(i * 200, 2) + " V"]


@check("M9-3")
def _():
    return [f"V_x = {9.0 - 2.5 - 4.0} V"]


def m9_solution():
    v = Fraction(72, 11)
    assert Fraction(12) / 4 - v / 4 + (6 - v) / 2 == v / 6
    i1, i2, i3 = (12 - v) / 4, (6 - v) / 2, v / 6
    assert i1 + i2 == i3
    return float(v), float(i1), float(i2), float(i3)


@check("M9-4")
def _():
    v, i1, i2, i3 = m9_solution()
    return ["V_X = " + sf(v, 3) + " V", sf(i1, 3) + " A", sf(i2, 3).replace("-", "−") + " A", sf(i3, 3) + " A", "72 = 11V"]


@check("M9-5")
def _():
    ia, ib, D = solve2(10, -6, 12, 6, -8, 6)
    v, i1, i2, i3 = m9_solution()
    assert close(ia, i1) and close(ib, -i2) and close(ia - ib, i3)
    # loop equations as written on the page
    assert close(12 - 4 * ia - 6 * (ia - ib), 0) and close(-6 * (ib - ia) - 2 * ib - 6, 0)
    return [f"= {D}".replace("-", "−"), sf(ia, 3) + " A", sf(ib, 3) + " A", sf(ia - ib, 3) + " A"]


@check("M9-6")
def _():
    v, i1, i2, i3 = m9_solution()
    sup, absb = 12 * i1, 6 * -i2
    p1, p2, p3 = i1 * i1 * 4, i2 * i2 * 2, i3 * i3 * 6
    assert close(sup, absb + p1 + p2 + p3)
    return [sf(sup, 3) + " W", sf(absb, 3) + " W", sf(p1, 3) + " W", sf(p2, 3) + " W", sf(p3, 3) + " W"]


# ============================================================================ M10
@check("M10-1")
def _():
    return ["20 V", "9.12 V", "OL"]


# ============================================================================ hands-on
@check("LAB-1")
def _():
    rx = 1000 * 4.90 / 4.12
    return [f"{sf(rx, 3)} Ω", "1.19 kΩ", dp(4.12 + 4.90, 2) + " V",
            f"{sf(rx * 0.95, 3)} Ω", f"{sf(rx * 1.05, 3)} Ω", sf(4.12, 3) + " mA"]


@check("LAB-2")
def _():
    i = 2.40 / 220
    p = 5.98 * i
    p1, p2 = 2.40 ** 2 / 220, (5.98 - 2.40) ** 2 / 330
    assert abs(p - (p1 + p2)) / p < 0.004
    return [sf(i * 1000, 3) + " mA", sf(p * 1000, 3) + " mW", sf(p1 * 1000, 3) + " mW", sf(p2 * 1000, 3) + " mW",
            sf((p1 + p2) * 1000, 3) + " mW"]


@check("LAB-3")
def _():
    return [f"{(9.0 - 4.0) / 0.020:.0f} Ω", f"{5.0 / 220 * 1000:.0f} mA", f"{5.0 / 330 * 1000:.0f} mA",
            f"{7.0 / 330 * 1000:.0f} mA", f"{2 * 7.0 / 330 * 1000:.0f} mA"]


@check("LAB-4")
def _():
    lines = [(5, 3), (9, 3), (15, 3), (20, 3.25)]
    pw = ", ".join(f"{v * i:.0f} W" for v, i in lines)
    wh = 3.85 * 4.500
    return [pw, sf(wh, 3) + " Wh", sf(wh / 27 * 60, 3) + " min", f"{wh / (27 * 0.85) * 60:.0f} min",
            sf(wh / 10, 3) + " h", f"({wh / 10 * 60:.0f} min)", f"{3.7 * 10:.0f} Wh", sf(37 / 5, 2) + " Ah"]


@check("LAB-5")
def _():
    pins = G.PINOUTS["7400"][1]
    pin = {name: k + 1 for k, name in enumerate(pins)}
    # gate 1: A,B -> N ; gate 2: A,N -> P ; gate 3: B,N -> Q ; gate 4: P,Q -> Y
    assert (pin["1A"], pin["1B"], pin["1Y"]) == (1, 2, 3)
    assert (pin["2A"], pin["2B"], pin["2Y"]) == (4, 5, 6)
    assert (pin["3A"], pin["3B"], pin["3Y"]) == (9, 10, 8)
    assert (pin["4A"], pin["4B"], pin["4Y"]) == (12, 13, 11)
    assert pin["VCC"] == 14 and pin["GND"] == 7
    rows = []
    for a, b in product((0, 1), repeat=2):
        n = 1 - (a & b)
        p, q = 1 - (a & n), 1 - (b & n)
        y = 1 - (p & q)
        assert y == a ^ b
        rows.append(f"| {a} | {b} | {a ^ b} | {n} | {p} | {q} | {y} |")
    return rows + ["A → pins 1 & 4; B → pins 2 & 9", "pin 3 (N) → pins 5 & 10", "pin 6 (P) → pin 12",
                   "pin 8 (Q) → pin 13", "Y = pin 11"]


LAB5T = [("0", "constant 0"), ("A·B", "AND"), ("A·B′", ""), ("A", ""), ("A′·B", ""), ("B", ""), ("A ⊕ B", "XOR"),
         ("A + B", "OR"), ("(A + B)′", "NOR"), ("(A ⊕ B)′", "XNOR"), ("B′", ""), ("A + B′", ""), ("A′", ""),
         ("A′ + B", ""), ("(A·B)′", "NAND"), ("1", "constant 1")]


@check("LAB-5T")
def _():
    out, seen = [], set()
    for expr, _name in LAB5T:
        f = bexpr(expr)
        pat = "".join(str(f(dict(A=a, B=b))) for a, b in product((0, 1), repeat=2))
        seen.add(pat)
        out.append(f"| {pat} | {expr} |")
    assert len(seen) == 16
    return out


@check("LAB-6")
def _():
    i = 9.0 / 6000
    i_short = 9.0 / 4000
    return [sf(i * 1000, 2) + " mA", sf(i * 1000, 2) + " V", sf(i * 2000, 2) + " V", sf(i * 3000, 2) + " V",
            sf(i_short * 1000, 3) + " mA", f"V1 = {sf(i_short * 1000, 3)} V", f"V3 = {sf(i_short * 3000, 3)} V"]


@check("LAB-7")
def _():
    rows = [("up", "up"), ("up", "down"), ("down", "up"), ("down", "down")]
    out = []
    for a, b in rows:
        out.append(f"| {a} | {b} | {'ON' if a == b else 'OFF'} |")
    return out


@check("LAB-8")
def _():
    assert close(par(200, 100 + 50 + 50), 100)
    return [f"{par(50, 50):.0f} Ω", sf(par(100, 200), 3) + " Ω", f"{100 + par(50, 50):.0f} Ω", "400 Ω",
            sf(par(100, 200, 50, 50), 3) + " Ω", f"{100 + par(100, 100):.0f} Ω",
            f"{par(100, 300):.0f} Ω"]



@check("LAB-1b")
def _():
    vx = 5.00 - 1.62
    rx, wrong = 470 * vx / 1.62, 470 * 5.00 / 1.62
    return [sf(vx, 3) + " V", f"{rx:.0f} Ω", f"{wrong:.0f} Ω", f"{(wrong - rx) / rx * 100:.0f} %"]


@check("LAB-2b")
def _():
    p, wrong = 8.74 * 0.0236, 9 * 0.0236
    return [sf(p, 3) + " W", f"({p * 1000:.0f} mW)", f"{wrong * 1000:.0f} mW", f"{(wrong / p - 1) * 100:.0f} %"]


@check("LAB-3b")
def _():
    assert 2.0 + 3.2 > 5.0
    return [f"{(5.0 - 2.0) / 0.015:.0f} Ω", f"{(5.0 - 3.2) / 0.015:.0f} Ω", sf(2.0 + 3.2, 2) + " V"]


@check("LAB-4b")
def _():
    return [f"{60 / 65 * 60:.0f} min", sf(60 / 65, 3) + " h", sf(65 / 20, 3) + " A"]


@check("LAB-6b")
def _():
    return [f"{9.0 / par(1000, 1000) * 1000:.0f} mA", f"{9.0 / 1000 * 1000:.1f} mA"]


@check("LAB-8b")
def _():
    r = par(220, 470)
    assert abs(r - 150) / 150 < 0.01
    return ["220 ‖ 470 = 150 Ω", f"({r:.1f})", f"{100 + par(100, 100):.0f}"]


if __name__ == "__main__":
    bad = 0
    for cid, fn in CHECKS.items():
        try:
            out = fn()
            print(f"✔ {cid}: {out}")
        except AssertionError as e:
            bad += 1
            print(f"✘ {cid}: {e}")
    print(f"{len(CHECKS) - bad}/{len(CHECKS)} checks passed")
    sys.exit(1 if bad else 0)

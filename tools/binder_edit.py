"""Small editing helpers for binder/*.md (used for the v2 "calm + plain words" pass).

    plain(file, {page-title-prefix: text})  insert a ":::plain In plain words" box right after that page's marker
                                            (replaces an existing plain box, so it is safe to re-run)
    split(file, anchor, title, rule, terms) start a new page just before the line that starts with `anchor`;
                                            `terms` are index terms moved from the previous page's marker;
                                            wrap='cols2' if inside a container, header=[rows] if inside a table
"""
import re
import sys
from pathlib import Path

BINDER = Path(__file__).resolve().parent.parent / "binder"
MARK = re.compile(r"<!-- page: (.*?) -->")


def _fields(marker_body):
    parts = [p.strip() for p in marker_body.split(" | ")]
    return parts[0], dict(p.split(": ", 1) for p in parts[1:] if ": " in p)


def plain(fname, boxes, title="In plain words"):
    path = BINDER / fname
    s = path.read_text(encoding="utf-8")
    for prefix, text in boxes.items():
        hits = [m for m in MARK.finditer(s) if _fields(m.group(1))[0].startswith(prefix)]
        if len(hits) != 1:
            sys.exit(f"{fname}: page prefix {prefix!r} matched {len(hits)} pages")
        m = hits[0]
        rest = s[m.end():]
        old = re.match(r"\s*:::plain[^\n]*\n.*?\n:::\n", rest, re.S)
        if old:
            rest = rest[old.end():]
        s = s[:m.end()] + f"\n\n:::plain {title}\n{text.strip()}\n:::\n" + "\n" + rest.lstrip("\n")
    path.write_text(s, encoding="utf-8")


def split(fname, anchor, title, rule, terms=(), wrap=None, header=None):
    path = BINDER / fname
    s = path.read_text(encoding="utf-8")
    lines = s.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    if len(idx) != 1:
        sys.exit(f"{fname}: anchor {anchor!r} matched {len(idx)} lines")
    i = idx[0]
    j = max(k for k in range(i) if MARK.match(lines[k]))
    t0, f0 = _fields(MARK.match(lines[j]).group(1))
    old_terms = [t.strip() for t in f0.get("index", "").split(";") if t.strip()]
    missing = [t for t in terms if t not in old_terms]
    if missing:
        sys.exit(f"{fname}: terms not on page {t0!r}: {missing}")
    f0["index"] = "; ".join(t for t in old_terms if t not in terms)
    lines[j] = "<!-- page: " + " | ".join([t0] + [f"{k}: {v}" for k, v in f0.items()]) + " -->"
    new = f"<!-- page: {title} | rule: {rule}" + (f" | index: {'; '.join(terms)}" if terms else "") + " -->"
    ins = [new, ""]
    if wrap:  # the split falls inside a :::wrap container: close it and reopen it on the new page
        ins = [":::", ""] + ins + [f":::{wrap}"]
    if header:  # the split falls inside a table: repeat its header rows
        ins = ins + header
    lines[i:i] = ins
    path.write_text("\n".join(lines), encoding="utf-8")

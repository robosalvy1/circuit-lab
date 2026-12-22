#!/usr/bin/env python3
"""Validate question-bank files: format fields, unique IDs, and re-run every 'Check:' command.
Numeric answers: every number printed by the check must appear (to the sig figs shown) in the answer block.
Text answers: if the answer has a 'Verified output:' line, it must equal the check's stdout.
Usage: python3 -I tools/qb_validate.py question-bank/UNI.md ...
"""
import re, shlex, subprocess, sys

NUM = re.compile(r"-?\d+(?:\.\d+)?(?:e[+-]?\d+)?")

def sf_match(p, tok):
    digits = tok.lstrip("-").replace(".", "").lstrip("0")
    sf = max(1, len(digits.rstrip("0")) if "." not in tok else len(digits))
    sf = max(sf, 1)
    return float(f"{p:.{sf}g}") == float(tok) or abs(p - float(tok)) < 1e-9

def main(paths):
    bad = n = 0
    for path in paths:
        text = open(path).read()
        blocks = re.split(r"(?m)^### ", text)[1:]
        ids = []
        for b in blocks:
            qid = b.split("\n", 1)[0].strip(); ids.append(qid); n += 1
            for fld in ("module", "rule", "level", "difficulty", "type", "origin", "source", "verified", "points"):
                if not re.search(rf"(?m)^- {fld}: ", b):
                    print(qid, "missing", fld); bad += 1
            if "<details>" not in b or "</details>" not in b:
                print(qid, "no details"); bad += 1
            if "- verified: yes" not in b:
                continue
            m = re.search(r"Check: `(.*)`", b)
            if not m:
                print(qid, "no check"); bad += 1; continue
            r = subprocess.run(shlex.split(m.group(1)), capture_output=True, text=True, timeout=20)
            if r.returncode:
                print(qid, "check failed", r.stderr.strip()); bad += 1; continue
            out = r.stdout.strip()
            ans = b.split("<details>", 1)[1]
            v = re.search(r"Verified output: (.*)", ans)
            if v:
                if v.group(1).strip() != out:
                    print(qid, "MISMATCH", repr(v.group(1)), repr(out)); bad += 1
                continue
            bold = re.search(r"(?m)^\*\*(.*)\*\*$", ans).group(1)
            toks = NUM.findall(ans.replace(",", ""))
            pr = NUM.findall(out)
            if not pr:
                print(qid, "check printed no number:", out); bad += 1; continue
            for p in pr:
                if not any(sf_match(float(p), t) for t in toks):
                    print(qid, "printed", p, "not in answer"); bad += 1
            if not any(sf_match(float(p), t) for p in pr for t in NUM.findall(bold.replace(",", ""))):
                print(qid, "bold answer has no printed value", bold); bad += 1
        if len(ids) != len(set(ids)):
            print(path, "duplicate ids"); bad += 1
        print(path, len(ids), "questions")
    print("problems:", bad)
    return bad

if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)

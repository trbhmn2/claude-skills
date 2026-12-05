#!/usr/bin/env python3
"""Flag mock-paper sentences that are too close to sentences in the evidence.

Usage: novelty_check.py paper_body.tex evidence_txt/ [--threshold 0.75]

Compares each question sentence (solutions excluded by default; use
--include-solutions to check those too) against every evidence sentence,
after normalising LaTeX and whitespace. Prints any pair whose similarity
ratio is at or above the threshold, and exits 1 if anything is flagged.
Short generic sentences (< 8 words, e.g. "Show that") are ignored.
"""
import argparse, os, re, sys
from difflib import SequenceMatcher


def norm(s):
    s = s.lower()
    s = re.sub(r"\\(mathbf|bf|mathrm|left|right|displaystyle|frac|qquad|quad)", " ", s)
    s = re.sub(r"[\\{}$()\[\]#&_^,.;:]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def sentences(text):
    parts = re.split(r"(?<=[.?!])\s+|\n\s*\n", text)
    return [p for p in (norm(x) for x in parts) if len(p.split()) >= 8]


def strip_solutions(tex):
    out, i = [], 0
    key = "\\solution{"
    while True:
        j = tex.find(key, i)
        if j < 0:
            out.append(tex[i:]); break
        out.append(tex[i:j])
        depth, k = 1, j + len(key)
        while k < len(tex) and depth:
            depth += {"{": 1, "}": -1}.get(tex[k], 0)
            k += 1
        i = k
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paper")
    ap.add_argument("evidence_dir")
    ap.add_argument("--threshold", type=float, default=0.75)
    ap.add_argument("--include-solutions", action="store_true")
    a = ap.parse_args()
    paper = open(a.paper, encoding="utf-8").read()
    if not a.include_solutions:
        paper = strip_solutions(paper)
    ev = []
    for f in sorted(os.listdir(a.evidence_dir)):
        for s in sentences(open(os.path.join(a.evidence_dir, f), encoding="utf-8", errors="ignore").read()):
            ev.append((f, s))
    flagged = 0
    for s in sentences(paper):
        best = max(ev, key=lambda e: SequenceMatcher(None, s, e[1]).ratio(), default=None)
        if best is None:
            continue
        r = SequenceMatcher(None, s, best[1]).ratio()
        if r >= a.threshold:
            flagged += 1
            print(f"[{r:.2f}] {best[0]}\n  mock:     {s}\n  evidence: {best[1]}\n")
    print(f"{flagged} sentence(s) flagged at threshold {a.threshold}")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())

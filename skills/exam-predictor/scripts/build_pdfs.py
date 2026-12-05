#!/usr/bin/env python3
"""Build the questions-only and with-solutions PDFs from one body file.

Usage:
  build_pdfs.py paper_body.tex --course MT4112 --title "Numerical Analysis" \
      --mock 1 --duration "1 hour" [--total 30] --out out_dir

The total is read from the [N] part marks in the body unless --total is given.
Requires pdflatex (run twice per version).
"""
import argparse, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "exam_template.tex")


def part_marks(body):
    return [int(m) for m in re.findall(r"\\qpart\{(\d+)\}", body)]


def build(body, args, solutions, total):
    tex = open(TEMPLATE, encoding="utf-8").read()
    rep = {
        "%%SOLUTIONSWITCH%%": "\\solutionstrue" if solutions else "\\solutionsfalse",
        "%%COURSE%%": args.course, "%%TITLE%%": args.title, "%%MOCK%%": str(args.mock),
        "%%DURATION%%": args.duration, "%%TOTAL%%": str(total), "%%BODY%%": body,
    }
    for k, v in rep.items():
        tex = tex.replace(k, v)
    kind = "Solutions" if solutions else "Questions"
    name = f"{re.sub(r'[^A-Za-z0-9]+', '_', args.course)}_Mock_{args.mock}_{kind}"
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, name + ".tex"), "w", encoding="utf-8").write(tex)
        for _ in range(2):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"],
                               cwd=d, capture_output=True, text=True)
            if r.returncode:
                print(r.stdout[-3000:]); sys.exit(f"pdflatex failed for {kind}")
        log = open(os.path.join(d, name + ".log"), errors="ignore").read()
        over = len(re.findall(r"Overfull \\hbox \(([\d.]+)pt", log))
        os.makedirs(args.out, exist_ok=True)
        dst = os.path.join(args.out, name + ".pdf")
        shutil.copy(os.path.join(d, name + ".pdf"), dst)
    print(f"wrote {dst}" + (f"  ({over} overfull hbox warnings — check layout)" if over else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("body")
    ap.add_argument("--course", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--mock", default="1")
    ap.add_argument("--duration", default="—")
    ap.add_argument("--total", type=int)
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    body = open(a.body, encoding="utf-8").read()
    marks = part_marks(body)
    total = a.total or sum(marks)
    print(f"{len(marks)} parts, marks sum to {sum(marks)}")
    for sol in (False, True):
        build(body, a, sol, total)


if __name__ == "__main__":
    main()

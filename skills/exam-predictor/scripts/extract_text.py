#!/usr/bin/env python3
"""Extract plain text (keeping LaTeX maths) from exam evidence files.

Usage: extract_text.py <file-or-folder> [...] --out evidence_txt/

Handles .html/.htm (incl. Jupyter-Book exports), .pdf (needs pdftotext),
.ipynb, .md, .tex, .txt. Writes one .txt per input file.
"""
import argparse, json, os, re, subprocess, sys
from html.parser import HTMLParser

SKIP_TAGS = {"script", "style", "nav", "header", "footer", "aside"}
BLOCK_TAGS = {"p", "div", "h1", "h2", "h3", "h4", "h5", "li", "br", "tr", "pre", "section"}


class _Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip += 1
        if tag in BLOCK_TAGS:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS:
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def from_html(path):
    p = _Text()
    p.feed(open(path, encoding="utf-8", errors="ignore").read())
    return "".join(p.out)


def from_pdf(path):
    r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        return f"[could not extract text from {path}; it may be scanned or cloud-only — view pages as images]\n"
    return r.stdout


def from_ipynb(path):
    nb = json.load(open(path, encoding="utf-8"))
    return "\n\n".join("".join(c.get("source", "")) for c in nb.get("cells", []) if c.get("cell_type") == "markdown")


def extract(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in (".html", ".htm"):
        t = from_html(path)
    elif ext == ".pdf":
        t = from_pdf(path)
    elif ext == ".ipynb":
        t = from_ipynb(path)
    elif ext in (".md", ".tex", ".txt"):
        t = open(path, encoding="utf-8", errors="ignore").read()
    else:
        return None
    return re.sub(r"\n\s*\n+", "\n\n", t).strip() + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", default="evidence_txt")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    files = []
    for i in a.inputs:
        if os.path.isdir(i):
            for root, _, fs in os.walk(i):
                files += [os.path.join(root, f) for f in sorted(fs)]
        else:
            files.append(i)
    for f in files:
        t = extract(f)
        if t is None:
            continue
        name = re.sub(r"[^A-Za-z0-9._-]+", "_", os.path.splitext(os.path.basename(f))[0])[:80]
        open(os.path.join(a.out, name + ".txt"), "w").write(t)
        print(f"{len(t):>8}  {f}")


if __name__ == "__main__":
    sys.exit(main())

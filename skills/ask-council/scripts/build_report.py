#!/usr/bin/env python3
"""Build a self-contained HTML council report from a transcript JSON file.

Usage:
    python build_report.py transcript.json -o council-report.html

The schema is documented in references/report-format.md. Every field except
"question" is optional; sections with no data are omitted rather than rendered
empty, so a three-advisor quick run produces a valid shorter report.
"""

import argparse
import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path

VERDICT_SECTIONS = [
    ("answer", "The verdict"),
    ("converged", "Where the council converged"),
    ("split", "Where the council split"),
    ("missed", "What the council nearly missed"),
    ("first_step", "Do this first"),
]

STATUS_LABELS = {
    "confirmed": ("confirmed", "ok"),
    "falsified": ("did not survive checking", "bad"),
    "unresolved": ("could not be checked", "warn"),
}


def md(text):
    """Render the small subset of markdown that shows up in council output."""
    if not text:
        return ""
    text = str(text)

    blocks = []

    def stash_code(m):
        blocks.append(m.group(1))
        return f"\x00{len(blocks) - 1}\x00"

    text = re.sub(r"```[a-zA-Z0-9_+-]*\n(.*?)```", stash_code, text, flags=re.S)
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)

    out, in_list = [], False
    for line in text.split("\n"):
        stripped = line.strip()
        if re.match(r"^[-*+]\s+", stripped):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>" + re.sub(r"^[-*+]\s+", "", stripped) + "</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            if stripped:
                out.append("<p>" + stripped + "</p>")
    if in_list:
        out.append("</ul>")

    rendered = "\n".join(out)
    for i, block in enumerate(blocks):
        rendered = rendered.replace(
            f"\x00{i}\x00", "<pre><code>" + html.escape(block) + "</code></pre>"
        )
    return rendered


def esc(text):
    return html.escape(str(text)) if text else ""


def details(summary, body, open_by_default=False):
    attr = " open" if open_by_default else ""
    return (
        f"<details{attr}><summary>{summary}</summary>"
        f"<div class='details-body'>{body}</div></details>"
    )


def build(data):
    question = data.get("question", "(no question recorded)")
    subject = data.get("subject") or question
    mode = data.get("mode", "")
    depth = data.get("depth", "")
    ts = data.get("timestamp") or datetime.now().isoformat(timespec="minutes")
    advisors = data.get("advisors") or []
    reviews = data.get("reviews") or []
    verification = data.get("verification") or []
    verdict = data.get("verdict") or {}

    tags = " ".join(
        f"<span class='tag'>{esc(t)}</span>" for t in (mode, depth) if t
    )
    if advisors:
        tags += f"<span class='tag'>{len(advisors)} advisors</span>"

    parts = [
        "<header>",
        "<div class='eyebrow'>Council report</div>",
        f"<h1>{esc(subject)}</h1>",
        f"<div class='tags'>{tags}</div>",
        f"<blockquote class='question'>{md(question)}</blockquote>",
        "</header>",
    ]

    # Verdict first — this is what nearly everyone actually reads.
    if verdict:
        parts.append("<section class='verdict'>")
        for key, heading in VERDICT_SECTIONS:
            if verdict.get(key):
                cls = " lead" if key == "answer" else ""
                cls = " first-step" if key == "first_step" else cls
                parts.append(
                    f"<div class='vsec{cls}'><h2>{heading}</h2>{md(verdict[key])}</div>"
                )
        parts.append("</section>")

    # Verification next — a falsified claim changes how you read everything above.
    if verification:
        rows = []
        for v in verification:
            label, cls = STATUS_LABELS.get(
                str(v.get("status", "")).lower(), (v.get("status", "—"), "warn")
            )
            note = f"<div class='vnote'>{md(v.get('note'))}</div>" if v.get("note") else ""
            rows.append(
                f"<li class='{cls}'><span class='status'>{esc(label)}</span>"
                f"<div class='vclaim'>{md(v.get('claim'))}</div>{note}</li>"
            )
        parts.append(
            "<section class='block'><h2>Verification</h2>"
            f"<ul class='verif'>{''.join(rows)}</ul></section>"
        )

    if advisors:
        items = []
        for a in advisors:
            letter = f"<span class='letter'>{esc(a.get('letter'))}</span>" if a.get("letter") else ""
            lens = f"<div class='lens'>{esc(a.get('lens'))}</div>" if a.get("lens") else ""
            summary = f"{esc(a.get('name', 'Advisor'))}{letter}"
            items.append(
                "<div class='advisor'>"
                + details(summary, lens + md(a.get("response")))
                + "</div>"
            )
        parts.append(
            "<section class='block'><h2>The advisors</h2>"
            "<p class='hint'>Each answered independently, before seeing the others.</p>"
            + "".join(items)
            + "</section>"
        )

    if reviews:
        items = [
            details(esc(r.get("reviewer", "Reviewer")), md(r.get("response")))
            for r in reviews
        ]
        parts.append(
            "<section class='block'><h2>Peer review</h2>"
            "<p class='hint'>Each advisor critiqued the others' answers anonymised.</p>"
            + "".join(items)
            + "</section>"
        )

    if data.get("brief"):
        parts.append(
            "<section class='block'>"
            + details("The brief every advisor received", md(data["brief"]))
            + "</section>"
        )

    parts.append(f"<footer>Counciled {esc(ts)}</footer>")
    return TEMPLATE.replace("{{TITLE}}", esc(subject)[:120]).replace(
        "{{BODY}}", "\n".join(parts)
    )


TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Council — {{TITLE}}</title>
<style>
:root{
  --bg:#fbfbfa; --fg:#1c1b19; --muted:#6c6a66; --rule:#e3e1dd;
  --card:#fff; --accent:#8a5a2b; --ok:#2f6f4f; --bad:#9b2c2c; --warn:#8a6d1f;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --bg:#171614; --fg:#eceae6; --muted:#9b9890; --rule:#2e2c29;
  --card:#1f1e1b; --accent:#d4a373; --ok:#7fb89a; --bad:#e08a8a; --warn:#d6bd72;
}}
*{box-sizing:border-box}
body{margin:0;padding:48px 16px 96px;background:var(--bg);color:var(--fg);
  font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,system-ui,sans-serif;}
main{max-width:720px;margin:0 auto}
.eyebrow{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:600}
h1{font-size:30px;line-height:1.2;margin:.3em 0 .5em;letter-spacing:-.02em}
h2{font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);
  font-weight:600;margin:0 0 .6em}
.tags{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px}
.tag{font-size:12px;padding:3px 10px;border:1px solid var(--rule);border-radius:99px;color:var(--muted)}
.question{margin:0 0 40px;padding:14px 18px;border-left:3px solid var(--accent);
  background:var(--card);border-radius:0 6px 6px 0;color:var(--muted)}
.question p{margin:0}
.verdict{background:var(--card);border:1px solid var(--rule);border-radius:10px;
  padding:28px;margin-bottom:32px}
.vsec+.vsec{margin-top:26px;padding-top:26px;border-top:1px solid var(--rule)}
.vsec.lead h2{color:var(--accent)}
.vsec.lead>p:first-of-type{font-size:18px}
.first-step{background:var(--bg);margin:26px -12px -8px;padding:18px 12px 4px;border-radius:8px}
.block{margin-bottom:32px}
.hint{color:var(--muted);font-size:14px;margin:-4px 0 14px}
details{border:1px solid var(--rule);border-radius:8px;margin-bottom:8px;background:var(--card)}
summary{cursor:pointer;padding:12px 16px;font-weight:600;list-style:none;display:flex;
  align-items:center;gap:10px}
summary::-webkit-details-marker{display:none}
summary::before{content:"›";color:var(--muted);transition:transform .15s;display:inline-block}
details[open] summary::before{transform:rotate(90deg)}
.details-body{padding:0 16px 14px;border-top:1px solid var(--rule);padding-top:14px}
.letter{margin-left:auto;font-size:11px;color:var(--muted);border:1px solid var(--rule);
  border-radius:4px;padding:1px 7px;font-weight:500}
.lens{color:var(--muted);font-size:14px;font-style:italic;margin-bottom:10px}
.verif{list-style:none;padding:0;margin:0}
.verif li{padding:12px 16px;border:1px solid var(--rule);border-radius:8px;
  margin-bottom:8px;background:var(--card)}
.status{font-size:11px;text-transform:uppercase;letter-spacing:.08em;font-weight:700}
.verif .ok .status{color:var(--ok)} .verif .bad .status{color:var(--bad)}
.verif .warn .status{color:var(--warn)}
.verif .bad{border-left:3px solid var(--bad)}
.vclaim p{margin:.3em 0} .vnote{color:var(--muted);font-size:14px}
.vnote p{margin:.2em 0}
code{background:var(--bg);border:1px solid var(--rule);border-radius:4px;
  padding:1px 5px;font-size:.88em}
pre{background:var(--bg);border:1px solid var(--rule);border-radius:8px;
  padding:14px;overflow-x:auto}
pre code{border:0;padding:0;background:none}
footer{color:var(--muted);font-size:13px;text-align:center;border-top:1px solid var(--rule);
  padding-top:20px;margin-top:48px}
</style></head><body><main>
{{BODY}}
</main></body></html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("transcript", help="path to the transcript JSON")
    ap.add_argument("-o", "--output", help="output HTML path")
    args = ap.parse_args()

    src = Path(args.transcript)
    try:
        data = json.loads(src.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"No such transcript: {src}")
    except json.JSONDecodeError as e:
        sys.exit(f"Transcript is not valid JSON ({e}). See references/report-format.md.")

    out = Path(args.output) if args.output else src.with_suffix(".html")
    out.write_text(build(data), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()

# Transcript JSON format

`scripts/build_report.py` turns a transcript JSON file into a self-contained HTML
report. Write the JSON, run the script, open the HTML. Building the page by hand
each session wastes effort and makes every report look slightly different.

```bash
python scripts/build_report.py transcript.json -o council-report-20261005-1430.html
```

## Schema

Every field except `question` is optional — the script omits sections it has no
data for, so a quick-mode run with three advisors and no peer review produces a
valid, shorter report.

```json
{
  "question": "The user's original question, verbatim",
  "brief": "The framed brief every advisor received",
  "mode": "review",
  "depth": "standard",
  "timestamp": "2026-10-05T14:30:00",
  "subject": "Short label for what was counciled, e.g. 'auth-service repo safety'",

  "advisors": [
    {
      "name": "The Verifier",
      "lens": "One line on what this seat was asked to care about",
      "letter": "C",
      "response": "Their full response, markdown allowed"
    }
  ],

  "reviews": [
    {
      "reviewer": "The Verifier",
      "response": "Their peer review, markdown allowed"
    }
  ],

  "verification": [
    {
      "claim": "git filter-repo rewrites history in place without a force-push",
      "status": "falsified",
      "note": "What was actually checked and what was found"
    }
  ],

  "verdict": {
    "answer": "The lead section — mode-dependent",
    "converged": "...",
    "split": "...",
    "missed": "...",
    "first_step": "..."
  }
}
```

### Notes on the fields

- **`letter`** is the anonymisation label the advisor was given during peer review.
  Including it lets a reader map "Response B" in a review back to who said it,
  which is the whole value of keeping the transcript.
- **`verification.status`** should be one of `confirmed`, `falsified`, or
  `unresolved`. The script colours these differently, and `falsified` entries are
  worth being visually loud — an advisor claim that did not survive checking is
  usually the most useful thing on the page.
- **`verdict`** keys map to the five sections in Step 6 of the skill. Any key you
  omit is skipped. In quick mode, `answer`, `split` (as "the one real risk") and
  `first_step` are often the only three worth filling.
- Advisor responses and verdict sections accept light markdown — `**bold**`,
  `` `code` ``, bullet lists and fenced code blocks render. Anything more exotic
  comes out as plain text, which is fine.

## What the report looks like

The verdict is at the top and expanded, because that is what nearly everyone
reads. Verification results sit directly beneath it, since a falsified claim
changes how you read everything else. Individual advisor responses and the peer
reviews are collapsed by default — available when someone wants to see the
reasoning, out of the way when they don't.

Styling is deliberately plain: system fonts, generous whitespace, a light left
border to separate advisors. It should read as a briefing document rather than a
dashboard. It respects the reader's dark mode preference.

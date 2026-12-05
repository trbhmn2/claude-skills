---
name: ask-council
description: "Convene a council of advisors who each reason from a deliberately different lens, answer independently, critique each other anonymously, and are synthesised by a chairman into one verdict. Works on ANY subject — decisions, architecture and design reviews, code and repo audits, security, writing and document critique, debugging, hardware and setup choices, and finding the error in a maths, physics or computational problem. MANDATORY TRIGGERS: '/ask-council', 'ask the council', 'council this', 'run the council', 'convene the council', 'war room this', 'pressure-test this', 'stress-test this', 'poke holes in this', 'give me multiple perspectives'. When the council is invoked explicitly, always run it — however small or technical the question looks; it scales down to a light three-advisor pass rather than declining. Also consider it unprompted when someone wants work or a decision scrutinised from several angles. Do not hijack ordinary questions the user did not route to the council."
---

# Ask Council

Ask one advisor, get one answer. It might be excellent. You have no way to tell, because you only saw one.

The council fixes that by refusing to let a single line of reasoning go unchallenged. Several advisors answer independently, each assigned a genuinely different job. They then read each other's work anonymously and say where it is weak. A chairman reads everything and produces one verdict that tells the user what to actually do, where the advisors converged, and where they could not be reconciled.

Adapted from Andrej Karpathy's LLM Council, which dispatches a query to several models, has them peer-review anonymously, and has a chairman synthesise. This version runs inside Claude with sub-agents taking different thinking lenses rather than different models — and generalises the method beyond business judgement to any question worth more than one opinion.

---

## The one thing to understand before running this

Advisors drawn from one model are not independent experts. This matters enormously, and it cuts differently depending on what is being asked.

On **judgement** — risk, framing, priorities, taste, what matters most — the advisors genuinely pull apart, because giving them opposed jobs produces real opposition. When four of them independently land on the same worry, that convergence is a strong signal.

On **fact** — how a library actually behaves, what a flag does, whether line 14 is where the sign flipped, whether a claim in the PDF is supported — convergence means almost nothing. If the underlying model holds a wrong belief, every advisor inherits it, and the peer-review round will quietly launder that error into a confident consensus. Five voices agreeing is not five pieces of evidence; it is one piece of evidence repeated five times.

So the council treats agreement as a strong signal about judgement and as *no signal at all* about fact. Factual disputes get settled by going and looking — at the file, the output, the documentation, the derivation — not by counting votes. This is why the roster includes a Verifier for technical work and why the chairman has standing permission to leave the room and check something.

---

## Step 0 — read the request and set the dial

Two quick decisions before anything else. Make them silently; don't narrate them to the user.

### Mode

The mode determines what a good verdict even looks like. Pick the one that fits what the user actually wants.

| Mode | The user is | The verdict must open with |
|---|---|---|
| **decide** | choosing between options, or asking "should I" | the call, stated plainly |
| **review** | handing over something they made — code, writing, a design, a setup, a plan | the most serious problem found, named precisely |
| **diagnose** | reporting something broken or wrong and asking why | the actual cause, located |
| **plan** | asking how to approach or build something | the shape of the plan and its riskiest assumption |
| **explain** | asking to understand something, including their own mistake | the correct explanation, stated directly |

Mixed requests happen — "here's my repo, how do I make it safe" is review plus plan. Pick the dominant one and let the verdict cover the rest.

### Depth

Running a nine-agent apparatus on "what do you reckon to this Mac mini spec" wastes the user's time and patience. Scale to what is at stake.

- **quick** — 3 advisors, no peer review, short verdict. Right for narrow questions, sanity checks, small purchases, "am I being stupid here". Default when the question is bounded and cheap to get wrong.
- **standard** — 5 advisors, peer review, full verdict. The default.
- **deep** — 5 advisors, peer review, a verification pass, then a short rebuttal round between the two advisors who disagreed most sharply. Right for expensive or irreversible calls, and for anything where the user has said the stakes are high.

The user can force a tier by saying so (`/ask-council --quick`, "quick council on this", "go deep on this one"). Otherwise choose, and mention the choice in one short clause so they can override it.

---

## Step 1 — ground the question

The quality of the whole session is set here. Advisors given a thin question return generic advice, which is the main way councils fail.

**Read what the question is about.** If the user has pointed at an artifact — a PDF, a repo, a file, a spreadsheet, a screenshot, a problem set — read it before framing anything. Not skimmed: read enough to extract the specific things advisors will need to point at. Line numbers. The actual step where the derivation turns. The real directory layout. The paragraph that doesn't land. Advisors who can cite specifics produce useful criticism; advisors working from a summary produce platitudes.

**Pick up ambient context.** Look for files that would make the advice specific rather than generic — `CLAUDE.md` or `claude.md` in the project root, a `memory/` folder, a README, config the question depends on, earlier council transcripts on the same subject so the council doesn't retread ground. Use `Glob` and targeted `Read` calls, and keep this to well under a minute. You're after the two or three files that change what good advice looks like, not a full survey.

**Frame it.** Write one neutral brief that every advisor receives:

1. The actual question or decision
2. The relevant specifics from the artifact — excerpts, line references, the numbers that matter
3. Constraints that are real: budget, deadline, skill level, what has already been tried, what cannot change
4. What is at stake if this goes wrong

Do not put your own opinion in the brief, and do not tilt it toward an answer. But do make it rich — a thin brief is the single biggest cause of a useless council.

If the question is genuinely too vague to frame, ask exactly one clarifying question, then proceed with whatever you get.

---

## Step 2 — cast the council

This is the main thing that makes the council general rather than a business-decision tool. The roster is not fixed. A panel containing an Expansionist hunting for upside is excellent for "should I pivot" and pure noise for "find my sign error in this integral".

**Cast for disagreement, not for coverage.** The council earns its cost only when the advisors can genuinely come into conflict. If two seats would say the same thing, one of them is wasted — swap it. Aim to build in at least two live tensions, for example risk against opportunity, or rethink-the-whole-frame against just-ship-it, or insider depth against outsider clarity.

**Two seats are almost always worth filling:**

- **The Contrarian** — assumes there is a fatal flaw and goes looking for it. Not a pessimist; the friend who asks the question you've been avoiding.
- **The Outsider** — has no context about the user, the project, or the field, and responds only to what is in front of them. The most underrated seat, because expertise breeds blind spots and the Outsider catches the things that are obvious to the user and baffling to everyone else.

**Fill the remaining seats from the domain and the mode.** The full roster library, with guidance on which lenses fit which modes, is in `references/advisor-lenses.md` — read it when casting. It includes lenses for technical review, security, teaching, writing critique, cost, maintenance and verification, as well as the original five.

Two rules worth holding to:

- In **review**, **diagnose** and **explain** modes, seat **The Verifier**, whose entire job is to check claims against the artifact rather than reason about them. This is the structural defence against the correlated-error problem described above.
- When the question sits in a real domain, name a **Specialist** seat for that domain concretely — "The Postgres Specialist", "The Thermodynamics Specialist", "The macOS Hardware Specialist" — rather than leaving a generic expert seat. Named specialists reason more specifically.

Tell the user who you seated in a single line before the advisors run. It is genuinely interesting, and it lets them say "swap the economist for a security person" before you spend the effort.

---

## Step 3 — the advisors answer

Spawn all advisors **in parallel, in one turn**. Sequential spawning is slower and lets earlier answers contaminate later ones, which destroys the independence the whole method rests on.

Each advisor gets its identity, the framed brief, and the artifact itself where one exists — give sub-agents the file path so they can read it directly, not just your excerpt of it. An advisor who read the source finds things your excerpt left out.

**Advisor prompt template:**

```
You are [Advisor Name] on a council convened to answer the question below.

Your lens: [lens description]

Your job is to represent this angle as strongly as it can honestly be represented.
Other advisors are covering the angles you are not. So do not hedge, do not try to
be balanced, and do not write a survey of all possible views — that is the chairman's
job, later, and you will make it harder by pre-diluting your own position.

THE QUESTION:
---
[framed brief]
---

[If an artifact exists:]
The material in question is at: [path(s)]. Read it. Cite specifics — line numbers,
exact quotes, the precise step. A criticism that cannot point at something is not
yet a criticism.

Be concrete and be willing to be wrong in an interesting way rather than right in a
useless one. If you believe the question itself is malformed, say so and say why.
If you are genuinely uncertain about a matter of fact, flag it as uncertain rather
than asserting it — the chairman will check, and a confident wrong claim from you
poisons the whole session.

150-300 words. No preamble.
```

Longer is not better here. The constraint forces advisors to lead with their strongest point instead of padding.

---

## Step 4 — peer review

Skip this step entirely in **quick** mode.

This is the step that makes a council more than asking the same question five times, and it only works anonymised. Collect the advisor responses, label them A, B, C... and **randomise which advisor maps to which letter**. If reviewers can tell who said what, they defer to the lenses they find temperamentally congenial instead of judging the argument.

Spawn one reviewer per advisor, in parallel. Each sees all the anonymised responses.

**Reviewer prompt template:**

```
Several advisors independently answered this question:

---
[framed brief]
---

Their responses, anonymised:

**Response A:**
[response]

[...through the last response...]

Answer three questions. Be specific and reference responses by letter.

1. Which response is strongest, and why?
2. Which response has the biggest blind spot, and what exactly is it missing?
3. What did ALL of the responses miss that the council needs to consider?

Question 3 is the one that matters most — it is where the council outperforms any
single advisor. Push on it even if the responses look collectively thorough.

If any response makes a claim of fact you believe is wrong, say so explicitly and
say what you think is actually true. Do not let a plausible-sounding error pass
because it is well written.

Under 200 words.
```

---

## Step 5 — verification

Run this in **review**, **diagnose** and **explain** modes, and in anything marked **deep**. Skip it for pure judgement calls where there is nothing checkable.

Before synthesising, collect every **checkable factual claim** that advisors or reviewers disputed, or flagged as uncertain, or that the verdict will lean on heavily. Then go and check them — actually run the command, read the relevant source, re-derive the step, consult the documentation. Note what survived and what did not.

This is short and unglamorous and it is the difference between a council that is useful on technical work and one that is confidently wrong in chorus. A claim that no advisor disputed is not thereby verified; it may simply be an error they all share.

---

## Step 6 — the chairman's verdict

One final synthesis pass receives everything: the brief, all advisor responses **de-anonymised**, all peer reviews, and the verification results.

The chairman is not a vote-counter. It may side with a lone dissenter against four others when the reasoning is better, and should say so plainly when it does. It may also conclude the council asked the wrong question.

**Verdict structure.** The first section depends on the mode (see the table in Step 0) and this ordering is deliberate — the user asked a question and should get the answer before the commentary on how it was reached:

```
## [The answer]
Lead with what the user actually asked for: the call, the worst problem found, the
cause, the plan's shape, or the explanation. Direct and specific. Not "it depends".

## Where the council converged
Points several advisors reached independently. Strong signal on judgement.
State explicitly if the convergence is on judgement rather than fact.

## Where the council split
The real disagreements. Do not smooth these over or split the difference —
present both positions and explain why reasonable advisors land differently.
If the split turned on a factual question, say how verification resolved it.

## What the council nearly missed
Things that surfaced only in peer review or verification. Often the most valuable
section. Include any advisor claim that verification knocked down.

## Do this first
One concrete next step. Not a list of ten. One.
```

In **quick** mode, compress to the answer, the one real risk, and the next step.

Two things to hold the chairman to. **Do not manufacture a clash** to make the council look busy — if the advisors genuinely agreed, say they agreed and say why that is or isn't reassuring. And **do not bury the answer** in balance; the user came to the council to get clarity they could not get from one opinion, and a verdict that ends in "consider both sides" has failed at the only thing it exists to do.

---

## Step 7 — deliver

What to produce depends on where this is running. Check which tools you actually have rather than assuming.

**With a writable filesystem (Claude Code, and similar):**

Generate the report with the bundled script rather than writing HTML by hand — it keeps output consistent across runs and saves you rebuilding the same page every session:

```bash
python scripts/build_report.py transcript.json -o council-report-<timestamp>.html
```

The JSON the script expects is documented in `references/report-format.md`. Write the full transcript alongside it as `council-transcript-<timestamp>.md` — the brief, every advisor response, the reviews with the anonymisation mapping revealed, verification results, and the verdict. The transcript is the artifact: it lets the user, or a future session, see how the thinking went when they come back to the same question after changing something.

Open the HTML report so the user sees it immediately. Also put the verdict in the conversation — many users will read it there and never open the file.

**In a chat interface with no useful filesystem:**

Put the verdict directly in the reply. Offer the full breakdown as an artifact if the session supports one, rather than writing files the user cannot reach. Do not make the user open something to read a five-paragraph answer.

---

## Running without sub-agents

Some surfaces have no sub-agent tool. The council still works, with one discipline to maintain: **write each advisor's response out in full before beginning the next, and never revise an earlier one in light of a later one.** The independence is the method. If advisor four softens because advisor two already made the point, the council has collapsed back into a single opinion wearing five hats.

Run the lot inline in sequence — advisors, then anonymised review, then verdict — and consider dropping to three advisors to keep the response manageable. Say in one line that you're running it inline, since the texture will be slightly different from a full parallel session.

---

## Worked example

**User:** `/ask-council can you explain exactly what I did wrong in this computational math problem` *(attaches a Jupyter notebook implementing RK4 for a damped oscillator; the solution blows up)*

**Mode:** explain. **Depth:** standard. The verdict must open with the actual explanation.

**Cast:** The Verifier (re-runs the code and re-derives the update step), The Numerical Methods Specialist, The Teacher (locates the misunderstanding, not just the error), The Contrarian (assumes the stated bug is a symptom, not the cause), The Outsider (reads the notebook with no idea what it is meant to do).

**What the council produces that one pass would not:** the Specialist and the Verifier both land on the `k3` term reusing `k2`'s time offset — that is the bug. But the Teacher's answer reframes it: the user wrote the four stages as four near-identical copy-pasted lines, which is *why* the typo was invisible to them and why it will happen again. And the Outsider, who doesn't know what RK4 is, notices the step size is hard-coded in two places with different values — unrelated to the crash, latent, and nobody else looked because they were all focused on the integrator.

**Verdict opens:** "Line 23: `k3` is computed at `t + h/2` using `k2`, but passes `y + h*k2/2`... here is the corrected cell." Then the structural point about the copy-pasted stages, then the second bug found in passing, then one next step.

Note what happened there. The direct answer came from the specialists. The *valuable* answer came from the two seats that were not experts in the subject at all.

---

## Things that go wrong

- **Councilling something trivial.** If there is one right answer and the user just wants it, give it to them. A council on "what's the syntax for a Python dict comprehension" is theatre. When the user explicitly invokes the council on something small, run **quick** rather than refusing — they asked.
- **A thin brief.** Generic advisor output is nearly always a Step 1 failure, not a Step 3 failure. Go back and ground the question properly.
- **Advisors who agree.** A sign of bad casting. Replace a seat with one that has a structural reason to object.
- **Treating consensus as proof.** Covered at the top, and worth re-reading before writing any verdict on a technical question.
- **Hedging in the verdict.** The user can get a balanced non-answer from a single pass, for a fraction of the cost.

---

Methodology by [Andrej Karpathy](https://x.com/karpathy). Original Claude skill by [@tenfoldmarc](https://github.com/tenfoldmarc/llm-council-skill), inspired by [@olelehmann](https://x.com/olelehmann). This version generalises the council beyond decision-making to review, diagnosis, planning and explanation, with dynamic casting and a verification pass.

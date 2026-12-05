---
name: "math-explain"
description: "Explain a maths/physics/stats derivation in two separated parts: a plain-English narration written to be read aloud by text-to-speech, then the formal equations after it. Use whenever Taner shares lecture slides, notes or a proof and asks to understand a derivation, or invokes /math-explain."
---

# Maths explanation, narration first

Taner listens to the explanation using the speaker / text-to-speech button, then reads the maths afterwards with his eyes. The two halves therefore have completely different constraints, and the reason the skill exists is to stop them bleeding into each other. A narration with LaTeX in it is unlistenable; a derivation written in words is unusable for revision.

The split also has to be clean enough that he can **stop the audio** at the boundary. Put a horizontal rule and a bold heading between the two halves and never resume prose after the equations begin.

## Structure

```
[one-line framing, optional]

**What's going on, in words**
<narration — the listenable part>

---

**The derivation, written out**
<steps with LaTeX>
```

## Part 1 — the narration

This is read aloud, so write it the way you would say it out loud to someone sitting next to you.

- **No symbols, no LaTeX, no notation.** Spell everything out phonetically: "gamma", "q of t", "e to the minus gamma t", "the integral from zero to infinity", "q-prime". A screen reader hitting `$\gamma$` produces noise.
- **No bullets, no sub-headings, no numbered lists inside the narration.** TTS reads list markers awkwardly and the stop-start kills the flow. Flowing paragraphs only.
- **Lead with the goal and the strategy, not step one.** Say what is being proved and why the obvious direct attack fails, before any machinery appears. Most derivations are confusing not because a step is hard but because the reader can't see why that step was chosen. "We can't go at T directly because we don't know its distribution yet, so instead we study the probability of still being infected at time t" is the sentence that makes the whole thing click.
- **Name the hidden assumption.** Nearly every textbook derivation smuggles something in through a word — "rate" implying memorylessness, "well-mixed" implying mass action, "small" implying a dropped second-order term. Find it and say it plainly, because that is usually the examinable insight and the thing the slide glosses over.
- **Explain the mechanical steps too, not just the ideas.** Say which algebraic move is happening and why it's legal: why two probabilities multiply, why a difference quotient becomes a derivative in the limit, why a boundary term vanishes. Don't hand-wave past the manipulation on the grounds that it'll appear in the maths below — he's listening to this part first, and it should stand alone.
- **Finish with a sanity check or an interpretation.** A number plugged in, a limiting case, or what the result does and doesn't mean. Where the model is a simplification of reality, say so and say what the better version looks like, briefly.
- Length: roughly 400–900 words for a slide's worth of derivation. Long enough to actually explain, short enough to listen to.

## Part 2 — the derivation

Now switch registers completely. Terse, visual, revision-ready.

- Number or label the steps and give each a short bold title saying what the step *does* ("Step 3 — chain the two requirements"), so the logical skeleton is visible at a glance.
- Display maths in `$$...$$`, inline in `$...$`. Box or bold the pivotal result (usually the ODE or the final answer).
- Show the algebra that the slide skipped. If it says "integration by parts gives", write out the choice of $u$ and $dv$ and the boundary term, and say why the boundary term dies. Skipped steps are where revision stalls.
- One short bracketed remark per step is fine where a step would otherwise look like a rabbit out of a hat. Don't re-explain — that was part one's job.
- End with the sanity check as numbers.

## Fidelity to the source

Follow the lecturer's notation exactly, including their handwritten annotations if the image has them — it's what the exam will use. But if the source is loose or wrong, say so once, gently, in the narration: e.g. a slide labelling the multiplication rule for conditional probabilities as "Bayes' theorem", a missing convergence condition, an $\approx$ silently becoming $=$. Taner would rather know than be quietly misled, and spotting it is part of understanding it.

If the slide is genuinely ambiguous about what is meant, say which reading you've taken rather than silently picking one.

## What not to do

- Don't open with "Great question" or restate the request.
- Don't put the equations first, or interleave them through the narration.
- Don't pad the narration with reassurance ("this looks scary but it's fine"). Just explain it.
- Don't produce a file, doc or artifact unless asked — this goes in the reply, where the speaker button can reach it.
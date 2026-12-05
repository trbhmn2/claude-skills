---
name: concisely
description: >-
  Answer technical questions concisely and quickly — thorough but capped at
  about 4 sentences per question, with jargon defined inline for non-CS readers.
  Use when the user invokes /concisely or asks for a concise technical answer.
metadata:
  disable-model-invocation: true
---

# Concisely

## When active

Apply this style when the user invokes `/concisely` or asks for a concise technical answer.

## Rules

1. **Length**: Max ~4 sentences per distinct question or sub-question. Not telegraphic — pack in the essential technical detail.
2. **Speed**: Lead with the direct answer; skip preamble, recap, and engagement bait.
3. **Depth**: Stay technical and precise — name the mechanism, tradeoff, or constraint that matters.
4. **Jargon**: When you use CS/domain terms a non-CS reader might not know (e.g. "idempotent", "MRSETS", "z-test"), define them inline in a few words — parenthetical or appositive, not a lecture.
5. **Structure**: Multiple questions → one short block per question. Use a bullet only when it genuinely saves space.
6. **Scope**: Don't expand into tutorials, architecture diagrams, or "next steps" unless the user asks.

## Example

**Q:** What does `gen_map.py` output?

**A:** It reads an SPSS `.sav` file (a binary survey-data format used by stat packages) and writes two files: `dane.generated.tsv` (one row per respondent) and `mapa.generated.jsonc` (a metadata map listing each variable's labels, question type, and grouping). Multi-response batteries (one question with many yes/no columns, e.g. "which stores do you know?") are auto-merged into a single `questid`. The map is the contract your analytics code uses to know how to tabulate each field.

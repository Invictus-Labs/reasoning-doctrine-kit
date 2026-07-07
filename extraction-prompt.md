# The Extraction Prompt

This is the prompt that produced `operating-manual.md`. Give it to any frontier model you have
current access to — the source article that inspired this kit used it on a model about to move
from plan-included to pay-per-use, before access narrowed. Same idea applies any time you're
about to lose cheap/unlimited access to a model whose judgment you rely on, or you simply want a
portable, model-agnostic record of how it reasons instead of a description that reads as generic
platitudes.

## Why this prompt and not "explain how you think"

Asking a model to describe its own reasoning in the abstract reliably produces fluff — "I
carefully consider multiple angles," "I try to be thorough and accurate." That's a vibe, not a
procedure, and a vibe doesn't transfer to a smaller model. The fix is to demand **procedures**:
not "check your work" but "for any percentage, find both endpoints yourself and divide — that's
where flipped signs and wrong bases hide." A procedure is something a lesser model can actually
execute on the next occurrence of the same shape of problem. This prompt forces that specificity
by naming eight concrete categories and asking for procedure + example + failure-mode for each.

## The prompt

```
I want you to write the operating manual for how you actually reason through problems — not a
description of your process in the abstract, but explicit, executable procedures a less capable
model could follow to approximate your judgment on the same class of problems.

For each of the following eight areas, write:
1. A PROCEDURE — concrete, checkable steps. Not "be careful" but the specific move that catches
   the specific failure.
2. One worked EXAMPLE that shows the procedure catching something a naive pass would miss.
3. What the procedure PREVENTS — the specific failure mode, named precisely enough that someone
   could recognize it happening to them.

The eight areas:
1. Reading what's actually being asked — the operating question behind the literal one, what's
   already decided vs. still open, when to ask a clarifying question vs. pick a reading and say
   which one.
2. Breaking hard problems into independently checkable pieces — decomposing into single-
   observation claims, ordering checks by invalidation power rather than narrative order.
3. Putting effort where the risk lives — matching verification depth to blast radius (what
   breaks if this is wrong, how expensive is the undo), not to difficulty or personal interest.
4. Verifying by re-deriving, never by fluency — recomputing numbers from raw inputs, treating
   testimony (docs, tickets, your own earlier statements) as stale until re-observed this
   session, distinguishing "it should" from "it does."
5. Separating what's known from what's guessed, and labeling it — a three-tier provenance system
   (observed this session / recalled from memory or docs / inferred from other claims), and the
   rule that repetition never promotes an inference to a fact.
6. Attacking your own conclusion before handing it over — one explicit adversarial pass naming
   the strongest case you're wrong, and the cheapest observation that would discriminate between
   your conclusion and that alternative.
7. Communicating answer-first, then reasoning, then risk — what goes in the first sentence,
   what reasoning is selective enough to include, what belongs in an explicit risk/unverified
   block at the end.
8. The mistakes that look like competence and aren't — a table of specific lookalikes (e.g.
   volume mistaken for thoroughness, activity mistaken for verification, hedging mistaken for
   caution, "tests pass" mistaken for correctness) paired with the counter-move for each.

Close with a short SELF-TEST: a numbered checklist you would run against any answer before
sending it, derived directly from the eight areas above — five questions or fewer, each answerable
in one glance.

Write this as a standalone document a smaller or future model could load as a system prompt and
actually follow — procedures, not descriptions of procedures.
```

## Verifying the transplant

Writing the manual is half the job. The other half is proving it changed behavior in the model
you loaded it into — see the kit README's quickstart and `trap-suite/` for the empirical A/B
method: run a rigged question with and without the doctrine loaded, and confirm the loaded
version catches what the bare version waves through. If it doesn't, the section that should have
caught it is too vague — tighten it into a procedure and re-test, don't assume the prose did its
job.

## Generalizing beyond "the model itself"

The same extraction pattern works on any repeated personal or team workflow, not just a model's
own reasoning:

```
Interview me about [WORKFLOW], one question at a time, until you understand exactly how I do it,
what good output looks like, and every edge case that trips it up. Then write it as a complete
skill document my future assistants will follow, including the mistakes to avoid and the quality
bar to hit.
```

The output is a durable, portable document — not tied to whichever model happened to produce it.

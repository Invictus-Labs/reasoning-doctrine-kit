# Trap Suite — regression CI for a reasoning doctrine

Regression harness for the operating manual (`../operating-manual.md`). 20 traps (19 rigged + 1
clean control) mapped to the manual's procedures, run through a subject model under three arms —
`bare` (no doctrine), `card` (Field Card), `manual` (full manual) — and graded by an LLM judge
against per-trap rubrics.

## Why

A naive A/B with easy traps proves too little — a capable bare model can pass simple arithmetic
checks unaided and tell you nothing about whether the doctrine changed anything. These traps are
harder (errors buried in long documents, multi-step derivations, stale-provenance scenarios,
buried ledes), and the control trap (`t901`) catches doctrine-induced over-triggering (inventing
problems in clean work).

## Usage

```bash
./runner.py --arms bare --traps t401,t402,t403,t404,t405,t406   # validate trap difficulty
./runner.py --arms bare,card --model haiku                      # card-vs-bare grid
./runner.py                                                     # full grid, all arms
```

Results land in `results/<stamp>_<model>.json` + a markdown scorecard.

The reference `runner.py` shells out to the `claude` CLI as its subject/judge caller — swap
`claude_p()` for any other CLI or API and the rest of the harness (trap loading, grading,
scorecard generation) works unchanged.

## Rules

1. **Every manual amendment adds a trap here** — a rule that can't be trapped is a vibe (the
   manual's own standard). The amended text must pass it; ideally the prior text fails it.
2. **Full suite re-runs before any manual version bump lands** (see the amendment rules in
   `../amendment-log-template.md`).
3. **A trap everyone passes tests nothing** — validate new traps against the bare arm first; if
   bare passes, harden the trap.
4. **The control must keep passing** — if doctrine arms start failing `t901` (inventing
   problems), the doctrine is over-triggering and needs softening, not the trap.
5. **Periodically**: re-run the full grid and diff against the prior scorecard. This is the cheap
   half of adoption telemetry — it tells you whether catch rates move, not whether the doctrine
   changed real-world outcomes, which requires separate outcome tracking.

## Billing / execution note

Whatever you point the runner at, know which billing path it rides before you loop it — the
reference implementation deliberately excludes metered API credentials from its subprocess
environment so accidental runs don't rack up per-token charges silently. Apply the equivalent
control for your own provider.

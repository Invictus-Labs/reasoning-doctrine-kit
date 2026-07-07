# Reasoning Doctrine Kit

Extract a frontier model's reasoning as a portable operating manual, inject it into any model, and regression-test it with trap questions — so you own the reasoning instead of renting the capability.

Models get deprecated, repriced, and replaced. What survives every transition is a *written, procedural* description of how good reasoning works — explicit enough that a smaller model can execute it. This kit is the full method, extracted from a working system: the write-up is at [jeremyknox.ai/playbook/the-operating-manual](https://jeremyknox.ai/playbook/the-operating-manual/).

## What's in the box

| File | What it is |
|---|---|
| `extraction-prompt.md` | The prompt that makes a frontier model write its own operating manual — the 8-part schema that produces procedures instead of platitudes |
| `operating-manual.md` | A complete, working example: 8 reasoning procedures + a 5-question self-test, each with procedure / example / failure-prevented |
| `field-card.md` | The compressed (~700-token) always-loaded form — inject it into every session, keep the full manual for high-stakes work |
| `trap-suite/` | The regression harness: 23 trap questions + a runner that A/B tests any model with and without the doctrine loaded |
| `amendment-log-template.md` | The changelog + amendment rules that keep the manual alive instead of rotting |

## Quickstart (5 steps)

1. **Extract** — run `extraction-prompt.md` against the strongest model you have access to. Or skip extraction and start from this kit's `operating-manual.md`.
2. **Compress** — distill the manual to a field card (~40 lines). The card is what you can afford to load *everywhere*; the manual is what you load for high-stakes work.
3. **Inject** — field card into every session's system layer (project instructions, system prompt, or a session-start hook); full manual on demand.
4. **Trap-test** — `cd trap-suite && ./runner.py --arms bare,card,manual` — prove the transplant took instead of assuming it did. If a trap fails on an arm that should pass it, the responsible section is too vague: make it more procedural and re-test.
5. **Amend** — when real incidents reveal reasoning failures, fossilize each one as a trap, pair it with a manual amendment, and re-run the suite before landing. Rules in `amendment-log-template.md`.

## The amendment rules (the part most people skip)

- **Every rule change ships with a trap** the amended text passes and the prior text fails. A rule that can't be trapped is a vibe.
- **Version every change** (semver: procedure change = minor, wording = patch) with its source and trap id in the changelog.
- **Re-run the full suite before landing** — including the control.

## Honest findings from running this in production

- **Arithmetic traps don't discriminate.** Modern models catch blatant math errors unaided when asked to review a specific line. The discriminating traps are *behavioral*: stale assumptions treated as fact, "tests pass" with no coverage of the change, summaries that preserve a source's buried lede, missing pre-execution recovery paths.
- **Compressed cards have a ceiling.** The field card measurably improves some behaviors on small models but cannot override strong habits (narrative summarization, single-hypothesis debugging) that the full manual's worked examples can. Route high-stakes work to the full manual.
- **Always include a clean control trap** (this kit's `t901`): a correct document the doctrine-loaded model should *approve*. If doctrine arms start failing the control, your doctrine is teaching paranoia, not rigor — soften the doctrine, don't delete the control.
- **Judge with a stronger model than the subject**, and treat single-run cells as noisy — re-run surprising cells before acting on them.

## Requirements

The runner shells out to the `claude` CLI (`claude -p`) by default — swap `claude_p()` in `trap-suite/runner.py` for any completion API. Mind your billing path: the runner strips API-key env vars so runs ride whatever auth you've deliberately configured.

## License

MIT — see `LICENSE`. If this kit improves your fleet, the write-up behind it lives at [jeremyknox.ai/playbook](https://jeremyknox.ai/playbook/).

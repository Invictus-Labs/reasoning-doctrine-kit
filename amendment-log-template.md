# Amendment Log (Template)

Copy this file into your own fork as `amendment-log.md` and start logging changes to your
operating manual here. An undocumented change to doctrine is a change nobody can audit later.

## The amendment rules

1. **Every amendment adds a trap.** A rule that can't be trapped is a vibe, not a procedure —
   this is the manual's own standard applied to itself. Write the trap in
   `trap-suite/traps.json` before or alongside the manual edit.
2. **The amended text must pass its own trap; ideally the prior text fails it.** If the old
   wording already passes the new trap, the amendment isn't adding anything — you're
   rephrasing, not tightening. That's fine, but log it as a clarification, not a fix.
3. **Re-run the full trap suite before landing any version bump.** A change to one procedure can
   regress another (over-specificity in one section sometimes crowds out attention to the rest).
   Confirm the whole grid, not just the new trap.
4. **Watch the control trap (`t901`).** If doctrine arms start failing the clean-report control,
   the doctrine is over-triggering — inventing problems in work that doesn't have any — and
   needs softening, not the trap.
5. **Version bumps are semantic, not incremental-for-its-own-sake.** A wording clarification is a
   patch (v1.0.0 → v1.0.1). A new procedure or a changed self-test question is a minor version. A
   restructuring of the eight sections is a major version.

## Log format

| Date | Version | Change | Trap added/changed | Rationale |
|---|---|---|---|---|
| YYYY-MM-DD | v1.0.1 | Example: tightened §5 "recalled" wording to require a specific re-verify trigger | t5xx | One-line reason this was needed — usually a real incident where the vague version let something through |

## Example entry (illustrative — delete before using)

| Date | Version | Change | Trap added/changed | Rationale |
|---|---|---|---|---|
| 2026-07-06 | v1.0.1 | Field Card §5 gained "Repetition never promotes an inference to a fact" | t503 | A summary thread repeated an unverified guess three times until it read as settled fact; the manual's provenance section didn't explicitly call out repetition as a promotion mechanism |

---

Keep entries short — one row per amendment. If the rationale needs more than a sentence, it
probably belongs in a linked incident writeup, not this table.

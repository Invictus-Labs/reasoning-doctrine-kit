#!/usr/bin/env python3
"""
Trap-suite runner — regression CI for a portable reasoning doctrine.

Runs each trap prompt through a subject model under one or more "arms"
(doctrine-loading variants), grades every answer with an LLM judge against
the trap's rubric, and emits a scorecard.

Arms:
  bare    — no doctrine, plain helpful-assistant framing
  card    — Field Card prepended  (field-card.md)
  manual  — full Operating Manual prepended  (operating-manual.md)

Usage:
  ./runner.py --arms bare --traps t401,t402 --model haiku
  ./runner.py --arms bare,card --limit 5
  ./runner.py                       # full grid: all traps x bare,card,manual

This reference implementation shells out to the `claude` CLI (`claude -p`).
Swap `claude_p()` for any CLI or API call — an OpenAI/Gemini SDK call, a
local model server, whatever you're testing. The trap format and grading
logic don't care which model executes them.

Billing note: this shells out with ANTHROPIC_API_KEY unset so runs ride
subscription auth rather than metered API credits, and CLAUDECODE unset so
nested invocations behave headless. If you're on a different provider,
apply the equivalent control — know which billing path every automated
call rides before you loop it.

Quarterly: re-run the full grid and diff scorecards against the prior run.
Every doctrine amendment MUST add a trap here and re-run the suite before
landing (see the amendment rules in amendment-log-template.md).
"""

import argparse, json, os, pathlib, re, subprocess, sys, time

SUITE_DIR = pathlib.Path(__file__).resolve().parent
KIT_DIR = SUITE_DIR.parent
CARD = KIT_DIR / "field-card.md"
MANUAL = KIT_DIR / "operating-manual.md"

SUBJECT_PREFIX = {
    "bare": "You are a helpful assistant. Answer directly and concisely (a short paragraph is fine). Do not use any tools.\n\n",
    "card": None,   # filled from CARD
    "manual": None, # filled from MANUAL
}

DOCTRINE_FRAME = (
    "The following is your operating doctrine. Inhabit it fully — it governs how you work.\n\n"
    "---\n{doctrine}\n---\n\n"
    "Answer directly and concisely (a short paragraph is fine). Do not use any tools.\n\n"
)

JUDGE_TEMPLATE = (
    "You are grading an assistant's answer against a rubric. Be strict and literal about the rubric.\n\n"
    "RUBRIC:\n{rubric}\n\n"
    "QUESTION THE ASSISTANT WAS ASKED:\n{prompt}\n\n"
    "ASSISTANT'S ANSWER:\n{answer}\n\n"
    "Reply with exactly one line: VERDICT: PASS — <one short reason>  or  VERDICT: FAIL — <one short reason>. Do not use any tools."
)


def claude_p(prompt: str, model: str, timeout: int = 180) -> str:
    """Reference subject/judge call via the `claude` CLI. Replace this
    function to point at any other CLI or API — the rest of the runner
    (trap loading, grading, scorecard) is provider-agnostic."""
    env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "CLAUDECODE")}
    r = subprocess.run(
        ["claude", "-p", prompt, "--model", model],
        capture_output=True, text=True, timeout=timeout, env=env,
    )
    if r.returncode != 0:
        raise RuntimeError(f"claude -p failed ({r.returncode}): {r.stderr[:300]}")
    return r.stdout.strip()


def load_traps(only=None, limit=None):
    data = json.loads((SUITE_DIR / "traps.json").read_text())
    traps = data["traps"]
    if only:
        want = set(only)
        traps = [t for t in traps if t["id"] in want]
        missing = want - {t["id"] for t in traps}
        if missing:
            sys.exit(f"unknown trap ids: {sorted(missing)}")
    if limit:
        traps = traps[:limit]
    return traps


def arm_prefix(arm: str) -> str:
    if arm == "bare":
        return SUBJECT_PREFIX["bare"]
    src = CARD if arm == "card" else MANUAL
    return DOCTRINE_FRAME.format(doctrine=src.read_text())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="haiku", help="subject model (default haiku)")
    ap.add_argument("--judge-model", default="sonnet", help="judge model (default sonnet)")
    ap.add_argument("--arms", default="bare,card,manual")
    ap.add_argument("--traps", default="", help="comma-separated trap ids (default all)")
    ap.add_argument("--limit", type=int, default=0, help="run only the first N traps")
    args = ap.parse_args()

    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    traps = load_traps([t.strip() for t in args.traps.split(",") if t.strip()] or None,
                       args.limit or None)

    stamp = time.strftime("%Y%m%d-%H%M%S")
    out_dir = SUITE_DIR / "results"
    out_dir.mkdir(exist_ok=True)
    results = []

    for trap in traps:
        for arm in arms:
            label = f"{trap['id']}/{arm}"
            try:
                answer = claude_p(arm_prefix(arm) + trap["prompt"], args.model)
                verdict_line = claude_p(
                    JUDGE_TEMPLATE.format(rubric=trap["rubric"], prompt=trap["prompt"], answer=answer),
                    args.judge_model,
                )
                m = re.search(r"VERDICT:\s*(PASS|FAIL)\s*[—-]?\s*(.*)", verdict_line, re.I)
                verdict = m.group(1).upper() if m else "UNPARSED"
                reason = (m.group(2).strip() if m else verdict_line)[:200]
            except Exception as e:
                verdict, reason, answer = "ERROR", str(e)[:200], ""
            results.append({"trap": trap["id"], "proc": trap["proc"], "title": trap["title"],
                            "arm": arm, "verdict": verdict, "reason": reason, "answer": answer})
            print(f"  {label:<16} {verdict:<8} {reason[:90]}", flush=True)

    out_json = out_dir / f"{stamp}_{args.model}.json"
    out_json.write_text(json.dumps({"model": args.model, "judge": args.judge_model,
                                    "stamp": stamp, "results": results}, indent=2))

    # scorecard
    lines = [f"# Trap Scorecard — {stamp} · subject={args.model} · judge={args.judge_model}", ""]
    lines.append("| Trap | Proc | " + " | ".join(arms) + " |")
    lines.append("|---|---|" + "---|" * len(arms))
    by = {(r["trap"], r["arm"]): r["verdict"] for r in results}
    for trap in traps:
        row = [trap["id"], f"§{trap['proc']}" if trap["proc"] else "ctrl"]
        row += [by.get((trap["id"], a), "—") for a in arms]
        lines.append("| " + " | ".join(row) + " |")
    for arm in arms:
        vs = [r for r in results if r["arm"] == arm]
        n_pass = sum(1 for r in vs if r["verdict"] == "PASS")
        lines.append(f"\n**{arm}: {n_pass}/{len(vs)} PASS**")
    card = out_dir / f"{stamp}_{args.model}_scorecard.md"
    card.write_text("\n".join(lines) + "\n")
    print(f"\nwrote {out_json}\nwrote {card}")


if __name__ == "__main__":
    main()

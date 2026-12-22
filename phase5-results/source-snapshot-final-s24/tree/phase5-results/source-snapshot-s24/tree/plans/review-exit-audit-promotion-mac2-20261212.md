# Review — .cao-tasks/20261212-phase4/exit-audit-promotion-mac2.md

**Verdict: CHANGES_REQUESTED** (Mac promotion evidence is correct; one stale reason must be fixed)

## Verified correct (independently re-checked)

- **(d) PARTIAL → PASS**: both mac2 manifests `verify_manifest.py` exit 0, `7 OK/0 FAIL`,
  native `results/{short,long}/…` paths, no `RELOCATION.md`. Confirmed.
- **§7 #3 PARTIAL → PASS**: same two manifest runs + `shasum -c SHA256SUMS` exit 0.
- **§7 #4 PASS**: all 10 timing JSONs `schema=postfix-timing-v1`, `valid:true`, `exit_code:1`,
  `attempt:1`. Confirmed.
- **§7 #5 PASS**: filename ↔ host/workload/round match for all 10. Confirmed (`fn_host`,
  `fn_wl`, round all True).
- **(g) PASS**: recomputed `speedup_median` + `speedup_per_round` via `run_repeats` helpers
  match recorded `postfix-parity-mac.json` bitwise — short median `0.9751053389721112`, long
  `0.9682738323980042`, both `per_round` lists identical. Confirmed.

## Required fix — §B item (f) reason is STALE

The (f) section carries ("exact, carried from audit") two blocker claims that are now **false**
at current HEAD (`8c9b885`, == `origin/phase4-repeats`):

1. "`ad91c42` exists only locally — `phase4-repeats` has no upstream push / no authorized
   `git push` yet" — **FALSE**: `git branch -r --contains ad91c42` → `origin/phase4-repeats`;
   `git merge-base --is-ancestor ad91c42 origin/phase4-repeats` → true. The push is done.
2. "the A37 runner fresh review is still `CHANGES_REQUESTED` (raw-mode `aexec` …)" — **FALSE**:
   `plans/review-phase4-a37-runner-r2-20261212.md` verdict is **APPROVED** (B1–B4 PASS).

The PENDING verdict itself is still correct (`phase4-results/a37/` does not exist), but the
reason should read: the a37 cell has simply **not been run yet** — the push and runner-review
prerequisites are already satisfied. Carrying the audit's stale wording (the same staleness
flagged in the phase4-exit-audit review) propagates the error into this promotion record.

## Minor

- Header states "HEAD `489f517`", but HEAD has since advanced to `8c9b885` (the mac2 run pin,
  also now `origin/phase4-repeats`). Refresh the header snapshot when fixing §B.

## Bottom line

Five Mac-cell promotions are accurate and well-evidenced. Fix the stale (f) blocker wording
(push done, R2 APPROVED) so the PENDING reason reflects current state, then this is APPROVED.

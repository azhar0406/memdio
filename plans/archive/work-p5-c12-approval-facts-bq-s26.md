# P5-C12-APPROVAL-FACTS-BQ-S26 — C12 latest review verdicts + canonical evidence state, live

**Capture cutoff: 2026-12-17 18:35:50Z** (identity re-measured 18:34:36Z; seventh byte-identical read today).
Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no loop re-run.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Canonical evidence state (18:34:36Z)

`phase5-results/c12-rust-verification-loop.txt` = **6,875 B, 107 L, SHA-256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**, final line `# C12-VERDICT=PASS`,
0 FAIL markers, tracked, `git status --porcelain` empty, mtime 07:46:33Z. Raw backing re-read:
`c12-raw-final-s24-fix2/results.tsv` = `fmt=0 clippy=0 test=0 machete=0 deny=0 maturin=0 pytest=0` — **all seven
exit 0**. Superseded predecessor preserved (23,812 B / `d32760b8…`). The in-file scope line still says what it
said: local Debian 12 run, **not CI evidence (criterion 13)**.

## 2. Latest C12-scoped review verdicts (first-marker rule)

40 `review-*c12*` files at cutoff — **15 APPROVED / 25 CHANGES_REQUESTED**, 0 BLOCKED. The verdict chain has
converged to APPROVED over the last two hours: 17:01:48 **AP** canonical-check · 17:21:49 **AP** latest-facts ·
17:37:10 **AP** claims · 17:51:10 CR fix2-review-check · 17:55:30 **AP** evidence-sha · 17:56:33 **AP** loop-count ·
**18:08:43 APPROVED `review-work-p5-c12-evidence-sha-check-s26.md` (2,509 B) — newest C12 verdict, and nothing
C12-scoped has landed since (census 18:34:10→18:35:50 empty)**. The CRs that sit inside the chain (rawlog-facts
lineage at 17:07:18, fix2-review-check at 17:51:10) target specific *reports*, not the canonical record — and the
rawlog reports' own criterion-level stance is honest ("local PASS … not criterion-level approval", self-marked
BLOCKED at criterion level).

## 3. Canonical-evidence state: three documentary defects, none evidential

1. `INDEX.md:22` row 12 still reads "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** … fmt PASS, test PASS
   (115 tests)". Against the live canonical this row is wrong in **both** directions: the file records **all seven
   methods exit 0 + PASS**, and the parenthetical test count needs checking against the file (the raw `test.log`
   summary, not the INDEX's number, is authoritative — see caveat). This is the 4th–5th stale-INDEX symptom
   (`:11`, `:22`, `:25`, `:26`-vs-`:50`).
2. `source-snapshot-final-s24/manifest.json`: correct `size 6875` / `sha256 743c2444…` / `mode 0644`, but
   `"origin": "untracked"` — tracked at HEAD.
3. `work-p5-c12-latest-state-s26.md:128–130` still mislabels the 10,917 B / `656002ca…` snapshot copy as
   "pre-toolchain" (real one: 23,812 B / `d32760b8…`).

## 4. Verdict

**At 18:35:50Z C12 is in its strongest observed state: canonical evidence byte-stable through seven reads, raw
7×exit-0 intact, verdict PASS, and a newest-word APPROVED (18:08:43Z) — tally 15 AP / 25 CR.** Residual work is
purely bookkeeping: refresh `INDEX:22` (including its "(115 tests)" aside — the loop file carries its own tally;
the INDEX must copy the recorded one, not a remembered one), fix the two manifest `origin` fields, relabel the
10,917 B copy. Standing caveat unchanged: the PASS is a recorded local verdict — criterion 13 remains the open gate
(0 successful parity runs on the branch at last live check).

# Review — P6 C4 execution checklist, fix 2 (s24)

**Verdict: APPROVED.** The fix closes all eight items from
`review-phase6-c4-execution-checklist-s24.md`, and every claim I re-checked reproduces — the
addendum hash, the link-gate capture, the P7 scope, the Step 0 re-grep, and all three validator
self-test scenarios.

## RC1 — stale link-gate baseline: closed

- The fix's §4 capture (`2028 / 890 / 531 / 0 / 359`, exit 2, 08:24:06Z) is a fresh run; my
  re-run minutes later gives `2045 / 890 / 531 / 0 / 359` — links, OK, WARN and FAIL identical,
  only the scanned-file count drifted (+17 new plans files). The fix's numbers were honest at
  capture time.
- "FAIL=86" is now explicitly labelled prep-era, and the replacement gate rule (run the exact
  command at report time, record stdout + exit + UTC, never claim green, never quote the 86) is
  coherent with the delivery-gate bullet.

## RC2 — P7 scope: closed

- P7a is prep P7 verbatim (`"copies remain" not in plan`, whole file); P7b adds an addendum-scoped
  diagnostic so a future failure is attributed. §3.2's rationale is correct: the motivating clause
  sits in `stale-claims-recheck.md:86` (verified), and a whole-file check catches reintroduction
  anywhere in the phase plan. Live `grep -n 'copies remain' plans/phase-plan.md` → rc 1, as stated.

## RC3 — pre-execution re-grep: closed

- Step 0 is prep §8's five commands with literal forms, expected values, a live capture column and
  an explicit drift-response rule (re-locate by text, update the map, re-run; 0.4 failure stops on
  P1/P2). All five reproduce live: 0.1 → L55 only; 0.2 → {55, 63, 75, 86}; 0.3 → L76
  `### 4. D5 Deletion Status — ACTIVE`; 0.4 → four `False`; 0.5 → recorded, not required empty
  (the fix's 422-entry capture is historical; the rule handles the noise honestly).

## RC4–RC8 — minor items: all closed

- §2.4 carries prep §6.2's two C4-scoped entries (item 5 D4 verify, item 12 E5 path).
- P4 restores prep P4's full token list + date regex; P3 is the READY-count predicate only and P5
  carries the per-fragment frozen checks — matching prep §3 exactly.
- The header now cites `phase6-c4-prep-s23.md` as the prep and demotes the fix record to background.
- The gate-item-5 / link-gate split is noted under §1 item 5.

## Addendum block hash (verified)

Extracted the Step 1 fence from the fix, prep §1.3 and addendum-draft §2: all three are
**14 lines / 1,360 B / sha256 `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`**,
byte-identical (diffed clean). The §2.1 table is accurate.

## Validator self-test (all three scenarios reproduce)

- **Live tree, change not applied:** `RESULT: FAIL`, exit 1 — exactly 15 failures (P4 ×11, P6 ×1,
  P8 ×3) and 12 passes, matching the fix's "P4 ×11, P6, P8 ×3".
- **Approved disposition applied** (`/tmp/opencode/c4fix2/sim-plan.md`): **27 PASS lines,
  `RESULT: PASS`, exit 0** — reproduced.
- **Drift (fifth D5 line added):** `FAIL P5 exactly four D5-bearing historical lines got=5`,
  exit 1 — reproduced.

## Minor notes (non-blocking)

1. Step 0.5's historical capture (422 entries) cannot be re-verified now (the worktree is much
   cleaner); the "not required empty" rule makes this acceptable, but the capture column would be
   more durable if it quoted the *rule* rather than a number that drifts.
2. §4's live-capture row will itself drift by execution time — the fix acknowledges this in prose
   ("it will differ again at execution time"), which is the right disposition.

*Read-only review; block hashes, greps, the checker, and the validator (three scenarios) re-run
once each.*

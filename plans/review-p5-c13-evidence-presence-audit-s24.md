# Review — P5 criterion 13 evidence-presence audit (developer 70b17552), s24

**Verdict: APPROVED.** The audit's central claim — both required c13 evidence files absent —
reproduces under all nine recorded checks, and every run fact I re-checked against the immutable
API responses agrees. Two minor defects (one in the audit, one in its input) do not change the
verdict.

## The presence verdict verifies (all 9 rows)

- **A:** `ls -l phase5-results/c13-parity-ci-run.json phase5-results/ci/` → exit 2, both
  "No such file or directory" — reproduced.
- **B/C:** `find` for the two names and for any `ci/` directory → empty — reproduced.
- **D/E:** `git ls-files` grep → rc 1; `git log --all --name-only` → no commits on any ref —
  reproduced (never committed).
- **F:** `git grep -l` → references only, no run data — the claim's substance holds.
- **G/H/I:** final snapshot, stable snapshot, and `phase5-results/` → no `c13*` and no `ci/` —
  reproduced.

## The run facts verify from the immutable responses

- Parity `49016910869` @ `8a16bade…` = **failure**, 16/16 jobs failed, unique failing step
  "Golden vector check" ✓; CI `49016910833` = failure, 3/3 at "Ruff" ✓; Rust `49016911088` =
  success, 12 jobs / 0 failed ✓ — all read from the saved `*_runs.json`/`*_jobs.json`.
- The status-fix's §4 metadata table checks out: 5/5 spot-checked sha256 values match the
  `/tmp/opencode/p5c13fix` responses; `responses.tsv` has exactly 9 HTTP-200 rows; the rate-limit
  numbers (60/60/0 → 60/53/7, reset 2026-12-17T08:48:56Z) reproduce from the JSON.
- The `capture.sh` in `/tmp` matches the script in §3 (comment/formatting differences only).
- "Remote tip 8a16bade, `protected: false`, no remote branch contains local `64fae9b`" was true at
  capture: `8a16bade` is an ancestor of `64fae9b`, and `origin/phase5-parity` only moved forward
  to `b413cdf` at 08:38:45Z — after the 08:11Z audit.

## Citations verify

- `phase5-results/INDEX.md:23` row-13 quote is verbatim; L50 "Entirely missing (5): … c13 …" and
  L54 "CI-ONLY: c13" verified.
- `phase5-ci-evidence-plan.md:36,66,87` (capture definition, artifact, "evidence, not a green
  checkmark") ✓; `scripts/phase5_verify.sh:13,60` consumes `$EVID/c13-parity-ci-run.json` ✓;
  `phase6-release-checklist.md:77` lists it ✓.
- The audit honestly marks the run facts "not re-fetched here" and notes the 04:38Z status file
  had identical identifiers — verified.
- The `memdio decode` CRC failure (`0x375844d0 vs 0xd564683e`) reproduces exactly.

## Defects (minor)

1. **§2 row F's reference list is incomplete:** it names three files ("only references"), but
   `phase5-results/INDEX.md` also carries both strings (row 13, L23) — and ≥4 non-snapshot files
   did even at capture time (40 today). The word "only" overstates.
2. **Input-only:** the status-fix §1.5 cites "D-011 (`decisions.md` L19)" but D-011 is at L87
   (L19 is empty). The audit does not repeat the line number, so nothing to fix here — flagged
   for the status-fix's next touch.

*Read-only review: nine presence checks re-run, `/tmp` JSON re-queried, hashes spot-checked,
greps; no source/plan edits, no network, no git mutations.*

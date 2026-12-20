# P5-C7 Status Claims Verify (s26)

**Task:** Verify the claims in `plans/work-p5-c7-status-live-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (no pytest re-run). Only this report written.
**Capture:** 2026-12-17T14:10:28Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. Primary artifact and metrics (§1)

`phase5-results/c7-optout-leg-s24.txt`, live:

| Claim | Live | Match |
|---|---|:---:|
| 1,256 B, sha256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | 1,256 B, same hash; tracked, `git status --porcelain` empty | YES |
| Command at L1 | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | YES |
| 16 passed (`16 passed in 14.72s`, 16 dots, no skips) | L13 sixteen dots `[100%]`, L14 `16 passed in 14.72s` | YES |
| Exit code 0 | `Exit Code: 0` | YES |
| HEAD `64fae9b`, UTC 2026-12-17T06:51:07Z | `UTC: Thu Dec 17 06:51:07 UTC 2026`, `HEAD: 64fae9b` | YES |

## 2. Carry-forward rationale (§2)

- `git merge-base --is-ancestor 64fae9b HEAD` → yes; `git rev-list --count 64fae9b..HEAD` → **30** (claimed 30). ✓
- `git diff --name-status 64fae9b HEAD` for the five named sources → all five `M`: `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs`, `tests/_parity_native.py`, `tests/test_codec_determinism.py`. ✓
- `dfdef82` (2026-12-17T08:28:07Z) on `tests/test_codec_determinism.py` removes exactly one line, `-import hashlib` (1 deletion). ✓
- `ls phase5-results/*c7*` → only `c7-optout-leg-s24.txt`; no criterion-7 rerun artifact. ✓
- `plans/work-p5-exit-table-s26.md:231` `### G8 — no HEAD re-execution for C4, C7, C8 (and C12)`, `:235` names C7 re-read without rerun. ✓ `plans/work-p5-evidence-tree-s25.md:15,39,46,55` list C7 as PENDING rerun. ✓

## 3. Mapping, requirement, review (§3)

- `plans/phase5-ci-evidence-plan.md:30` contains "this is exactly the `USE_RUST=0` half of the matrix". ✓
- `plans/phase5-exit-criteria.md:11` states the exact command (without `-m` before pytest) and "exits 0. Local-only." ✓
- `plans/review-p5-c7-mapping-verify-s23.md:3-4`: "APPROVED for the narrow collection, selector, naming, and provenance verification. This is not approval of Phase 5 criterion 7 as satisfied…" ✓
- `plans/work-p5-exit-table-s26.md:73` "PASS (local)" with the narrow-review caveat; `:96` "APPROVED (narrow)". ✓

## 4. Cited corroboration files (§4)

`plans/review-work-p5-c7-status-s25.md`, `plans/work-p5-c7-status-verify-s26.md`, `plans/work-p5-c7-status-s25.md`: all exist. (Not independently verified: the memdio note decode failure mentioned there, which is incidental.)

## 5. Verdict

**Approved.** Every checkable claim in `work-p5-c7-status-live-s26.md` reproduces exactly live at HEAD `e1b9066`; no defect found. The C7 status remains "PASS (local)" on the s24 artifact with no rerun at current HEAD and no criterion-level approval.

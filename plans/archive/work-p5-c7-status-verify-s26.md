# P5-C7 Status Verify (s26)

**Objective:** Verify the claims in `plans/work-p5-c7-status-s25.md` against live files.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T12:5xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`).

## 1. Claim-by-claim check

| # | s25 claim | Live result | Verdict |
|---|---|---|---|
| 1 | Primary artifact is `phase5-results/c7-optout-leg-s24.txt` | Exists, tracked, 1,256 B, 16 lines, SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | CONFIRMED |
| 2 | Command: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | Line 1 of the evidence file is exactly this command (verbatim) | CONFIRMED |
| 3 | 16 tests passed | Line 14: `16 passed in 14.72s` (16 dots, no skips) | CONFIRMED |
| 4 | Exit code 0 | Line 16: `Exit Code: 0` | CONFIRMED |
| 5 | Verified at HEAD `64fae9b` | Line 5: `HEAD: 64fae9b`; `64fae9b` exists and is an ancestor of HEAD `e1b9066` | CONFIRMED |
| 6 | Pure-Python fallback (no Rust extension) is what was exercised | `MEMDIO_USE_RUST=0` is in the recorded command | CONFIRMED |
| 7 | Both test files cited | `tests/test_codec_parity_matrix.py` (22,337 B) and `tests/test_codec_determinism.py` (7,668 B) both exist | CONFIRMED |

`plans/phase5-exit-criteria.md:11` (SHA-256 `3f72eb3b…df`): criterion 7 is "Opt-out/fallback leg preserves parity… exits 0. Local-only." The recorded command and result match that proof requirement.

## 2. Defects

1. **"Verified at HEAD `64fae9b`" is stale relative to current HEAD, and the two codec test files changed after that evidence run.** HEAD is `e1b9066`; `tests/test_codec_determinism.py` was modified in `dfdef82` (removed an unused `import hashlib`, one line, no behavioral change) after `64fae9b`. The s25 verdict does not state that this is a read-only re-read of old evidence with **no rerun** at current HEAD. `plans/work-p5-exit-table-s26.md:73,235` already records this as gap G8 (C7: "evidence re-read; no rerun"). The s25 conclusion should carry the same qualification; otherwise it reads as fresh verification.
2. **The only review is narrow and predates the evidence.** `plans/review-p5-c7-mapping-verify-s23.md:3` is "APPROVED for the narrow collection, selector, naming, and provenance verification. This is not approval of Phase 5 criterion 7 as satisfied." It was written before the s24 evidence file existed. The s25 "Review Summary" implies the evidence is reviewed, which overstates it.

## 3. Verdict

The factual claims (artifact, command, pass count, exit code, source HEAD) are accurate. The PASS conclusion needs defects 1–2 qualified: the evidence is a re-read, not a rerun at HEAD `e1b9066`, and no review has approved criterion 7 itself.

# Phase 5 evidence index (criteria 1-16)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` · **Mode:** read-only inventory; this file is the only file created.
**Naming source:** `plans/phase5-ci-evidence-plan.md` (S1 table, S3 naming summary). **Criteria source:** `plans/phase5-exit-criteria.md`.
**Presence check:** `ls phase5-results/` and `git status --short phase5-results` on 2026-12-17. `git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md` committed; c9/c10/c11/c12/c14/c15 are untracked.

Status: **PRESENT** = file on disk with proper evidence header · **MISSING** = no file with the expected name · **PARTIAL** = file exists but not yet plan-complete · **UNVERIFIABLE** = needs CI access this host lacks (`gh` not installed) · **STALE** = old raw output not to be used · **PENDING** = needs rerun after source fixes land · **CI-ONLY** = only producible by CI runners · **MACOS-ONLY** = macOS-specific file (not run on this host). `{py}` = py3{11,12,13,14}, `{os}` = {ubuntu,macos}; one file per matrix cell.

| # | Criterion (short) | Expected evidence file(s) | Presence | Notes |
|---|---|---|---|---|
| 1 | Golden vectors stable | `c1-goldens-check.txt` | **PRESENT** | Command echo + exit 0 + empty diff required. Proper evidence header (Host OS, UTC timestamp, tool versions). |
| 2 | Rust byte parity | `c2-byte_parity-{ubuntu,macos}.txt` (2) + `ci/<run-id>/byte_parity-{os}.log` | **PRESENT (ubuntu)** | macOS file **PENDING** (needs macOS run). Ubuntu file has proper evidence header. |
| 3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt` + `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` | **PRESENT** | Proper evidence header; must pair with c8 red leg. |
| 4 | Codec matrix (norm pin + MC3M) | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` + `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (2) | **PRESENT (local Debian py3.11)** | Supervisor decision (s24): criterion 4 is **Local-only**; recorded on the true host OS **Debian** (never "ubuntu"). Both legs exit 0, 12/12 passed, 0 skipped; proper evidence header. Supersedes the 16-cell `{py}×{os}` matrix plan for c4. See `plans/work-p5-c4-evidence-s24.md`. |
| 5 | Determinism | `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | **PENDING** | |
| 6 | Loader contract | `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | **PENDING** | |
| 7 | Opt-out leg | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8) | **PENDING** | Cross-reference to c4/c5 USE_RUST=0 cells. |
| 8 | Red leg without wheel | `c8-red-leg-scratch-venv.txt` | **PRESENT** | Native-import failure AND exit ≠ 0; paired with c3 as the plan requires. Proper evidence header. |
| 9 | No numeric tolerance | `c9-no-tolerance-grep.txt` | **PRESENT, NOT ACCEPTANCE-GRADE** | Untracked; its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed. |
| 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT, INCOMPLETE HEADER** | Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3. |
| 11 | No conditional ECC path | `c11-no-conditional-ecc-grep.txt` + pointer to c4 | **PRESENT** | |
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` | **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** | fmt PASS, test PASS (115 tests); clippy, machete, deny BLOCKED (tools not installed) - criterion requires all five exit 0. Has proper evidence header. |
| 13 | CI parity matrix green | `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | **CI-ONLY** | Only CI-produced criterion; needs `gh run view <id> --json jobs`. Requires GitHub REST access (no secrets/tokens needed). |
| 14 | Phase 4 schema compatible | `c14-phase4-schema-fixture.json` | **PRESENT** | Seven checks from exit-criteria item 14. Proper evidence header (JSON with fixture paths, checks, verdicts). |
| 15 | Docs/test filename set equality | `c15-parity-doc-set-equality.txt` | **PRESENT, INCOMPLETE HEADER** | Untracked; verify it includes both-direction comm output and forbidden-wording grep. Missing tool version/host/UTC header per plan S3. |
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PENDING** | Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land. |

## Stale / deprecated files (to be removed or ignored)

- `c12-raw-clippy.txt` (299 bytes) - old raw clippy output, not to be used
- `c12-raw-extra.txt` (740 bytes) - old raw extra output, not to be used
- `c12-raw-fmt.txt` (3601 bytes) - old raw fmt output, not to be used
- `c12-raw-machete-deny.txt` (442 bytes) - old raw machete/deny output, not to be used
- `c12-raw-test.txt` (25155 bytes) - old raw test output, not to be used
- `c12-raw-versions.txt` (835 bytes) - old raw versions output, not to be used

## Present but needs redo/header

- **c2:** macOS file missing (needs macOS run or skip in rerun checklist)
- **c9:** Wrong command (no inverted `!`, wrong file set). Needs rerun after source fixes land.
- **c10:** Missing evidence header (needs tool version, host OS, UTC timestamp).
- **c15:** Missing evidence header (needs tool version, host OS, UTC timestamp).

## Present but not green / incomplete

- **c12:** fmt PASS, test PASS (115 tests); clippy, machete, deny BLOCKED (tools not installed). Criterion requires all five exit 0. May need to add clippy/machete/deny tools or relax criterion for local-only verification.

## Missing / not acceptable (summary)

- **Entirely missing (5):** c5, c6, c7, c13, c16. (c4 recorded 2026-12-17 s24 as local-only Debian evidence — see c4 row.)
- **Present but needs redo/header:** c2 (macos file missing), c9 (wrong command), c10 and c15 (add command/version/host/UTC header per plan S3).
- **Present but not green:** c12 (fmt/clippy/machete/deny tools not installed, so criterion 12 not proven).
- **Partial:** c2 (ubuntu only), c8 (verify native-import failure & nonzero exit - verified in rerun).
- **CI-ONLY:** c13 (needs `gh` on a machine that can run parity.yml).
- **PENDING rerun after source fixes:** c5, c6, c7, c9, c16. (c4 satisfied s24 by local-only recording.)

## Evidence headers present

✅ **c1:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code
✅ **c2:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code
✅ **c3:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, environment preconditions
✅ **c8:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, scratch setup
✅ **c12:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, summary, tool versions section

⚠️ **Missing headers:**
- c9: No header (untracked)
- c10: No header (untracked)
- c11: No header (untracked)
- c14: Has JSON structure (fixture paths, checks, verdicts) - not a text header but sufficient
- c15: No header (untracked)

## Rerun checklist reference

- `plans/work-p5-rerun-checklist-s23.md` — exact commands, prerequisites, and stable-source-state requirements for regenerating c1, c2, c3, c4-c7, c8, c12, c13, c14, c16.
- `plans/work-p5-c13-access-s23.md` — GitHub REST access check and exact curl commands for criterion c13 (CI-only).

## Next steps

1. **Rerun after source fixes land:** Regenerate c5, c6, c7, c9, c16 using `work-p5-rerun-checklist-s23.md`. (c4 completed s24 as local-only Debian evidence, so it no longer needs the matrix rerun.)
2. **Add evidence headers:** Update c10 and c15 with proper headers (Host OS, UTC timestamp, tool versions, exact command, working dir, exit code).
3. **CI access for c13:** Use `work-p5-c13-access-s23.md` to capture c13 on a machine with GitHub CLI or direct curl access.
4. **Remove stale files:** Delete `c12-raw-*.txt` files after confirming c12-rust-verification-loop.txt is the canonical evidence.
5. **macOS run for c2:** Either run c2 on macOS or mark c2 as macOS-only in the rerun checklist.

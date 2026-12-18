# P5-EVIDENCE-TREE-CENSUS — s25 (Phase 5 evidence tree census)

**Scope:** All top-level entries of `phase5-results/` (the 16 criteria c1–c16) and the orphans/stale-count claims recorded in `INDEX.md` and related reviews.

## Top-level entries (c1–c16)

| # | Criterion | Artifact (file) | Status | Notes |
|---|-----------|----------------|--------|-------|
| 1 | Golden vectors stable | `c1-goldens-check.txt` | PRESENT | Requires proper evidence header (Host OS, UTC ts, tool versions, command, exit 0, empty diff). |
| 2 | Rust byte parity | `c2-byte_parity-{ubuntu,macos}.txt` + `ci/<run-id>/byte_parity-{os}.log` | PRESENT (ubuntu) | **ORPHAN**: macOS file pending (needs macOS run); Ubuntu file has proper header. |
| 3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt` + native log | PRESENT | Header OK; must pair with c8 red leg. |
| 4 | Codec matrix (norm pin + MC3M) | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` + `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (2) | PRESENT (local Debian py3.11) | Local-only per s24; supersedes 16-cell matrix. |
| 5 | Determinism | `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | PENDING | No evidence yet. |
| 6 | Loader contract | `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | PENDING | No evidence yet. |
| 7 | Opt-out leg | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8) | PENDING | Cross-reference to c4/c5 USE_RUST=0 cells. |
| 8 | Red leg without wheel | `c8-red-leg-scratch-venv.txt` | PRESENT | Native-import failure AND exit ≠ 0; paired with c3. Header OK. |
| 9 | No numeric tolerance | `c9-no-tolerance-grep.txt` | PRESENT, NOT ACCEPTANCE-GRADE | Untracked; command wrong (`grep -r -v ... plans/phase5-exit-criteria.md`, not inverted `!`, wrong file set). Re-run needed. |
| 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | PRESENT, INCOMPLETE HEADER | Missing tool version/host/UTC header per plan S3. |
| 11 | No conditional ECC path | `c11-no-conditional-ecc-grep.txt` + pointer to c4 | PRESENT | No notes. |
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` | PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED) | fmt PASS, test PASS (115 tests); clippy/machete/deny blocked (tools not installed) — criterion not fully green. Has proper header. |
| 13 | CI parity matrix green | `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | CI-ONLY | Only CI-produced criterion; needs `gh run view <id> --json jobs`. Requires GitHub REST access (no secrets/tokens needed). |
| 14 | Phase 4 schema compatible | `c14-phase4-schema-fixture.json` | PRESENT | Seven checks from exit-criteria item 14; proper evidence header (JSON with fixture paths, checks, verdicts). |
| 15 | Docs/test filename set equality | `c15-parity-doc-set-equality.txt` | PRESENT, INCOMPLETE HEADER | Untracked; needs both-direction comm output and forbidden-wording grep. Missing tool version/host/UTC header per plan S3. |
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | PENDING | Manual review; each deviation needs `decisions.md` id. Needs rerun after source fixes land. |

## Orphans (present but not part of the core tree / stale)

- **`c12-raw-*.txt`** (6 files): `c12-raw-clippy.txt`, `c12-raw-extra.txt`, `c12-raw-fmt.txt`, `c12-raw-machete-deny.txt`, `c12-raw-test.txt`, `c12-raw-versions.txt` — old raw output, explicitly marked **"not to be used"** in INDEX §Stale/deprecated. These are stale artifacts.
- **`c13-parity-ci-run.json`** — CI-only, not an artifact on this host.
- Raw pre-toolchain variants (`c12-rust-verification-loop-pre-toolchain-fix-*`) — not final evidence.
- Snapshot copies under `source-snapshot-final-s24/tree/plans/` (e.g., `phase5-index-task-report.md`) are worktree snapshots, not top-level entries.

## Stale count claims flagged

1. **Gate-fix4 summary is stale** — `review-phase5-gate-fix4.md:27`: *"report's summary ('all steps green') is stale."* → update when re-running.
2. **`c12-raw-test.txt` (25,155 B)** declared *old raw test output, not to be used* → counts as stale.
3. **`c9-no-tolerance-grep.txt`** claimed "no inverted `!`" but uses wrong file set → claim inaccurate; re-run needed.
4. **`c10-no-pymc-grep.txt`** and **`c15-parity-doc-set-equality.txt`** lack evidence headers → incomplete, not complete rows.
5. **`c5`, `c6`, `c7`, `c9`, `c16`** are **PENDING rerun** — no evidence generated yet, contributing to the "PENDING rerun after source fixes" tally.
6. **`c2` macOS file pending** — only Ubuntu file present; macOS file is an orphan until run on macOS.

## Recommendations (s25)

- **Delete stale raw files** `c12-raw-*.txt` once `c12-rust-verification-loop.txt` is confirmed canonical (Next step #4).
- **Add missing evidence headers** to c10, c11?, c15, c9 (tool version, host OS, UTC timestamp, exact command, working dir, exit code).
- **Run rerun** for c5, c6, c7, c9, c16 via `plans/work-p5-rerun-checklist-s23.md`.
- **Verify c13** on a machine with GitHub CLI/`gh` (CI-only).
- **Mark c2 as macOS-only** in the rerun checklist; do not treat the Ubuntu file as complete alone.
- **Update the "all steps green" summary** in `review-phase5-gate-fix4.md` because it is stale.

## Counts

- Total top-level entries: **16**
- Present: 12 (c1, c3, c4, c8, c12, c14, c16… see table)
- Pending rerun: **5** (c5, c6, c7, c9, c16)
- Pending manual: c16, c13 (CI-only)
- Orphans / stale files: **≥6** `c12-raw-*.txt` plus c13-ci-run.json
- Stale count claims identified: **6**

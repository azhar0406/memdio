# Phase 5 Evidence Presence and Header Audit — Session 23

**Audit date:** 2026-12-17 UTC  
**Scope:** Read-only audit of `phase5-results/` against `plans/phase5-ci-evidence-plan.md` §1/§3 and `plans/phase5-exit-criteria.md` criteria 1–16. No source or evidence files were edited. The only new file is this report.

## Result

The plan names **69 local evidence files** across criteria 1–16 (including matrix-cell files). **10 are present and non-empty; 59 are missing.** There is no `phase5-results/ci/` directory/evidence in the observed inventory. `gh` is not installed, so criterion 13 cannot be independently retrieved here. Presence is not the same as acceptance: some present files have incomplete headers, stale snapshots, or non-green results.

## Per-criterion inventory

| Criterion | Expected files | Current presence | Header / current-state assessment |
|---|---|---|---|
| 1 | `c1-goldens-check.txt` | Present, non-empty (3,003 B) | Header includes exact `uv run python memdio-rs/tests/gen_parity_goldens.py --check`, uv/Python versions, Debian host, UTC interval, exit 0. Captured 2026-12-17 03:23:47–03:23:59Z; newer than the 2026-12-16 index. Historical pass, not a guarantee of present-day status. |
| 2 | `c2-byte_parity-ubuntu.txt`; `c2-byte_parity-macos.txt` | Ubuntu present/non-empty (4,538 B); macOS missing | Ubuntu header records exact cargo test command, Cargo 1.79, Debian/Linux host, UTC, exit 0 (2026-12-17 03:27:08–03:27:31Z). No Mac Mini/hosted macOS artifact present. |
| 3 | `c3-native-python-byte-parity.txt` | Present, non-empty (4,736 B) | Exact command, Python/pytest/native versions, host and UTC are recorded; captured 2026-12-16 18:48:06Z, exit 0. Historical. |
| 4 | 16 `c4-codec-matrix-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` files | **0/16 present** | All missing. |
| 5 | 16 `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` files | **0/16 present** | All missing. |
| 6 | 16 `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` files | **0/16 present** | All missing. |
| 7 | 8 `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` files | **0/8 present** | All missing. |
| 8 | `c8-red-leg-scratch-venv.txt` | Present, non-empty (16,309 B) | Header includes command, Python/pytest versions, host and UTC (2026-12-16 18:48:07Z); expected negative leg exits 1. Supplemental `c8-native-green-run.txt` also exists but is not the named red-leg artifact and lacks version/host metadata in its header. |
| 9 | `c9-no-tolerance-grep.txt` | Present, non-empty (720 B) | Command, grep/bash versions, host and UTC recorded; exit 0. Header evidence is present; result should still be re-run against current sources before claiming current status. |
| 10 | `c10-no-pymc-grep.txt` | Present, non-empty (447 B) | Command, grep/bash versions, host and UTC recorded; exit 0. Historical snapshot. |
| 11 | `c11-no-conditional-ecc-grep.txt` | Present, non-empty (399 B) | Command, grep/bash versions, host and UTC recorded; exit 0. Criterion plan also requires a pointer to criterion 4 evidence, which is missing. |
| 12 | `c12-rust-verification-loop.txt` (or five split files) | Present, non-empty (34,215 B) | Historical audit dated 2026-12-16; contains tool-version sections and individual command outcomes, but lacks the required consolidated exact-command/version/host/UTC header. It reports fmt/test pass but clippy, machete and deny blocked. The captured warning statements predate subsequent source warning fixes; do not treat it as current source status. |
| 13 | `c13-parity-ci-run.json` and `ci/<run-id>/matrix-jobs.json` | Both missing | No CI evidence directory or named JSON. `gh --version` returned “gh: not found.” The current status of `.github/workflows/parity.yml` is modified, but that is not a successful run or job-list proof. Criterion is unverified. |
| 14 | `c14-phase4-schema-fixture.json` | Present, non-empty (9,403 B) | JSON parses; contains invocation/fixture/check data. It does not begin with the required command, tool-version, host-OS and UTC header (no such metadata wrapper was found). Historical fixture assertions are not a complete plan-conforming evidence record. |
| 15 | `c15-parity-doc-set-equality.txt` | Present, non-empty (2,342 B) | Contains commands, Python/grep/bash versions, Debian/Linux host and UTC (2026-12-16 18:45:12Z). Recorded set-equality verdict passes; forbidden-wording grep returns the expected no-match status. Historical; re-run if asserting current tree. |
| 16 | `c16-divergence-review.md` | Missing | Manual review and decisions cross-check not evidenced. |

### Exact missing set by expansion

- Criterion 2: `c2-byte_parity-macos.txt`.
- Criteria 4, 5, 6: for each `c` in `{4,5,6}`, each `USE_RUST` in `{0,1}`, each `py3` in `{11,12,13,14}`, and each OS in `{ubuntu,macos}`, the corresponding file named in the table is missing: **48 files**.
- Criterion 7: for each Python `{11,12,13,14}` and OS `{ubuntu,macos}`, `c7-optout-leg-USE_RUST0-py3<PY>-<OS>.txt` is missing: **8 files**.
- Criterion 13: both `c13-parity-ci-run.json` and `ci/<run-id>/matrix-jobs.json` are missing.
- Criterion 16: `c16-divergence-review.md` is missing.

Total missing local named files: 1 + 48 + 8 + 1 + 1 = **59**. Thus **69 planned local named files = 10 present + 59 missing**. The `ci/<run-id>/matrix-jobs.json` artifact is an additional CI artifact outside that 69-file local naming count; it is also missing. Criterion 13 has both required records absent.

## Current/staleness notes

- `phase5-results/INDEX.md` is dated 2026-12-16 and is stale against the present inventory: newer c1/c2 artifacts and `c8-native-green-run.txt` appeared on 2026-12-17, but its historical statuses/counts were not refreshed. It cannot be used as a current completeness statement.
- The c1 and c2 Ubuntu evidence files are stamped 2026-12-17. Most other acceptance records are stamped 2026-12-16 or earlier. They remain historical evidence of those runs, not evidence that the criteria still pass against today's live files.
- Criterion 12 is not green even on its recorded run. Later Rust warning fixes mean the old warning portion is stale, but the record still documents missing tools; no replacement complete loop is present.
- The two c8 files serve different purposes: red-leg evidence (`c8-red-leg-scratch-venv.txt`) is the expected criterion artifact; `c8-native-green-run.txt` is supplemental and is not a substitute for c3's exact standard artifact (which is separately present).

## Audit method / commands

Read-only checks used: `find phase5-results -maxdepth 2 -type f -print | sort`; per-file size and header inspection (`head` / Python `Path.stat` and text parsing); expected filename enumeration from the evidence-plan matrix dimensions; `gh --version`; `git status --short -- phase5-results plans/phase5-ci-evidence-plan.md plans/phase5-exit-criteria.md .github/workflows/parity.yml`. Status inspection was read-only. No git-mutating command was run.


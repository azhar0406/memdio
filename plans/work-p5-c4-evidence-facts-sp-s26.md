# P5-C4-EVIDENCE-FACTS-SP-S26 — live verification of C4 RUST0/RUST1 codec-matrix evidence

**Capture:** 2026-12-18T05:54:14Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded pytest commands, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — both files VERIFIED live

| File | Bytes | Lines | SHA-256 | Git | Verdict |
|---|---|---|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818** | **34** | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | tracked, clean, 100644 | **VERIFIED** |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817** | **34** | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | tracked, clean, 100644 | **VERIFIED** |

- **RUST0:** `stat` 2818 B; `wc -l` 34; LF 34; CR **0**; `splitlines()` 34; ends LF; mtime
  **2026-12-17 04:35:42Z**; porcelain empty; index mode 100644 (blob `46270b04…2d98`); HEAD blob 2,818 B
  / identical sha.
- **RUST1:** `stat` 2817 B; `wc -l` 34; LF 34; CR **0**; `splitlines()` 34; ends LF; mtime
  **2026-12-17 04:35:51Z**; porcelain empty; index mode 100644 (blob `0b56d602…9717`); HEAD blob
  2,817 B / identical sha.
- Snapshot copies under `phase5-results/source-snapshot-final-s24/tree/phase5-results/` match exactly
  (RUST0 2,818 B / `8787971e…b748b`; RUST1 2,817 B / `8d94c63b…5f246`).
- `source-snapshot-final-s24/manifest.json` L2807–2812 (RUST0) and L2815–2820 (RUST1) list matching
  `size` (2818 / 2817), `sha256`, `mode: 0o644`, `origin: untracked`.

## 2. Content — both 34-line records complete and green (0 CR)

Verified markers:

- L1 `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` (RUST0) /
  `… (USE_RUST=1)` (RUST1); L2 names the respective evidence file.
- L3–L4 criterion reference `plans/phase5-exit-criteria.md` criterion 4 (Local-only), session s24;
  L5 `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)`.
- L8 commands: `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
  tests/test_codec_parity_matrix.py` (RUST0) and `… MEMDIO_USE_RUST=1 …` (RUST1).
- L10 `# pytest: pytest 9.2.0`; L11–L13 Debian GNU/Linux 12 (bookworm), host `a7yr9xquq7` kernel
  string with explicit "never \"ubuntu\" for this evidence" note; L14 `MEMDIO_PARITY_REQUIRE=1`
  mandatory gate.
- L20 `............ [100%]`; L21 **RUST0 `12 passed in 14.66s`**, **RUST1 `12 passed in 9.34s`**;
  L22 `--- END FULL OUTPUT ---`.
- L23 **`Exit code: 0`**; L24 blank; L25 `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0
  errored — see the summary line above;`; L26 notes `"skipped"` not in run output.
- L27–L32 list the 12 required tests (`test_p_c01_c0_empty` … `test_no_numeric_tolerance_predicates`,
  including `test_mc3m_framing_byte_identical` and `test_mem3_signal_normalization_pinned`).
- L33–L34 skip-policy verdict: with 0 skips the skip rule does not trigger; evidence stands PASS
  (terminal L34 `# skipped" rule does not trigger; this evidence file stands as PASS.`).

A line-by-line comparison confirms the two files differ exactly on **L1, L2, L8 and L21**; the L21
timing strings (`14.66s` vs `9.34s`) account for the 1-byte size difference (2,818 vs 2,817).

## 3. Limits

Verifies the stored artifacts (identity, Git state, snapshot copies/manifests, verbatim markers); does
not re-execute either pytest command or widen the recorded single-host run scope.

## Verdict

**VERIFIED.** Both C4 evidence files are live at the stated sizes and line counts — RUST0 **2,818 B /
34 LF lines** (sha `8787971e…b748b`) and RUST1 **2,817 B / 34 LF lines** (sha `8d94c63b…5f246`) — 0 CR,
fully terminated, identical to HEAD blobs and snapshot copies, tracked 100644 and clean, mtime
2026-12-17 04:35Z; both record `Exit code: 0`, 12 passed / 0 failed / 0 skipped and the 12 required
tests.

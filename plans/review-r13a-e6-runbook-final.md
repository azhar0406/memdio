# Review R13a — E6 execution runbook (final, reviewer A)

**Verdict:** APPROVED
**Reviewer:** DeepSeek V4 Pro (reviewer A) · 2026-12-11
**Subject:** `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` against
`memdio-rs/bench/run_bench.py`, `plans/review-r10-fixes.md`, and `plans/review-r6-e6-runbook-baseline.md`.
**Context:** the USER has ratified E3 = B as the E6 gate contract.

## Baseline recorded (sha256 + bytes)

| File | Bytes | SHA256 |
|---|---|---|
| `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | **26,340** | `63b6de32c2c44b2b45841bba3d0b549c17d4b2270a90c15e57909b3f11efd7dd` |
| `memdio-rs/bench/run_bench.py` | 45,081 | `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913` (unchanged from R6 baseline) |

`run_bench.py` is byte-identical to the R6 baseline hash, so all harness citations below are
against the frozen source.

## Checklist (all PASS)

### 1. Executability end-to-end — PASS
Complete ordered pipeline: §S1 operator staging (`:15–19`) → §S2 Mac transfer + workspace
(`:21–48`) → §S3 Agent37 create/upload/workspace (`:50–100`) → four runs (`:108–159`) → pull &
archive **before** cleanup (`:161–184`) → completion record (`:225–227`) → cleanup (§`229–234`).
`$WORK` is pinned (`/tmp/e6mac` `:37`, `/home/node/e6a37` `:87`); all helper scripts cited
(`mac_ssh.py`, `mac_scp.py`, `a37.py`, `pull_mac_file.py`, `pull_a37_file.py`) exist in
`.cao-tasks/20261205-phase0-resume/`. Resolves R6 B-2.

### 2. Exit-code handling 0/1/2 — PASS
- exit `0` ⇔ `gate.passed == true` (`:211`) — matches `run_bench.py:1007`.
- exit `1` = gate FAIL, report written (`:212`) — matches `run_bench.py:1007`.
- exit `2` = Python backend load failure, no report (`:213`) — matches `run_bench.py:947–950`
  (stderr `harness error: cannot load Python backend: …`, `return 2` before `out_dir.mkdir` at `:983–984`).
- Executable capture `rc=0; <cmd> || rc=$?` + `tee …/exit_code.txt` (`:118–121,123–126,148–151,153–156`);
  `set -e` hazard documented (`:106`); executable exit-`2` tee fallback (`:129–136,159`).
  Resolves R6 B-3 and the R10 prose-only-fallback note.

### 3. E3 = B two-level acceptance — PASS (user-ratified)
Two-level rule (`:195–205`): (i) raw harness contract, exit `0` iff `gate.passed == true`, never
relabel exit `1` as raw PASS (`:197`); (ii) E3 = B acceptance rule (`:198–203`) — report pulled,
exit exactly `1`, all six correctness checks true (`active_rust`, `tolerance_explicit`,
`codec_measured`, `accuracy_python`, `accuracy_rust`, `semantic_python_measured`), `proxy == false`,
and `gate.failures` containing **only** the two deferred items. Verified against
`run_bench.py:703,713,723,747–749,775` (checks), `:765–768` (proxy rejection), `:790` and `:801`
(failure strings; `REQUIRED_SPEEDUP = 1.3` at `:76`). Deterministic exit `1` claim correct
(`measure_semantic_rust` returns `available:False` at `:637/:642–643`). Resolves R6 B-1.

### 4. Staging / provisioning — PASS
Wheel filenames match the actual artifacts (cp312-macosx arm64, cp311-manylinux_2_34, py3-none-any).
pip command matches `rebuild-readiness-checklist.md:255–256` and `pyproject.toml:30`
(`sqliteai-vector`; import verified as `sqlite_vector` at `:47/:97` — distribution-name ≠
import-name is the project's own convention). HEAD-pin waiver (`:19`) is accurate:
`git rev-parse HEAD` = `62096dd0d60a3b132ad777492445878c83c8939d` (verified), and
`e5-preflight-runbook.md:124/:191` pin `6f7ba4806c59c067cccf5d57f94b7a5dc4d44645` (verified).

### 5. Pull / archive — PASS
`pull_mac_file.py` / `pull_a37_file.py` loops pull all four `bench_gate.{json,md}` pairs +
`exit_code.txt` into `.cao-tasks/20261205-phase0-resume/` as `postfix-gate-<host>-<workload>.*`
(`:165–182`), ordered **before** cleanup (`:161`, `:229`).

### 6. Completion record — PASS
Pinned to `.cao-tasks/20261205-phase0-resume/e6-execution-result.md` (`:227`); records host/
interpreter, workload, tolerance `0.25`, exit code, artifact names, **raw** `gate.passed` (expected
`false`), and the E3 = B acceptance verdict; records `$E6_ID`. Full `gate.failures`/`backend`
detail is preserved in the archived `postfix-gate-*.json`, so the "exactly two deferred items" test
stays auditable post-cleanup.

### 7. Cleanup incl. `qolohnofwe` exclusion — PASS
Delegates to `rebuild-readiness-checklist.md` §8 (`:229`); Mac `$WORK`/`/tmp/e6inbox` removal + `ls`
fails + no `run_bench` + `~/memdio` untouched (`:231`); Agent37 `DELETE → {"deleted":true}` AND
`GET → 404`, `$E6_ID` absent from list `data` (not `data:[]`) (`:232`); **`qolohnofwe` excluded,
must not be deleted without user approval** (`:233`, `:100`); no credentials persisted (`:234`).

### 8. No weakened requirement — PASS
`≥1.3×` semantic speedup is **deferred, not dropped** (`:205`); codec correctness (accuracy within
explicit `0.25`) and proxy rejection remain fully enforced (`:201–202`, `:205`); "never relabel
exit 1 as raw PASS, never claim a semantic speedup, never accept a proxy" (`:212`).

### 9. No false APPROVED claim — PASS
`STATUS: READY TO EXECUTE / NOT EXECUTED`; "No gates have been run and no PASS result is claimed"
(`:3`); "does not record execution or assert any gate result" (`:236`).

## Non-blocking polish (recommended, not required — carried from R6 N-1…N-4)

| ID | File:line | Note |
|---|---|---|
| N-1 | `e6-execution-runbook.md:209` | "exactly three outcomes" wording; the subsequent enumeration (`:215–219`) already covers uncaught-exception/argparse/signal cases, so guidance is safe. |
| N-2 | `:201` | The six-check list omits the two deferred keys (`semantic_rust_measured`, `semantic_speedup`) without saying they are expected `false`; `:203` implies it via the two deferred failure strings. |
| N-3 | `:201` | "…is true" vs "present and true" (accuracy keys absent if tolerance not explicit); unreachable under the mandated `0.25` export. |
| N-4 | `:227` | Completion record could also record raw `gate.failures` + `backend.rust_reason` verbatim; already preserved in the pulled `postfix-gate-*.json`. |

## Blockers

None. All three R6 blocking findings (B-1/B-2/B-3) and the R10 follow-up items (HEAD-pin waiver,
executable exit-`2` fallback) are resolved. The runbook is ready to execute under the user-ratified
E3 = B contract.

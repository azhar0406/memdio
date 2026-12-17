# P5 — evidence exit-code consistency audit (session 24)

**Date:** 2026-12-17 UTC · **Capture:** `08:33–08:37Z` · **HEAD:**
`2ec4c702fd78e026eff4211adf811d6901a62d2a` (branch `phase5-parity`; HEAD advanced several times
during the session)
**Mode:** READ-ONLY. The only repository write is this file. `phase5-results/` is tracked and clean
(`git status --porcelain phase5-results` → 0 lines). No source, evidence, index, or Git state was
modified; no test, build, or benchmark was run.

**Inputs**

| Input | Lines / size | Role |
|---|---:|---|
| `plans/work-p5-gap-table-fix2-s24.md` | 235 lines / 17,024 B | claims under audit (§1 `:35–60`, table `:71–86`, §5 `:165–174`) |
| `plans/phase5-exit-criteria.md` | 29 lines / 6,116 B | the 16 criteria and their expected exit semantics (note: the task names `phase5-exit-criteria.md`; the real path is `plans/phase5-exit-criteria.md`) |
| `phase5-results/*.txt` / `*.md` / `*.json` / `*.log` / `*.tsv` | 104 non-snapshot files + `c12-raw-final-*` logs | evidence corpus scanned for exit-code lines |

Scan: every non-snapshot file under `phase5-results/` was read and searched for `Exit code`,
`exit code`, `[exit`, `exit:`, `_rc=`, `returncode`. 29 files carry such a line. Snapshot
`source-snapshot*` trees were excluded (historical copies, not live evidence).

---

## 1. Verdict

**No cited exit-code claim in the gap table is false.** Every criterion row's cited evidence file
records the exit code the row asserts, and the two nonzero results are the ones the criteria require
(nonzero red leg) or the negative-gate convention (grep no-match).

The **mismatches found are not in the table's exit-code claims** but in surrounding artifacts:

1. **Stale tracked raw logs** under `phase5-results/` still record the pre-toolchain-fix failures
   (`c12-raw-clippy.txt:5` = 1; `c12-raw-machete-deny.txt:7,17` = 101;
   `c12-raw-versions.txt:14,20,28` = 1/101/101). They are **superseded** by
   `c12-raw-final-s24-fix2/results.tsv` (all 0) and the canonical
   `c12-rust-verification-loop.txt` (all five `exit 0`), but they remain in the tree and would
   contaminate any glob-based exit-code scan.
2. **A historical QA artifact** `phase5-results/local-evidence.md` (2026-12-13) records the
   criterion-9 gate as `Exit code: 1 (first failure: step 5)` (`:10`, `:19`) and 118 Rust tests
   (`:108`), contradicting the current `c9-no-tolerance-grep.txt:11` (`exit 0`) and the canonical
   c12 count (115). It says itself it is "not the exit-gate artifact" (`:5–6`).
3. **One adjacent non-exit-code claim is wrong:** gap-table row 16 says c16 is "243 lines; D1–D5
   with per-deviation verdicts", but the file is 244 lines and truncated mid-D5 with no verdict
   (see `plans/work-p5-c16-truncation-audit-s24.md`).

Two nonzero exits are **correct-by-design** and must not be "fixed": `c8-red-leg-scratch-venv.txt`
red legs (`:107`, `:421` = 1, required) and `c15-parity-doc-set-equality.txt:38` (grep no-match = 1,
the pass condition for a negative gate).

---

## 2. Claim-by-claim exit-code table

`GT` = `plans/work-p5-gap-table-fix2-s24.md`; `EC` = `plans/phase5-exit-criteria.md`.

| # | GT claim (line) | Evidence file:line | Observed exit | Verdict |
|---:|---|---|---|---|
| 1 | "Exit 0, `--check OK: no drift`" (`:71`) | `c1-goldens-check.txt:33` (and `:37` output) | 0, `--check OK: no drift` | **MATCH** |
| 2 | "exit 0, 72 passed" (`:72`) | `c2-byte_parity-ubuntu.txt:31`; 72 passed `:33`, `:82` | 0, 72 passed | **MATCH** |
| 3 | "exit 0, 11 passed" (`:73`) | `c3-native-python-byte-parity.txt:56`; 11 passed `:58–59` | 0, 11 passed | **MATCH** |
| 4 | "Both legs exit 0, 12 passed" (`:74`) | `c4-…-USE_RUST0.txt:23` / `…USE_RUST1.txt:23`; 12 passed `:20–21` each | 0 / 0, 12 passed each | **MATCH** |
| 5 | "4 passed / 0 skipped / 0 failed" (`:75`) | `c5-codec-determinism-s24.txt:18` (`exit_code=0`), `:15–16` | 0, 4 passed | **MATCH** (uses `exit_code=`, not `Exit code:`) |
| 6 | "12 passed / 0 skipped / 0 failed" (`:76`) | `c6-loader-pipeline-parity-s24.txt:23`, `:19–20` | 0, 12 passed | **MATCH** |
| 7 | "16 passed / 0 skipped / 0 failed" (`:77`) | `c7-optout-leg-s24.txt:16`, `:13–14` | 0, 16 passed | **MATCH** |
| 8 | "native-import failure AND `exit: 1` confirmed" (`:78`) | `c8-red-leg-scratch-venv.txt:107` (`red_single_rc=1`), `:421` (`red_full_rc=1`); green controls `:437`, `:449` = 0; `c8-native-green-run.txt:11` = 0 (81 passed) | 1 red (required), 0 controls | **MATCH** (nonzero is the criterion) |
| 9 | "exit 0, empty match set" (`:79`) | `c9-no-tolerance-grep.txt:11` | 0 | **MATCH** |
| 10 | "…`2026-12-16T18:45:09Z`, exit 0" (`:80`) | `c10-no-pymc-grep.txt:7` | 0 | **MATCH** |
| 11 | "…`2026-12-16T18:45:09Z`, exit 0" (`:81`) | `c11-no-conditional-ecc-grep.txt:7` | 0 | **MATCH** |
| 12 | "all five steps `exit 0`, 29+72+5+8+1 = 115 tests" (`:82`) | `c12-rust-verification-loop.txt:63–67` (0 each), tests `:74–81`, warnings `:83`; `c12-raw-final-s24-fix2/results.tsv` all 0 | 0, 115 tests | **MATCH** |
| 13 | "File missing" (`:83`) | `c13-parity-ci-run.json` | absent | **MATCH** (absent as claimed) |
| 14 | "4 fixtures × 7 checks, all PASS" (`:84`) | `c14-phase4-schema-fixture.json` — `overall: PASS`, 4 fixtures, 7 checks each all `PASS`, `cli_subcommand_check: PASS`; no process exit code recorded (JSON evidence) | n/a | **MATCH** (criterion 14 proof is structural, not a process exit) |
| 15 | "`SET EQUALITY: PASS` + empty forbidden-wording grep" (`:85`) | `c15-parity-doc-set-equality.txt:34` (command 1 exit 0), `:38` (command 2 exit 1, "grep no-match, expected") | 0 and 1 | **MATCH** (see §3.2) |
| 16 | "243 lines; D1–D5 with per-deviation verdicts" (`:86`) | `c16-divergence-review.md` — 244 lines, truncated mid-D5 | n/a (no exit code) | **MISMATCH** (content claim, not exit code; §4) |

Independently corroborated by the newer s24/final evidence files (not cited but same results):
`c1-goldens-check-s24.txt:20–21` (0/0), `c1-goldens-check-final-s24.txt:61,72` (0),
`c2-byte-parity-s24.txt:102` (0), `c2-byte-parity-final-s24.txt:60` (0, 72 passed `:142`),
`c3-native-python-byte-parity-s24.txt:27` (0), `c3-native-python-byte-parity-final-s24.txt:61`
(0, 11 passed `:68`).

---

## 3. Exit codes that are non-zero but correct

### 3.1 Criterion 8 — the red leg must fail

`plans/phase5-exit-criteria.md:12` requires a **nonzero** exit in a scratch venv without the wheel.
Evidence: `c8-red-leg-scratch-venv.txt:107` and `:421` (`# exit: 1 … nonzero as required`), with
setup `:14` = 0 and the paired green run `:449` = 0 (`11 passed`). A blanket "every exit code in
`phase5-results` must be 0" rule would wrongly flag this file; the correct rule is per-criterion.

### 3.2 Criterion 15 — a negative grep exits 1 by design

`plans/phase5-exit-criteria.md:19` asks to "confirm no 'approximate parity' wording". The gate is
`grep -niE 'approximate[[:space:]]+parity' PARITY.md`; no match → exit **1**, which the evidence
labels "grep no-match, expected for forbidden-wording gate" (`c15-parity-doc-set-equality.txt:38`).
Command 1 (set equality) is the exit-0 half (`:34`). The gap-table row does not claim a single exit 0
and is correct; the evidence convention needs to be stated whenever exit codes are aggregated.

The same negative-gate convention covers `c9`, `c10`, `c11`: their commands are `! grep …`, so the
*shell* exit is 0 while the inner grep exits 1 — the evidence records only the final 0.

---

## 4. Genuine inconsistency requiring a note or cleanup (not in the cited claims)

### 4.1 Stale tracked raw logs (pre-toolchain-fix)

| File | Line | Recorded exit | Date / context |
|---|---|---:|---|
| `phase5-results/c12-raw-clippy.txt` | `:5` | **1** (`'cargo-clippy' is not installed for the toolchain '1.79.0'`) | mtime 2026-12-16T18:16:41Z |
| `phase5-results/c12-raw-machete-deny.txt` | `:7` | **101** (`no such command: machete`) | mtime 2026-12-16T18:16:41Z |
| `phase5-results/c12-raw-machete-deny.txt` | `:17` | **101** (`no such command: deny`) | same |
| `phase5-results/c12-raw-versions.txt` | `:14` | **1** (`cargo-clippy --version`) | mtime 2026-12-16T18:16:37Z |
| `phase5-results/c12-raw-versions.txt` | `:20` | **101** (`cargo machete --version`) | same |
| `phase5-results/c12-raw-versions.txt` | `:28` | **101** (`cargo deny --version`) | same |

All six are **tracked** (`git ls-files` lists them), and they predate the 1.85.0 toolchain fix. The
canonical replacements are `c12-raw-final-s24/` (`results.tsv` all 0, 04:35Z), `c12-raw-final-s24-fix2/`
(`results.tsv` all 0, 07:46Z), and `c12-raw-final-s24-toolchain-fix/` (all 0, 07:47Z). The gap table
does not cite the stale logs, so its claim stands; but any automated audit that globs
`phase5-results/c12-raw-*` will see exit 1/101 and mis-score c12. **Action (future, not this audit):**
retire or annotate the stale logs, or restrict the glob to `c12-raw-final-s24-fix2/`.

### 4.2 Historical QA artifact contradicting current criterion-9 evidence

`phase5-results/local-evidence.md` (2026-12-13, 319 lines) records:
- `:10` "**Exit code:** 1 (first failure: step 5)" and `:19` step 5 "**FAIL (exit 1)**" — the
  criterion-9 tolerance grep matched in the then-dirty tree;
- `:108` "**Total 118**" Rust tests (30 unit + 72 + 5 + 8 + 1 + 1 + 1);
- `:112` full pytest exit 0, `:116–118` 472 passed / 1 skipped / 0 failed.

The current criterion-9 evidence is `c9-no-tolerance-grep.txt:11` (`exit 0`, empty match set) and the
current c12 count is 115 (`c12-rust-verification-loop.txt:74–81`). The file says itself it "is the
QA-of-action artifact, not the exit-gate artifact" (`:5–6`), so it is not a cited contradiction, but
it is a live file in `phase5-results/` with an exit 1 and different test counts. **Action:** label it
historical/superseded (or move it out of the criterion evidence corpus); do not treat its exit 1 or
118 as current.

### 4.3 Gap-table row 16 (content, not exit code)

Row `:86` claims c16 is a completed "243 lines; D1–D5 with per-deviation verdicts" review. The file
is 15,496 B / 244 `splitlines()` (243 newlines), ends without a final newline at
`` `memdia-rs/src/lib.rs:641-735` (`#[ `` — D5 has a heading and no analysis or verdict, and there is
no overall conclusion. This is recorded in `plans/work-p5-c16-truncation-audit-s24.md`; the row must
be corrected from "completed" to "truncated / incomplete". This is outside the exit-code question but
is the only claim in the table contradicted by its evidence file.

### 4.4 Minor naming drift (no exit-code impact)

Row `:72` labels criterion 2 "(Ubuntu)" while the evidence file states the host is
`Debian GNU/Linux 12 (bookworm)` and `c4` explicitly warns never to call it Ubuntu (only the kernel
build string says "Ubuntu SMP"). Criterion 2 in `plans/phase5-exit-criteria.md:6` is just "Rust byte
parity passes". Cosmetic label drift; not an exit-code mismatch.

---

## 5. Criterion-level check against `plans/phase5-exit-criteria.md`

| EC # | Required exit semantics (`plans/phase5-exit-criteria.md`) | Evidence observed | Consistent |
|---:|---|---|:--:|
| 1–7 | exits 0 | 0 in each cited file | yes |
| 8 | **nonzero** in scratch venv | 1 (red), 0 (controls) | yes |
| 9 | `! grep …` exits 0 | 0 | yes |
| 10 | `! grep …` exits 0 | 0 | yes |
| 11 | `! grep …` exits 0 | 0 | yes |
| 12 | five-step chain exits 0 | 0 × 5 (+maturin/pytest 0) | yes |
| 13 | CI success | no file (CI-only) | as claimed |
| 14 | structural 7-check PASS (no process exit) | JSON `PASS` × 4 fixtures | yes |
| 15 | set equality; no forbidden wording (grep no-match = 1) | command 1 = 0, command 2 = 1 | yes |
| 16 | manual review recorded | file truncated, no conclusion | **no** (content, not exit code) |

No criterion's **exit-code** requirement is contradicted by its recorded evidence. Only criterion 16
is unsatisfied, for the truncation reason.

---

## 6. Gaps and limits

1. **Text scan, not re-execution.** Exit codes were read from the evidence files; no criterion command
   was rerun (read-only, and several need the native wheel/venv).
2. **Capture-time counts.** `phase5-results/` is clean/tracked at this capture, but concurrent
   sessions continue to add files; the 104-file / 29-exit-line count is stamped `08:33–08:37Z`.
3. **No semantic re-derivation.** Test counts were matched to each file's own summary lines, not
   recomputed by running pytest/cargo.
4. **`c14` has no exit code.** It is JSON structural evidence; the gap table correctly treats it as
   such. A strict "exit-code header" rule would mark it non-compliant, which would be wrong.
5. **Stale artifacts are not this audit's to change.** §4.1/§4.2 list cleanup candidates; no file was
   edited or removed.

---

## 7. What this task did not do

It did not edit `phase5-results/` (any evidence file, `INDEX.md`, the stale raw logs, `local-evidence.md`),
`plans/work-p5-gap-table-fix2-s24.md`, `plans/phase5-exit-criteria.md`, or any source; did not rerun
criteria, build, test, or benchmark; and did not run a Git-mutating command. The only repository write
is this audit file.
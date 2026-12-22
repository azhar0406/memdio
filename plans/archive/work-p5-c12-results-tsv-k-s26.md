# P5-C12-RESULTS-TSV-K-S26 — rows and columns of the C12 `results.tsv`

**Task:** record, live and read-only, the rows and columns of
`phase5-results/c12-raw-final-s24-fix2/results.tsv`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T15:24:27Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Rows (non-empty lines)** | **7** — all data rows; the file has **no header row** |
| **Columns per row** | **4**, uniform on every row |
| Delimiter | tab (21 tab bytes = 7 rows × 3 separators) |
| Trailing newline / CR | yes / none (LF-only) |
| Bytes | **352** |
| SHA-256 | **`283d66a7fe05a339e2efab7a31ccf88113bb830630ee4db069ce37468fadaf50`** |

The four columns are, in order: **step name · start UTC · end UTC · exit code**. The file itself
carries no header, so those names are taken from the sibling canonical file
`phase5-results/c12-raw-final-s24/results.tsv`, whose first line is literally
`step<TAB>start_utc<TAB>end_utc<TAB>exit` — same 4-column layout, same value types.

## 2. File identity

| Property | Live |
|---|---|
| Path | `phase5-results/c12-raw-final-s24-fix2/results.tsv` |
| Bytes / lines | **352 B / 7 lines** (7 `\n`, trailing newline, no CR) |
| SHA-256 | `283d66a7fe05a339e2efab7a31ccf88113bb830630ee4db069ce37468fadaf50` |
| MD5 | `65fb1fb5d899f0f576836f57db142e5c` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime / birth | `2026-12-17 07:46:11.813178808Z` / `2026-12-17 07:46:04.820178475Z`, mode 644 |
| Snapshot copy | one byte-identical copy (352 B / `283d66a7…af50`) at `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix2/results.tsv` |
| Directory | `c12-raw-final-s24-fix2/` also holds `fmt.log` (0 B), `clippy.log` (137 B), `test.log` (6,549 B), `machete.log` (139 B), `deny.log` (638 B), `maturin-develop.log` (459 B), `pytest-native-parity.log` (793 B), `versions.txt`, `input-hashes.txt`, `native-provenance.txt`, `start_utc.txt`, `end_utc.txt` |

## 3. The 7 rows (4 columns each)

| # | step | start_utc | end_utc | exit |
|---:|---|---|---|---:|
| 1 | `fmt` | `2026-12-17T07:46:04Z` | `2026-12-17T07:46:05Z` | 0 |
| 2 | `clippy` | `2026-12-17T07:46:05Z` | `2026-12-17T07:46:07Z` | 0 |
| 3 | `test` | `2026-12-17T07:46:07Z` | `2026-12-17T07:46:08Z` | 0 |
| 4 | `machete` | `2026-12-17T07:46:08Z` | `2026-12-17T07:46:08Z` | 0 |
| 5 | `deny` | `2026-12-17T07:46:08Z` | `2026-12-17T07:46:09Z` | 0 |
| 6 | `maturin` | `2026-12-17T07:46:09Z` | `2026-12-17T07:46:10Z` | 0 |
| 7 | `pytest` | `2026-12-17T07:46:10Z` | `2026-12-17T07:46:11Z` | 0 |

All seven exit codes are `0`. Start/end times are non-decreasing and back-to-back (each step's
`start_utc` equals or follows the previous step's `end_utc`), spanning `07:46:04Z` → `07:46:11Z`
(8 s wall clock, 7 steps).

## 4. Cross-checks against the same directory

| Check | Live | Result |
|---|---|:---:|
| First row's `start_utc` | `07:46:04Z`; file birth `07:46:04.820Z`; `fmt.log` written at `07:46` | ✅ consistent |
| Last row's `end_utc` | `07:46:11Z`; `end_utc.txt` contains `2026-12-17T07:46:11Z`; file mtime `07:46:11.813Z` | ✅ consistent |
| `start_utc.txt` | `2026-12-17T07:45:57Z` — 7 s **before** the first row, i.e. the loop's setup/prelude, not a step row | ✅ explained, not a missing row |
| Row set vs log files | 7 rows ↔ `fmt`, `clippy`, `test`, `machete`, `deny`, `maturin-develop`, `pytest-native-parity` logs | ✅ 1:1 |
| Citing evidence | `phase5-results/c12-rust-verification-loop.txt:99–100` lists `c12-raw-final-s24-fix2/{…}.log` "plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC" | ✅ this directory is the loop's raw-log directory |
| Prior review | `plans/review-p5-c12-evidence-header-check-fix2-s24.md:14` describes the fix2 `results.tsv` as **seven rows** (fmt/clippy/test/machete/deny/maturin/pytest) | ✅ agrees |

## 5. Shape differences worth recording (same name, other directories)

`results.tsv` is not format-identical across the C12 raw directories, so "rows = header + steps" would
be wrong for this file:

| File | Lines | Header row | Data rows | Columns |
|---|---:|---|---:|---:|
| `c12-raw-final-s24/results.tsv` (canonical) | 7 | **yes** (`step  start_utc  end_utc  exit`) | 6 (five steps + `chain_all_five`) | 4 |
| **`c12-raw-final-s24-fix2/results.tsv` (this file)** | 7 | **no** | **7** (fmt, clippy, test, machete, deny, maturin, pytest) | 4 |
| `c12-raw-final-s24-fix/results.tsv` | 6 | no | 6 (no `maturin` row) | 4 |
| `c12-raw-final-s24-toolchain-fix/results.tsv` | 6 | no | 6 | 5 (extra command column) |

So for **this** file the answer is: **7 rows × 4 columns, zero header rows.** The canonical sibling is
the only one with a header, and it is also the source used above for the column names.

Scope note: the file's 7 rows include `maturin` (wheel build) and `pytest` (native byte-parity) in
addition to criterion 12's five verification commands (fmt, clippy, test, machete, deny); the row set
therefore documents the whole loop, not only the five criterion steps.

## 6. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; no network call; no `pytest`, `cargo`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `cat -A`, `nl`, `head`, `find`, `git ls-files`, `git status`,
`git log`, and in-memory byte/tab parsing with `.venv/bin/python`.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:24:27Z; values are capture-time.*
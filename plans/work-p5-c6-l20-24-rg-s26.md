# P5-C6-L20-24-RG-S26 — lines 20–24 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** quote lines 20–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded pytest run was **not** re-executed.
**Capture:** 2026-12-18T03:56Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c6 :N` = `phase5-results/c6-loader-pipeline-parity-s24.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`; `prior :N` =
`plans/work-p5-c6-l20-24-re-s26.md` (the largest earlier reproduction of this window).

## 1. Verdict

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 lines / 1,895 bytes**, tracked and clean at
`HEAD` (blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`), SHA-256
`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`. Lines 20–24 are the **tail**
of the record: the pytest summary line, the closing rule of the captured output block, one blank line,
the exit code and the skip/failure verdict.

As a block the five lines are **157 bytes** at byte offsets **1,737–1,893**: **153 content bytes =
153 characters** (the window is pure ASCII, so no multi-byte excess) plus **4** newlines. The file's
own 24th newline terminates L24 and brings the file to 1,895 B; it is outside the block.

Two traps are preserved: **L22 is empty** (0 bytes, zero-width offset range), and **L24 carries a
seven-space run** between `Skip/failure check` and `:` — an internal alignment gap, not trailing
whitespace. No line in the window has leading or trailing spaces, and the file has no tabs and no CR
bytes.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | 1,895 B |
| Lines | 24 (`wc -l` = 24; final newline present; no CR) |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob at `HEAD` | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 07:15:00.089089558Z` |
| Own run window | `2026-12-17T07:14:38Z` → `2026-12-17T07:14:50Z` (`c6 :6–7`), 12 s before the mtime |
| Snapshot | `manifest` entry: 1,895 B, same digest, origin `untracked`; the tree copy at `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` is byte-identical |
| On-disk copies | two: the worktree file and the snapshot tree copy (same digest) |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L20–L24 (tail of the file) |
| Byte offsets in file | 1,737–1,893 inclusive |
| Block bytes | **157** |
| Content bytes | 153 |
| Characters | 153 |
| Multi-byte excess | 0 (pure ASCII; no non-ASCII byte in the window) |
| Newlines inside block | 4 |
| Check | 153 + 0 + 4 = 157 ✅ |
| File bytes incl. L24 terminator | 1,895 |
| Line lengths | L20 19 B · L21 76 B · L22 0 B · L23 12 B · L24 46 B |

## 4. Per-line account (5 rows)

| Line | Chars | Bytes | Byte offsets | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L20 | 19 | 19 | 1,737–1,755 | 0 | 0 |
| L21 | 76 | 76 | 1,757–1,832 | 0 | 0 |
| L22 | 0 | 0 | 1,834–1,834 | 0 | 0 |
| L23 | 12 | 12 | 1,835–1,846 | 0 | 0 |
| L24 | 46 | 46 | 1,848–1,893 | 0 | 0 |

Offsets tile the block exactly: L20 ends at 1,755, its newline occupies 1,756, L21 starts at 1,757;
L22 is empty and its zero-width range sits between the newline at 1,833 and the one at 1,834; L23
starts at 1,835 and ends at 1,846; its newline is 1,847; L24 runs 1,848–1,893.

## 5. Verbatim block (L20–L24, no prefixes)

The block below is the file's own bytes; the newline that follows L24 in the file is outside it.

```text
12 passed in 11.59s
=========================== END FULL TEST OUTPUT ===========================

Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```

## 6. Content walkthrough

- **L20** — `12 passed in 11.59s`: the pytest summary of the criterion-6 run, 12 tests in 11.59 s.
- **L21** — `=========================== END FULL TEST OUTPUT ===========================`:
  the closing rule of the captured-output section opened at `c6 :15` (that opener is 79 B; this closer
  is 76 B, so the rules are not width-matched).
- **L22** — empty.
- **L23** — `Exit code: 0`.
- **L24** — `Skip/failure check       : 0 skipped, 0 failed`: the verdict line, with a seven-space
  alignment gap before the colon. It states no skips and no failures.

Read with the preceding lines, the window is a **pass** record, but that reading depends on `c6 :4`
(`MEMDIO_PARITY_REQUIRE=1 ... -m pytest -q tests/test_loader_pipeline_parity.py`) and `c6 :16–19`,
which are outside this window and are not restated as verified here.

## 7. Cross-checks

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :10` (criterion 6) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0, local-only | ✅ the command at `c6 :4` is that invocation; L23 records exit 0 and L20/L24 record 12 passed with 0 skipped and 0 failed. Not re-executed |
| test file cited by the run | `tests/test_loader_pipeline_parity.py` | ✅ live 18,049 B, SHA-256 `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0`, equal to its `manifest` entry |
| `INDEX :16` (row 6) | Loader contract; artifact `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16); **PENDING** | ⚠️ the row names a 16-file contract matrix, **not** this pipeline-parity record, and it is still PENDING; the row was not re-scored here (read-only), so it is reported as a register/artifact-name mismatch, not corrected |
| `manifest` | snapshot membership | ✅ entry present: 1,895 B, same digest, origin `untracked` — i.e. the file was untracked at the 2026-12-17T07:51:12Z capture and is tracked now at `HEAD` (commit `e1b9066`, 2026-12-17T10:41:26Z), so the recorded origin is a capture-time fact, not a current one |
| `c6 :9` | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | ✅ that digest is `phase5-results/source-snapshot-s24/manifest.json` (211,935 B), the **earlier** snapshot, not the final one (`b3944c7e…`); the earlier manifest is itself an entry in `manifest` with exactly that digest. The header is therefore consistent with an earlier snapshot, and this record is not paired to the final-s24 manifest digest |
| `prior :12–18` | same 24-line / 1,895-byte file with the same digest | ✅ unchanged |

## 8. Earlier reproductions of this window

Five earlier reports quote this window: `work-p5-c6-l20-24-qf`, `-qv`, `-ra`, `-re`, `-ri`
(all `-s26.md`, 582–2,403 B). Every one carries **one fenced block that is byte-identical to the
live 157-byte window** (5 of 5 exact; none needs `N|` prefix stripping). `re` and `ri` are the same
length (2,403 B) but differ in bytes (SHA-256 `472682df…` vs `80de7910…`), so they are two
distinct documents, not duplicates.

## 9. Read-only statement

This report is `plans/work-p5-c6-l20-24-rg-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`, `show`). No
cargo, maturin, pytest, grep evidence run or benchmark command was executed; the recorded pytest run
was quoted, not repeated. The only side effect is a best-effort `memdio encode` attempt for session
memory (reported in the task summary, not treated as evidence here).

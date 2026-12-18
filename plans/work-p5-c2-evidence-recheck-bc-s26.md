# P5-C2-EVIDENCE-RECHECK-BC-S26 — `c2-byte-parity-final-s24.txt` re-measured live (size/sha/lines/exit lines)

**Capture cutoff: 2026-12-17 18:07:15Z** (three earlier independent reads — 17:50:34Z, 17:58:03Z, 18:00:14Z — all
identical). Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, and
**the byte-parity test was not re-run** — this is a re-measurement of the recorded evidence, not an execution.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Identity, measured 18:07:15Z

`phase5-results/c2-byte-parity-final-s24.txt`:

* **7,551 B** (`stat -c %s`).
* **148 lines** — `wc -l` = 148 **and** `awk END{NR}` = 148: every line newline-terminated (no C16-style truncation).
* SHA-256 **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** — the "b3edf050" short form quoted
  across the C2 chain expands exactly.
* Git: `git ls-files` → **1 (tracked)**; `git status --porcelain --` → **empty (clean)**; not gitignored.
* mtime **2026-12-17 07:52:13Z**, equal to the file's own header stamp `# UTC evidence header captured:
  2026-12-17T07:52:13Z` → file has not been touched since capture.
* Header pins: run command `cargo test --locked --test byte_parity` from `memdio-rs` (lines 55–59, window
  07:52:11Z→07:52:13Z), HEAD `64fae9be…71062e` (line 4; re-checked at 18:10:30Z as an **ancestor** of the current
  HEAD `e1b9066`), host `a7yr9xquq7` / Debian 12, frozen snapshot `p5-final-s24-20261217T075112Z-faa149c6`
  (manifest sha `b3944c7e…`, 1,542 entries = 527 tracked + 1,014 untracked + 1 native `.so`, 30,602,759 B), native
  `.so` sha `d70bd1e9…b8bfd6a5` @ 9,188,200 B, snapshot self-verification `RESULT: PASS`.

## 2. Exit lines and verdict, verbatim with line numbers

| Line | Content |
|---|---|
| `:60` | `exit code: 0` — the single run's exit status |
| `:142` | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| `:146–147` | `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` |
| `:148` | `C2-VERDICT=PASS` — final line; `grep -c 'C2-VERDICT=FAIL'` = **0** |

Four exit-bearing lines, all mutually consistent (exit 0 both per-run and in summary; 72/0/0 test tally), and
consistent with the run window (:58–:59) and the byte count of captured stdout+stderr (`output_bytes=3010`).

## 3. Cross-file arithmetic (why two sizes circulate)

Three live C2 records: final **7,551 B** + `c2-byte-parity-s24.txt` + `c2-byte_parity-ubuntu.txt` = **16,338 B**.
The superseded report figures 7,521 B / 16,308 B (each exactly 30 B lower, of an earlier capture of the same run)
were corrected to 7,551 / 16,338 by `review-work-p5-c2-hash-s26.md:17–20` (CHANGES_REQUESTED, 13:55:12Z);
`work-p5-c2-evidence-command-y-s26.md` still carries the stale pair. Live settles it in favour of the corrected
values. No `macos`-flavoured C2 artifact exists (`ls phase5-results | grep -ci macos` = 0) — the three-file set is
final + s24 + ubuntu only.

## 4. Verdict

**Recheck passes on every claimed dimension at 18:07:15Z: 7,551 bytes, 148 newline-terminated lines, SHA-256
`b3edf050…47d757`, tracked and porcelain-clean, with exit markers `exit code: 0` (`:60`, `:147`),
`72 passed; 0 failed` (`:142`) and `C2-VERDICT=PASS` (`:148`) all present and mutually consistent.** Caveats:
(1) PASS is the recorded verdict at capture, not a fresh run — criterion 13's CI parity leg still has 0 successful
runs on the branch; (2) docs quoting 7,521 B are stale, corrected in-channel at 13:55:12Z, and `INDEX`-level C2
bookkeeping should be refreshed alongside the c12/c16 rows noted in sibling reports.

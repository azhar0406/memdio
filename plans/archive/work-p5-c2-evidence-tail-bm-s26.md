# P5-C2-EVIDENCE-TAIL-BM-S26 — L140–148 of `c2-byte-parity-final-s24.txt`, verbatim, with hashes

**Capture cutoff: 2026-12-17 18:18:02Z** (block hash recomputed twice, identical; file itself re-read five times
today, all reads byte-identical). Read-only: only this file written; no source/plan/evidence edit, no Git mutation,
no benchmark, no test re-run. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Source identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 B** — tracked (`git ls-files`→1), `git status --porcelain` clean, mtime 07:52:13Z = in-file capture stamp |
| Lines | **148** (`wc -l` = `awk END{NR}` = 148) → L140–148 is the file's **tail**, ending on its last line |
| SHA-256 (whole file) | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| SHA-256 of L140–148 alone | `9619a1359d8472bba6320aad89dfcf019daae4fa837b614a85ed2e8fbb486e21` (recompute: `sed -n '140,148p' <file> \| sha256sum`) |

## 2. L140–148 verbatim (9 lines; `cat -A` verified: pure ASCII, bare LF endings, no trailing spaces, no CR)

```text
test s8_framed_outputs_match_goldens ... ok

test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s


================================================================================
VERIFY SUMMARY:
  run 1: exit code 0; output_bytes=3010
  C2-VERDICT=PASS
```

Line-by-line map: L140 last test line (`s8_framed_outputs_match_goldens … ok`); L141 blank; L142 cargo's summary
line (`72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`); L143–144 blank; L145 an
80-character `=` rule; L146 `VERIFY SUMMARY:` header; L147 per-run record `exit code 0; output_bytes=3010`;
L148 `C2-VERDICT=PASS` — the final line, newline-terminated.

## 3. Consistency checks against the rest of the file

* `output_bytes=3010` (L147) vs the whole transcript at 7,551 B: the header block (L1–54) plus captured
  stdout+stderr is exactly the run's own output size plus the wrapper — no contradiction (the `3010` figure is the
  captured stdout+stderr section only; `Compiling …` lines visible at `:62` are part of it).
* Test tally: cargo reports `72 passed` (L142) and the file shows zero `FAILED`/`error[` lines; `grep -c
  'C2-VERDICT=FAIL'` = 0. The run window `:58–59` (07:52:11Z→07:52:13Z) is consistent with `finished in 0.04s`
  for the final binary plus compile cache reuse.
* HEAD pin at L4 (`64fae9be…`) verified an ancestor of live HEAD `e1b9066` at 18:10:30Z.

## 4. Verdict

**The nine tail lines reproduce exactly and their block hash `9619a135…486e21` re-derives the quote.** The tail is
the strongest nine lines of the artifact: cargo's green summary, the per-run exit-0 record, and `C2-VERDICT=PASS`
as the closing line, all on a tracked, clean, frozen file. No defect in L140–148; the known C2 documentary issues
(stale 7,521/16,308 pair in one report) sit in other documents, not here. Recorded verdict remains local — CI
criterion 13 still has 0 successful runs on the branch.

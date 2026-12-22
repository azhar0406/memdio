# P5-C2-EVIDENCE-FACTS-QS-S26 — live verification of the C2 byte-parity final tail

**Capture:** 2026-12-18T03:25:13Z (UTC, s26) · `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Scope:** read-only — only this report file written; no source/plan/review/evidence edits, no
Git-mutating command, no build/test/benchmark, no re-run of the recorded `cargo test`, no network call.
**Baseline tracked changes** (untouched): ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` failed with "database is locked" before capture; reported here and
not retried destructively.

## 1. Identity — VERIFIED against the live file and its HEAD blob

`phase5-results/` contains three C2 candidates (`c2-byte-parity-final-s24.txt` 7,551 B,
`c2-byte-parity-s24.txt` 4,249 B, `c2-byte_parity-ubuntu.txt` 4,538 B). Only
**`phase5-results/c2-byte-parity-final-s24.txt`** matches the requested **148 lines / 7,551 B /
sha `b3edf050…`**:

| Check | Requested | Live at 03:25:13Z | Verdict |
|---|---|---|---|
| bytes | 7,551 B | `stat -c %s` = **7551**; Python `len(bytes)` = **7551**; HEAD blob `git cat-file -s` = **7551** | **VERIFIED** |
| lines | 148 | `wc -l` = **148**; LF count = **148**; Python `splitlines()` = **148**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`; identical from `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD` empty | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:52:13Z** (`275746618` ns) | frozen |

## 2. Tail — VERIFIED verbatim (lines 145–148 are the last four lines)

```
145  ================================================================================
146  VERIFY SUMMARY:
147    run 1: exit code 0; output_bytes=3010
148    C2-VERDICT=PASS
```

Byte checks: line 145 is exactly 80 `=` characters; lines 147–148 each begin with two spaces
(`cat -A` shows trailing `$` on each line); line 148 is terminal (no content after it; file ends in LF).
Preceding context: line 139 `test s1_headers_match_goldens_for_all_vectors ... ok`, line 140
`test s8_framed_outputs_match_goldens ... ok`, blank line 141, line 142
`test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`,
blank lines 143–144 (two blank lines before the separator).

## 3. Provenance header (L1–L14) — self-consistent

L1 names `CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity)` and
`FINAL FREEZE s24`; L3–L6 give branch `phase5-parity`, recorded HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`, host `a7yr9xquq7` (protected instance, cited
as data only), Debian 12; L7 capture time `2026-12-17T07:52:13Z` equals the live mtime; L8–L14 give
snapshot `phase5-results/source-snapshot-final-s24`, `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`,
`manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`,
`manifest.sha256 matches: True`, `identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`,
`entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, and
`snapshot self-verification: RESULT: PASS`.

## 4. Scope limit

This verifies the stored artifact (size, line count, digest, Git identity, tail bytes, header
consistency) on 2026-12-18; it does not re-execute the test and does not widen the record's scope
(single host/toolchain, recorded at HEAD `64fae9b`). The Ubuntu companion is a separate artifact.

## Verdict

**VERIFIED.** `phase5-results/c2-byte-parity-final-s24.txt` is live at **7,551 B / 148 LF lines**
(0 CR, fully terminated), sha256
`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (prefix `b3edf050`), equal to its
HEAD blob, tracked mode 100644 and clean; tail line 148 is `  C2-VERDICT=PASS`.

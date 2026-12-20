# P5-C9-GREP-RERUN-Q-S26 — size, lines, SHA-256 + last 5 lines of c9-no-tolerance-grep.txt

**Task:** Record the file size, line count and SHA-256 of
`phase5-results/c9-no-tolerance-grep.txt` and its last 5 lines live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the criterion-9 inverted grep was **not** re-executed (the task name "rerun" is honored
by static re-measurement of the recorded evidence only).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Lines (`wc -l`) | **13** |
| Bytes (`wc -c` / `stat %s`) | **720** |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| mtime | 2026-12-16 18:45:20Z |
| mode | 0644 |
| Git | tracked, clean |
| Trailing byte | `\n` (file ends with a newline, so `wc -l` = 13 is the true line count) |

## 2. Last 5 lines (L9–L13), byte-exact

| Line | Content |
|---:|---|
| L9 | `is out of scope and was not scanned.` |
| L10 | (blank) |
| L11 | `Exit code: 0 (expected: inverted grep found no matches)` |
| L12 | `Output:` |
| L13 | `    (no output — empty match set)` |

## 3. Cross-check against full file

- **L1** `Exact command (run from /home/node/work/memdio):`, **L2** the criterion-9 inverted grep
  `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py
  tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`.
- **L3** Tool (`grep 3.8`, `bash 5.2.15`), **L4** Host (`Debian 12`), **L5** UTC
  (`2026-12-16T18:45:09Z`).
- **L7–L9** Scope note (verbatim file set; `tests/test_rust_dsp_cross_language.py` out of scope,
  not scanned).
- **L11** `Exit code: 0` and **L13** empty match set — the inverted grep found nothing, which is the
  PASS signal for "no numeric-tolerance predicates".

## 4. Conclusion

`phase5-results/c9-no-tolerance-grep.txt` is **720 bytes / 13 lines**, SHA-256
`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, tracked and clean (mtime
2026-12-16 18:45:20Z). Its last 5 lines (L9–L13) are recorded byte-exact above: a scope note, a
blank, then `Exit code: 0 (expected: inverted grep found no matches)` / `Output:` / `(no output —
empty match set)`. All values re-measured live and consistent with the recorded c9 evidence.
**0 defects.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark; the criterion-9 grep was not re-run.*
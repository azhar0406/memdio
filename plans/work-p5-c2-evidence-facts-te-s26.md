# P5-C2-EVIDENCE-FACTS-TE-S26 — live verification of the C2 byte-parity final record (148 lines / 7,551 B)

**Capture:** 2026-12-18T06:23:22Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded cargo/pytest commands, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c2-byte-parity-final-s24.txt`**:

| Property | Requested | Live at 06:23:22Z | Verdict |
|---|---|---|---|
| bytes | 7,551 B | `stat -c %s` = **7551**; Python `len(bytes)` = **7551**; `git cat-file -s HEAD:<path>` = **7551** | **VERIFIED** |
| lines | 148 | `wc -l` = **148**; LF count = **148**; Python `splitlines()` = **148**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `b3edf050…` | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644** (blob `bf78e7d4…11c3`); `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:52:13Z** (`275746618` ns) | frozen |
| snapshot copies | — | only the live file exists under `phase5-results` (`find` returns 1 path); no snapshot copy and **0** manifest hits in either `source-snapshot-final-s24/manifest.json` or `source-snapshot-s24/manifest.json` | recorded |

Related `c2-*.txt` candidates in `phase5-results/` (not requested): `c2-byte-parity-s24.txt` 4,249 B
and `c2-byte_parity-ubuntu.txt` 4,538 B; the requested triple 148 lines / 7,551 B / sha `b3edf050…`
uniquely selects `c2-byte-parity-final-s24.txt`.

## 2. Content — VERIFIED tail (lines 145–148) and end-of-file

The file ends with LF (last 10 bytes `b'DICT=PASS\n'`), L148 is the last line, nothing follows it.

```
145  ================================================================================
146  VERIFY SUMMARY:
147    run 1: exit code 0; output_bytes=3010
148    C2-VERDICT=PASS
```

Surrounding tail context (verified verbatim):

- L139 `test s1_headers_match_goldens_for_all_vectors ... ok`
- L140 `test s8_framed_outputs_match_goldens ... ok`
- L141 blank
- L142 `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`
- L143–L144 blank
- L145 separator line (80 `=`), L146 `VERIFY SUMMARY:`, L147 two-space-indented
  `run 1: exit code 0; output_bytes=3010`, L148 two-space-indented **`C2-VERDICT=PASS`**.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` L12 names the criterion-2 evidence as
`c2-byte_parity-{ubuntu,macos}.txt` (2) + `ci/<run-id>/byte_parity-{os}.log`, marked "PRESENT
(ubuntu)" with macOS PENDING; `INDEX.md` has no row for the later
`phase5-results/c2-byte-parity-final-s24.txt` record (nor for `c2-byte-parity-s24.txt`). Flagged only;
no file edited.

## 4. Limits

Verifies the stored artifact (identity, Git state, tail content, end-of-file); does not re-execute the
recorded commands or adjudicate criterion-2 acceptance.

## Verdict

**VERIFIED.** `phase5-results/c2-byte-parity-final-s24.txt` is live at **7,551 B / 148 LF lines** (0 CR,
fully terminated), sha256
**`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (prefix `b3edf050`), equal to
its HEAD blob, tracked mode 100644 and clean, mtime 2026-12-17 07:52:13Z; its tail (L145–L148) ends
with `VERIFY SUMMARY:`, `run 1: exit code 0; output_bytes=3010`, and `C2-VERDICT=PASS` (no final
newline issue; file ends LF).

# P5-C2-EVIDENCE-FACTS-RZ-S26 — live verification of the C2 byte-parity final record tail

**Capture:** 2026-12-18T04:40:03Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded `cargo test`, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 1. Requested identity — VERIFIED live

Three `c2-*.txt` candidates exist in `phase5-results/`; only
**`phase5-results/c2-byte-parity-final-s24.txt`** matches the requested **148 lines / 7,551 B / sha
`b3edf050…`** triple (others: `c2-byte-parity-s24.txt` 4,249 B; `c2-byte_parity-ubuntu.txt` 4,538 B):

| Property | Requested | Live at 04:40:03Z | Verdict |
|---|---|---|---|
| bytes | 7,551 B | `stat -c %s` = **7551**; Python `len(bytes)` = **7551**; `git cat-file -s HEAD:<path>` = **7551** | **VERIFIED** |
| lines | 148 | `wc -l` = **148**; LF count = **148**; Python `splitlines()` = **148**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `b3edf050…` | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty; index blob `bf78e7d4…11c3` | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:52:13Z** (`275746618` ns) | frozen |
| snapshot copy | absent | `find phase5-results -path '*c2-byte-parity-final-s24.txt'` (1 hit = the working-tree file only); `grep -c` in both manifests = **0** / **0** (exit 1) | **not in snapshots** |

**Snapshot nuance:** the final-s24 snapshot freeze is 07:51:12Z; this record was written at
07:52:13Z, one minute later, so it has no snapshot copy and no manifest entry. It is tracked at HEAD
in the working tree only.

## 2. Tail and markers — VERIFIED verbatim

Last four lines (L145–L148):

```
145  ================================================================================
146  VERIFY SUMMARY:
147    run 1: exit code 0; output_bytes=3010
148    C2-VERDICT=PASS
```

Byte checks: L145 is exactly 80 `=` characters; L147–L148 start with two spaces; file ends in LF at
L148 and nothing follows. Preceding context: L139
`test s1_headers_match_goldens_for_all_vectors ... ok`, L140
`test s8_framed_outputs_match_goldens ... ok`, L141 blank, L142
`test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`,
L143–L144 blank (two blanks) before the L145 rule.

Header L1–L14 (verified): L1 criterion-2 title `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test
--locked --test byte_parity) (FINAL FREEZE s24)`; L2–L6 repo `/home/node/work/memdio`, branch
`phase5-parity`, recorded HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`, host
`a7yr9xquq7` (protected, data only), OS Debian GNU/Linux 12 (bookworm); L7 UTC header
`2026-12-17T07:52:13Z` (equals live mtime); L8–L14 frozen snapshot
`phase5-results/source-snapshot-final-s24`, `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`,
`manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`,
`manifest.sha256 matches: True`, `identity_digest:
faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, `entries: 1542 (527 tracked,
1014 untracked, 1 native .so), total_bytes=30602759`, `snapshot self-verification: RESULT: PASS`.

## 3. Limits

Verifies the stored artifact (identity, Git state, verbatim tail/header) and documents its absence
from snapshots. Does not re-execute the recorded test run or extend its single-host scope.

## Verdict

**VERIFIED.** `phase5-results/c2-byte-parity-final-s24.txt` is live at **7,551 B / 148 LF lines**
(0 CR, fully terminated), sha256
**`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (prefix `b3edf050`), equal to
its HEAD blob, tracked mode 100644 and clean, mtime 2026-12-17 07:52:13Z; tail ends with
`run 1: exit code 0; output_bytes=3010` and `C2-VERDICT=PASS`.

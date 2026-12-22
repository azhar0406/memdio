# P5-C2-EVIDENCE-FACTS-RL-S26 — live verification of the C2 byte-parity final record tail

**Capture:** 2026-12-18T04:06:43Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded `cargo test`, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Three `c2-*.txt` candidates exist in `phase5-results/`; the requested **148 lines / 7,551 B / sha
`b3edf050…`** triple uniquely selects `phase5-results/c2-byte-parity-final-s24.txt`:

| Property | Requested | Live at 04:06:43Z | Verdict |
|---|---|---|---|
| bytes | 7,551 B | `stat -c %s` = **7551**; Python `len(bytes)` = **7551**; `git cat-file -s HEAD:<path>` = **7551** | **VERIFIED** |
| lines | 148 | `wc -l` = **148**; LF count = **148**; Python `splitlines()` = **148**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `b3edf050…` | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:52:13Z** (`275746618` ns) | frozen |

Other c2 candidates (not the target): `c2-byte-parity-s24.txt` 4,249 B and
`c2-byte_parity-ubuntu.txt` 4,538 B.

**Snapshot nuance:** there is **no** snapshot copy of this file under `source-snapshot-final-s24/` or
`source-snapshot-s24/`, and neither manifest lists `c2-byte-parity-final-s24.txt` (grep empty). The
final-s24 snapshot freeze is `07:51:12Z`; this record was written at `07:52:13Z`, one minute later. It
is tracked at HEAD in the working tree only; this report claims no snapshot copy.

## 2. Tail and markers — VERIFIED verbatim

Last four lines of the 148-line file (L145–L148):

```
145  ================================================================================
146  VERIFY SUMMARY:
147    run 1: exit code 0; output_bytes=3010
148    C2-VERDICT=PASS
```

Byte checks: line 145 is exactly 80 `=` characters; lines 147–148 start with two spaces; file ends
with LF at L148 and nothing follows. Preceding context: L139
`test s1_headers_match_goldens_for_all_vectors ... ok`, L140
`test s8_framed_outputs_match_goldens ... ok`, L141 blank, L142
`test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`,
L143–L144 blank (two blanks) before the rule at L145.

Provenance header (L1–L14, verified verbatim): L1 criterion-2 title `RUST BYTE-PARITY TEST (cargo test
--locked --test byte_parity) (FINAL FREEZE s24)`; L3–L6 branch `phase5-parity`, recorded HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`, host `a7yr9xquq7` (protected, data only),
Debian 12; L7 `UTC evidence header captured: 2026-12-17T07:52:13Z` (equals live mtime); L8–L14 frozen
snapshot `phase5-results/source-snapshot-final-s24`, `snapshot_id
p5-final-s24-20261217T075112Z-faa149c6`, `manifest.json sha256:
b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, `manifest.sha256 matches: True`,
`identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, `entries: 1542 (527
tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, `snapshot self-verification: RESULT: PASS`.

## 3. Limits

Verifies the stored artifact (identity, Git state, verbatim tail/header). Does not re-execute the test
run, does not extend the recorded single-host scope, and notes the file's absence from snapshots.

## Verdict

**VERIFIED.** `phase5-results/c2-byte-parity-final-s24.txt` is live at **7,551 B / 148 LF lines**
(0 CR, fully terminated), sha256
**`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (prefix `b3edf050`), equal to
its HEAD blob, tracked mode 100644 and clean, mtime 2026-12-17 07:52:13Z; tail ends with
`run 1: exit code 0; output_bytes=3010` and `C2-VERDICT=PASS`.

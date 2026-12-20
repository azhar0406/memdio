# P5 C4 — evidence-file facts, second pass (qo, s26)

**Task:** verify live that `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` is
2,818 B and `…-USE_RUST1.txt` is 2,817 B, each 34 lines; write
`plans/work-p5-c4-evidence-facts-qo-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark or pytest run.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`;
other agents' ` M status.md` / ` M memdio-issues.md` were not touched.

---

## 0. Verdict

**Both files are exactly as stated.**

| File | Bytes | Lines | Verdict |
|---|---:|---:|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818** | **34** | **VERIFIED** |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817** | **34** | **VERIFIED** |

| Property | RUST0 | RUST1 |
|---|---|---|
| `stat -c %s` | 2,818 | 2,817 |
| `wc -l` / `wc -c` | 34 / 2,818 | 34 / 2,817 |
| `awk END{NR}` | 34 | 34 |
| Last byte | `\n` | `\n` |
| SHA-256 | `8787971e9884…d42b748b` | `8d94c63ba0a6…3485f246` |
| Git blob | `46270b042a10…15c42d98` | `0b56d602425c…c93f09717` |
| Tracked / dirty | yes / no | yes / no |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |

The pair differs by exactly one byte, which the content explains: `12 passed in 14.66s` (RUST0) vs
`12 passed in 9.34s` (RUST1). Both files are 34 lines with a trailing newline.

## 1. Cross-checks

| Check | Result |
|---|---|
| Both files are the complete local C4 set | `phase5-results/c4-*` lists exactly these two; `phase5-results/INDEX.md:14` lists the same pair as **PRESENT (local Debian py3.11)** |
| Snapshot copies | both present under `phase5-results/source-snapshot-final-s24/tree/phase5-results/` with byte-identical SHA-256; none in `source-snapshot-s24/tree` (that snapshot predates the capture) |
| Header facts | recorded `2026-12-17T04:35:06Z`; interpreter `Python 3.11.2` (matches `.venv/bin/python`); `pytest 9.2.0` (matches the installed package) |
| Test set | the referenced `tests/test_codec_parity_matrix.py` exists (22,337 B) and defines the 12 named tests; both output blocks show `12 passed` and `Exit code: 0` |
| Skip rule | `skipped` count inside the `--- BEGIN FULL OUTPUT ---` block is 0 in both files; the three whole-file hits are the author's own footer wording |

No pytest run was performed: re-running would generate new evidence rather than verify the recorded
bytes, and the task is the size/line fact set.

## 2. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git ls-files -s`, `git status`, `ls`, `grep`,
`sed`, `awk`, `od`, `.venv/bin/python --version` and a read-only `import pytest` version print.
Caveat: the worktree is shared; both files are tracked and clean, so any later change would appear in
`git status`.

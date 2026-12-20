# P5 C15 — parity doc/test filename set-equality evidence facts (rm, s26)

**Task:** verify live that `phase5-results/c15-parity-doc-set-equality.txt` is 2,342 B / 41 lines with
SHA-256 prefix `5d62a968`; write `plans/work-p5-c15-evidence-facts-rm-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. Both recorded checks
were re-executed read-only (they print and exit, write nothing).
**Capture:** 2026-12-18T04:11–04:14Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c15 :N` = `phase5-results/c15-parity-doc-set-equality.txt`.

---

## 0. Verdict

**The record is exactly as stated: 2,342 bytes, 41 lines, SHA-256 `5d62a968…` — and its PASS
reproduces today.**

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Bytes | **2,342** (`stat -c %s`, `wc -c`, `git cat-file -s`, two snapshot copies — all agree) |
| Lines | **41** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** (prefix `5d62a968`) |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-16 18:45:20 |
| Snapshot copies | **both** trees, 2,342 B each, identical SHA-256 |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 2,342 B | **VERIFIED** | Four independent readings return 2,342 |
| K2 41 lines | **VERIFIED** | `wc -l` 41, `awk END{NR}` 41, `grep -c ""` 41; LF-terminated |
| K3 SHA-256 starts `5d62a968` | **VERIFIED** | Full digest `5d62a9689d47…59d0f3df`; both snapshot copies carry it |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `2adfcc8e…` from `dfdef82`; porcelain empty; mtime 2026-12-16 18:45:20Z |
| K5 The record answers criterion 15's two-part proof (`c15` whole file) | **VERIFIED** | `plans/phase5-exit-criteria.md:19` asks for "a set-equality check [that] confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no 'approximate parity' wording". The record contains exactly those two checks and nothing that goes beyond them |
| K6 Command 1 is a genuine two-direction set comparison (`c15 :1–20`) | **VERIFIED** | It reads `PARITY.md`, extracts `tests/test_[A-Za-z0-9_]+\.py`, globs `tests/test_*parity*.py`, intersects the listing with that glob, computes `missing = actual - listed` and `extra = listed_parity - actual`, and exits 1 if either is non-empty |
| K7 Set equality reproduces today, with the same numbers | **VERIFIED** | Re-ran the exact check: `listed(all)` = **6** files, `listed ∩ parity-glob` = **4**, `actual` = **4**, `missing` = `[]`, `extra` = `[]`, `SET EQUALITY: PASS`, exit 0 — identical to `c15 :28–34` |
| K8 The forbidden-wording gate reproduces (`c15 :21–22,:36–38`) | **VERIFIED** | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` returns **no output and exit status 1**, exactly the recorded `(no output — empty match set)` / `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| K9 Header fields match live (`c15 :23–25`) | **VERIFIED** | `.venv/bin/python --version` → 3.11.2; `grep --version` → `grep (GNU grep) 3.8`; `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`; host line names `Debian GNU/Linux 12 (bookworm)` / `Linux 7.0.0-38-generic x86_64`; `UTC timestamp 18:45:12Z` is 8 s before the 18:45:20Z file write |
| K10 Every filename the record lists really exists on disk | **VERIFIED** | All six — `test_codec_determinism.py`, `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`, `test_rust_dsp_cross_language.py` — are present; no listed-but-missing file |
| K11 The document it measures is unchanged since capture | **VERIFIED** | `PARITY.md` blob `ff9e3e83…` is identical at `64fae9b`, HEAD and in the worktree; mtime 2026-12-16 12:49, i.e. already final before the 18:45Z run. So the PASS is not a stale-artifact accident |
| K12 The record's verdict text states only what its own output shows (`c15 :40–41`) | **VERIFIED** | "filenames listed in PARITY.md equal the existing `tests/test_*parity*.py` files in both directions; no 'approximate parity' wording in PARITY.md" — both clauses are exactly the two outputs above, with no broader claim |

**Count:** 12 of 12 claims verified (K7/K8 by read-only re-execution, K11 by blob comparison), 0
partial, 0 wrong. Three notes (D1–D3).

## 1. Shape of the record (41 lines)

| Lines | Content |
|---|---|
| 1–20 | `Exact command 1` — the inline Python set-equality script (read, extract, glob, intersect, both-direction diff, PASS/FAIL and `sys.exit(1)`) |
| 21–22 | `Exact command 2` — `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| 23–25 | Tool versions (Python 3.11.2, grep 3.8, bash 5.2.15), host OS, UTC timestamp |
| 27–34 | Set-equality output: `listed` (6), `listed ∩ parity-glob` (4), `actual` (4), `missing []`, `extra []`, `SET EQUALITY: PASS`, `Exit code 1: 0` |
| 36–38 | Forbidden-wording output: empty set, `Exit code 2: 1` with the explanation that grep's no-match code is the expected pass |
| 40–41 | `Verdict: PASS` with the two clauses restated |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The record carries no evidence-file path line and no criterion reference; it identifies itself only through its two commands. Also the exit-code labels (`Exit code 1: 0`, `Exit code 2: 1`) mean "command 1 / command 2", so a reader can misread the second as a failure: it is the expected grep no-match, and the record does explain that inline |
| D2 | Minor | `phase5-results/INDEX.md` is stale about this artifact: row 15 calls it **PRESENT, INCOMPLETE HEADER**, "Untracked", "Missing … tool version/host/UTC" (`:25`, repeated at `:42`, `:51`, `:70`, `:80`), while the header has carried versions, host OS and UTC since 2026-12-16 and the file is tracked since `dfdef82`. `INDEX.md:5`'s "only `local-evidence.md` and `INDEX.md` committed" is stale too |
| D3 | Informational | `PARITY.md` legitimately lists six test files while the criterion's glob matches four: `tests/test_codec_determinism.py` and `tests/test_rust_dsp_cross_language.py` are parity-adjacent but outside `tests/test_*parity*.py`. The record handles this correctly by intersecting (`listed ∩ parity-glob`) before comparing, and labels the two sets distinctly; only a careless reading of "listed (all)" could suggest a mismatch |

Nothing in the fact set depends on the snapshots or the index: the file is tracked and clean, both checks
reproduce byte-for-byte from the current tree, and the document being measured has not changed since
before the capture.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git hash-object`, `git log`, `git status`, `ls`, `grep`, `awk`, `od`,
`.venv/bin/python --version`, `grep --version`, `bash --version`, a read-only re-execution of the
recorded set-equality script (no file is written by it) and a read-only re-run of the recorded
forbidden-wording grep. Caveats: (a) the worktree is shared and volatile, so HEAD and index states are
point-in-time; (b) the record is tracked and clean, so any later edit would appear in `git status`;
(c) the set-equality PASS is a statement about today's `PARITY.md` and today's `tests/` directory, and
`PARITY.md` has not changed since 2026-12-16 12:49, which is why it matches the capture.

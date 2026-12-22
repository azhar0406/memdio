# P5 C15 — parity documentation set-equality evidence facts (rt, s26)

**Task:** verify live that `phase5-results/c15-parity-doc-set-equality.txt` is 2,342 B / 41 lines with
SHA-256 prefix `5d62a968`; write `plans/work-p5-c15-evidence-facts-rt-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. Both recorded checks
were re-executed read-only: the set-equality program (stdlib only — reads `PARITY.md`, globs `tests/`)
and the forbidden-wording grep.
**Capture:** 2026-12-18T04:34–04:44Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c15 :N` = `phase5-results/c15-parity-doc-set-equality.txt`.

---

## 0. Verdict

**The record is exactly as stated — 2,342 bytes, 41 lines, SHA-256 `5d62a968…` — and both of its checks
reproduce today: the set equality passes with empty `missing`/`extra` sets, and the forbidden-wording
grep finds nothing (exit 1, no output).**

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Bytes | **2,342** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **41** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** (prefix `5d62a968`) |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 |
| Snapshot copies | **both** trees, same digest; s24 manifest 1 entry, final manifest **2** entries (the record plus the s24 tree's nested copy) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 2,342 B | **VERIFIED** | Four independent readings return 2,342 |
| K2 41 lines | **VERIFIED** | `wc -l` 41 and `awk END{NR}` 41; LF-terminated |
| K3 SHA-256 starts `5d62a968` | **VERIFIED** | Full digest `5d62a9689d47…59d0f3df` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `2adfcc8e…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 2026-12-16 18:45:20.384Z |
| K5 Present in **both** snapshot trees | **VERIFIED** | Both `tree/` copies are 2,342 B with sha `5d62a968…`; s24 manifest 1 matching entry, final manifest 2 (record + nested s24 copy) |
| K6 Command 1 still passes (`c15 :1–20,:27–34`) | **VERIFIED (re-execution)** | Re-ran the program: `listed` = the same 6 files, `listed ∩ parity-glob` = the same 4, `actual` = the same 4, `missing []`, `extra []`, `SET EQUALITY: PASS`, exit **0** — line for line what `c15 :28–34` records, including `Exit code 1: 0` |
| K7 Command 2 still passes (`c15 :21–22,:36–38`) | **VERIFIED (re-execution)** | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → no output, exit **1**, matching `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`; `PARITY.md` has **0** occurrences of `approximate` in total |
| K8 The four parity files are the whole parity glob | **VERIFIED** | `glob('tests/test_*parity*.py')` returns exactly `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` — 4 files, identical to `c15 :29–30` |
| K9 All six listed test files exist on disk (new check) | **VERIFIED** | Besides the 4 parity files, `listed` contains `tests/test_codec_determinism.py` and `tests/test_rust_dsp_cross_language.py` (26,423 B); **6/6 exist**, so the document names no test file that is missing — the set-equality is not passing around a stale entry |
| K10 Both inputs are pinned and identical everywhere (new check) | **VERIFIED** | `PARITY.md` = **14,688 B**, sha256 **`bc324e92e2…`**, blob **`ff9e3e837a`** — the same blob at `64fae9b`, HEAD and in the worktree, and both manifests pin `14688 / bc324e92e2`. The 4 parity test files are pinned in both manifests with sha256 values that match the live files **4/4** (`32f66104e2`, `ce94813c9e`, `1b7c3a75a8`, `558a16bf8d`) |
| K11 Tool versions (`c15 :23`) | **VERIFIED** | `.venv/bin/python -VV` → `Python 3.11.2 …`; `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` (the record paraphrases the bash string as `GNU bash 5.2.15(1)-release …`, same numbers) |
| K12 Host OS and kernel (`c15 :24`) | **VERIFIED** | `/etc/os-release` → `Debian GNU/Linux 12 (bookworm)`; `uname -srm` → `Linux 7.0.0-38-generic x86_64` |
| K13 Timing (`c15 :25`, mtime) | **VERIFIED** | Timestamp 2026-12-16T18:45:12Z, file written **8.384 s** later — consistent with running two short commands then composing the record |
| K14 The recorded command text is display-indented, not copy-pasteable (new check, D1) | **VERIFIED as a limitation** | Lines 3–19 carry a 4-space indent for readability; feeding those lines to `python` as a file fails at line 1 with `IndentationError` (exit 1). Removing the indent reproduces `missing []` / `extra []` / `SET EQUALITY: PASS` (exit 0). The same is true of the `-c "` form shown at `:2–20`: the embedded newlines keep the indent, so the published snippet cannot be the exact executed text |

**Count:** 14 of 14 claims verified (K6/K7 by re-execution, K9/K10 by filesystem and manifest
comparison, K14 by running the recorded text both ways), 0 partial, 0 wrong. Four notes (D1–D4).

## 1. Shape of the record (41 lines)

| Lines | Content |
|---|---|
| 1–20 | `Exact command 1`: the stdlib set-equality program (regex over `PARITY.md`, glob over `tests/`, parity-glob intersection, `missing`/`extra`, `SET EQUALITY: PASS` or exit 1) |
| 21–22 | `Exact command 2`: `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| 23–25 | Tool versions (Python 3.11.2, GNU grep 3.8, GNU bash 5.2.15(1)), host OS/kernel, UTC timestamp |
| 27–34 | Set-equality output: 6 listed files, the 4-file intersection, the 4 on disk, `missing []`, `extra []`, `SET EQUALITY: PASS`, `Exit code 1: 0` |
| 36–38 | Forbidden-wording output: empty match set, `Exit code 2: 1` with the reason spelled out |
| 40–41 | `Verdict: PASS` narrative — filenames equal in both directions and no "approximate parity" wording |

There is exactly one C15 record in the repository, and it is the only C15 path `dfdef82` ever committed.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (recorded command is formatted, not literal)** | The command-1 body is indented four spaces for display (`c15 :2–20`). Run verbatim it fails immediately (`IndentationError` at the first `import`), so the record does not contain an executable transcription of what was run; only the dedented form exits 0 with `SET EQUALITY: PASS`. The result is reproducible, but a checker pasting the snippet will see a failure that is formatting, not evidence, and the record gives no warning |
| D2 | **Minor (index description is stale and wrong twice)** | `phase5-results/INDEX.md:25` calls this record **"PRESENT, INCOMPLETE HEADER"** and says "Untracked; … Missing tool version/host/UTC header per plan S3". Both statements are false against live state: the file is **tracked and clean** in `dfdef82` (blob `2adfcc8e…`), and it carries tool versions, host OS/kernel and a UTC timestamp at `:23–25`. The index also asks for "both-direction comm output", which the `missing`/`extra` lines provide in substance |
| D3 | Minor (scope of the equality) | The set equality only compares the parity-glob subset: any *non-parity* test filename in `PARITY.md` could be missing from disk and the check would still print `SET EQUALITY: PASS`. Today all six listed files exist (K9), so no defect exists now, but criterion 15's "documentation matches the suite" is enforced only for `tests/test_*parity*.py` |
| D4 | Informational (batch mtime, no revision pin) | `c11-no-conditional-ecc-grep.txt` and this file share a byte-identical mtime — `2026-12-16 18:45:20.384127561` — so they were written by one batch script in the same instant; each record's own UTC timestamp (18:45:09 and 18:45:12) is the per-check time, and the shared mtime is not independent evidence. Like the C11 record, this one has **no** `HEAD`/branch/repository line (0 matches), so it ties its result to a time rather than a commit. Mitigation: `PARITY.md` and all four parity test files are byte-identical at `64fae9b`, HEAD and in the worktree, and both snapshot manifests pin them |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; the set equality still passes in both directions with empty `missing`/`extra`; the forbidden
wording is absent (0 hits for `approximate`, grep exit 1); every filename the document lists exists; and
both `PARITY.md` and the four parity test files are pinned identically in both snapshots.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git log`, `git status`, `ls`, `grep`, `awk`, `od`,
`sed`, `cmp`, `uname`, `cat /etc/os-release`, `.venv/bin/python -VV`, `grep --version`,
`bash --version`, re-executions of the record's two checks (stdlib-only program reading `PARITY.md` and
globbing `tests/`, plus the forbidden-wording grep), one deliberate run of the recorded indented text
both verbatim and dedented (output only to `/tmp/opencode/`), and manifest parsing with
`.venv/bin/python`. Caveats: (a) the worktree is shared and volatile, so HEAD, status and untracked
counts are point-in-time; (b) the record is tracked and clean, so any later edit would appear in
`git status`; (c) the record predates both snapshots, so it appears once in each tree and twice in the
final manifest.

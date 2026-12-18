# P5 C15 — parity doc set-equality evidence facts (sd, s26)

**Task:** verify live that `phase5-results/c15-parity-doc-set-equality.txt` is 2,342 B / 41 lines with
SHA-256 prefix `5d62a968`; write `plans/work-p5-c15-evidence-facts-sd-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, no test and no benchmark. The record's two
commands were replayed read-only (the set-equality check and the forbidden-wording grep) with
`PYTHONDONTWRITEBYTECODE=1`; `.pytest_cache` was not involved and the three pre-existing tracked
modifications were unchanged before and after.
**Capture:** 2026-12-18T05:08–05:16Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c15 :N` = `phase5-results/c15-parity-doc-set-equality.txt`; criterion 15 =
`plans/phase5-exit-criteria.md:19`; verifier gate 15 = `scripts/phase5_verify.sh:410–432`.

---

## 0. Verdict

**The record is exactly as stated — 2,342 bytes, 41 lines, SHA-256 `5d62a968…` — and both of its checks
reproduce live: the set-equality check returns the same six printed lines byte-for-byte (`SET EQUALITY:
PASS`, exit 0) and the forbidden-wording grep returns no match (exit 1), with PARITY.md containing zero
occurrences of `approximat*` in any form. All four `tests/test_*parity*.py` files are listed in PARITY.md
and all listed parity files exist, in both directions. The record is also the only c-file in this family
that is present in *both* snapshot trees with the same hash, because it predates the s24 capture by ten
hours. Caveats: the printed "Exact command 1" is an indented transcript that must be de-indented to run,
the index row's header complaint is false, and PARITY.md's own prose counts a fifth parity-suite file that
the criterion's glob excludes.**

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Bytes | **2,342** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **41** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** (prefix `5d62a968`) |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 (eight days before capture; identical nanosecond mtime to c9/c10/c11) |
| Snapshot copies | **present in both trees** with sha `5d62a968…`: s24 manifest **1** entry (2,342 B), final manifest **2** entries (the file plus the nested `source-snapshot-s24/tree/…` copy), all 2,342 B |
| Subject document | `PARITY.md`, 14,688 B, sha `bc324e92…`, blob `ff9e3e83…` — **byte-identical** at `64fae9b`, `dfdef82`, HEAD and the worktree, so no doc drift since the record |
| Format | Two numbered "Exact command" transcripts, a tool/host/UTC header, two output blocks and two exit-code lines, then a two-line verdict |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 2,342 B | **VERIFIED** | Four independent readings return 2,342, including both snapshot copies |
| K2 41 lines | **VERIFIED** | `wc -l` 41 and `awk END{NR}` 41; LF-terminated |
| K3 SHA-256 starts `5d62a968` | **VERIFIED** | Full digest `5d62a968…d59d0f3df` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `2adfcc8e…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -- <path>` shows `dfdef82` only; mtime 2026-12-16 18:45:20.384Z |
| K5 Snapshot placement | **VERIFIED, and the strongest of this family** | s24 tree **present**, 1 s24-manifest entry (2,342 B, `5d62a968`); final tree **present**, 2 final-manifest entries (the file and its nested s24 copy). No c-file checked so far is in both trees with the same hash — this one is, because it was written at 18:45 on 12-16 and the s24 capture was 04:34 on 12-17 |
| K6 Command 1 (`c15 :2–20`) is the check that ran | **VERIFIED (re-execution)** | De-indenting the printed block by exactly four spaces and running it yields **rc 0** and output identical to the recorded block on all six lines (see K7). As printed (still indented) it cannot be pasted into a shell — `IndentationError` — so it is a faithful transcript, not a literal copy-paste (D1) |
| K7 Set-equality result (`c15 :28–33`) | **VERIFIED to the byte** | Independent re-implementation prints the same six lines with identical byte lengths (278 / 181 / 200 / 29 / 34 / 18): 6 `tests/test_*.py` listed in PARITY.md, 4 of them matching the parity glob, 4 on disk, `missing []`, `extra []`, `SET EQUALITY: PASS`. The recorded block is byte-identical to a live run of the recorded code |
| K8 Four parity files, both directions | **VERIFIED** | On disk: `test_codec_parity_matrix.py` (12 tests), `test_loader_pipeline_parity.py` (12), `test_native_python_byte_parity.py` (11), `test_parity_native_locator.py` (11). PARITY.md §4 lists all four by name (`:149–:153`); no listed parity file is missing and no on-disk parity file is unlisted |
| K9 The six listed test files all exist | **VERIFIED** | The record prints six `tests/test_*.py` mentions; all six exist as files — the four parity ones plus `tests/test_codec_determinism.py` and `tests/test_rust_dsp_cross_language.py`. There is no broken doc reference |
| K10 Forbidden wording (`c15 :36–38`) | **VERIFIED** | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → **no output, rc 1**. Wider probes also return rc 1: every `approximat*` occurrence (0), and the hyphen/underscore variants `approximate[-_ ]?parity` (0). PARITY.md's six `toleran*` hits (`:36`, `:48`, `:159`, `:188`, `:194`, `:200`) are all negations ("no tolerance predicates", "Zero tolerance", "no tolerance-based parity category") |
| K11 Tool-version line (`c15 :23`) | **VERIFIED** | Live: `Python 3.11.2` (`.venv/bin/python`), `grep (GNU grep) 3.8`, `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` — all three fields match the recorded line |
| K12 Host-OS line (`c15 :24`) | **VERIFIED** | `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` and `uname -srm` → `Linux 7.0.0-38-generic x86_64`; the recorded line concatenates exactly these |
| K13 UTC stamp (`c15 :25`) and mtime | **VERIFIED** | `2026-12-16T18:45:12Z` is a valid Wednesday timestamp; the file was written **8.38 s** later (18:45:20.384128). Sibling records c9/c10/c11 carry `18:45:09Z` and share the same nanosecond mtime, consistent with one batch script that stamps at step start and writes at the end (D5) |
| K14 Both exit codes (`c15 :34`, `:38`) | **VERIFIED** | Replay: check 1 rc **0** (`Exit code 1: 0` correct); check 2 rc **1** (`Exit code 2: 1 (grep no-match …)` correct); the file exists, so 1 is a genuine no-match rather than grep's 2 |
| K15 Verdict line (`c15 :40–41`) | **VERIFIED** | Matches criterion 15's definition ("filenames listed in PARITY.md equal the existing `tests/test_*parity*.py` files; confirm no 'approximate parity' wording"): both directions are empty and the wording gate is clean |
| K16 A committed verifier gate implements the same check | **VERIFIED (cross-check)** | `scripts/phase5_verify.sh:410–432` runs the same regex/glob/fnmatch logic on the same file, with the same "only parity-suite files count" note, plus the same `approximate parity` rejection under `IGNORECASE`, and fails the step on missing/extra or wording. The record's script prints five diagnostic lines the verifier's does not; the pass condition is the same, so the evidence is reproducible from the repo alone |

**Count:** 16 of 16 claims verified (K6/K7/K10/K14 by read-only re-execution and byte comparison, K5 by
manifest inspection, K8/K9/K16 by independent enumeration), 0 partial, 0 wrong. Five notes (D1–D5), none
of them touching the size, line count, hash, check results, exit codes or verdict.

## 1. Shape of the record (41 lines)

| Lines | Content |
|---|---|
| 1 | `Exact command 1 (set-equality check, run from /home/node/work/memdio):` |
| 2–20 | The `.venv/bin/python -c "…"` block, indented four spaces: regex over PARITY.md, glob of `tests/test_*parity*.py`, `fnmatch` intersection, `missing`/`extra`, five `print` lines, a `SET EQUALITY: FAIL` + `sys.exit(1)` branch and the PASS line |
| 21–22 | `Exact command 2 (forbidden wording check):` and `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| 23 | Tool-version line (Python, grep, bash) |
| 24 | Host-OS line (Debian 12 bookworm, kernel) |
| 25 | `UTC timestamp: 2026-12-16T18:45:12Z` |
| 27 | `Set-equality output:` |
| 28–33 | Six output lines: the 6 listed files, the 4-file intersection, the 4 on disk, `missing …: []`, `extra …: []`, `SET EQUALITY: PASS` |
| 34 | `Exit code 1: 0` |
| 36–37 | `Forbidden-wording grep output:` and `(no output — empty match set)` |
| 38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| 40–41 | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py files in both directions; no "approximate parity" wording in PARITY.md.` |

There is no `output_bytes` field, no `HEAD` line, no snapshot line and no per-file test detail (D4).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the "exact command" is an indented transcript) | Lines 2–20 are printed with a four-space block indent, so a literal copy-paste fails (`IndentationError: unexpected indent`). Removing exactly that indent reproduces the recorded output byte-for-byte, so the transcript is faithful; it is simply not runnable as printed. The script also differs from the committed gate (`scripts/phase5_verify.sh:410–432`), which prints one summary line and tests the wording with the literal `'approximate parity'` under `IGNORECASE` instead of `[[:space:]]+`; the record's pattern is the broader of the two |
| D2 | Minor (the doc's own "parity test suite" is five files, the criterion's glob is four) | PARITY.md `:147–:153` introduces its list with "The following test files define the parity test suite" and names **five** files, including `tests/test_codec_determinism.py`. The criterion's set is `tests/test_*parity*.py`, which matches only **four** — `test_codec_determinism.py` is in the doc's suite but outside the glob, so set-equality passes only because the glob is the authority. The record is transparent about this: it prints the full six-file `listed` set, the four-file intersection and the four files on disk. Criterion 5 and criterion 7 commands cover `test_codec_determinism.py`, so nothing goes untested — the gap is one of naming between the document and the criterion |
| D3 | Minor (index row's two complaints are stale) | `INDEX.md:25` says **"PRESENT, INCOMPLETE HEADER"** and "Missing tool version/host/UTC header per plan S3". The file contains exactly that header at `:23–:25`, and its other request — "verify it includes both-direction comm output and forbidden-wording grep" — is satisfied by `missing []` / `extra []` and the grep block. The row also calls the file "Untracked", true at capture time (it was first committed in `dfdef82`) |
| D4 | Minor (no revision or snapshot pin) | The record identifies its inputs only by timestamp and by the content of PARITY.md; there is no `HEAD` line, no manifest digest and no `output_bytes`. It is nonetheless fully bijective here: PARITY.md's sha `bc324e92…` is identical at `64fae9b`, `dfdef82`, HEAD and the worktree, and the record's own bytes are in both snapshot trees, so the doc set it measured is provably the doc set that ships |
| D5 | Informational (one batch, four records) | `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt` and this file share mtime `2026-12-16 18:45:20.384127561`, and the sibling UTC stamps are `18:45:09Z` against this file's `18:45:12Z`. The four were evidently produced by a single scripted batch; the three-second offset is consistent with per-step stamping, and it explains why the four records share a template |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; both commands reproduce their recorded results and exit codes; the set equality holds in both
directions today with the same four files; PARITY.md contains no occurrence of the forbidden phrase in any
spelling; and the tool, host and timestamp lines all match live.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, no test run and
no benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git log`, `git status`, `git grep`, `find`, `ls`, `grep`,
`awk`, `od`, `sed`, `uname`, `cat /etc/os-release`, `python --version`, `grep --version`, `bash --version`,
two read-only replays of the record's own commands (the set-equality block de-indented, run under
`PYTHONDONTWRITEBYTECODE=1`, and the forbidden-wording grep), plus `python3` / `.venv/bin/python` for
manifest parsing, hash recomputation, byte-length and time arithmetic. Caveats: (a) the worktree is shared
and volatile, so HEAD, status and untracked counts are point-in-time; (b) the record is tracked and clean
in `dfdef82`, so any later edit would appear in `git status`; (c) the three pre-existing tracked
modifications (`decisions.md`, `memdio-issues.md`, `status.md`) were unchanged before and after.

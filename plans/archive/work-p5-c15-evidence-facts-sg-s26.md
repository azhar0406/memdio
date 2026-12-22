# P5 C15 — parity doc set-equality evidence facts (sg, s26)

**Task:** verify live that `phase5-results/c15-parity-doc-set-equality.txt` is 2,342 B / 41 lines with
SHA-256 prefix `5d62a968`; write `plans/work-p5-c15-evidence-facts-sg-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The record's set-equality
script and its wording grep were replayed read-only with `PYTHONDONTWRITEBYTECODE=1`; `.pytest_cache` was
not involved and the three pre-existing tracked modifications were unchanged before and after.
**Capture:** 2026-12-18T05:19–05:26Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c15 :N` = `phase5-results/c15-parity-doc-set-equality.txt`; criterion 15 =
`plans/phase5-exit-criteria.md:15`; committed gate = `scripts/phase5_verify.sh:410–432`.

---

## 0. Verdict

**The record is exactly as stated — 2,342 bytes, 41 lines, SHA-256 `5d62a968…` — and both of its checks
reproduce today: the set-equality script (de-indented) exits 0 and prints six lines that are byte-identical
to the recorded block, and the forbidden-wording grep returns no match while PARITY.md contains no
`approximat*` string at all. The doc set is healthy in both directions: all four `tests/test_*parity*.py`
files are listed, every one of the six `tests/test_*.py` names in PARITY.md exists, and PARITY.md itself is
byte-identical at `64fae9b`, `dfdef82`, HEAD and in the worktree. This is also the only c-file examined so
far that is present in both snapshot trees with the same hash. Caveats: the printed "Exact command 1" must
be de-indented to run, the index row's header complaint is false, and PARITY.md's own prose counts a fifth
parity-suite file that the criterion's filename glob excludes.**

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Bytes | **2,342** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **41** (`wc -l`, `awk END{NR}`; last byte `\n`; no CR byte anywhere; UTF-8 text) |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** (prefix `5d62a968`) |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 (identical nanosecond mtime to c9/c10/c11 — one batch) |
| Snapshot copies | **present in both trees** with sha `5d62a968…`: s24 manifest **1** entry (2,342 B), final manifest **2** entries (the file plus the nested `source-snapshot-s24/tree/…` copy) |
| Subject document | `PARITY.md`, 14,688 B, sha `bc324e92…`, blob `ff9e3e83…` — **byte-identical** at `64fae9b`, `dfdef82`, HEAD and the worktree, so no doc drift since the record |
| Format | Two numbered "Exact command" transcripts, a tool/host/UTC header, two output blocks, two exit-code lines, then a two-line verdict |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 2,342 B | **VERIFIED** | Four independent readings return 2,342, including both snapshot copies |
| K2 41 lines | **VERIFIED** | `wc -l` 41 and `awk END{NR}` 41; LF-terminated; `grep -c $'\r'` = 0 |
| K3 SHA-256 starts `5d62a968` | **VERIFIED** | Full digest `5d62a968…d59d0f3df` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `2adfcc8e…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -- <path>` shows `dfdef82` only; mtime 2026-12-16 18:45:20.384Z |
| K5 Snapshot placement | **VERIFIED, strongest of the family** | s24 tree present (1 manifest entry, 2,342 B) **and** final tree present (2 entries incl. the nested s24 copy), all with sha `5d62a968`; the file predates the 04:34:00Z capture by ten hours, so both trees hold it |
| K6 Command 1 (`c15 :2–20`) is the check that ran | **VERIFIED (re-execution)** | De-indenting the block by exactly four spaces and running it gives **rc 0** and six output lines identical to the record on every line and length (278 / 181 / 200 / 29 / 34 / 18 after dedent). As printed (indented) it raises `IndentationError` and rc 1, so it is a transcript, not a literal paste (D1) |
| K7 Set-equality result (`c15 :28–33`) | **VERIFIED by an independent implementation** | My own extraction and comparison return the same six lines: 6 `tests/test_*.py` names listed in PARITY.md, 4 of them matching `tests/test_*parity*.py`, 4 such files on disk, `missing []`, `extra []`, PASS. Six listed files all exist as files |
| K8 Four parity files, both directions | **VERIFIED** | On disk: `test_codec_parity_matrix.py` (12 tests), `test_loader_pipeline_parity.py` (12), `test_native_python_byte_parity.py` (11), `test_parity_native_locator.py` (11). PARITY.md §4 names all four (`:149–:153`); no listed parity file is missing and no on-disk parity file is unlisted |
| K9 The record's regex is correctly narrow (new check — D6) | **VERIFIED as deliberate scoping** | Its `tests/test_[A-Za-z0-9_]+\.py` pattern ignores the two non-test paths PARITY.md also mentions — `tests/_parity_native.py` (`:124`, a helper, exists) and `memdio-rs/tests/gen_parity_goldens.py` (`:68`, `:107`, `:190`, the generator, which really lives under `memdio-rs/tests/`). A broader `tests/[A-Za-z0-9_]+\.py` extraction picks up 8 tokens and a **false** `tests/gen_parity_goldens.py`, i.e. a spurious "missing" entry; the recorded pattern avoids that false positive |
| K10 Forbidden wording (`c15 :36–38`) | **VERIFIED** | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → **no output, rc 1**; `grep -nio "approximat[a-z]*"` → rc 1 (zero occurrences). PARITY.md's six `toleran*` lines (`:36`, `:48`, `:159`, `:188`, `:194`, `:200`) are all negations ("no tolerance predicates", "Zero tolerance", "no tolerance-based parity category") |
| K11 Tool-version line (`c15 :23`) | **VERIFIED** | Live: Python 3.11.2, `grep (GNU grep) 3.8`, `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` — all three fields match |
| K12 Host-OS line (`c15 :24`) | **VERIFIED** | `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` and `uname -srm` → `Linux 7.0.0-38-generic x86_64`; the record concatenates exactly these |
| K13 UTC stamp (`c15 :25`) and mtime | **VERIFIED** | `2026-12-16T18:45:12Z` is valid; the file was written **8.384 s** later (18:45:20.384128); c9/c10/c11 carry 18:45:09Z and share the same nanosecond mtime (D5) |
| K14 Both exit codes (`c15 :34`, `:38`) | **VERIFIED** | Replay: check 1 rc **0**; wording grep rc **1** because the file exists and simply does not match (grep would return 2 for an unreadable/missing file) |
| K15 Verdict line (`c15 :40–41`) | **VERIFIED** | Matches criterion 15's definition exactly: both directions empty (`missing`, `extra`) and no "approximate parity" wording |
| K16 A committed gate implements the same check | **VERIFIED (cross-check)** | `scripts/phase5_verify.sh:410–432` applies the same regex/glob/fnmatch logic to the same file, keeps only parity-suite names in `extra`, rejects `approximate parity` under `IGNORECASE` and fails the step on any hit — the same pass condition, so the evidence is reproducible from the repo alone (the record's script prints five extra diagnostic lines and uses the broader `[[:space:]]+` wording pattern) |

**Count:** 16 of 16 claims verified (K6/K7/K10/K14 by read-only re-execution and byte comparison, K5 by
manifest inspection, K8/K9/K16 by independent enumeration and source reading), 0 partial, 0 wrong. Six
notes (D1–D6), all Minor or informational: none touches size, lines, hash, check results, exit codes or the
verdict.

## 1. Shape of the record (41 lines)

| Lines | Content |
|---|---|
| 1 | `Exact command 1 (set-equality check, run from /home/node/work/memdio):` |
| 2–20 | The `.venv/bin/python -c "…"` block, four-space indented: regex over PARITY.md, glob of `tests/test_*parity*.py`, `fnmatch` intersection, `missing`/`extra`, five `print` lines, a FAIL + `sys.exit(1)` branch, the PASS line, and the closing quote |
| 21–22 | `Exact command 2 (forbidden wording check):` and `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| 23 | Tool-version line (Python, grep, bash) |
| 24 | Host-OS line (Debian 12 bookworm, kernel) |
| 25 | `UTC timestamp: 2026-12-16T18:45:12Z` |
| 27 | `Set-equality output:` |
| 28–33 | Six indented output lines: the 6 listed files, the 4-file intersection, the 4 on disk, `missing …: []`, `extra …: []`, `SET EQUALITY: PASS` |
| 34 | `Exit code 1: 0` |
| 36–37 | `Forbidden-wording grep output:` and `(no output — empty match set)` |
| 38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| 40–41 | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py files in both directions; no "approximate parity" wording in PARITY.md.` |

Line 28 is 282 characters before dedent (278 after), so the three long output lines are the real wrapped
set listings, not truncations. There is no `output_bytes`, no `HEAD`/branch line and no snapshot digest
(D4).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the "exact command" is an indented transcript) | Lines 2–20 carry a four-space block indent, so pasting them literally into a shell fails with `IndentationError: unexpected indent` (rc 1). Removing exactly that indent reproduces the recorded output byte-for-byte. The script also differs cosmetically from the committed gate: it prints five diagnostic lines and tests wording with `[[:space:]]+` rather than the gate's literal `'approximate parity'`, which makes the record *stricter* on the wording check |
| D2 | Minor (the doc's own "parity test suite" is five files, the criterion's glob is four) | PARITY.md `:147–:153` says "The following test files define the parity test suite" and names **five**, including `tests/test_codec_determinism.py`. The criterion's set is `tests/test_*parity*.py`, which matches only **four**, so set-equality passes because the glob is the authority; the record is transparent, printing the six-file `listed` set, the four-file intersection and the four on disk. The fifth file is executed by criteria 5 and 7, so nothing goes untested — the gap is naming, not coverage |
| D3 | Minor (index row's complaints are stale) | `INDEX.md:25` says **"PRESENT, INCOMPLETE HEADER"** and "Missing tool version/host/UTC header per plan S3". The file has exactly that header at `:23–:25`, and the row's other request ("verify it includes both-direction comm output and forbidden-wording grep") is satisfied by `missing []` / `extra []` and the grep block. The row's "Untracked" was true at capture (first committed in `dfdef82`) but is no longer |
| D4 | Minor (no revision or snapshot pin, no byte accounting) | There is no `HEAD` line, no manifest digest and no `output_bytes`; identification rests on the file name and the 18:45:12Z stamp. It is nonetheless fully bijective here: PARITY.md's sha is unchanged at all four revisions and the record's own bytes sit in both snapshot trees, so the doc set it measured is provably the doc set that ships |
| D5 | Informational (one batch, four records) | `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt` and this file share mtime `2026-12-16 18:45:20.384127561`; their UTC stamps are 18:45:09Z for the first three and 18:45:12Z here — one scripted batch with per-step stamping, which explains the shared template |
| D6 | Informational (the regex choice matters) | Because PARITY.md also names `tests/_parity_native.py` and `memdio-rs/tests/gen_parity_goldens.py`, a looser `tests/[A-Za-z0-9_]+\.py` extraction yields 8 tokens, one of which (`tests/gen_parity_goldens.py`) does not exist at that path and would show up as a spurious "missing" entry. The record's `tests/test_…` pattern is the one that matches criterion 15's wording ("filenames listed in PARITY.md equal the existing `tests/test_*parity*.py` files") and produces the clean result; this is a strength, recorded here so a future reader does not "fix" the pattern |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; both commands reproduce their recorded results and exit codes; the set equality holds in both
directions today with the same four files; PARITY.md contains no `approximat*` string in any spelling; and
the tool, host and timestamp lines match live.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, no test run and
no benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git rev-parse`, `git show`, `git log`, `git status`, `find`, `ls`, `grep`, `awk`, `od`,
`sed`, `file`, `uname`, `cat /etc/os-release`, `python --version`, `grep --version`, `bash --version`, two
read-only replays of the record's own commands (the set-equality block de-indented, and the wording grep;
`PYTHONDONTWRITEBYTECODE=1`, output under `/tmp/opencode/`), one independent re-implementation of the
set-equality check, and `python3` / `.venv/bin/python` for manifest parsing, hash and byte-length
arithmetic. Caveats: (a) the worktree is shared and volatile, so HEAD, status and untracked counts are
point-in-time; (b) the record is tracked and clean in `dfdef82`, so any later edit would appear in
`git status`; (c) the three pre-existing tracked modifications (`decisions.md`, `memdio-issues.md`,
`status.md`) were unchanged before and after.

# P5 C10 — no-`_PyMC` grep evidence facts (td, s26)

**Task:** verify live that `phase5-results/c10-no-pymc-grep.txt` is 447 B / 9 lines with SHA-256 prefix
`311b2b00`; write `plans/work-p5-c10-evidence-facts-td-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pipeline was
re-executed read-only with stdout/stderr captured under `/tmp/opencode/`.
**Capture:** 2026-12-18T06:21–06:33Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; the
subject file's porcelain status is empty.

**Citations.** `c10f :N` = `phase5-results/c10-no-pymc-grep.txt`; criterion 10 =
`plans/phase5-exit-criteria.md:14`; index row = `phase5-results/INDEX.md:20`; s24 manifest =
`phase5-results/source-snapshot-s24/manifest.json`; final manifest =
`phase5-results/source-snapshot-final-s24/manifest.json`; earlier proof facts =
`plans/work-p5-c10-proof-s26.md`.

---

## 0. Verdict

**The record is exactly as stated — 447 bytes, 9 lines, SHA-256 `311b2b00…` — and it is accurate on
identity, command and exit semantics.** The command is character-for-character criterion 10's proof
(101 characters), the inverted pipeline exits 0 with empty stdout and empty stderr, and the 447 bytes
close arithmetically: 438 characters plus 9 newlines. The header carries the tool, host and UTC fields
the index says are missing, and the file is now tracked and clean in `dfdef82` with byte-identical copies
in **both** snapshot trees. Three qualifications matter for interpretation: the DSP filter is
**load-bearing** — the raw grep does return two matches (`PARITY.md:20` and `:46`), and both are removed
only because each line contains the literal token `DSP`; the criterion's file list deliberately excludes
`tests/test_rust_dsp_cross_language.py`, where `_PyMC`/`_PyMCEnc` occurs eleven times; and
`INDEX.md:20` still calls the file "INCOMPLETE HEADER … Untracked … Missing tool version/host/UTC
header", which is false on all three points. The artifact itself needs no correction; the index row does.

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Bytes | **447** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`; line lengths 48 / 105 / 83 / 70 / 35 / 0 / 55 / 7 / 35) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** (prefix `311b2b00`) |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 **18:45:20.384127561** (11.384 s after the record's own `18:45:09Z` stamp; shared exactly with c9, c11 and c15) |
| Snapshot copies | s24 tree **present and `cmp`-identical**; final tree **present and `cmp`-identical**; s24 manifest **1** entry, final manifest **2** (file plus nested s24 tree copy), all 447 B / `311b2b00` |
| Shape | 5 metadata lines, blank, exit-code line, `Output:`, empty-match-set line |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 447 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 447 |
| K2 9 lines | **VERIFIED** | `wc -l` 9 and `awk END{NR}` 9; LF-terminated; no trailing spaces or tabs on any line |
| K3 SHA-256 starts `311b2b00` | **VERIFIED** | Full digest `311b2b00…e07a4c`; `git hash-object` reproduces blob `d86eb476…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty; mtime 2026-12-16 18:45:20.384Z, 9.811 h before the s24 capture |
| K5 Byte arithmetic is exact | **VERIFIED** | 438 characters + 9 newlines = **447**; nothing unexplained |
| K6 The command is criterion 10 verbatim (`c10f :2`) | **VERIFIED character for character** | After the four-space indent, `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` equals the backticked command in `plans/phase5-exit-criteria.md:14` (101 characters on both sides), and `:1` states the repository root it was run from |
| K7 `Exit code: 0` (`c10f :7`) | **VERIFIED by re-execution** | The pipeline's last stage is `grep -v 'DSP'`, which receives the two matches and filters both out, so it exits **1**; the leading `!` negates that to **0**, exactly as recorded |
| K8 `(no output — empty match set)` (`c10f :9`) | **VERIFIED** | The inverted command writes 0 bytes to stdout and 0 bytes to stderr, with rc 0 |
| K9 The DSP filter is what empties the set | **VERIFIED** | The un-inverted grep prints exactly **2** lines, both in `PARITY.md` (`:20` "appears only as a DSP-signal cross-check", `:46` "`_PyMC` DSP sub-reference"); `grep -v 'DSP'` drops both. The four test files in the set (`test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`) contain **0** occurrences each |
| K10 Tool and host lines (`c10f :3–4`) | **VERIFIED** | Live `grep (GNU grep) 3.8`, `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`, `Linux 7.0.0-38-generic x86_64`, `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` — every number and token matches (D5 on the bash paraphrase) |
| K11 UTC stamp and timing (`c10f :5`) | **VERIFIED** | `2026-12-16T18:45:09Z` is a valid Wednesday; the file's mtime is **11.384 s** later, and c9, c11 and c15 carry the identical mtime `18:45:20.384127561` (one scripted batch, D4) |
| K12 Snapshot placement | **VERIFIED** | Both `tree/` copies are 447 B / `311b2b00` and `cmp`-identical to the worktree file; the s24 manifest has 1 entry and the final manifest 2 (the second is the nested s24 copy). Both predate today's capture by roughly 9.8 h, so both snapshots legitimately contain the file |
| K13 The excluded DSP file is genuinely out of scope | **VERIFIED** | `tests/test_rust_dsp_cross_language.py` does not match the criterion's glob `tests/test_*parity*.py` (no "parity" in the name) and holds **11** `_PyMC`/`_PyMCEnc` occurrences — all outside the file list this record scans (D3) |
| K14 No new framing-authority mention has appeared | **VERIFIED** | `git grep _PyMC HEAD` finds only `PARITY.md` (2), `tests/_parity_native.py:266` (1, a docstring reference) and the DSP cross-language test (11); none of the criterion's scanned files gained a match, so the negative result still holds 24 h later |
| K15 `INDEX.md:20` describes this file correctly | **PARTIAL (this is D1)** | The row says "**PRESENT, INCOMPLETE HEADER** … Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3." None of that is true of the live file: `:3` is the tool line, `:4` the host line, `:5` the UTC stamp, and the file is tracked in `dfdef82` (blob `d86eb476…`). The same stale row is preserved verbatim in the s24 and final snapshot trees |

**Count:** 15 claims — **14 verified, 1 partial (K15), 0 wrong**. Six notes (D1–D6): two Minor, four
informational (D6 positive).

## 1. Structure of the record (9 lines)

| Lines | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | The command, indented: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| 3 | Tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu) |
| 4 | Host: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| 5 | UTC stamp `2026-12-16T18:45:09Z` |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8 | `Output:` |
| 9 | `    (no output — empty match set)` |

No HEAD, branch, repository line, snapshot digest, `output_bytes` or separate stderr field appears (D4).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the index row is wrong on all three counts, and stays wrong in both snapshots) | `INDEX.md:20` prints "PRESENT, **INCOMPLETE HEADER**" and "Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3". The file has carried `:3` (grep 3.8 / bash 5.2.15), `:4` (Debian 12, kernel) and `:5` (UTC) since its 18:45:20 write, i.e. before the 04:36:25 INDEX edit that left the row untouched, and it has been tracked since `dfdef82`. The row is therefore not a stale snapshot artefact but a live inaccuracy in the current index, repeated in both snapshot trees |
| D2 | Minor (the recorded "empty match set" depends on one literal token) | The un-inverted grep returns **2** lines; both are removed only because each contains `DSP` (uppercase). `grep -v` is case-sensitive, so a future edit that wrote "dsp" or `dsp.rs` alone, or a new `_PyMC` sentence without the token, would make criterion 10 fail while the substance (no framing authority) stayed true. The record shows the command and the empty output but not the two filtered lines, so a reader cannot see that the carve-out is doing the work; `plans/work-p5-c10-proof-s26.md` §2 documents the 0/1/0 statuses and both lines, and my re-run agrees |
| D3 | Informational (scope is the criterion's file list, not the repository) | `_PyMC` occurs 11 times in `tests/test_rust_dsp_cross_language.py` (including the `_PyMCEnc` adapter at `:410`, which wraps the production `MultiChannelEncoder`) and once in a `tests/_parity_native.py:266` docstring. Neither file is in the criterion's set — the glob requires "parity" in the test filename — and `PARITY.md:46` records the N5 allowance explicitly ("byte-exact recovery only; never framing", `_prepare_data` raises `NotImplementedError`). The artifact's phrase "empty match set" is therefore true of the scanned set only |
| D4 | Informational (thin identity, batch-written) | Nine lines, no HEAD/branch/snapshot id, no `output_bytes`, and a single `Output:` field that does not separate stderr (the live run produced none, 0 bytes). Mitigations: the file predates the 04:34:00Z s24 capture by 9.811 h so both snapshots hold it byte-identically, and the command is trivially re-runnable — my re-execution reproduced rc 0, 0 stdout, 0 stderr |
| D5 | Informational (the bash banner is paraphrased) | `:3` writes "GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)" where the live banner is "GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)" — the numbers and architecture are right, the words differ. `:4` correctly composites `PRETTY_NAME` with `uname -srm`; the parenthetical "Linux 7.0.0-38-generic x86_64" is not a literal `uname -a`, but no false token is introduced |
| D6 | **Informational (positive: criterion-literal and stable across a day)** | The command is 101 characters identical to the criterion, the inversion is recorded with its expected semantics, the pipeline's three exit states reproduce exactly (raw 0 with 2 DSP lines, filtered 1, negated 0), the byte count closes (438 + 9 = 447), and the result is stable across 24 h and a toolchain-changing day — no scanned file has gained a `_PyMC` mention, and both snapshot copies are byte-identical to the worktree |

None of the notes changes the fact set: size, line count and hash are exact; the command equals criterion
10 character for character; the pass reproduces with the same three exit statuses; the header fields the
index calls missing are all present; and the file sits byte-identically in both snapshot trees and both
manifests. The criticism is directed at the index row (D1) and at what the nine lines leave implicit
(D2, D3), not at the record's accuracy.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git grep`, `git rev-parse`, `git status`, `git branch`, `cmp`, `ls`,
`grep`, `grep -P`, `awk`, `sed`, `nl`, `head`, `tail`, `cat`, `uname`, the version lines for grep and
bash, one read-only re-execution of the recorded pipeline (bare, filtered and negated, with stdout and
stderr separated into `/tmp/opencode/`), and `.venv/bin/python` for manifest parsing, byte arithmetic
and the weekday check. Caveats: (a) the worktree is shared and volatile, so HEAD, status and the
untracked count (4,806 at capture) are point-in-time; (b) the record is tracked and clean in `dfdef82`,
so a later edit would appear in `git status`; (c) the three pre-existing tracked modifications were
unchanged before and after and `.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).

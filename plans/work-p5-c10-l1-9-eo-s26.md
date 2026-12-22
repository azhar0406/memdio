# P5-C10-L1-9-EO-S26 — all 9 lines of `c10-no-pymc-grep.txt`, verbatim

**Task:** quote all 9 lines of `c10-no-pymc-grep.txt` verbatim.
**Answer:** the file is **exactly 9 newline-terminated lines**, so the whole file is quoted below: a
**446-byte** block at byte offsets **0–445**, made of **438 content bytes = 436 characters** plus
**8** newlines; the ninth line's LF sits at byte **446**, making **447 B**. The 2-byte bytes/chars gap
is the single U+2014 em dash on L9 (char index 15, bytes 426–428). The content is the criterion-10
**no-`_PyMC`-framing-authority** grep record: the exact inverted-grep command, the tool and host
header, the UTC timestamp, the blank separator, the exit code, and the empty output line.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded grep pipeline **was** re-run, because `grep -rn` only reads; it printed nothing and exited
0, and no file was touched by it.
**Capture:** **2026-12-17T21:50Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c10-no-pymc-grep.txt`. The snapshot trees
hold three further copies, all verified identical by `sha256sum`:

| Path | Size / lines | SHA-256 | Role |
|---|---:|---|---|
| **`phase5-results/c10-no-pymc-grep.txt`** | **447 B / 9** | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** | **the target** (mtime 2026-12-16 18:45:20Z) |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 B / 9 | `311b2b00…` | stable-s24 copy, byte-identical |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 B / 9 | `311b2b00…` | final-s24 copy, byte-identical |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 B / 9 | `311b2b00…` | nested stable tree, byte-identical |

The stable-s24 manifest lists the path pair once, the final-s24 manifest twice (the live path plus the
nested stable-tree path), each with `size: 447` and the same digest. No file was created, moved or
renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Size | **447 bytes** (`wc -c` = `stat` size) |
| Lines | **9** (`wc -l` = 9; 9 LF; L9 terminated; 0 CR) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** |
| MD5 | `51ae4e7121db859b887483d1f63163cc` |
| Git | tracked, clean (`git status --porcelain` empty for it); `git ls-files` lists it; HEAD blob `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-16 18:20:02.347055176Z` / `2026-12-16 18:45:20.384127561Z` / `644` |
| Charset | **one** non-ASCII character in the file: U+2014 `—` on **L9** (char 15, file bytes 426–428); every other byte is ASCII |
| Blanks | **L6** only (0 B), the separator between the header and the result block |
| Leading spaces | **4** on L2 and L9; the other seven lines start at column 0 |
| Trailing spaces / tabs / CR | none / none / none |
| Longest line | **105 B (L2)**, the command line |
| Layout | L1 command label; L2 the inverted-grep command; L3 tool versions; L4 host OS; L5 UTC timestamp; L6 blank; L7 exit code; L8 output label; L9 empty match set |

Arithmetic that closes: **438 content bytes = 436 characters + 2** (one 3-byte em dash) and
**438 + 9 newlines = 447 B** for the file; the fenced block below is **438 + 8 = 446 B** because it
excludes the final LF at byte 446.

## 2. All 9 lines, verbatim (byte-exact block)

Line numbers are 1 through 9; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
Exact command (run from /home/node/work/memdio):
    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

## 3. Line map

- **L1** `Exact command (run from /home/node/work/memdio):` — the label and the working directory.
- **L2** the command itself, indented 4 spaces: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` — the leading `!` inverts the pipeline status and the second stage drops any line containing `DSP`.
- **L3** `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`.
- **L4** `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.
- **L5** `UTC timestamp: 2026-12-16T18:45:09Z`.
- **L6** blank separator.
- **L7** `Exit code: 0 (expected: inverted grep found no matches)`.
- **L8** `Output:`.
- **L9** 4 spaces, then `(no output — empty match set)`; the em dash is the file's only non-ASCII character.

## 4. Per-line measurements (L1–L9)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 48 | 48 | 0–47 | 0 | 0 |
| L2 | 105 | 105 | 49–153 | 4 | 0 |
| L3 | 83 | 83 | 155–237 | 0 | 0 |
| L4 | 70 | 70 | 239–308 | 0 | 0 |
| L5 | 35 | 35 | 310–344 | 0 | 0 |
| L6 | 0 | 0 | 346–346 | 0 | 0 |
| L7 | 55 | 55 | 347–401 | 0 | 0 |
| L8 | 7 | 7 | 403–409 | 0 | 0 |
| L9 | 33 | 35 | 411–445 | 4 | 0 |

Span **bytes 0–445 = 446 bytes**; the fenced block is the same **446 bytes**, made of
**438 content bytes = 436 characters** plus **8** newlines. L9 ends at byte 445; its LF sits at
**446**, the file's last byte (hence 447 B). Only L9 has a byte/char gap (3-byte U+2014, +2 bytes);
every other line has equal counts. L6 is the one empty line, L2 and L9 are the two indented lines, and
no line has trailing whitespace.

## 5. What the file records, and what reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L1–L2 command | ✅ re-ran the exact two-stage pipeline recorded on L2 (inverted grep plus the `DSP` filter) from the repo root: no output, exit **0** |
| L2 filter semantics | ✅ the raw `grep -rn '_PyMC'` stage finds **2** lines, both in `PARITY.md` (`:20` and `:46`), each of which contains `DSP`, so the `grep -v 'DSP'` stage removes both; its no-match exit 1 is inverted by the leading `!` to 0. The empty match set is therefore exactly "no non-DSP occurrence" |
| L2 input paths | ✅ all inputs exist: `tests/test_codec_parity_matrix.py` and `PARITY.md` directly, and the `tests/test_*parity*.py` glob expands to `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py` and `tests/test_parity_native_locator.py` |
| L3 tool versions | ✅ `grep --version` reports `grep (GNU grep) 3.8`; `bash --version` reports `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| L4 host OS | ✅ `uname -a` reports `Linux a7yr9xquq7 7.0.0-38-generic … x86_64`; `/etc/os-release` is `Debian GNU/Linux 12 (bookworm)` |
| L5 UTC timestamp | ✅ record-level `2026-12-16T18:45:09Z`; the file's mtime is `18:45:20Z`, 11 s later, so the header was written just before the file was closed |
| L6 blank separator | ✅ the file's only empty line |
| L7 exit code | ✅ re-observed 0 |
| L8–L9 output | ✅ re-observed empty: the pipeline printed nothing |
| Criterion wording | ✅ `plans/phase5-exit-criteria.md:14` (criterion 10) carries the same command, `exits 0`, and the `Local-only` note |

## 6. Byte-exactness traps

- **The em dash on L9 is 3 bytes** at file bytes 426–428; replacing it with `-` gives 445/436 instead
  of 446/436 and drops the file to 446 B.
- **The file is exactly nine lines.** There is no partial window; dropping the blank L6 or the final
  `Output:` pair changes both the line count and the 438-B content.
- **L2 and L9 are indented 4 spaces**, and those four spaces are content; `cat -A` shows them as
  `    ! grep …$` and `    (no output …)$`.
- **L2 carries a leading `!` and single quotes**; swapping `'` for `"` or dropping the `!` changes the
  bytes and the recorded semantics.
- **The glob is literal in the file**: `tests/test_*parity*.py` must not be expanded in the quote.
- **`—` is the only non-ASCII byte in the file**, so bytes = chars on the other eight lines.
- **No trailing whitespace, tabs or CR**; `cat -A` shows only `$` end-of-line markers.
- **The final LF at byte 446** is not part of the fenced block; the file still ends with it.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c10*.md` against the whole file finds **16 block
reproductions** — **12 exact** and **4 display-prefixed** (`N|` labels that strip back to the same
446 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c10-l1-9-bc-s26.md` | all 9 lines | ✅ 446 B, byte-identical |
| `work-p5-c10-l1-9-bl-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-bo-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-bp-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-bu-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-cc-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-cw-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-db-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-dt-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-ea-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-ee-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-facts-az-s26.md` | all 9 lines | ✅ 446 B |
| `work-p5-c10-l1-9-bd-s26.md` | all 9 lines | ⚠️ display-prefixed `N|`: 464 B = 446 + 18 label overhead; strips to 446 B |
| `work-p5-c10-l1-9-bm-s26.md` | all 9 lines | ⚠️ display-prefixed `N|`: 464 B, same overhead |
| `work-p5-c10-l1-9-cz-s26.md` | all 9 lines | ⚠️ display-prefixed `N|`: 464 B, same overhead |
| `work-p5-c10-l1-9-de-s26.md` | all 9 lines | ⚠️ display-prefixed `N|`: 464 B, same overhead |
| `plans/phase5-exit-criteria.md:14` | criterion 10 | ✅ same command and the `exits 0` requirement |
| `phase5-results/INDEX.md:20` (row 10) | `c10-no-pymc-grep.txt` **PRESENT, INCOMPLETE HEADER**; "Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3." | ⚠️ stale on both counts: the file carries the tool-version line (L3), the host line (L4) and the UTC line (L5), and it is **tracked** (`git ls-files` lists it, `git ls-tree HEAD` shows blob `d86eb476…`, `git status` is clean). The PRESENT and exit-0 parts still hold |
| Snapshot manifests | `origin: untracked` for this path | ⚠️ the label is inaccurate: the same manifests label other clearly tracked `phase5-results` files (e.g. `INDEX.md`) `untracked` too, so it reflects the capture script's classification, not Git state |

No checked record gives a different text, size or digest for the nine lines. The only deltas are the
four presentation prefixes and the stale INDEX header claim.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `git status
  --porcelain`, `git ls-files`, `git ls-tree`, `git rev-parse`, `git log`, `git show -s`,
  `git merge-base --is-ancestor`, `grep --version`, `bash --version`, `uname -a`, a grep of
  `/etc/os-release`-level facts, the recorded grep pipeline itself (read-only search), and a
  `.venv/bin/python` pass that split the file on `\n` (9 parts), computed per-line chars/bytes/offsets/
  leading/trailing spaces, the blank/CR/tab/non-ASCII censuses, the L9 em-dash location, the sums
  (438 + 9 = 447; 438 + 8 = 446), and extraction/re-comparison of every fenced block in
  `plans/*c10*.md` plus `json` reads of both snapshot manifests.
- The quoted block was extracted from the file's own bytes and compared for exact equality with all
  9 lines (446 bytes); it was not retyped.
- No test, build, benchmark or gate was executed; the only command with side-effect potential was a
  grep pipeline, which opens files read-only and wrote nothing.

Only `plans/work-p5-c10-l1-9-eo-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-l1-9-eo-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:50Z; sizes, hashes, offsets and Git states are capture-time.*

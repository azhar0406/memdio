# P5-C9-L1-13-JL-S26 — all 13 lines of `c9-no-tolerance-grep.txt`, verbatim

**Task:** quote all 13 lines verbatim of `c9-no-tolerance-grep.txt`.
**Answer:** the file is **exactly 13 lines**, so the whole file is quoted below: a **719-byte** block at
byte offsets **0–718**, made of **707 content bytes = 705 characters** plus **12** newlines, with the
file's 13th newline at byte **719** making **720 B**. The 707/705 gap is the single U+2014 em dash on
L13 (bytes 699–701). The content is the criterion-9 **inverted grep** with its tool/host header, the
2026-12-13 scope note, `Exit code: 0` and an **empty output line**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The criterion-9 grep recorded in the file was **not** re-executed here; its text was verified against
the criterion and its recorded result is quoted as a record-level value.
**Capture:** **2026-12-17T23:32Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

There is exactly **one** live file matching the name: `phase5-results/c9-no-tolerance-grep.txt`
(`ls phase5-results/*c9*` returns only it). It must not be confused with:

| Path | Role |
|---|---|
| **`phase5-results/c9-no-tolerance-grep.txt`** | **the target**: this 13-line, 720-B criterion-9 record |
| `plans/phase5-exit-criteria.md` | holds criterion 9 at **line 13**; its inline span is the command quoted on L2 |
| `decisions.md` | holds the 2026-12-13 scope decision cited by the file's L7–L9 note |
| `phase5-results/INDEX.md` | its row 9 describes this file; the row is stale (see §7) |

No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size | **720 bytes** (`wc -c` = `stat` size) |
| Lines | **13** (`wc -l` = 13; 13 LF; L13 terminated; 0 CR) |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** |
| MD5 | `7b67fc0f3c21609a779226efeaacb7de` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `b191395581c1384684454a8bb4db1d6709346e85`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-16 18:17:39.390048359Z` / `2026-12-16 18:45:20.384127561Z` / `644` |
| Charset | **one** non-ASCII character in the file: U+2014 `—` on **L13**, bytes **699–701**; every other byte is ASCII |
| Blanks | **L6** and **L10** (both outside any quoted command) |
| Leading spaces | **L2 = 4** and **L13 = 4**; all other lines start at column 0 |
| Trailing spaces / tabs / CR | none / none / none |
| Longest lines | **173 B (L2)**, 87 B (L8), 83 B (L3) |
| Structure | L1 heading; **L2 the command**; L3 tool versions; L4 host; L5 UTC; L6 blank; L7–L9 scope note; L10 blank; L11 exit code; L12 output label; L13 the empty output |

Arithmetic that closes: **707 content bytes = 705 characters + 2** (one 3-byte em dash) and
**707 + 13 newlines = 720 B**; the fenced block below is **707 + 12 = 719 B** because it excludes the
file's final LF at byte 719.

## 2. All 13 lines, verbatim (byte-exact block)

Line numbers are 1 through 13; the block is the file's own bytes with no prefixes and no re-wrapping.
It starts at byte 0 and does **not** include the final LF at byte 719.

```text
Exact command (run from /home/node/work/memdio):
    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
is out of scope and was not scanned.

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

## 3. Line map

- **L1** `Exact command (run from /home/node/work/memdio):` (48 B) — heading for the command.
- **L2** the **criterion-9 inverted grep**, indented **4 spaces**, one 173-B physical line:
  `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'` over `tests/test_*parity*.py`,
  `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py` and
  `memdio-rs/tests/byte_parity.rs`.
- **L3** `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` (83 B).
- **L4** `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (70 B).
- **L5** `UTC timestamp: 2026-12-16T18:45:09Z` (35 B).
- **L6** blank (0 B).
- **L7–L9** the scope note: L7 `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the` (78 B), L8 `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py` (87 B), L9 `is out of scope and was not scanned.` (36 B).
- **L10** blank (0 B).
- **L11** `Exit code: 0 (expected: inverted grep found no matches)` (55 B).
- **L12** `Output:` (7 B) — label for the captured result.
- **L13** `    (no output — empty match set)` (35 B, 33 chars, 4 leading spaces) — the empty match set.

Counts: 13 lines = 1 heading + 1 command + 2 tool/host/UTC-style metadata lines (L3, L4) + 1 UTC line
(L5) + 2 blanks (L6, L10) + 3 scope lines (L7–L9) + 1 exit line (L11) + 1 label (L12) + 1 output line
(L13).

## 4. Per-line measurements (L1–L13)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 48 | 48 | 0–47 | 0 | 0 |
| L2 | 173 | 173 | 49–221 | 4 | 0 |
| L3 | 83 | 83 | 223–305 | 0 | 0 |
| L4 | 70 | 70 | 307–376 | 0 | 0 |
| L5 | 35 | 35 | 378–412 | 0 | 0 |
| L6 | 0 | 0 | 414–414 | 0 | 0 |
| L7 | 78 | 78 | 415–492 | 0 | 0 |
| L8 | 87 | 87 | 494–580 | 0 | 0 |
| L9 | 36 | 36 | 582–617 | 0 | 0 |
| L10 | 0 | 0 | 619–619 | 0 | 0 |
| L11 | 55 | 55 | 620–674 | 0 | 0 |
| L12 | 7 | 7 | 676–682 | 0 | 0 |
| L13 | 33 | 35 | 684–718 | 4 | 0 |

Span **bytes 0–718 = 719 bytes**; the fenced block is the same **719 bytes**, made of
**707 content bytes = 705 characters** plus **12** newlines. L13 ends at byte 718; its LF sits at
**719**, the file's last byte (hence 720 B). Only L13 has a byte/char gap (3-byte U+2014, +2 bytes);
every other line has equal counts. L2 and L13 carry 4 leading spaces each; no line has trailing
whitespace.

## 5. What the file records, and what reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| Its L2 is the criterion-9 command | ✅ criterion 9 is **`plans/phase5-exit-criteria.md:13`** (`grep -n '^9\.'` returns exactly one hit at `13:`); L2 with its 4-space indent stripped is **byte-identical** to the criterion's first inline span |
| L3 tool versions | ✅ live `grep --version` = `grep (GNU grep) 3.8`; live `bash --version` = `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| L4 host OS and kernel | ✅ `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; `uname -r` = `7.0.0-38-generic` |
| L5 timestamp | ✅ recorded `2026-12-16T18:45:09Z`; the file's mtime is `18:45:20.384Z`, i.e. **11 s later** |
| L7–L9 scope note | ✅ `decisions.md:161` heads `## Supervisor decision 2026-12-13 — criterion-9 grep scoping (amended)` and states the same verbatim file set; `tests/test_rust_dsp_cross_language.py` exists and is the named out-of-scope file |
| The file set exists | ✅ `tests/test_*parity*.py` matches four files (`test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`); `tests/test_codec_determinism.py` and `memdio-rs/tests/byte_parity.rs` exist |
| L11 `Exit code: 0` and L13 `(no output …)` | 🔒 record-level result: an inverted `grep` that finds nothing exits 0 with empty output; the grep was **not** re-run here, so this row records the file's claim, not a fresh run |
| Tracking and snapshots | ✅ tracked, blob `b1913955…`; present in the s24 manifest (720 B, `a3e5cb74…`, captured `2026-12-17T04:34:00Z`) and in the final manifest; both `tree/` copies are byte-identical to the live file |

## 6. Byte-exactness traps

- **The em dash is 3 bytes.** L13's `—` occupies bytes 699–701; replacing it with `-` would give 718 B
  and 705 chars, not 720/705.
- **Exactly 13 lines, whole file.** There is no partial window; omitting L13 (the empty output line)
  would drop 35 B + 1 LF and the very result the file exists to record.
- **L2 is one 173-B physical line** and must not be re-wrapped; its 4-space indent is payload, and
  the criterion's inline span is the same text **without** that indent.
- **The regex is quoted verbatim:** `'pytest\.approx|max_diff *<|1e-[0-9]'` — backslash-dot, literal
  `|`, the space inside `max_diff *<`, and the `[0-9]` class must all survive exactly.
- **The proof is inverted.** L2 starts with `! `; dropping it turns the proof into its opposite, and
  the recorded `Exit code: 0` would no longer mean “no matches”.
- **The empty result is a line, not an absence.** L12 `Output:` and L13 `    (no output — empty match
  set)` record the empty match set; deleting L13 would make the file look truncated.
- **Two blank lines (L6, L10)** separate the header, the command/metadata block and the result; they
  are part of the 707-B content.
- **No trailing spaces, tabs or CR.** `cat -A` shows only the `$` end-of-line markers.
- **The glob is part of the argument list**, not a pre-expanded list: `tests/test_*parity*.py` must
  stay in the quoted command even though four files match it live.

## 7. Consistency with other records

A scan of every fenced block in `plans/work-p5-c9*.md` against the whole file finds **32 block
reproductions** — **27 exact** and **5 display-prefixed** (`N|` labels that strip back to the same
719 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c9-l1-13-bo-s26.md` | whole file block | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-bp-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-bu-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-bw-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-cb-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-cc-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-cf-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-cz-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-de-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-dh-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-dt-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-ea-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-ee-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-eo-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-ff-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-gh-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-hj-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-if-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-ih-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-il-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-in-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-iu-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-ix-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-jg-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-evidence-command-lines-aw-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-header-exact-au-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-evidence-facts-az-s26.md` | whole file block | ✅ 719 B |
| `work-p5-c9-l1-13-bc-s26.md` | whole file block | ⚠️ display-prefixed `N|`: 749 B = 719 + 30 label overhead; strips to 719 B |
| `work-p5-c9-l1-13-cw-s26.md` | whole file block | ⚠️ display-prefixed `N|`: 749 B, same overhead; strips to 719 B |
| `work-p5-c9-l1-13-db-s26.md` | whole file block | ⚠️ display-prefixed `N|`: 749 B, same overhead; strips to 719 B |
| `work-p5-c9-l1-13-ib-s26.md` | whole file block | ⚠️ display-prefixed `N|`: 749 B, same overhead; strips to 719 B |
| `work-p5-c9-l1-13-iq-s26.md` | whole file block | ⚠️ display-prefixed `N|`: 749 B, same overhead; strips to 719 B |
| `plans/phase5-exit-criteria.md:13` | criterion 9 text with the inline grep | ✅ the span equals L2 after stripping the 4-space indent |
| `phase5-results/INDEX.md:19` (row 9) | `c9-no-tolerance-grep.txt` **PRESENT, NOT ACCEPTANCE-GRADE**; “Untracked; its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed.” | ⚠️ stale on both points: the file **is tracked** (HEAD blob `b1913955…`, clean), and its L2 **is** the inverted criterion-9 grep over the verbatim set. This is an INDEX-owner record, not edited here |
| `decisions.md:161` | supervisor scope decision, 2026-12-13 | ✅ matches L7–L9 |
| Snapshot manifests | 720 B / `a3e5cb74…`; `tree/` copies identical | ✅ s24 and final both carry it |

No checked record gives a different text, size or digest for this file. The only defect is the stale
INDEX row; every quoting report reproduces the same 719 bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `grep -n`, `grep --version`,
  `bash --version`, `uname -r`, `cat -A`, `git status --porcelain`, `git rev-parse`, `git cat-file`,
  `git log`, plus a `.venv/bin/python` pass that split the file on `\n` (13 parts), reported each
  line's chars/bytes/offsets/leading/trailing spaces, located the single U+2014 (bytes 699–701),
  compared L2 with the criterion-9 span, and re-compared every fenced block in `plans/work-p5-c9*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with all
  13 lines (719 bytes); it was not retyped.
- The criterion-9 grep was **not** executed; `Exit code: 0` and the empty output are quoted as the
  file's recorded result.

Only `plans/work-p5-c9-l1-13-jl-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-l1-13-jl-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T23:32Z; sizes, hashes, offsets and Git states are capture-time.*
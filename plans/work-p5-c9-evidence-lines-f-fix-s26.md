# P5-C9-EVIDENCE-LINES-F-FIX-S26 — revised: size, lines and sha256 of the C9 no-tolerance evidence

**Task:** record, live and read-only, the size, line count and SHA-256 of
`phase5-results/c9-no-tolerance-grep.txt`.
**Revision:** this is the revised copy of `plans/work-p5-c9-evidence-lines-f-s26.md` requested by
`plans/review-work-p5-c9-evidence-lines-f-s26.md`. The review asked for exactly **one** substantive
change: the non-ASCII byte count in §1 must say **3 bytes** (one U+2014 code point), not 1 byte. The
reviewed facts are unchanged; every value below was re-verified read-only at the capture stamp, and
only the capture metadata (timestamp and the live baseline file list) was refreshed.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. The criterion-9 grep was re-run
because it is a read-only search (it creates and modifies nothing); no build or test was involved.
The correction in this revision came from re-reading the file bytes: exactly three bytes at or above
128 exist at offsets 699–701, and they decode to one U+2014 character.
**Capture:** 2026-12-17T20:48Z (UTC, s26; original capture 2026-12-17T15:08:00Z) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · only tracked
working-tree changes are the pre-existing ` M memdio-issues.md` and ` M status.md`.

## 1. Recorded values

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| **Bytes** | **720** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **13** (`wc -l`; `len(bytes.splitlines())` = 13; 13 `\n` bytes, ends with a newline, LF only, no CR) |
| **SHA-256** | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** |
| MD5 (cross-reference) | `7b67fc0f3c21609a779226efeaacb7de` |
| Non-ASCII bytes | **3** — the single em dash in `:13` `(no output — empty match set)` is one U+2014 code point encoded as the three UTF-8 bytes `E2 80 94` at byte offsets **699–701** (so 720 B = **718 characters** = 720 − 2) |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85`, `100644 blob` in the `dfdef82` tree |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime | `2026-12-16 18:45:20.384127561Z`, mode 644 |
| birth time | `2026-12-16 18:17:39.390048359Z` (28 min before the mtime; the content was written last, the file was created earlier) |
| Snapshot copies | three byte-identical copies (720 B / `a3e5cb74…9e1d`) under `source-snapshot-final-s24/tree/phase5-results/`, `source-snapshot-s24/tree/phase5-results/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/` |

## 2. Line map (13 lines)

| Line | Content |
|---:|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | blank |
| 7–9 | Scope note: verbatim criterion-9 file set; `tests/test_rust_dsp_cross_language.py` out of scope, not scanned |
| 10 | blank |
| 11 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 12 | `Output:` |
| 13 | `    (no output — empty match set)` |

## 3. Corroboration (checked live, not taken from the file's own text)

- **Command (`:2`) is character-identical to criterion 9.** `plans/phase5-exit-criteria.md:13`
  contains the same string between backticks; a programmatic comparison of the criterion's inline
  code span against the header line (after stripping the 4-space indent) returns `identical: True`.
- **Re-running that exact command (read-only, repeated in this revision)**: **exit 0** with **0 bytes** of stdout/stderr —
  matching `:11` `Exit code: 0` and `:13` `(no output — empty match set)`.
- **Glob inputs exist**: `tests/test_*parity*.py` expands to
  `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`,
  `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`; plus
  `tests/test_codec_determinism.py` and `memdio-rs/tests/byte_parity.rs` — all present.
- **Tool line (`:3`)** matches live `grep --version` → `grep (GNU grep) 3.8` and
  `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` (the header drops
  the comma after "bash").
- **Host line (`:4`)** matches live `uname -srm` → `Linux 7.0.0-38-generic x86_64` and
  `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`.
- **UTC (`:5`) `2026-12-16T18:45:09Z`** is 11 s before the file mtime (`18:45:20.384Z`) — a normal
  write-out lag, consistent.
- **Snapshot copies** are byte-identical to the live file (720 B / `a3e5cb74…9e1d`), so the content
  is stable across the s24 freeze and today.

## 4. Note on `phase5-results/INDEX.md` (not part of this evidence file)

`INDEX.md` still carries stale claims about c9:

- `:5` "c9/c10/c11/c12/c14/c15 are untracked" — false live: this file is tracked (blob
  `b1913955…`) and clean.
- `:19` row 9 "**PRESENT, NOT ACCEPTANCE-GRADE** … its command (`grep -r -v ...
  plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set.
  Re-run needed." — false live: `:2` **is** the criterion-9 grep verbatim (inverted `!`, exact file
  set), and the re-run gives exit 0 with no output.
- `:40`, `:51`, `:66`, `:79` repeat the "wrong command" / "no header" / "untracked" readings.

Those INDEX lines predate the current file content; correcting them is INDEX-owner work, not an
edit to this evidence.

## 5. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; no network call; no `pytest`, `cargo`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `bash`, `git ls-files`, `git status`, `git log`,
`git hash-object`, `git ls-tree`, `find`, `uname`, `/etc/os-release`, and an in-memory byte read and
regex comparison with `.venv/bin/python`. The non-ASCII scan enumerated every byte with value >= 128
and found `E2 80 94` at offsets 699, 700 and 701, i.e. one U+2014 character in three bytes; the
criterion-9 grep re-run exited 0 with 0 bytes on stdout and 0 bytes on stderr.

---

*Revised read-only at HEAD `e1b9066` on 2026-12-17T20:48Z (original report captured 2026-12-17T15:08:00Z); sizes, hashes, offsets and Git states are capture-time.*

# P5-C9-EVIDENCE-FACTS-RB-S26 — live verification of the C9 no-tolerance grep evidence

**Capture:** 2026-12-18T03:41:39Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file was written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-execution of the recorded grep, no network call.
**Baseline tracked changes** (untouched): ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; live checks were run
directly with read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c9-no-tolerance-grep.txt`** (the only 720-byte file in `phase5-results/`;
3 snapshot copies also match the same digest):

| Property | Requested | Live at 03:41:39Z | Verdict |
|---|---|---|---|
| bytes | 720 B | `stat -c %s` = **720**; Python `len(bytes)` = **720**; `git cat-file -s HEAD:<path>` = **720** | **VERIFIED** |
| lines | 13 | `wc -l` = **13**; LF count = **13**; Python `splitlines()` = **13**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `a3e5cb74…` | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-16 18:45:20Z** (`384127561` ns) | frozen |
| snapshot copies | — | 3 identical copies, each 720 B / sha `a3e5cb74…9e1d`: `source-snapshot-final-s24/tree/phase5-results/…`, `source-snapshot-s24/tree/phase5-results/…`, and nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/…` | **VERIFIED** |
| snapshot manifests | — | final-s24 `manifest.json` L2863–2868 and s24 `manifest.json` L2548–2553 both list `size: 720`, `sha256: a3e5cb74…9e1d`, `mode: 0o644`, `origin: untracked` | consistent |

## 2. Content — VERIFIED verbatim (all 13 lines)

```
1  Exact command (run from /home/node/work/memdio):
2      ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
3  Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4  Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5  UTC timestamp: 2026-12-16T18:45:09Z
6  (blank)
7  Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
8  supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
9  is out of scope and was not scanned.
10 (blank)
11 Exit code: 0 (expected: inverted grep found no matches)
12 Output:
13     (no output — empty match set)
```

Byte-level checks: LF count 13 and CR count 0; line 6 and line 10 are empty; lines 7–9 wrap the
scope note; line 13 begins with four spaces and contains the em dash; file ends at line 13 with LF.
Recorded command L2 is an **inverted** grep (`! grep -rnE`) over the four-path criterion-9 file set
(`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`,
`memdio-rs/tests/byte_parity.rs`); all referenced glob/file paths exist in the current tree
(`tests/test_*parity*.py` matches `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
`test_native_python_byte_parity.py`, `test_parity_native_locator.py`; the other three paths exist).
Recorded header timestamp L5 `2026-12-16T18:45:09Z` is 11 s before the file mtime (18:45:20Z), and L11
records exit code 0 with an empty match set at L13.

## 3. Adjacent observation (not a change made here)

`phase5-results/INDEX.md` L19 (mtime 2026-12-17 04:36Z, 8,095 B) describes c9 as **"PRESENT, NOT
ACCEPTANCE-GRADE" / "Untracked"** with a command lacking `!` and a wrong file set; L40/L51/L55/L66/L79
repeat the redo/header notes. That row is **stale relative to the live artifact**: the tracked file at
HEAD has an inverted `!` grep over the expanded criterion-9 file set, includes the command/version/
host/UTC header, and `git ls-files` shows it tracked (commit `dfdef82`). This report does not edit the
INDEX; it flags the mismatch for the owner of the index/verdict record.

## 4. Limits

This verifies the stored artifact and its provenance/snapshot identity; it does **not** re-execute the
grep (the recorded run is from 2026-12-16T18:45Z, HEAD-era tree) and does not adjudicate acceptance
status beyond what the artifact bytes say.

## Verdict

**VERIFIED.** `phase5-results/c9-no-tolerance-grep.txt` is live at **720 B / 13 LF lines** (0 CR, fully
terminated), sha256
**`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** (prefix `a3e5cb74`), identical
to its HEAD blob and three snapshot copies, tracked mode 100644 and clean, mtime 2026-12-16
18:45:20Z; content records the inverted grep command, exit code 0 and empty match set.

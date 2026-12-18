# P5-C9-EVIDENCE-FACTS-RJ-S26 — live verification of the C9 no-tolerance grep evidence

**Capture:** 2026-12-18T04:03:23Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-execution of the recorded grep, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; live checks were run
directly with read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c9-no-tolerance-grep.txt`**:

| Property | Requested | Live at 04:03:23Z | Verdict |
|---|---|---|---|
| bytes | 720 B | `stat -c %s` = **720**; Python `len(bytes)` = **720**; `git cat-file -s HEAD:<path>` = **720** | **VERIFIED** |
| lines | 13 | `wc -l` = **13**; LF count = **13**; Python `splitlines()` = **13**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `a3e5cb74…` | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty | **VERIFIED** |
| mtime | frozen | **2026-12-16 18:45:20Z** (`384127561` ns) | frozen |
| snapshot copies | — | 4 identical copies, each 720 B / sha `a3e5cb74…9e1d`: live file + `source-snapshot-final-s24/tree/phase5-results/…` + `source-snapshot-s24/tree/phase5-results/…` + nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/…` | **VERIFIED** |
| manifests | — | final-s24 `manifest.json` L2863–2868 and s24 `manifest.json` L2548–2553 both list `size: 720`, `sha256: a3e5cb74…9e1d`, `mode: 0o644`, `origin: untracked` | consistent |

## 2. Content — VERIFIED verbatim (13 lines, 0 CR)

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
10  (blank)
11  Exit code: 0 (expected: inverted grep found no matches)
12  Output:
13      (no output — empty match set)
```

Byte-level: lines 6 and 10 are blank; line 13 starts with four spaces and uses the em dash (`—`);
every line ends in LF; no content after line 13. L5 timestamp (18:45:09Z) precedes mtime
(18:45:20Z) by 11 s. L2 is an **inverted** `! grep -rnE` over the four-path criterion-9 file set
(`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`,
`memdio-rs/tests/byte_parity.rs`); L11 records exit code 0; L12–L13 record empty output.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` (mtime 2026-12-17 04:36Z) L19 calls c9 "PRESENT, NOT ACCEPTANCE-GRADE" /
"Untracked" with a command lacking `!`; L40/L51/L55/L66/L79 repeat redo/header notes. Those lines are
stale relative to the live artifact: the file is tracked at HEAD (commit `dfdef82`) and contains the
inverted `!` grep over the expanded file set plus a command/tool/host/UTC header. Flagged only; no
file edited.

## 4. Limits

Verifies the stored artifact (identity, Git state, snapshot copies/manifests, verbatim content); does
not re-execute the recorded grep or adjudicate criterion-9 acceptance beyond the artifact bytes.

## Verdict

**VERIFIED.** `phase5-results/c9-no-tolerance-grep.txt` is live at **720 B / 13 LF lines** (0 CR, fully
terminated), sha256
**`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** (prefix `a3e5cb74`), identical
to its HEAD blob and four snapshot copies, tracked mode 100644 and clean, mtime 2026-12-16 18:45:20Z;
content records the inverted grep command, exit code 0 and empty match set.

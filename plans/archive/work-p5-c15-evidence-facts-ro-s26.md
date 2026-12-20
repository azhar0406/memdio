# P5-C15-EVIDENCE-FACTS-RO-S26 — live verification of the C15 parity doc set-equality evidence

**Capture:** 2026-12-18T04:20:45Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-execution of the recorded commands, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c15-parity-doc-set-equality.txt`**:

| Property | Requested | Live at 04:20:45Z | Verdict |
|---|---|---|---|
| bytes | 2,342 B | `stat -c %s` = **2342**; Python `len(bytes)` = **2342**; `git cat-file -s HEAD:<path>` = **2342** | **VERIFIED** |
| lines | 41 | `wc -l` = **41**; LF count = **41**; Python `splitlines()` = **41**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `5d62a968…` | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-16 18:45:20Z** (`384127561` ns) | frozen |
| snapshot copies | — | 4 identical copies, each 2,342 B / sha `5d62a968…0f3df`: live file + `source-snapshot-final-s24/tree/phase5-results/…` + `source-snapshot-s24/tree/phase5-results/…` + nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/…` | **VERIFIED** |
| manifests | — | final-s24 `manifest.json` L2759–2764 and s24 `manifest.json` L2500–2505 list `size: 2342`, `sha256: 5d62a968…0f3df`, `mode: 0o644`, `origin: untracked` | consistent |

## 2. Content — VERIFIED verbatim structure (41 lines, 0 CR)

Header and commands (L1–L25):

- L1 `Exact command 1 (set-equality check, run from /home/node/work/memdio):`.
- L2–L20 an inline `.venv/bin/python -c` script that reads `PARITY.md`, extracts
  `tests/test_[A-Za-z0-9_]+\.py`, globs `tests/test_*parity*.py`, filters `listed_parity` with
  `fnmatch.fnmatch(f, 'tests/test_*parity*.py')`, computes `missing = actual - listed` and
  `extra = listed_parity - actual`, prints the five sets, and exits 1 unless both are empty, printing
  `SET EQUALITY: PASS` at the end.
- L21–L22 `Exact command 2 (forbidden wording check):` and
  `grep -niE 'approximate[[:space:]]+parity' PARITY.md`.
- L23 `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`.
- L24 `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.
- L25 `UTC timestamp: 2026-12-16T18:45:12Z`; L26 blank.

Recorded outputs (L27–L41):

- L27 `Set-equality output:`; L28 `listed (all tests/test_*.py in PARITY.md):` lists six files
  (`test_codec_determinism.py`, `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
  `test_native_python_byte_parity.py`, `test_parity_native_locator.py`,
  `test_rust_dsp_cross_language.py`).
- L29 `listed ∩ parity-glob:` and L30 `actual (tests/test_*parity*.py on disk):` both list the same
  four files (`test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
  `test_native_python_byte_parity.py`, `test_parity_native_locator.py`).
- L31 `missing (actual - listed): []`; L32 `extra (listed_parity - actual): []`; L33
  **`SET EQUALITY: PASS`**; L34 `Exit code 1: 0`; L35 blank.
- L36 `Forbidden-wording grep output:`; L37 `(no output — empty match set)`; L38
  **`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`**; L39 blank.
- L40–L41 verdict (2 lines): `Verdict: PASS — filenames listed in PARITY.md equal the existing
  tests/test_*parity*.py` / `files in both directions; no "approximate parity" wording in PARITY.md.`

Byte checks (`cat -A` equivalent via Python): LF 41, CR 0, terminal LF present, nothing after L41.
The evidence correctly reports exit code 1 for the inverted-forbidden-wording grep (no match is the
desired result).

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` L5 says c15 is "untracked"; L25 says **"PRESENT, INCOMPLETE HEADER"**
(missing tool version/host/UTC header); L42/L51/L70/L80 repeat the missing-header/untracked note.
Those lines are stale relative to the live artifact: `git ls-files` shows it tracked (mode 100644,
commit `dfdef82`), and the 41-line file includes tool version (L23), host OS (L24), UTC timestamp
(L25), both exact commands, and both exit codes. Flagged only; no file edited.

## 4. Limits

Verifies the stored artifact (identity, Git state, snapshot copies/manifests, verbatim content); does
not re-execute either recorded command or adjudicate criterion-15 acceptance beyond the artifact.

## Verdict

**VERIFIED.** `phase5-results/c15-parity-doc-set-equality.txt` is live at **2,342 B / 41 LF lines**
(0 CR, fully terminated), sha256
**`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** (prefix `5d62a968`), identical
to its HEAD blob and four snapshot copies, tracked mode 100644 and clean, mtime 2026-12-16 18:45:20Z;
content records `SET EQUALITY: PASS` (missing/extra empty), forbidden-wording grep empty with exit
code 1, and verdict PASS.

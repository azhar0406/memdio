# P5-C10-L1-9-CF-S26 — verbatim L1–L9 of c10-no-pymc-grep.txt

**Task:** Quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim
(byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C10 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| **Lines (`wc -l`)** | **9** |
| **Bytes (`wc -c`)** | **447 B** |
| **SHA-256** | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| SHA-256 (16-prefix) | `311b2b005cb57bc8` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 9 `\n` bytes = 9 physical lines) |
| Non-ASCII in file | **one** em-dash (U+2014 `—`) on **L9** (col 15); all other lines pure ASCII |
| Trailing-space lines | **none** |

The file is **9 lines** total; **L1–L9 is the entire file**. It uses the
**`label: value`** plain-text convention (no `#` prefix, no spaces around the colon,
no fixed-width padding, no borders) — the **same convention** as the sibling C11
(`c11-no-conditional-ecc-grep.txt`, 9 L / 399 B) and C9
(`c9-no-tolerance-grep.txt`, 13 L / 720 B) grep-evidence files. This is **distinct**
from the `key=value` convention of C5, the `#`-comment convention of C3/C4/C8, and
the `key : value` fixed-width-label convention of C6.

## 2. Lines 1–9 verbatim (byte-exact)

**`phase5-results/c10-no-pymc-grep.txt` L1–L9 (the entire file):**

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `Exact command (run from /home/node/work/memdio):` |
| **L2** | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| **L3** | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **L4** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L5** | `UTC timestamp: 2026-12-16T18:45:09Z` |
| **L6** | *(empty line)* |
| **L7** | `Exit code: 0 (expected: inverted grep found no matches)` |
| **L8** | `Output:` |
| **L9** | `    (no output — empty match set)` |

**Non-ASCII codemap for L9:** the single em-dash is U+2014 `—` (byte sequence
`E2 80 94`, displayed as `M-bM-^@M-^T` in `cat -A`). All other characters in the file
are ASCII.

## 3. Line-level reading

- **L1** — the **command-intro line**: `Exact command (run from /home/node/work/
  memdio):`. The **working directory** (`/home/node/work/memdio`, the repo root) is
  stated explicitly here (unlike the C5 file where `cwd=` is a separate key=value line).
  The **(run from …)** parenthetical notes the command was executed from the repo root.
- **L2** — the **exact command** (indented 4 spaces): `! grep -rn '_PyMC'
  tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`.
  The **`!`** inverts the pipeline's exit code: the command **exits 0 iff no non-DSP
  line** in the target files contains `_PyMC`. The **`grep -rn`** is a recursive
  plain-string grep for `_PyMC` across the **parity test files**
  (`tests/test_*parity*.py` — four files: `test_codec_parity_matrix.py`,
  `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`,
  `test_parity_native_locator.py`), the **codec-parity-matrix** test file (redundant
  with the glob but named explicitly for clarity), and **`PARITY.md`** itself. The
  **`| grep -v 'DSP'`** pipes the output through an inverted grep that
  **excludes** any line containing the string `DSP`. This **proves** that `_PyMC`
  (the Python reference model for DSP signal processing) has **no framing authority**
  in the parity tests or `PARITY.md` — it may appear only in **DSP** context (which is
  filtered out).
- **L3** — the **tool versions**: `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release
  (x86_64-pc-linux-gnu)`. **GNU grep 3.8** and **GNU bash 5.2.15** — the **same**
  versions as C11 (`c11-no-conditional-ecc-grep.txt` L3) and C9
  (`c9-no-tolerance-grep.txt`).
- **L4** — the **host OS**: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic
  x86_64`. **Debian 12 bookworm**, kernel **7.0.0-38-generic**, arch **x86_64** — the
  **same** host/kernel/arch as all s24 evidence.
- **L5** — the **UTC timestamp**: `2026-12-16T18:45:09Z`. This is the **same instant**
  as C11 (`2026-12-16T18:45:09Z`) and C9 (`2026-12-16T18:45:09Z`) — all three grep
  evidence files were recorded at the **same UTC instant** (the s24 grep batch).
- **L6** — a **blank line** (separator between the metadata block and the results block).
- **L7** — the **exit code**: `Exit code: 0 (expected: inverted grep found no
  matches)`. The **inverted** grep exits **0** because **no non-DSP line** in the
  target files contains `_PyMC`. The **(expected: …)** parenthetical confirms the
  expected outcome.
- **L8** — the **output label**: `Output:` (introduces the grep output, which is the
  empty match set on L9).
- **L9** — the **output**: `(no output — empty match set)`. The **empty match set**
  (no lines matched) is the **criterion-10 PASS** condition. The **em-dash** (U+2014)
  separates `(no output` from `empty match set)`. This is the **only non-ASCII
  character** in the entire file.

## 4. Cross-check

- **File identity** (9 L / 447 B / `311b2b00…`): tracked, clean, NL-terminated. The
  447-byte size is consistent with the 9-line plain-text convention (comparable to
  C11's 399 B and C9's first 9 lines).
- **The `_PyMC` grep target** (L2) matches the **criterion-10 proof** in
  `plans/phase5-exit-criteria.md:14` exactly: the criterion says `! grep -rn '_PyMC'
  tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`
  exits 0 — **byte-identical** to the L2 command.
- **The `_PyMC` occurrences in `PARITY.md`** (L20 and L46) both contain the string
  `DSP` (L20: "DSP-signal cross-check"; L46: "DSP sub-reference"), so `grep -v 'DSP'`
  **filters them out** — the inverted grep correctly exits 0. **Zero** parity test
  files contain `_PyMC` (all four `tests/test_*parity*.py` files have **0**
  occurrences). This **confirms** the criterion-10 PASS: no non-DSP `_PyMC` reference
  exists in parity tests or `PARITY.md`.
- **The `2026-12-16T18:45:09Z` UTC timestamp** (L5) is **identical** to C11 and C9 —
  all three were recorded in the **same grep batch** at the same instant. This is
  **earlier** than the s24 main batch (C1 at 03:23:47Z, C4 at 04:35:06Z, C5 at
  06:50:49Z, C6 at 07:14:38Z) — the C9/C10/C11 grep evidence was recorded as a
  **separate batch** at 18:45:09Z.
- **The `grep (GNU grep) 3.8` / `GNU bash 5.2.15(1)`** tool versions (L3) are
  **identical** to C11 (L3) and C9 (L3) — the same host tools.
- **The `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`** host OS
  (L4) is **identical** to C11 (L4) and C9 (L4) — the same physical host.
- **The `label: value` convention** (no `#` prefix, no spaces around `:`, no
  fixed-width padding) is **shared** with C11 (9 L) and C9 (13 L) — the grep-evidence
  file family. All three use the same structural layout: L1 command-intro, L2 command,
  L3 tool version, L4 host OS, L5 UTC timestamp, L6 blank, L7 exit code, L8 output
  label, L9 output.
- **The single em-dash on L9** is the **only non-ASCII character** in the file — the
  same **1 em-dash** pattern as C11 (L9) and C9 (L13). The em-dash is used in the
  `(no output — empty match set)` phrase, consistent across all three grep evidence
  files.

## 5. Conclusion

`phase5-results/c10-no-pymc-grep.txt` is **9 lines / 447 B**, SHA-256
**`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`**, tracked, clean,
**newline-terminated** (9 `\n` bytes = 9 physical lines), with **one em-dash** (U+2014)
on **L9** and **no trailing whitespace**. **Lines 1–9** (the entire file) are quoted
byte-exact above. The file records the **criterion-10 machine-check**: the inverted
`grep -rn '_PyMC'` pipeline (L2) across parity test files + `PARITY.md`, filtered by
`grep -v 'DSP'`, which **exits 0** (L7) because **zero** parity test files contain
`_PyMC` and the **two** `_PyMC` references in `PARITY.md` (L20, L46) both contain
`DSP` (and are therefore filtered out) — the **criterion-10 PASS** condition
(no `_PyMC` framing authority remains). The `label: value` convention, the
`2026-12-16T18:45:09Z` UTC instant, the `grep 3.8` / `bash 5.2.15` tool versions, and
the `Debian 12 bookworm` / `7.0.0-38-generic x86_64` host OS are **identical** to the
sibling C11 and C9 grep evidence files (same grep batch, same instant, same tools,
same host). **0 drift** vs the live measure above; no file was modified; the C10
command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C10 command (`! grep -rn '_PyMC'
tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`)
was not re-executed. Only static reads (`wc -lc`, `sha256sum`, `git ls-files
--error-unmatch`, `sed | cat -A`, a Python byte-level non-ASCII/trailing-space scan,
and `grep` against `PARITY.md` and the parity test files for `_PyMC` occurrence
counts) were used.*
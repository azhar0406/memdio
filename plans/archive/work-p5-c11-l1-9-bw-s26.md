# P5-C11-L1-9-BW-S26 — all 9 lines of c11-no-conditional-ecc-grep.txt verbatim

**Task:** Quote all 9 lines of `phase5-results/c11-no-conditional-ecc-grep.txt` verbatim
(byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The criterion-11 grep
command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| **Lines (`wc -l`)** | **9** |
| **Bytes (`wc -c`)** | **399 B** |
| **SHA-256** | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| SHA-256 (16-prefix) | `8c002f6e978978f1` |
| Git | tracked, clean |
| mtime | 2026-12-16 18:45 (the file's last-modified; the UTC header line inside records `2026-12-16T18:45:09Z`) |
| Final byte | `0x0a` (newline — **NL-terminated**; 9 `\n` bytes = 9 physical lines) |
| Non-ASCII in L9 | **1 em-dash** (U+2014 `—`); L1–L8 pure ASCII |
| Trailing-space lines | **none** |

This is the complete file — **9 lines total, all quoted**. L1–L8 are pure ASCII key-labels and the
key=value content of the environment/command block; L6 is the single empty (blank) separator; L9
carries the **only** non-ASCII character in the file (1 em-dash).

## 2. All 9 lines verbatim (byte-exact)

| Line | Content (byte-exact) | Non-ASCII |
|---:|---|---|
| **L1** | `Exact command (run from /home/node/work/memdio):` | none |
| **L2** | `    ! grep -n 'except ImportError' memdio/core/encoder.py` | none |
| **L3** | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | none |
| **L4** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | none |
| **L5** | `UTC timestamp: 2026-12-16T18:45:09Z` | none |
| **L6** | *(empty line)* | none |
| **L7** | `Exit code: 0 (expected: inverted grep found no matches)` | none |
| **L8** | `Output:` | none |
| **L9** | `    (no output — empty match set)` | 1 em-dash `—` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture). L2 and L9
are indented with **4 leading spaces** (the file's `key: value` convention: the label at column 0;
the wrapped value indented 4 spaces). No line has trailing whitespace.

## 3. Line-level reading

- **L1** — the **command-label** line: `Exact command (run from /home/node/work/memdio):` — the
  preamble to the exact grep+inverter command, with its working directory (`/home/node/work/memdio`,
  the repo root).
- **L2** — the **exact command** (indented 4 spaces): `    ! grep -n 'except ImportError'
  memdio/core/encoder.py` — the **criterion-11** proof. Decoding:
  - The leading `!` is the **shell negation** (bash's history expansion `!` in this context means
    "invert the exit code" — i.e. exit 0 if grep finds **no** matches, exit 1 if grep **does** find
    any). This is the **inverted-grep idiom** for criterion 11: the criterion is that
    **`except ImportError` does NOT appear** in `memdio/core/encoder.py` (i.e. the encoder has **no
    conditional-ECC gate** — ECC is not opt-in via an import-failure check).
  - `grep -n` — print matching lines **with line numbers** (the `-n` flag: if it **did** match, any
    matching line numbers would appear in the output; the **empty match set** confirms **zero**
    matches).
  - `'except ImportError'` — the **exact string** to search for (in single quotes — no shell
    expansion; search for the **literal** string `except ImportError`).
  - `memdio/core/encoder.py` — the **target file** (the encoder module under the Python package
    `memdio/` at the repo root; the file where criterion 11 says the conditional-ECC `except
    ImportError` guard **must not** be present).

  **Interpretation:** the **empty match set** (no grep output) + **exit code 0** (the `!` inversion,
  i.e. "no matches" from grep got inverted to 0) is the **criterion-11 PASS** — the encoder has
  **no `except ImportError`** guard (no conditional-ECC path). If the encoder **did** have `except
  ImportError` (a conditional/ECC-optional path), grep would print line numbers and the `!` would
  invert to exit 1, **failing** criterion 11.

- **L3** — the **tool version** line: `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release
  (x86_64-pc-linux-gnu)` — the provenance of the **inversion tool** (`bash` running `grep`). The
  **(x86_64-pc-linux-gnu)** is the `bash` build target triple; **`1`** in `5.2.15(1)-release` is
  bash's **internal patch-level** marker (a bash convention, not a line number).
- **L4** — the **host OS** line: `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic
  x86_64` — the distro (Debian 12 bookworm) + a compressed `uname -m`-form host (`7.0.0-38-generic
  x86_64` — kernel + arch). This matches the s24-host lineage (`a7yr9xquq7`, `7.0.0-38-generic`,
  Debian 12).
- **L5** — the **UTC timestamp**: `2026-12-16T18:45:09Z` — the capture instant (18:45:09Z on
  2026-12-16). This is a **historical s24-window** capture (the 18:45 window; consistent with the
  C9 sibling window).
- **L6** — the **empty separator** line (key block → output block).
- **L7** — the **exit-code** line: `Exit code: 0 (expected: inverted grep found no matches)` — the
  **exit code** of the `! grep …` command is **0**, which (with the `!` inversion) means
  **grep found no matches** — i.e. there is **no** `except ImportError` in the target file. The
  `(expected: …)` parenthetical **documents the pass-condition** explicitly: the **inverted** grep
  returning exit 0 is **the expected (passing) outcome**. If grep **had** matched, the `!` would
  invert to exit 1, and the annotation would read `(expected: … no matches)` — but it got matches,
  contradicting the expectation — i.e. the line **self-documents** that an exit 0 here is **the
  PASS path**.
- **L8** — the **output label**: `Output:` — the header for the (empty) grep output that follows.
- **L9** — the **output content** (indented 4 spaces, 1 em-dash `—`): `    (no output — empty match
  set)` — the **actual output** of the command: **no output** (empty match set). The em-dash
  (U+2014 `—`) is the file's **only** non-ASCII character.

## 4. Cross-check

- **File identity** (9 L / 399 B / sha `8c002f6e…`) and **all 9 lines** are **freshly** re-measured
  this session (this is the **first** C11 capture this session; there are no earlier C11
  line-window reports to compare against).
- The **criterion-11 semantics** are internally consistent within the file:
  - L2 (the command) + L7 (the exit annotation) + L9 (the empty output) **together** assert:
    "`! grep -n 'except ImportError' memdio/core/encoder.py` produced **no output** (empty match
    set) and exited **0** (the `!` inverting grep's "no match" to 0)" — i.e. the encoder **does not
    contain** `except ImportError`.
  - The **three independent checks** are all **mutually consistent**: (a) no match (L9), (b) the
    `!` inversion of that "no match" → exit 0 (L7), and (c) the **expected** interpretation (L7's
    parenthetical). All three agree.
- The **host/OS/tool-version** lines (L3, L4) are **consistent** with the s24 evidence lineage
  (Debian 12, kernel 7.0.0-38, x86_64, `a7yr9xquq7` host — the same host the C9/C4/C5/C7 s24
  evidence was recorded on).
- The **UTC** (L5 `2026-12-16T18:45:09Z`) is in the **C9 sibling**'s UTC window (the C9 no-
  tolerance grep was also `2026-12-16T18:45:09Z` — **the exact same instant**). This places C11's
  capture **co-temporal** with C9's capture (both recorded at 18:45:09Z), so the two are from the
  **same s24 evidence batch**.
- The **`except ImportError`** target is the **criterion-11 gate**: the criterion is that the
  encoder's ECC path is **not** conditional on a missing import (i.e. ECC is **always on**, not
  opt-out via `try: import … except ImportError: <fallback to pure-python>`). An **empty match set**
  (no `except ImportError` in the encoder) is the **PASS** path for this criterion.

## 5. Conclusion

`phase5-results/c11-no-conditional-ecc-grep.txt` is **9 lines / 399 B**, SHA-256
**`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`**, tracked, clean,
newline-terminated (final byte `0x0a`), with **1 em-dash** (on L9 only; L1–L8 pure ASCII), no
trailing spaces. **All 9 lines** quoted byte-exact above: the **command label** (L1), the **exact
inverted-grep command** (L2, `! grep -n 'except ImportError' memdio/core/encoder.py`), the
**tool versions** (L3, grep 3.8 + bash 5.2.15(1) x86_64-pc-linux-gnu), the **host OS** (L4, Debian
12 bookworm, kernel 7.0.0-38, x86_64), the **UTC capture** (L5, `2026-12-16T18:45:09Z` — co-temporal
with C9), the **blank separator** (L6), the **exit-code line self-documenting the pass-condition**
(L7, `Exit code: 0 (expected: inverted grep found no matches)` — the `!` inversion of "no match" →
exit 0 = PASS), the **output label** (L8, `Output:`), and the **output** (L9, indented
`(no output — empty match set)` with 1 em-dash). The file **asserts criterion-11 PASS**: the encoder
has **no `except ImportError`** guard (no conditional-ECC path). **0 discrepancies; no file was
modified; the C11 grep was not re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C11 grep command was not re-executed. Only static reads (`ls -la`, `wc -lc`,
`sha256sum`, `git ls-files --error-unmatch`, `cat -A`, `ode -An -tx1` on the final byte, and a
byte-level non-ASCII/trailing-space scan) were used.*
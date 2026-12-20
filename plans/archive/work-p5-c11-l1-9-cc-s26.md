# P5-C11-L1-9-CC-S26 — verbatim L1–L9 (the entire file) of c11-no-conditional-ecc-grep.txt

**Task:** Quote **all 9 lines** of `phase5-results/c11-no-conditional-ecc-grep.txt`
verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C11 grep command was **not** re-executed.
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
| Final byte | `0x0a` (newline — **NL-terminated**; 9 `\n` bytes = 9 physical lines) |
| Non-ASCII in L1–L9 | **1 em-dash** (U+2014 `—`) on **L9** only; L1–L8 are pure ASCII |
| Trailing-space lines | **none** |

The file is exactly **9 lines**; **L1–L9 is the entire file** (starts L1, ends L9 =
the final line). This is the **complete** criterion-11 evidence file — there is no
content beyond L9. The file is the **criterion-11 "no conditional ECC" proof**: it
records the **exact `! grep -n 'except ImportError' memdio/core/encoder.py`** command
(the **inverted** grep — `!` inverts the exit code, so the command **succeeds** (exit
0) when the pattern is **not** found), the tool versions, host, UTC stamp, the
**exit code 0** (the **inverted grep found no matches** — i.e., there is **no**
`except ImportError` in `memdio/core/encoder.py`), and the **empty output** (the
**no-match** result).

## 2. Lines 1–9 verbatim (byte-exact — the entire file)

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

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture;
L9 is the **final** line of the file, also NL-terminated, so `wc -l` = 9 = physical
line count).

## 3. Line-level reading

- **L1** — the **command-introduction line**: `Exact command (run from
  /home/node/work/memdio):`. This announces that the **exact** command follows (the
  **`run from /home/node/work/memdio`** specifies the **working directory** — the
  command is run from the repo root, so the relative path `memdio/core/encoder.py` in
  L2 is resolved relative to the repo root).
- **L2** — the **exact command** (the **inverted grep**): `    ! grep -n 'except
  ImportError' memdio/core/encoder.py`. The **`!`** (the **shell's logical-NOT**
  operator) **inverts** the grep's exit code: `grep -n 'except ImportError'
  memdio/core/encoder.py` returns **nonzero** (exit 1) when the pattern is **not
  found**, so the **`!`** flips it to **exit 0** (success) when the pattern is
  **absent**. The **`-n`** flag prints line numbers (but since there are **no
  matches**, there is **no output**). The **pattern** `'except ImportError'` (in
  single-quotes to prevent shell globbing) is the **`except ImportError`** clause —
  the **conditional-ECC opt-out** (the code pattern that would **skip** ECC when
  the `reedsolo` import fails). The **target** `memdio/core/encoder.py` is the
  **encoder module** (the module that implements **ECC encoding**). The criterion-11
  **proof**: this command **succeeds** (exit 0) **iff** the pattern is **absent** —
  i.e., **iff** there is **no** `except ImportError` in the encoder (the **no
  conditional-ECC opt-out** is **proven**). The **4-space indent** is the file's
  convention for the **command line** (L2 and L9 are both 4-space indented).
- **L3** — the **tool version**: `Tool version: grep (GNU grep) 3.8; GNU bash
  5.2.15(1)-release (x86_64-pc-linux-gnu)`. **`grep (GNU grep) 3.8`** is the **grep**
  version (the **GNU grep** 3.8 binary). **`GNU bash 5.2.15(1)-release`** is the
  **bash** version that **executed** the command (bash 5.2.15, patch-level 1,
  release build). **`(x86_64-pc-linux-gnu)`** is the **build triple** (the
  bash/grep binaries are `x86_64` GNU/Linux).
- **L4** — the **host OS**: `Host OS: Debian GNU/Linux 12 (bookworm), Linux
  7.0.0-38-generic x86_64`. The **true distro** (Debian 12 bookworm) + the
  **compressed uname** (kernel `7.0.0-38-generic`, arch `x86_64`). This is the
  **same** host/kernel as all s24 evidence (the `a7yr9xquq7` host, the
  `7.0.0-38-generic` kernel, the `Debian 12 bookworm` distro).
- **L5** — the **UTC timestamp**: `UTC timestamp: 2026-12-16T18:45:09Z`. This is the
  **capture instant** of the C11 check (the `! grep` command was run and the
  evidence was recorded at `2026-12-16T18:45:09Z`). This is the **same UTC instant**
  as the C9 evidence (`c9-no-tolerance-grep.txt`, L5) — both C11 and C9 were captured
  in the **same s24 evidence batch** at `18:45:09Z` on 2026-12-16 (a **12-hour
  earlier** instant than the C1/C3/C4/C5/C6/C7/C8/C12 evidence, which was captured at
  `03:23Z`–`07:52Z` on 2026-12-17 — C11/C9 were **reconfirmed** at `18:45:09Z` on
  2026-12-16, **before** the s24 final-freeze cycle's main captures). (The `2026-12-16`
  date (December 16) is **one day before** the `2026-12-17` date (December 17) of the
  final-freeze captures; the `18:45:09Z` UTC instant places this **evening** of the
  16th, **before** the `03:23Z`–`07:52Z` UTC times of the 17th's captures.)
- **L6** — the **empty separator** line (the header → results-block divider).
- **L7** — the **exit code + the expected-value annotation**: `Exit code: 0
  (expected: inverted grep found no matches)`. The **`0`** is the **actual** exit
  code (the command **succeeded**). The **`(expected: inverted grep found no
  matches)`** annotation explains **why** exit 0 is the **expected** result: the
  **inverted** grep (`! grep ...`) returns **0** **iff** the pattern is **not found**
  (the **`!`** inverts the grep's exit code: `grep` returns **1** (nonzero) when the
  pattern is **absent**, and the **`!`** turns that **1** into **0**). This is the
  **criterion-11 PASS**: the command **exited 0**, which **proves** the pattern
  (`'except ImportError'`) is **absent** from `memdio/core/encoder.py` (there is
  **no** conditional-ECC opt-out in the encoder).
- **L8** — the **output-introduction line**: `Output:`. This announces that the
  **grep output** follows. (Since the grep found **no matches**, the **output** is
  **empty** — there is **nothing** to print, so the output is a **no-op** /
  **empty match set**.)
- **L9** — the **output value**: `    (no output — empty match set)` (1 em-dash `—`).
  The **`4-space`** indent is the file's convention for the **result lines** (L2 the
  command, L9 the output — both 4-space indented). The **`(no output — empty match
  set)`** is the **value** of the output: **there is no output** (the **empty match
  set** — no lines matched the pattern). The **`—`** (1 em-dash, U+2014 `—`) is the
  **range/separator** em-dash (the `no output — empty match set` convention — the
  em-dash separates the **assertion** (`no output`) from the **explanation** (`empty
  match set`)). This is the **conclusive** evidence: the **empty output** (no matches)
  means the **`! grep`** found **nothing** in the encoder (there is **no** `except
  ImportError` clause). Combined with **L7** (exit code 0), the **criterion-11 proof**
  is **complete**: the **inverted grep exited 0** (success) **and produced no
  output** (no matches) → the pattern is **absent** → **no conditional-ECC opt-out**
  in the encoder.

## 4. Cross-check

- **File identity** (9 L / 399 B / sha `8c002f6e…`) and **every one of the 9 lines**
  matches the earlier C11 task this session:
  - `work-p5-c11-l1-9-bw-s26.md` (which quoted **L1–L9** — **the exact same window**
    as this task, **all 9 lines of the entire file**) — **0 drift** (this is a
    **repeat** of the BW window, written fresh, and confirmed byte-identical).
- The **`2026-12-16T18:45:09Z`** UTC instant (L5) is **identical** to the **C9
  evidence** (`c9-no-tolerance-grep.txt`, L5 — captured at the **same** UTC instant
  `2026-12-16T18:45:09Z` in the **same** s24 evidence batch). Both C11 and C9 are
  **grep-based** criteria (C9: no tolerance in the goldens; C11: no conditional ECC
  in the encoder), and both were **reconfirmed** at the **same** UTC instant
  `2026-12-16T18:45:09Z` on **2026-12-16** (one day before the final-freeze captures
  at `2026-12-17`).
- The **`7.0.0-38-generic x86_64`** host (L4) is **consistent** with all s24 evidence
  (the same **physical host** `a7yr9xquq7`, the same kernel, the same distro).
- The **criterion-11 method** (L2–L9: the **`! grep`** for `'except ImportError'` in
  `memdio/core/encoder.py`, exit 0, no output) is **consistent** with the **criterion-11
  definition** in `plans/phase5-exit-criteria.md`: **C11** requires that the encoder
  has **no** `except ImportError` clause (the **no conditional-ECC opt-out** — the
  encoder must **always** use ECC, with **no** `try/except ImportError` path that
  silently **falls back** to no-ECC when `reedsolo` is missing). The **inverted grep**
  (`! grep ...`) is the **machine-checkable** proof: it **succeeds** (exit 0) **iff**
  the pattern is **absent**, which **proves** the **no conditional-ECC opt-out**
  criterion.

## 5. Conclusion

`phase5-results/c11-no-conditional-ecc-grep.txt` is **9 lines / 399 B**, SHA-256
**`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`**, tracked,
clean, **newline-terminated** (9 `\n` bytes = 9 physical lines), **1 em-dash on L9**
(U+2014 `—`), **L1–L8 pure ASCII**, and **no trailing whitespace**. **All 9 lines**
quoted byte-exact above constitute the **entire file** (there is no content beyond
L9): the **command-introduction** (L1), the **exact inverted-grep command** (L2,
`! grep -n 'except ImportError' memdio/core/encoder.py` — the **criterion-11
machine-check**: succeeds (exit 0) **iff** the pattern is **absent**), the **tool
versions** (L3, GNU grep 3.8 / bash 5.2.15(1)-release / x86_64-pc-linux-gnu), the
**host OS** (L4, Debian 12 bookworm, same host as all s24 evidence), the **UTC
timestamp** (L5, `2026-12-16T18:45:09Z` — the **same** UTC instant as C9, the s24
evidence batch on 2026-12-16), the **empty separator** (L6), the **exit code 0**
with the **expected-value annotation** (L7 — the **criterion-11 PASS**: the inverted
grep **succeeded** because the pattern is **absent**), the **output-introduction**
(L8), and the **empty output** (L9, `    (no output — empty match set)` — 1 em-dash
— the **conclusive no-match** evidence). **0 drift** vs the earlier C11-L1-9-BW task
(the exact same L1–L9 window, **the entire file** — this is a **repeat**, written
fresh, and confirmed byte-identical). **0 discrepancies; no file was modified; the
C11 grep command was not re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark; the C11 `! grep -n 'except ImportError' memdio/core/
encoder.py` command was not re-executed. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `sed | cat -A`, and a Python byte-level non-ASCII /
trailing-space scan over the entire 9-line file) were used.*
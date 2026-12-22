# P5-C3-L1-20-CD-S26 — verbatim L1–L20 of c3-native-python-byte-parity-final-s24.txt

**Task:** Quote lines 1–20 of `phase5-results/c3-native-python-byte-parity-final-s24.txt`
verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C3 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| **Lines (`wc -l`)** | **73** |
| **Bytes (`wc -c`)** | **5,516 B** |
| **SHA-256** | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| SHA-256 (16-prefix) | `7dbc44e7dc1db1c0` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 73 `\n` bytes = 73 physical lines) |
| Non-ASCII in L1–L20 | **1 em-dash** (U+2014 `—`) on **L1** only; L2–L20 are pure ASCII |
| Trailing-space lines in L1–L20 | **none** |

The file is 73 lines; **L1–L20** is the **20-line leading window** (starts L1, ends
L20 — not the file end). This window is the **entire `#`-comment evidence header**:
the title, the repo/branch/HEAD/host/OS/UTC lines, the **final-freeze snapshot pin**
triplet (frozen-snapshot path, snapshot_id, manifest sha), the **manifest-match**
assertion, the **identity_digest**, the **1,542-entry breakdown**, the
**self-verification PASS**, and the **native-extension provenance block** (the `.so`
path / sha / size / mtime / ABI). L1 is the only non-ASCII line (1 em-dash); L2–L20
are pure ASCII. No line has trailing whitespace.

## 2. Lines 1–20 verbatim (byte-exact)

| Line | Content (byte-exact) | Non-ASCII |
|---:|---|---|
| **L1** | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` | 1 em-dash `—` |
| **L2** | `# Repo: /home/node/work/memdio` | none |
| **L3** | `# Branch: phase5-parity` | none |
| **L4** | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` | none |
| **L5** | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` | none |
| **L6** | `# OS: Debian GNU/Linux 12 (bookworm)` | none |
| **L7** | `# UTC evidence header captured: 2026-12-17T07:52:14Z` | none |
| **L8** | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` | none |
| **L9** | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` | none |
| **L10** | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | none |
| **L11** | `#   manifest.sha256 matches: True` | none |
| **L12** | `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | none |
| **L13** | `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` | none |
| **L14** | `#   snapshot self-verification: RESULT: PASS` | none |
| **L15** | `# Native extension / build provenance:` | none |
| **L16** | `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | none |
| **L17** | `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | none |
| **L18** | `#   size: 9188200` | none |
| **L19** | `#   mtime_utc: 2026-12-17T07:47:33Z` | none |
| **L20** | `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)` | none |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture).
Every line is a `#`-comment (the evidence-file preamble convention). **L1** is the only
non-ASCII line (1 em-dash); **L2–L20** are pure ASCII. **No line has trailing
whitespace.** The **nested** items (L9–L14 under the "Frozen snapshot:" header at L8,
and L16–L20 under the "Native extension / build provenance:" header at L15) use a
**2-space** indent; L1–L8 and the two top-level section headers (L8, L15) are at column 0.

## 3. Line-level reading

- **L1** — the **file title**: `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY /
  AUTHORITY / ECC PYTEST (FINAL FREEZE s24)`. The **`#`** marks it as a comment (the
  evidence-file convention: the title is a comment so it doesn't leak into the output
  block). The **`—`** (1 em-dash, U+2014 `—`) is the **title-separator**. **`CRITERION
  3`** names the exit criterion this file proves. **`NATIVE-REQUIRED PYTHON BYTE-PARITY
  / AUTHORITY / ECC PYTEST`** is the **assertion** (the **Python** byte-parity path,
  with the **native** extension **required**, plus **authority** and **ECC** checks,
  passes under pytest). **`(FINAL FREEZE s24)`** is the **lineage tag** (the **final
  freeze** of the s24 cycle — the last capture; all post-s23 evidence was re-frozen at
  `s24`; the `final-s24` suffix marks the **frozen** record).
- **L2** — the **repo path** (`/home/node/work/memdio`): the canonical location.
- **L3** — the **branch** (`phase5-parity`): the active feature branch.
- **L4** — the **historical capture HEAD**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
  (short `64fae9b`) — the **commit the evidence was recorded against** (the
  **final-freeze HEAD**, not the current live HEAD `e1b9066`).
- **L5** — the **full `uname -a` host line** (the **same** as all s24 evidence — the
  same physical host `a7yr9xquq7`, the same `7.0.0-38-generic` kernel, the same
  `#38-Ubuntu` build tag, the same x86_64 arch).
- **L6** — the **OS** (the **true distro**: `Debian GNU/Linux 12 (bookworm)`).
- **L7** — the **UTC evidence-header capture stamp** (`2026-12-17T07:52:14Z`) — just
  after the `07:51:12Z` final freeze (L9's snapshot_id).
- **L8** — the **frozen-snapshot path**: `phase5-results/source-snapshot-final-s24`
  (the **final-freeze** snapshot directory; the 2-space indent for the nested items
  that follow begins at L9).
- **L9** — the **snapshot_id** (2-space indent): `p5-final-s24-20261217T075112Z-faa149c6`
  — the `p5` Phase-5 prefix, the `final-s24` marker, the `20261217T075112Z` freeze
  timestamp, and the `faa149c6` tail-id.
- **L10** — the **manifest sha256** (2-space indent):
  `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` — the **final**
  snapshot's `manifest.json` sha (1,542 entries). The **key marker** that this is the
  **final-freeze** record (versus the pre-freeze sibling which pins the `dbaf5a1d…`
  pre-toolchain manifest).
- **L11** — **`manifest.sha256 matches: True`** (2-space indent) — the
  **self-verification** (the snapshot's recorded manifest sha **matches** the sha
  recorded inside the manifest — the snapshot is **internally consistent**).
- **L12** — the **identity_digest** (2-space indent): `faa149c6a9bf7737f64632ed40cd8f4f
  1984f702b7d1a6d3a2b0b4f2df802e88` — the full hash of the snapshot (its `faa149c6`
  tail appears in L9's snapshot_id — the snapshot was **named by its own identity
  digest**).
- **L13** — the **entry breakdown** (2-space indent): `entries: 1542 (527 tracked, 1014
  untracked, 1 native .so), total_bytes=30602759`. **1,542 total**, **527 tracked**
  (Git index), **1,014 untracked** (outside Git — the `.venv/`, the snapshot directory
  itself, etc.), **1 native `.so`** (the compiled extension), **30,602,759 bytes** (~30.6 MB).
- **L14** — **`snapshot self-verification: RESULT: PASS`** (2-space indent) — the final
  snapshot self-check **verdict** (the snapshot is **intact**).
- **L15** — the **section header**: `# Native extension / build provenance:` (column 0).
- **L16** — the **`.so` path** (2-space indent):
  `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
  (the compiled extension's canonical location in the `.venv`).
- **L17** — the **`.so` sha256** (2-space indent):
  `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` — the compiled
  artifact's identity pin (the exact binary the Python tests loaded).
- **L18** — the **`.so` size** (2-space indent): `9188200` (9,188,200 bytes ≈ 9.19 MB).
- **L19** — the **`.so` mtime** (2-space indent): `2026-12-17T07:47:33Z` — the **build
  timestamp**. Built at `07:47:33Z`, **before** both the final freeze (`07:51:12Z`, L9)
  and the C3 capture (`07:52:14Z`, L7). (No contradiction: the `07:51:12Z` freeze is a
  **snapshot**, not a build — the `.so` was already built, then frozen, then used.)
- **L20** — the **ABI / extension-module detail** (2-space indent):
  `abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)`.
  The **standard `pyo3` extension-module ABI**: a **`cdylib`** crate type (C-ABI shared
  library) with CPython **symbols left undefined** at link time and **resolved at
  `dlopen`** (the Python interpreter's ELF `dlopen` resolves them at load). This is the
  **ABI-strict** native extension.

## 4. Cross-check

- **File identity** (73 L / 5,516 B / sha `7dbc44e7…`) and **every L1–L20 line** match
  the earlier C3 tasks this session:
  - `work-p5-c3-l1-10-bh-s26.md` / `work-p5-c3-l1-10-br-s26.md` /
    `work-p5-c3-l1-10-bw-s26.md` (each quoted **L1–L10** — a **leading subset** of this
    L1–L20 window) — all **0 drift**;
  - `work-p5-c3-l1-20-bk-s26.md` (quoted **L1–L20** — **the exact same window** as this
    task) — **0 drift** (this is a **repeat** of the BK window, written fresh, and
    confirmed byte-identical);
  - `work-p5-c3-l1-20-by-s26.md` (quoted **L1–L20** — **the exact same window**, the
    task immediately before this one) — **0 drift** (another **repeat**, byte-identical).
- The **native `.so` identity** (sha `d70bd1e9…` / size `9,188,200` / mtime `07:47:33Z`)
  **matches** the **C12 NATIVE BINDING** block pinned in `work-p5-c12-l21-44-bu-s26.md`
  (the `.so` recorded in `c12-rust-verification-loop.txt` is the **same** compiled
  artifact — a **byte-identical** later rebuild). The **`142fc95a…` build-id** on the C12
  side is a **different field** (the ELF `build-id` GSSA-section hash) — **different**
  **schemes** (`sha256` here vs. `build-id` there) for the **same** artifact, both
  **byte-stable** within their schemes.
- The **`64fae9b` HEAD** (L4), the **`07:52:14Z`** UTC (L7), the **`07:51:12Z`**
  snapshot_id (L9), and the **`b3944c7e…`** manifest sha (L10) are **all internally
  consistent** and match the **final-freeze C3 lineage** (a capture made **after** the
  `07:51:12Z` final freeze, **before** the current live HEAD `e1b9066`).
- The **L20 ABI detail** (`cdylib`, CPython symbols undefined at link time, resolved at
  `dlopen`) is the **standard `pyo3` extension-module pattern** — consistent with the
  **Rust side** (`pyo3-ffi` / `pyo3 v0.29.3` in the C2 evidence — the same toolchain,
  emitting the same `.so`).

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **73 lines / 5,516 B**,
SHA-256 **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`**,
tracked, clean, **newline-terminated** (73 `\n` bytes = 73 physical lines), **1 em-dash
on L1** (U+2014 `—`), **L2–L20 pure ASCII**, and **no trailing whitespace**. **Lines
1–20** quoted byte-exact above are the **20-line leading window** = the **entire
`#`-comment evidence header**: the **FINAL FREEZE s24 title** (L1, 1 em-dash), the
**repo path** (L2), the **branch** (L3), the **historical capture HEAD `64fae9b`** (L4),
the **full `uname -a` host line** (L5, same as all s24 evidence), the **OS Debian 12
bookworm** (L6), the **UTC capture stamp `07:52:14Z`** (L7), the **final-freeze snapshot
pin triplet** (L8–L10: the `source-snapshot-final-s24` path, the
`p5-final-s24-20261217T075112Z-faa149c6` snapshot_id, the **`b3944c7e…`** manifest sha —
the **final** freeze manifest, distinct from the pre-freeze sibling's `dbaf5a1d…`
pre-toolchain manifest), the **manifest-match self-check `True`** (L11), the
**identity_digest `faa149c6…0288`** (L12), the **1,542-entry breakdown** `527 tracked,
1014 untracked, 1 native .so, total_bytes=30602759` (L13), the **snapshot
self-verification `RESULT: PASS`** (L14), and the **native-provenance block** (L15–L20:
the section header, the **`.so` path**, the **`d70bd1e9…`** sha, the **`9,188,200` B**
size, the **`07:47:33Z`** mtime, and the **full ABI detail** (`cpython-311` / `cdylib` /
CPython symbols undefined + resolved at `dlopen` = the standard `pyo3` extension-module
ABI)). **0 drift** vs C3-L1-10-BH/BR/BW (leading L1–10 subsets), C3-L1-20-BK (exact same
L1–L20 window, a repeat), and **C3-L1-20-BY** (the exact same L1–L20 window, the task
**immediately before** this one — a repeat, byte-identical). **0 discrepancies; no file
was modified; the C3 command was not re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark; the C3 command was not re-executed. Only static reads
(`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`, and a Python
byte-level non-ASCII / trailing-space scan over the L1–L20 window) were used.*
# P5-C4-L11-20-BV-S26 — verbatim L11–L20 of both C4 evidence files

**Task:** Quote lines 11–20 of **both** C4 evidence files verbatim (byte-exact).
**Files:**
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (RUST0 leg)
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (RUST1 leg)

**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C4 commands were **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | RUST0 | RUST1 |
|---|---|---|
| Path | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **Lines (`wc -l`)** | **34** | **34** |
| **Bytes (`wc -c`)** | **2,818 B** | **2,817 B** |
| **SHA-256 (16-prefix)** | `8787971e98844e41` | `8d94c63ba0a6a146` |
| Git | tracked, clean | tracked, clean |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |
| Non-ASCII in L11–L20 | 1 em-dash (U+2014) on **L11** + 1 on **L13** | 1 em-dash on **L11** + 1 on **L13** |

Both files are 34 lines; **L11–L20** is a **10-line** interior window covering the **tail of the
`#`-comment header** (host OS, `uname -a`, the Ubuntu-clarification note, the gate line) and the
**opening of the output block** (`BEGIN FULL OUTPUT` frame, the `pytest_asyncio` deprecation warning,
the `warnings.warn` tail, and the 12-dot progress bar). The two files are **byte-identical** in this
window (a live `diff` returns empty, exit 0); the only cross-file differences are L1/L2/L8 (all
before L11) and L21 (just after this window).

## 2. Lines 11–20 — RUST0 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L11** | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` (1 em-dash) |
| **L12** | `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L13** | `#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)` (1 em-dash) |
| **L14** | `# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)` |
| **L15** | `--- BEGIN FULL OUTPUT ---` |
| **L16** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L17** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| **L18** | *(empty line)* |
| **L19** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L20** | `............                                                             [100%]` |

## 3. Lines 11–20 — RUST1 (byte-exact)

The RUST1 file is **byte-identical** to RUST0 for L11–L20 (a live `diff <(sed -n '11,20p' RUST0)
<(sed -n '11,20p' RUST1)` returns **empty**, exit 0). Every line is exactly as in the RUST0 table
above.

## 4. Line-by-line diff (RUST0 vs RUST1, L11–L20)

A live `diff <(sed -n '11,20p' RUST0) <(sed -n '11,20p' RUST1)` shows **zero differing lines** —
the two files are **byte-identical** over L11–L20. The only cross-file differences in the whole file
are L1 (the `USE_RUST=0` vs `=1` value), L2 (the self-referential path), L8 (the `MEMDIO_USE_RUST`
env value), and L21 (the `14.66s` vs `9.34s` wall-time) — all **outside** this window (L1/L2/L8
before L11; L21 just after L20).

## 5. Line-level reading

- **L11** — the **host OS** ("true distro"): **Debian GNU/Linux 12 (bookworm)** — the file explicitly
  records the true distro and its `/etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`
  (1 em-dash separator).
- **L12** — the **`uname -a`** output: `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC
  Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the full kernel line, including the `#38-Ubuntu`
  build-string tag (that is a **kernel build** detail, not the distro).
- **L13** — a **note** clarifying the `Ubuntu SMP` string in L12 is just the kernel build tag and the
  host distro is **Debian, never "ubuntu"** for this evidence (1 em-dash).
- **L14** — the **gate** line: `MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard
  fail, no skip path)` — the parity gate forces the native leg to be present (no skip fallback).
- **L15** — the **`--- BEGIN FULL OUTPUT ---`** frame: opens the captured raw output block (the
  pytest stdout/stderr as run).
- **L16–L17** — the **`pytest_asyncio` deprecation warning** (the `PytestDeprecationWarning` line
  about the unset `asyncio_default_fixture_loop_scope`, and its explanatory text). **Informational**
  — the codec-parity-matrix tests do not exercise the asyncio path; the plugin emits the warning at
  import regardless.
- **L18** — blank line (inside the warning block).
- **L19** — the **`warnings.warn(...)`** tail of the warning (the `PytestDeprecationWarning`
  constructor with the `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` reason token).
- **L20** — the progress bar: **12 dots** + `[100%]` — 12 tests collected/passed, converged at 100 %
  of the suite.

## 6. Cross-check

- Identity (34 L / 2,818 B / `8787971e…` for RUST0; 34 L / 2,817 B / `8d94c63b…` for RUST1) and the
  L11–L20 content match the earlier C4 tasks this session (`work-p5-c4-l1-10-bu-s26.md`, which quoted
  L1–L10; `work-p5-c4-l1-14-bc-s26.md`, which quoted L1–L14; `work-p5-c4-l15-24-bi-s26.md`, which
  quoted L15–L24) — **live re-measure confirms 0 drift**. This window (L11–L20) **overlaps** the
  earlier L1–L14 (L11–L14) and L15–L24 (L15–L20) windows and is byte-identical to those lines.
- The **12 dots** on L20 and the **`12 passed`** summary (at L21, just beyond this window) are
  consistent: 12 tests = the `test_codec_parity_matrix.py` module (criterion 4), and the gate line
  (L14) is the criterion-4 "native extension mandatory / no skip path" requirement.
- The **host distro** clarification (L11–L13: Debian, not ubuntu) is consistent with the C3/C5/C7
  evidence (Debian 12 bookworm; the `#38-Ubuntu` kernel-build tag).
- The **`BEGIN FULL OUTPUT`** frame (L15) and the **informational `pytest_asyncio` deprecation
  warning** (L16–L19) are consistent with the same frame + warning in the C7 opt-out-leg record and
  the C4 L15–L24 window.

## 7. Conclusion

Both C4 evidence files are **34 lines** each (RUST0 = 2,818 B / sha `8787971e…`; RUST1 = 2,817 B / sha
`8d94c63b…`), **tracked, clean**, with 1 em-dash each on L11 and L13. **Lines 11–20** of each are quoted
byte-exact above and are **byte-identical** between the two files: the **host OS** (L11, Debian 12
bookworm), the **`uname -a`** (L12, with the `#38-Ubuntu` kernel-build tag), the **Ubuntu-clarification
note** (L13, the distro is Debian, never "ubuntu"), the **gate line** (L14, `MEMDIO_PARITY_REQUIRE=1`
makes the native extension mandatory / no skip path), the **`BEGIN FULL OUTPUT`** frame (L15), the
**informational `pytest_asyncio` deprecation warning** (L16–L19), and the **12-dot `[100%]`** progress
bar (L20). A live `diff` confirms **zero differences** in this window. **0 discrepancies; no file was
modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C4 commands were not re-executed.*
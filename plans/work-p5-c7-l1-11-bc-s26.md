# P5-C7-L1-11-BC-S26 — verbatim L1–L11 of c7-optout-leg-s24.txt, with sha/size/lines

**Task:** Quote lines 1–11 of `phase5-results/c7-optout-leg-s24.txt` verbatim (byte-exact) with the
file's sha, size, and line count.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C7 opt-out command was
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| **Lines (`wc -l`)** | **16** |
| **Bytes (`wc -c`)** | **1,256 B** |
| **SHA-256** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| SHA-256 (16-prefix) | `7cf065056d829720` |
| Git | tracked, clean |
| mtime | 2026-12-17 06:xxZ |
| Final byte | `\n` (newline-terminated; 16 `\n` bytes = 16 physical lines) |

The window L1–L11 is an **11-line** leading window (the file is 16 lines; it ends at L16 `Exit
Code: 0`). All 11 lines are **pure ASCII** (no non-ASCII characters).

## 2. Lines 1–11 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| **L2** | `Versions: Python 3.11.2, pytest 9.2.0` |
| **L3** | `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L4** | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| **L5** | `HEAD: 64fae9b` |
| **L6** | `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| **L7** | *(empty line)* |
| **L8** | `---` |
| **L9** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L10** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| **L11** | *(empty line)* |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output); L7 and L11 are
empty lines.

## 3. Line-level reading

- **L1** — the **exact command** (137 chars; the criterion-7 "opt-out/fallback leg preserves parity"
  proof run): `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` — the parity gate plus the
  `MEMDIO_USE_RUST=0` (pure-Python) leg, over the **codec-parity-matrix** and **codec-determinism**
  test modules. This is the leg that must pass even when the Rust binding is absent, proving the
  fallback preserves byte parity.
- **L2** — the **runtime versions**: Python 3.11.2, pytest 9.2.0.
- **L3** — the **host** line (full `uname -a`): `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP
  PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` — note the kernel build string
  carries the `#38-Ubuntu` tag even though the distro is Debian 12 (a kernel-version detail, not the
  distro).
- **L4** — the **UTC** capture time: `Thu Dec 17 06:51:07 UTC 2026` (the file's own recording
  timestamp, consistent with the mtime 06:xx).
- **L5** — the capture **HEAD**: `64fae9b` — the historical capture HEAD (distinct from the current
  live HEAD `e1b9066`; earlier C7 tasks already noted this evidence is a historical record).
- **L6** — the **snapshot manifest sha256**: `dbaf5a1d…a5cd91` — the same s24 source-snapshot
  manifest pin seen in the C6 evidence file (L6 `dbaf5a1d…`), tying this opt-out leg to the same
  pre-toolchain snapshot.
- **L7** — empty separator.
- **L8** — the **`---`** subsection rule (header/output divider).
- **L9–L10** — the **`pytest_asyncio` deprecation warning** (two lines: the `PytestDeprecationWarning`
  about the unset `asyncio_default_fixture_loop_scope`, and its explanatory text about how future
  pytest-asyncio will default the loop scope). This is **informational** — the `opt-out` (pure-Python)
  run does **not** exercise the asyncio path, and this warning is emitted by the pytest-asyncio plugin
  at import regardless.
- **L11** — empty line (continues into the output body at L12 onward, up to L16 `Exit Code: 0`).

## 4. Cross-check

- Identity (16 L / 1,256 B / sha `7cf06505…`) and the L12–L16 tail match the earlier C7 task this
  session (`work-p5-c7-tail-lines-ai-s26.md`, which recorded L12–L16 and the full identity) —
  **live re-measure confirms 0 drift**.
- L1 (137 chars) matches the criterion-7 requirement phrasing (`MEMDIO_USE_RUST=0` opt-out leg) and
  the **opt-out-command** recorded earlier.
- The `Snapshot Manifest SHA256: dbaf5a1d…` (L6) is **byte-identical** to the C6 evidence pin (L9
  `dbaf5a1d…` in `c6-loader-pipeline-parity-s24.txt`), i.e. both C7 and C6 evidence files pin the
  same pre-toolchain s24 snapshot manifest.
- The `HEAD: 64fae9b` (L5) and the UTC (`06:51:07Z`) are consistent with the file being a
  **historical s24** capture (pre-final-freeze), not a current-HEAD record.

## 5. Conclusion

`phase5-results/c7-optout-leg-s24.txt` is **16 lines / 1,256 B**, SHA-256
**`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`**, tracked, clean,
newline-terminated. **Lines 1–11** are quoted byte-exact above: the **exact criterion-7 command**
(L1, 137 chars, `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 … pytest -q
test_codec_parity_matrix.py test_codec_determinism.py`), versions (L2), host (L3), UTC (L4),
HEAD `64fae9b` (L5), the s24 snapshot-manifest sha `dbaf5a1d…` (L6), a blank (L7), the `---` rule
(L8), the informational `pytest_asyncio` deprecation warning (L9–L10), and a blank (L11). The
opt-out summary (L13 `16 dots [100%]`), `16 passed in 14.72s` (L14), `---` (L15), and `Exit Code: 0`
(L16) lie just beyond this window. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C7 command was not re-executed.*
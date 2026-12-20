# P5-C7-L1-16-BG-S26 — all 16 lines of c7-optout-leg-s24.txt, verbatim, with sha

**Task:** Quote all 16 lines of `phase5-results/c7-optout-leg-s24.txt` verbatim (byte-exact) with the
file's SHA-256.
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
| Non-ASCII | **none** — the entire file is pure ASCII |

The file is exactly 16 lines, so the whole file is quoted below.

## 2. All 16 lines verbatim (byte-exact)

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
| **L12** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L13** | `................                                                         [100%]` |
| **L14** | `16 passed in 14.72s` |
| **L15** | `---` |
| **L16** | `Exit Code: 0` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture); L16 is the
file's final line.

## 3. Line-level reading

- **L1** — the **exact command** (the criterion-7 "opt-out/fallback leg preserves parity" proof run):
  `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` — the parity gate plus the
  **`MEMDIO_USE_RUST=0` (pure-Python) leg**, over the **codec-parity-matrix** and
  **codec-determinism** test modules. This leg must pass even when the Rust binding is absent,
  proving the fallback preserves byte parity.
- **L2** — runtime versions: Python 3.11.2, pytest 9.2.0.
- **L3** — the host (`uname -a`): `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC
  Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the `#38-Ubuntu` tag is a **kernel-build-string**
  detail, not the distro (the distro is Debian 12 bookworm).
- **L4** — the UTC capture time: `Thu Dec 17 06:51:07 UTC 2026` (consistent with the mtime 06:xx).
- **L5** — the capture **HEAD**: `64fae9b` — the historical capture HEAD (distinct from the current
  live HEAD `e1b9066`; this is a historical s24 record, not a current-HEAD capture).
- **L6** — the **snapshot manifest sha256**: `dbaf5a1d…a5cd91` — the same s24 source-snapshot
  manifest pin seen in the C6 evidence file, tying this opt-out leg to the same pre-toolchain
  snapshot.
- **L7** — empty separator.
- **L8** — the `---` subsection rule (header/output divider).
- **L9–L12** — the **`pytest_asyncio` deprecation warning** (the `PytestDeprecationWarning` line, its
  explanatory text, and the `warnings.warn(...)` tail). This is **informational** — the opt-out
  (pure-Python) run does not exercise the asyncio path; the plugin emits the warning at import
  regardless.
- **L13** — the progress bar: **16 dots** + `[100%]` (16 tests collected/passed, converged at 100 %
  of the suite).
- **L14** — the **pytest summary**: `16 passed in 14.72s` — **16/16 pass**, no `failed`/`skipped`
  tokens, wall-time 14.72 s. The 16 = the 12 functions in `test_codec_parity_matrix.py` (C4 matrix)
  plus the 4 functions in `test_codec_determinism.py` (C5 determinism).
- **L15** — the `---` footer rule.
- **L16** — the **`Exit Code: 0`** — the criterion-7 "opt-out leg exits 0" verdict line.

## 4. Cross-check

- Identity (16 L / 1,256 B / sha `7cf06505…`) and every line match the two earlier C7 tasks this
  session — the C7 tail-lines task (`work-p5-c7-tail-lines-ai-s26.md`, which recorded L12–L16 and the
  full identity) and the C7 L1–L11 task (`work-p5-c7-l1-11-bc-s26.md`, which recorded L1–L11).
  **Live re-measure confirms 0 drift**; this report stitches the two previously-quoted windows (L1–L11
  and L12–L16) into the complete 16-line file.
- The L1 command (`MEMDIO_USE_RUST=0` opt-out over codec-parity-matrix + codec-determinism), the
  `16 passed` (L14), and the `Exit Code: 0` (L16) together establish the **criterion-7 opt-out leg**
  (the pure-Python fallback preserves parity and exits 0).
- The `HEAD: 64fae9b` (L5) and UTC `06:51:07Z` (L4) confirm this is a **historical s24** capture
  (pre-final-freeze).

## 5. Conclusion

`phase5-results/c7-optout-leg-s24.txt` is **16 lines / 1,256 B**, SHA-256
**`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`**, tracked, clean,
newline-terminated, **entirely pure ASCII**. **All 16 lines** (the whole file) are quoted byte-exact
above: the exact criterion-7 opt-out command (L1, `MEMDIO_USE_RUST=0` over codec-parity-matrix +
codec-determinism), versions (L2), host (L3), UTC (L4), HEAD `64fae9b` (L5), the s24 snapshot-manifest
sha `dbaf5a1d…` (L6), the `---` rule (L8), the informational `pytest_asyncio` deprecation warning
(L9–L12), the 16-dot `[100%]` bar (L13), **`16 passed in 14.72s`** (L14), the `---` rule (L15), and
the **`Exit Code: 0`** verdict (L16). **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C7 command was not re-executed.*
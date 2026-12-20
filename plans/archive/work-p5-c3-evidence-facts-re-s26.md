# P5-C3-EVIDENCE-FACTS-RE-S26 — live verification of the C3 native-required byte-parity evidence

**Capture:** 2026-12-18T03:44:47Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded pytest command, no network call.
**Baseline tracked changes** (untouched): ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Three `c3-native-python-byte-parity*` files exist in `phase5-results/`; only
**`c3-native-python-byte-parity-final-s24.txt`** matches **73 lines / 5,516 B / sha `7dbc44e7…`**
(the others are `c3-native-python-byte-parity-s24.txt` 2,919 B / 30 L / sha `30b24587…` and
`c3-native-python-byte-parity.txt` 4,562 B / 71 L / sha `e4b223e6…`):

| Check | Requested | Live at 03:44:47Z | Verdict |
|---|---|---|---|
| bytes | 5,516 B | `stat -c %s` = **5516**; Python `len(bytes)` = **5516**; `git cat-file -s HEAD:<path>` = **5516** | **VERIFIED** |
| lines | 73 | `wc -l` = **73**; LF count = **73**; Python `splitlines()` = **73**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `7dbc44e7…` | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:52:14Z** (`896806238` ns) | frozen |

**Snapshot nuance (verified):** the artifact is **not** in either snapshot tree or manifest — the
final-s24 snapshot was taken at 07:51:12Z (manifest lists only the older 2,919-byte and 4,562-byte c3
files; no `*final-s24` c3 entry exists under `source-snapshot-final-s24/` or `source-snapshot-s24/`).
The final evidence file was written at 07:52:14Z, immediately after the freeze, and is tracked at HEAD.
This report does not claim a snapshot copy for it.

## 2. Content — VERIFIED verbatim structure (73 lines, 0 CR)

Header L1–L53 (verified):

- L1 `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)`
- L2–L4 repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD
  `64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`.
- L5–L7 host `a7yr9xquq7` (protected instance, cited as data only), Debian 12, UTC header
  `2026-12-17T07:52:14Z` (matches file mtime).
- L8–L14 final-s24 snapshot provenance: `source-snapshot-final-s24`, `snapshot_id
  p5-final-s24-20261217T075112Z-faa149c6`, `manifest.json sha256:
  b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, `manifest.sha256 matches: True`,
  `identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, `entries: 1542
  (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, `self-verification: RESULT: PASS`.
- L15–L32 native extension/build provenance: `.venv/…/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`,
  `sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, `size: 9188200`,
  `mtime_utc: 2026-12-17T07:47:33Z`, ABI/ELF/BuildID `142fc95a…26d1da6`, 81 undefined CPython symbols,
  exact build command `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin
  develop --locked`, build window 07:47:29Z..07:47:33Z, `P5-C12-TOOLCHAIN-FIX (s24)`, raw build log
  path, toolchain pin `maturin 1.16.0 / rustc 1.85.0 / cargo 1.85.0 / pyo3 0.29.3`, `source_matches_
  build_inputs: True`, and 8 listed `build_inputs_sha256` files (deny.toml, Cargo.lock, Cargo.toml,
  build.rs, rust-toolchain.toml, dsp.rs, lib.rs, multichannel.rs).
- L42–L49 versions: Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0; L50–L52 command
  `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` and
  native-required gate note.

Run block L54–L73 (verified, including blank lines per `cat -A`):

```
54  ================================================================================
55  RUN 1
56  command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
57  cwd: /home/node/work/memdio
58  env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)
59  UTC start: 2026-12-17T07:52:13Z
60  UTC end: 2026-12-17T07:52:14Z
61  exit code: 0
62  stdout+stderr (verbatim, merged; complete):
63  /home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
64  The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
65  (blank)
66    warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
67  ...........                                                              [100%]
68  11 passed in 1.29s
69  (blank)
70  ================================================================================
71  VERIFY SUMMARY:
72    run 1: exit code 0; output_bytes=793
73    C3-VERDICT=PASS
```

Green markers: **`11 passed in 1.29s`** at L68, **`exit code: 0`** at L61, **`run 1: exit code 0;
output_bytes=793`** at L72, terminal **`  C3-VERDICT=PASS`** at L73. The pytest-asyncio deprecation
warning at L63–L66 is captured output, not a failure.

## 3. Adjacent live checks (context, read-only)

- The referenced native extension
  `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
  exists live: `sha256 d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` and size
  9,188,200 bytes, matching L17–L18 and mtime 2026-12-17 07:47Z (matching L19 build window).
- `phase5-results/INDEX.md` L13 names the older artifact `c3-native-python-byte-parity.txt` plus CI
  logs; it does not list the `final-s24` file. Noted as a stale index reference only; no file edited.

## 4. Limits

This verifies the stored artifact (identity, Git state, content, header claims against the live
extension, and the snapshot-coverage fact). It does not re-execute the pytest command, does not rebuild
the extension, and does not adjudicate the tree-state comparison beyond the recorded claims.

## Verdict

**VERIFIED.** `phase5-results/c3-native-python-byte-parity-final-s24.txt` is live at **5,516 B / 73 LF
lines** (0 CR, fully terminated), sha256
**`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (prefix `7dbc44e7`), identical
to its HEAD blob, tracked mode 100644 and clean, mtime 2026-12-17 07:52:14Z; content records
`11 passed in 1.29s`, `exit code: 0`, `output_bytes=793` and terminal `C3-VERDICT=PASS`.

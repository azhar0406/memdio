# P5-C3-L1-20-BU-S26 — Lines 1–20 (verbatim) of `c3-native-python-byte-parity-final-s24.txt`

**Task:** Quote lines 1–20 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers), a
Python UTF-8 scan for non-ASCII code points, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **73 lines / 5,516 bytes**, SHA-256 `7dbc44e7…ce75`, tracked and clean (HEAD blob
`c26f0384…`). Lines 1–20 (20 lines) form the **comment header** of the criterion-3 native-Python
byte-parity evidence record — every line begins with `#`. Line 1 is the title, containing an em dash
(—, U+2014) between `CRITERION 3` and `NATIVE-REQUIRED`. Lines 2–7 name the repo, branch, full HEAD
SHA, host, OS, and the UTC capture time. Lines 8–14 give the **frozen snapshot** metadata
(`source-snapshot-final-s24`, `snapshot_id`, `manifest.json sha256`, the match flag, `identity_digest`,
the `entries: 1542` tally, and `snapshot self-verification: RESULT: PASS`). Lines 15–20 open the **Native
extension / build provenance** section: the path to the built `.so`, its `sha256`, `size: 9188200`,
`mtime_utc`, and (line 20) the `abi` string. The window is **not pure ASCII**: line 1 carries an em dash
(U+2014); lines 2–20 are pure ASCII.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size (bytes) | 5,516 |
| Lines (`wc -l`) | 73 |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c3-native-python-byte-parity-final-s24.txt` | 73 |
| Bytes | `wc -c c3-native-python-byte-parity-final-s24.txt` | 5,516 |
| SHA-256 | `sha256sum c3-native-python-byte-parity-final-s24.txt` | `7dbc44e7…ce75` |

## Lines 1–20 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` |
| 2 | `# Repo: /home/node/work/memdio` |
| 3 | `# Branch: phase5-parity` |
| 4 | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| 5 | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 6 | `# OS: Debian GNU/Linux 12 (bookworm)` |
| 7 | `# UTC evidence header captured: 2026-12-17T07:52:14Z` |
| 8 | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| 9 | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` |
| 10 | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| 11 | `#   manifest.sha256 matches: True` |
| 12 | `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| 13 | `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` |
| 14 | `#   snapshot self-verification: RESULT: PASS` |
| 15 | `# Native extension / build provenance:` |
| 16 | `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| 17 | `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| 18 | `#   size: 9188200` |
| 19 | `#   mtime_utc: 2026-12-17T07:47:33Z` |
| 20 | `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)` |

Raw verbatim (no prefix):

```
# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:14Z
# Frozen snapshot: phase5-results/source-snapshot-final-s24
#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
#   manifest.sha256 matches: True
#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759
#   snapshot self-verification: RESULT: PASS
# Native extension / build provenance:
#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
#   size: 9188200
#   mtime_utc: 2026-12-17T07:47:33Z
#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)
```

## Notes on the window

- **Line 1** — the title; the dash between `CRITERION 3` and `NATIVE-REQUIRED` is an em dash (U+2014).
- **Lines 2–7** — repo (`/home/node/work/memdio`), branch (`phase5-parity`), full HEAD SHA
  (`64fae9be…1062e`), host (`a7yr9xquq7`, kernel 7.0.0-38-generic, note the double space `Sep  4`
  preserved from the `uname` string), OS (Debian 12 bookworm), and the UTC capture time.
- **Lines 8–14** — frozen-snapshot metadata: source dir `source-snapshot-final-s24`,
  `snapshot_id`, `manifest.json sha256`, the match flag (`True`), `identity_digest`, the
  `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` tally, and
  `snapshot self-verification: RESULT: PASS`.
- **Lines 15–20** — native extension / build provenance: the built `.so` path under
  `.venv/lib/python3.11/site-packages/memdio_rs_native/`, its `sha256`, `size: 9188200`,
  `mtime_utc`, and the `abi` string (line 20) describing the CPython 3.11 extension-module ABI and
  `dlopen` symbol resolution.
- Indentation: header lines 2–7 begin `# ` (hash + one space); lines 9–13 and 15–20 use `#` followed
  by three spaces for the sub-bullets (visible in `cat -A`).

## Non-ASCII check

`sed -n '1,20p' c3-native-python-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched only line 1
(the em dash `M-bM-^@M-^T` in `cat -A` — i.e. U+2014). Lines 2–20 are pure ASCII (no `M-` escape
sequences in `cat -A`; each line ends with a lone `$`).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 1–20 of `c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 L, tracked and clean, blob
`c26f0384…`) are quoted verbatim above. This 20-line comment header (every line begins with `#`) is the
title (with em dash, line 1), repo/branch/HEAD/host/OS/capture-time metadata, the frozen-snapshot
identity block (`source-snapshot-final-s24`, manifest SHA-256, `identity_digest`, `entries: 1542`,
`RESULT: PASS`), and the opening of the native-extension build-provenance block (`.so` path, SHA-256,
size, mtime, abi). The only non-ASCII character in the window is the em dash (U+2014) on line 1.

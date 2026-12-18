# P5-C3-MID-EXIT-AZ-S26 — L55–L73 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 55–73 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:22Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c3-native-python-byte-parity-final-s24.txt` has **no root-level file**; the single
file in the tree with that basename is
`phase5-results/c3-native-python-byte-parity-final-s24.txt`, the canonical C3 final-freeze evidence file
cited by prior reports (`plans/work-p5-c3-approval-status-s26.md:66`,
`plans/work-p5-c3-evidence-command-lines-av-s26.md:109–111`). The match is unique, so this report quotes
that file and names the full path in every table. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (73 LF, 0 CR, final `\n` present) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`c26f0384ac698f46b40b2020ae26d190a78fc58f`** |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Non-ASCII (whole file) | exactly **1** × `—` U+2014 (in the L1 title, **outside** this window) |
| Non-ASCII in L55–L73 | **none (pure ASCII)** |

Because the file has 73 lines, **L55–L73 run from `RUN 1` to the file's last line** (`C3-VERDICT=PASS`),
so the window is a 19-line segment that ends at EOF. The file was written at 07:52:14Z, i.e. **after** the
final-s24 freeze (07:51:12Z), so neither snapshot manifest has an entry and there is **no snapshot-tree
copy** (`plans/work-p5-c3-snapshot-copies-s-s26.md:38`: "0 snapshot copies").

## 2. L55–L73, verbatim (byte-exact block)

```
RUN 1
command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
cwd: /home/node/work/memdio
env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:13Z
UTC end: 2026-12-17T07:52:14Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
...........                                                              [100%]
11 passed in 1.29s

================================================================================
VERIFY SUMMARY:
  run 1: exit code 0; output_bytes=793
  C3-VERDICT=PASS
```

Line map: L55 run label · L56 command · L57 cwd · L58 env note · L59–L60 UTC start/end · **L61
`exit code: 0`** · L62 output label · L63–L64 the pytest asyncio warning · **L65 empty** · L66 the
two-space-indented `warnings.warn(...)` source line · L67 the progress line · **L68 `11 passed in 1.29s`**
· **L69 empty** · L70 an 80-`=` rule · L71 `VERIFY SUMMARY:` · **L72 `  run 1: exit code 0; output_bytes=793`**
· **L73 `  C3-VERDICT=PASS`** (file's last line).

## 3. Per-line measurements (L55–L73)

| Line | Chars = Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---|---:|---:|
| L55 | 5 | 4,230–4,234 | 0 | 0 |
| L56 | 101 | 4,236–4,336 | 0 | 0 |
| L57 | 27 | 4,338–4,364 | 0 | 0 |
| L58 | 82 | 4,366–4,447 | 0 | 0 |
| L59 | 31 | 4,449–4,479 | 0 | 0 |
| L60 | 29 | 4,481–4,509 | 0 | 0 |
| L61 | 12 | 4,511–4,522 | 0 | 0 |
| L62 | 43 | 4,524–4,566 | 0 | 0 |
| L63 | 185 | 4,568–4,752 | 0 | 0 |
| L64 | 429 | 4,754–5,182 | 0 | 0 |
| L65 | 0 | 5,184 (empty) | 0 | 0 |
| L66 | 76 | 5,185–5,260 | 2 | 0 |
| L67 | 79 | 5,262–5,340 | 0 | 0 |
| L68 | 18 | 5,342–5,359 | 0 | 0 |
| L69 | 0 | 5,361 (empty) | 0 | 0 |
| L70 | 80 | 5,362–5,441 | 0 | 0 |
| L71 | 15 | 5,443–5,457 | 0 | 0 |
| L72 | 38 | 5,459–5,496 | 2 | 0 |
| L73 | 17 | 5,498–5,514 | 2 | 0 |

Span **bytes 4,230–5,514 = 1,285 bytes** (the nineteen lines joined by eighteen newlines); the
L73-terminating newline is byte 5,515, so the window plus its final `\n` is the file's final 1,286 of
5,516 bytes.

Byte-exactness traps:

- **L65 and L69 are empty lines**; dropping either loses a line and a newline and shifts every later
  offset by one.
- **L66, L72 and L73 carry a two-space indent**; the other lines in the window start at column 0.
- **L67 has 11 dots** (`.`) — the run collected and passed 11 tests — followed by spaces then `[100%]`;
  the exact padding (the line is 79 chars) is content. A careless retype to 12 dots or to a tab breaks
  byte equality.
- **L70 is exactly 80 `=` characters** (a rule line); a shorter or longer rule is not byte-exact.
- L61 says `exit code: 0` in **lower case** `exit` (matching this file's own label style), while L72
  phrases the same fact as `run 1: exit code 0; output_bytes=793`; L73's `C3-VERDICT=PASS` is uppercase.
- The one em dash in the file is on **L1**, not in this window; the window itself is pure ASCII.

## 4. What L55–L73 is (and what it is not)

The window is the **recorded run report and its verdict tail**: the run label, command, cwd, env note,
UTC start/end, `exit code: 0`, the verbatim merged stdout+stderr (the pytest asyncio deprecation warning
and the progress/summary lines `11 passed in 1.29s`), a rule, and the `VERIFY SUMMARY` block ending in
`  run 1: exit code 0; output_bytes=793` and `  C3-VERDICT=PASS`.

It is **not** the provenance header: L1–L20 carry the criterion title, the repo/branch/HEAD `64fae9b`,
host/OS, capture UTC and the frozen-snapshot block, and L21–L54 carry the native-extension build
provenance. Quoting L55–L73 records what the run *printed* and its recorded exit/verdict; it does not
re-execute `pytest` or re-verify the snapshot.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c3-evidence-command-lines-av-s26.md:109–111,123` | L61 `exit code: 0`; L72 `  run 1: exit code 0; output_bytes=793`; L73 `  C3-VERDICT=PASS` | ✅ all three exact; same file, same lines |
| `plans/work-p5-c3-approval-status-s26.md:28,66,93` | 5,516 B / 73 lines, sha `7dbc44e7…`; `exit code: 0`, `11 passed in 1.29s`, `C3-VERDICT=PASS`; blob `c26f038` | ✅ identical figures and wording |
| `plans/work-p5-c3-distinct-variants-v-s26.md:27` | final variant 5,516 B, snapshot-pinned header, ends `C3-VERDICT=PASS` | ✅ last line matches |
| `plans/work-p5-c3-evidence-copies-u-s26.md:74,109` | tail: `VERIFY SUMMARY: run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS`; 0 snapshot copies; written 07:52:14Z | ✅ |
| `plans/work-p5-c3-snapshot-copies-s-s26.md:13,38` | 5,516 B `7dbc44e7…`; 0 snapshot copies | ✅ |
| `phase5-results/c2-byte-parity-final-s24.txt` (sibling C2) | analog: `run 1: exit code 0; output_bytes=3010`, `C2-VERDICT=PASS` | ✅ same format, different bytes/verdict (context only) |

No document states a different size or hash for this path, and no prior record quotes L55–L73 as a
block. Note that this C3 file reports **11 passed**, consistent with its own L67 (11 dots) and L68;
the C2 sibling reports its own different pass count — the two files are not interchangeable.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`, `cmp`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L55–L73 (1,285 bytes, including the two empty lines, the two-space indents, the 11-dot progress line
  and the 80-`=` rule); it was not retyped from memory.
- No test, build, benchmark or gate was run; the recorded `pytest` run, its `exit code: 0` and
  `output_bytes=793` were **not** re-executed.

Only `plans/work-p5-c3-mid-exit-az-s26.md` was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-mid-exit-az-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:22Z; sizes, hashes, offsets and Git states are capture-time.*
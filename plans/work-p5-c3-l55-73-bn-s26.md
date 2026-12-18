# P5-C3-L55-73-BN-S26 — L55–73 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 55–73 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T18:08Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the unique live file is
**`phase5-results/c3-native-python-byte-parity-final-s24.txt`** (the criterion-3 final-freeze record).
Unusually, `find` returns **only this one path**: this file has **no `source-snapshot-*` tree copy and no
manifest entry in either snapshot** (stable-s24 with 691 entries or final-s24 with 1,542). That is expected,
not a defect: the file was born at **2026-12-17 07:52:14.895Z**, about 62 seconds *after* the final-s24
freeze it names on L8–L12 (`snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`), so it post-dates the
snapshot by construction. `plans/work-p5-c123-recheck-s26.md:36` records it as "post-snapshot evidence, not a
manifest entry". No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (73 LF, 0 CR, final `\n` present — `split(b"\n")` gives 74 parts with an empty tail) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII (whole file) | exactly **1** code point: one `—` U+2014 on **L1** (the title), i.e. +2 bytes over ASCII |
| Non-ASCII in L55–73 | **none — the window is pure ASCII** |
| Snapshot | absent from both manifests and from every `source-snapshot-*` tree (created after the freeze) |

The file's own header (L1–L12) is capture-time provenance: L1 title with the em dash, L2 repo, L3 branch,
L4 `HEAD: 64fae9be3e4e…` (the s24 HEAD at freeze time, not the live `e1b9066`), L5 `uname`, L6 OS, L7 UTC
header stamp, L8–L12 the frozen-snapshot self-reference (`snapshot_id`, manifest sha256 `b3944c7e…`,
`manifest.sha256 matches: True`, `identity_digest: faa149c6…`).

## 2. L55–73, verbatim (byte-exact block)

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

Line map — the file has exactly **one** run (`RUN 1`; there is no `RUN 0` or second run, unlike some other
criteria's evidence):

- **L55–62** the run header: `RUN 1`; `command:` with the repository `.venv` interpreter and the parity test
  module; `cwd:`; `env_extra:` with the `MEMDIO_PARITY_REQUIRE=1` gate and its parenthetical; `UTC start:` /
  `UTC end:` (one second apart, 07:52:13Z → 07:52:14Z); `exit code: 0`; the stdout+stderr lead-in.
- **L63–68** the merged stdout+stderr: the two `pytest_asyncio` deprecation lines (L63 the `plugin.py:306:`
  warning, L64 its 429-byte continuation), a **blank L65**, the 2-space-indented `warnings.warn(…)` source
  line L66, the progress line L67 (11 dots + 62 spaces + `[100%]`), and the summary L68 `11 passed in 1.29s`.
- **L69** a blank separator; **L70** an exactly-80-`=` rule; **L71** `VERIFY SUMMARY:`;
  **L72** `  run 1: exit code 0; output_bytes=793`; **L73** `  C3-VERDICT=PASS` (last line of the file).

## 3. Per-line measurements (L55–L73)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L55 | 5 | 5 | 4,230–4,234 | 0 | 0 |
| L56 | 101 | 101 | 4,236–4,336 | 0 | 0 |
| L57 | 27 | 27 | 4,338–4,364 | 0 | 0 |
| L58 | 82 | 82 | 4,366–4,447 | 0 | 0 |
| L59 | 31 | 31 | 4,449–4,479 | 0 | 0 |
| L60 | 29 | 29 | 4,481–4,509 | 0 | 0 |
| L61 | 12 | 12 | 4,511–4,522 | 0 | 0 |
| L62 | 43 | 43 | 4,524–4,566 | 0 | 0 |
| L63 | 185 | 185 | 4,568–4,752 | 0 | 0 |
| L64 | 429 | 429 | 4,754–5,182 | 0 | 0 |
| L65 | 0 | 0 | 5,184–5,184 | 0 | 0 |
| L66 | 76 | 76 | 5,185–5,260 | 2 | 0 |
| L67 | 79 | 79 | 5,262–5,340 | 0 | 0 |
| L68 | 18 | 18 | 5,342–5,359 | 0 | 0 |
| L69 | 0 | 0 | 5,361–5,361 | 0 | 0 |
| L70 | 80 | 80 | 5,362–5,441 | 0 | 0 |
| L71 | 15 | 15 | 5,443–5,457 | 0 | 0 |
| L72 | 38 | 38 | 5,459–5,496 | 2 | 0 |
| L73 | 17 | 17 | 5,498–5,514 | 2 | 0 |

Span **bytes 4,230–5,514 = 1,285 bytes** (the nineteen lines joined by eighteen newlines); the
L73-terminating newline is byte **5,515**, which is also the file's last byte (size 5,516 = 0-based offsets
0–5,515). Every line is ASCII, so chars = bytes; the window is **1,267 content bytes + 18 newline bytes =
1,285**. Only L66 (2 leading spaces), L72 (2) and L73 (2) are indented; **no line has trailing whitespace**.

## 4. Byte-exactness traps

- **L65 is completely empty** and sits *inside* the captured stdout block, between the warning text (L64) and
  the `warnings.warn(…)` source line (L66). Dropping it changes the 793-byte output count (see §5).
- **L66 begins with exactly two spaces** — it is the indented `warnings.warn(...)` line pytest prints inside
  the warning, not a top-level line. L72 and L73 also start with two spaces; L71 starts at column 0.
- **L63 and L64 are multi-clause warnings with literal double quotes**:
  `The configuration option "asyncio_default_fixture_loop_scope" is unset.` on L63, and on L64 the four quoted
  scope names `"function"`, `"class"`, `"module"`, `"package"`, `"session"` plus the closing
  `Set it to "fixture-scope" to keep the current behavior.` L64 is **429 bytes** — by far the longest line in
  the window (L63 is 185 B; everything else is ≤ 101 B). Neither line is wrapped in the file.
- **L67 is almost entirely padding**: 11 `.` then **62 spaces** then `[100%]` = 79 bytes. The eleven dots are
  the eleven tests; the spaces are pytest's progress-bar padding and must not be collapsed.
- **L68 is the only line proving the test count**: `11 passed in 1.29s` (18 B) — no `skipped`, no `failed`,
  no `deselected` fragment, and no trailing punctuation.
- **L70 is exactly 80 `=`** and nothing else; L54 (just above the window) is the same 80-byte rule, so a
  bare `=` run is not a unique marker.
- **L58's parenthetical is content**: `env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed
  unless set here)` explains that the variable is stripped from the inherited environment — the text matters.
- **L56 repeats `pytest` and the module path** and has **no `MEMDIO_PARITY_REQUIRE=1` prefix** (the gate is
  recorded separately on L58); the interpreter is the absolute repository `.venv` path, not `python`.
- **L72 embeds `output_bytes=793`**, and L73 is the verdict `C3-VERDICT=PASS` — neither carries a leading `#`,
  unlike the file's metadata header above L54.
- **L59/L60 differ only in the time token** (`07:52:13Z` vs `07:52:14Z`): the run took one second and the
  mtime second matches the `UTC end`. A quote must not reconcile the two stamps.
- **L4's `HEAD 64fae9b` is capture-time provenance**; the live worktree HEAD at this capture is `e1b9066`, so
  the two differ by design.

## 5. The recorded `output_bytes=793` reproduces exactly

The captured block is L63–L68. Its bytes are 185 + 429 + 0 + 76 + 79 + 18 = **787**, plus the five newlines
between the six lines = **792**, plus the newline that terminates L68 = **793** — exactly the value printed on
L72. So `output_bytes=793` counts the merged stdout+stderr **including its final newline**, and it does not
include the blank separator L69 or the `VERIFY SUMMARY` block. This is an internal consistency check the file
passes against itself.

## 6. What the window is (and what it is not)

It is the **entire run body and the footer** of the criterion-3 final evidence: the one recorded `RUN 1`
header, the merged pytest output, and the three-line `VERIFY SUMMARY` ending in `C3-VERDICT=PASS`.

It is **not** the file's provenance header (L1–L12: title, repo, branch, HEAD, host, OS, UTC stamp, frozen
snapshot id and manifest hashes), not the snapshot self-verification and native-extension/build provenance
block (L13–L41: entry counts, the `.so` `sha256 d70bd1e9…`, ELF/build-id detail, the maturin build command and
`build_inputs_sha256` for `deny.toml`, `Cargo.lock`, `Cargo.toml`, `build.rs`, `rust-toolchain.toml` and the
`memdio-rs` sources), not the versions block (L42–L49, Python/rustc/cargo/rustup/maturin/pytest), and not the
command/environment restatement (L50–L53). Above L55 the file stops at the 80-byte `=` rule on L54; below L73
there is nothing — L73 is the final line and the file ends with its newline. The window also does **not**
contain the header's `#`-prefixed lines, so nothing in it is commented out; every byte is evidence output or
the record's own summary.

Criterion 3 itself is `plans/phase5-exit-criteria.md:7`, tagged Local-only, with the proof command
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exiting 0 — which is exactly L56
(with an absolute interpreter) plus L61 `exit code: 0`.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l55-73-bg-s26.md` | same window; 5,516 B / 73 lines / sha `7dbc44e7…ce75` / blob `c26f0384…`; window pure ASCII | ✅ identical identity; line-by-line content agrees (that report renders the window as a numbered table; this one quotes it byte-exactly) |
| `work-p5-c3-footer-j-s26.md:9,14,18–19` | 5,516 B, 73 lines, same SHA; L68 `11 passed in 1.29s`, L72 `output_bytes=793`, L73 `C3-VERDICT=PASS` | ✅ all four lines are inside this window and match exactly |
| `work-p5-c3-footer-j-s26.md:28–33` | `output_bytes=793` = byte count of L63–L68; 11 dots on L67 | ✅ reproduced independently in §5 (787 + 5 + 1 = 793) |
| `review-p5-c3-final-evidence-s24.md:10,39–40` | sha `7dbc44e7…`, 5,516 B, mtime 07:52:14Z; exit 0; output ends `11 passed in 1.29s`; `VERIFY SUMMARY: run 1: exit code 0; output_bytes=793; C3-VERDICT=PASS` | ✅ every quoted fragment is in this window at L61, L68, L71–L73 |
| `work-p5-c11-test-evidence-s24.md:85,108` | cites `:56` command, `:58` env, `:61` exit 0, `:68` 11 passed, `:73` `C3-VERDICT=PASS` | ✅ all five line assignments match |
| `work-p5-c3-final-approval-s26.md:30–31,81–82` | 5,516 B / 73 L / sha / blob `c26f038`, `dfdef82`; `RUN 1` only; `fin :61,:68,:72,:73` | ✅ identical; and the live file indeed contains exactly one `RUN` marker |
| `work-p5-c123-recheck-s26.md:36` | 5,516 B, sha `7dbc44e7…`, tracked-clean, "post-snapshot evidence, not a manifest entry" | ✅ matches, including the snapshot absence documented in §0–§1 |
| `review-work-p5-c123-recheck-s26.md:12` | 5,516 B / `7dbc44e7…6ce75` | ✅ |
| both snapshot manifests (691 / 1,542) | no entry for this path | ✅ absent from both, consistent with the 07:52:14Z birth |
| `phase5-results/INDEX.md:13` (row 3) | names `c3-native-python-byte-parity.txt` plus `ci/<run-id>/…` logs as `PRESENT` | ⚠️ observation only: the row does not name this `-final-s24.txt` file (INDEX rows are known-stale in several places); no edit made here |

No record states a different size, hash or line count for this path.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `find`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`, `git log -1`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 74 parts), offset arithmetic, run-length counts of
  `.` and spaces, a per-line codepoint census, and a manifest lookup with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L55–L73 (1,285 bytes, including the empty L65, the two-space indents on L66/L72/L73, the 62-space gap on
  L67, the 429-byte warning continuation on L64 and the 80-`=` rule on L70); it was not retyped.
- No test, build, benchmark or gate was run; the recorded run (`exit code: 0`, `11 passed in 1.29s`) was
  **not** re-executed.

Only `plans/work-p5-c3-l55-73-bn-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l55-73-bn-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:08Z; sizes, hashes, offsets and Git states are capture-time.*
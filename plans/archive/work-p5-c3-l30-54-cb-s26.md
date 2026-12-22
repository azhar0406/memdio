# P5-C3-L30-54-CB-S26 — L30–54 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 30–54 verbatim of `c3-native-python-byte-parity-final-s24.txt` — the window runs from the flat
`toolchain:` summary to the 80-`=` rule that opens the `RUN 1` section.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call, and **no pytest run** — the
native-parity test was not re-executed.
**Capture:** **2026-12-17T19:01Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned basename resolves to exactly one path, **`phase5-results/c3-native-python-byte-parity-final-s24.txt`**
(the criterion-3 final-freeze record). Unlike the c1 and c2 records, this file has **no snapshot tree copy and no
manifest entry in either snapshot** (stable-s24, 691 entries, captured `2026-12-17T04:34:00Z`; final-s24, 1,542
entries, captured `2026-12-17T07:51:12Z`): it was born **2026-12-17 07:52:14.895Z**, about 62 seconds *after* the
final freeze its own L8–L14 describe. That is expected, not a defect, and matches
`plans/work-p5-c123-recheck-s26.md:36` (5,516 B / `7dbc44e7…` / "post-snapshot evidence, not a manifest entry").

Two **different** files share the stem and must never be substituted: `c3-native-python-byte-parity.txt`
(71 lines / 4,562 B, with three snapshot copies) and `c3-native-python-byte-parity-s24.txt` (30 lines / 2,919 B,
copied into both snapshot trees). No file was created, moved or renamed.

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
| Non-ASCII (whole file) | **exactly 1** code point: one `—` U+2014 on **L1** (L1 is 94 chars / 96 bytes) |
| Non-ASCII in L30–L54 | **none — the window is pure ASCII**, so chars = bytes on all 25 lines |
| Empty lines | **two**, at L65 and L69 — both **outside** the window |

## 2. L30–54, verbatim (byte-exact block)

```
#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0
#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   source_matches_build_inputs: True
#   build_inputs_sha256:
#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8
#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223
#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379
#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd
#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10
#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461
#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a
# Versions:
#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])
#   Python executable: /home/node/work/memdio/.venv/bin/python
#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)
#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)
#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   maturin: maturin 1.16.0
#   pytest: pytest 9.2.0
# Commands to run:
#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)
#
================================================================================
```

Line map — the window is the **build-provenance and tool-version tail of the header**, every line still carrying
its `#` comment marker:

- **L30** the flat `toolchain:` summary: six `key=value` fields joined by `; `, including two commit-dated version
  strings in parentheses and a final `pin=1.85.0`.
- **L31** `rustup_active_toolchain:` with the toolchain name and the quoted absolute path of the overriding
  `rust-toolchain.toml`.
- **L32** `source_matches_build_inputs: True` — the boolean that ties the recorded hashes to the built `.so`.
- **L33** `build_inputs_sha256:` — the label introducing the eight-entry list.
- **L34–L41** the **eight** build-input hashes, one per line, at a **five-space** indent, in ASCII sort order
  (`deny.toml` first, then `memdio-rs/…`).
- **L42** `# Versions:` — a section heading at a one-space indent.
- **L43** the `Python:` line with the interpreter's own build string, nested parentheses and a double space.
- **L44** `Python executable:`, whose key contains a space, unlike `Python:`, `rustc:`, `cargo:`, `maturin:` and
  `pytest:` around it.
- **L45/L46** `rustc:` and `cargo:` with the same commit-dated forms as L30.
- **L47** `rustup active toolchain:` — the **space form** of L31's key, with the identical value.
- **L48/L49** `maturin: maturin 1.16.0` and `pytest: pytest 9.2.0`.
- **L50** `# Commands to run:` — the second section heading at a one-space indent.
- **L51** the recorded command, whose `MEMDIO_PARITY_REQUIRE=1` prefix is the native-required gate.
- **L52** `# Environment:` — a field at a one-space indent, with its own parenthetical (different from L58's).
- **L53** a **bare `#`** — one byte, the file's only single-character line, used as a spacer.
- **L54** the 80-`=` rule that opens the `RUN 1` section.

Above the window sit L1 (title, with the file's only non-ASCII code point), L2–L7 (repo, branch, HEAD `64fae9b`,
host, OS, capture stamp), L8–L14 (the frozen-snapshot block: snapshot id, manifest digest, self-hash assertion,
identity digest, entry counts, self-verification PASS), L15–L29 (native extension path, sha256, size, mtime, ABI,
ELF facts, build id, `dt_needed`, 81 undefined CPython symbols, build command, working directory, build window,
build task `P5-C12-TOOLCHAIN-FIX (s24)`, raw build log). Below it sit L55–L73: `RUN 1`, the command, cwd,
`env_extra`, the UTC window, `exit code: 0`, the pytest warning block, the 11-dot progress line,
`11 passed in 1.29s`, the second 80-`=` rule, and `VERIFY SUMMARY:` / `run 1: exit code 0; output_bytes=793` /
`C3-VERDICT=PASS`.

## 3. Per-line measurements (L30–L54)

| Line | Chars | Bytes | Byte offsets (0-based) | Spaces after `#` | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L30 | 181 | 181 | 2,386–2,566 | 3 | 0 |
| L31 | 131 | 131 | 2,568–2,698 | 3 | 0 |
| L32 | 37 | 37 | 2,700–2,736 | 3 | 0 |
| L33 | 24 | 24 | 2,738–2,761 | 3 | 0 |
| L34 | 81 | 81 | 2,763–2,843 | 5 | 0 |
| L35 | 92 | 92 | 2,845–2,936 | 5 | 0 |
| L36 | 92 | 92 | 2,938–3,029 | 5 | 0 |
| L37 | 90 | 90 | 3,031–3,120 | 5 | 0 |
| L38 | 101 | 101 | 3,122–3,222 | 5 | 0 |
| L39 | 92 | 92 | 3,224–3,315 | 5 | 0 |
| L40 | 92 | 92 | 3,317–3,408 | 5 | 0 |
| L41 | 101 | 101 | 3,410–3,510 | 5 | 0 |
| L42 | 11 | 11 | 3,512–3,522 | 1 | 0 |
| L43 | 77 | 77 | 3,524–3,600 | 3 | 0 |
| L44 | 62 | 62 | 3,602–3,663 | 3 | 0 |
| L45 | 46 | 46 | 3,665–3,710 | 3 | 0 |
| L46 | 46 | 46 | 3,712–3,757 | 3 | 0 |
| L47 | 131 | 131 | 3,759–3,889 | 3 | 0 |
| L48 | 27 | 27 | 3,891–3,917 | 3 | 0 |
| L49 | 24 | 24 | 3,919–3,942 | 3 | 0 |
| L50 | 18 | 18 | 3,944–3,961 | 1 | 0 |
| L51 | 97 | 97 | 3,963–4,059 | 3 | 0 |
| L52 | 85 | 85 | 4,061–4,145 | 1 | 0 |
| L53 | 1 | 1 | 4,147–4,147 | 0 | 0 |
| L54 | 80 | 80 | 4,149–4,228 | — | 0 |

Span **bytes 2,386–4,228 = 1,843 bytes** (the twenty-five lines joined by twenty-four newlines); the
L54-terminating newline is byte **4,229**, and L55 (`RUN 1`) begins at byte **4,230**. The window is
**1,819 content bytes + 24 newline bytes = 1,843 bytes**, and because it is pure ASCII the character count
equals the byte count on every line. **No line in the window is empty** (the file's two blanks are L65 and L69,
below it), **no line has trailing whitespace**, every line begins at column 0 (the marker or the rule is the first
character), and the indent *after* the marker is 3 spaces on 12 lines (L30–L33, L43–L49, L51), 5 spaces on the
eight hash lines (L34–L41), 1 space on three lines (L42, L50, L52), 0 on the bare `#` (L53), and not applicable on
the unmarked rule (L54).

## 4. Byte-exactness traps

- **Three comment-indent classes plus a bare marker in one window.** Fields use `#` + **3** spaces (L30–L33,
  L43–L49, L51), the hash list uses `#` + **5** spaces (L34–L41), and L42/L50/L52 use `#` + **1** space; L53 is a
  lone `#` with no text at all. L52 is semantically a field but is written with the one-space indent, so indent
  cannot be predicted from meaning — it has to be copied.
- **L31 and L47 are near-twins that are not duplicates.** Both are 131 bytes and carry the identical value
  `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`, but the
  key is `rustup_active_toolchain:` on L31 and `rustup active toolchain:` on L47. A character-by-character
  comparison finds **exactly two** differing positions — the underscores at key offsets 6 and 13 become spaces —
  and nothing else differs. Only the underscore value form is recorded in the manifest (`native.build_provenance.
  toolchain.rustup_active`); L47's space key is a hand-written variant of the same field. Both must stay as written,
  and deleting one as a "duplicate" would be wrong.
- **L30 packs six fields into one 181-byte line** with exactly **five** `; ` separators and exactly **six** `=`
  signs, and each version value contains its own spaces and parentheses: `rustc=rustc 1.85.0 (4d91de4e4
  2025-02-17)`, `cargo=cargo 1.85.0 (d73d2caf9 2024-12-31)`. Splitting this into several lines, or adding spaces
  around `=`, changes the bytes.
- **The hash list is sorted but not aligned.** The eight paths are in ASCII order, yet the values start immediately
  after `: ` with a single space, so the hash column is ragged and the line lengths differ (81, 92, 92, 90, 101, 92,
  92, 101 B). L38 (`memdio-rs/rust-toolchain.toml`) and L41 (`memdio-rs/src/multichannel.rs`) happen to tie at
  101 B; that is a coincidence of path length, not padding.
- **L43 nests parentheses three deep**: `Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])`. It has
  two spaces between `Oct` and `7` (a formatter artefact, not a typo to fix), an inner `(main, …)` group, a
  square-bracketed compiler tag, and two closing parentheses at the end.
- **L44's key contains a space** (`Python executable:`), unlike the other field keys in the Versions block; its value
  is an absolute interpreter path.
- **L51 is a bare command line, not a shell snippet**: it begins with the environment assignment
  `MEMDIO_PARITY_REQUIRE=1`, then `.venv/bin/python`, then `-m pytest -q` (short flag, not `--quiet`) and one file
  argument. No quotes, no continuation, single spaces only.
- **L52 and L58 state the same variable with different parentheticals.** L52 reads
  `# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)`, while the run block's
  L58 reads `env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)`. Same assignment,
  two different explanations — substituting one parenthetical for the other (or "de-duplicating" them) falsifies
  the record.
- **L53 is a one-byte line**: a lonely `#` with no trailing space. Any filter that drops blank-ish or
  comment-only lines silently deletes it and shifts every later offset.
- **L54 is a rule, and it is the section boundary**: it is 80 `=` bytes and the file contains exactly two such rules
  (L54 and L70). Everything from L55 down is the run record; the window deliberately stops on the opening rule, so
  the quote contains no run output, no exit code, no pass count and no verdict.
- **The window is pure ASCII while the file is not**: the single em dash sits on L1 (94 chars / 96 bytes), so a
  file-wide character-count reasoning does not apply, but the window's chars = bytes on all 25 lines.

## 5. What the window asserts, and which parts reproduce read-only

| Claim (line) | Live read-only check |
|---|---|
| Eight build-input hashes (L34–L41): `deny.toml`, `memdio-rs/Cargo.lock`, `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs` | ✅ **all eight reproduce exactly** against `sha256sum` of the live files, and they are byte-identical to the manifest's `native.build_provenance.build_inputs_sha256` object (same eight keys, same full 64-hex values) |
| `source_matches_build_inputs: True` (L32) | ✅ the manifest records `source_matches_build_inputs: True` in the same `native.build_provenance` object, and the eight live hashes above are unchanged, so the claim still holds today |
| `toolchain:` fields (L30) — maturin 1.16.0, rustc 1.85.0, cargo 1.85.0, target `x86_64-unknown-linux-gnu`, pyo3 0.29.3, `pin=1.85.0` | ✅ each equals the corresponding manifest `toolchain` entry (`maturin`, `rustc`, `cargo`, `target`, `pyo3`, and `rust_toolchain_pin` = `1.85.0`), and the live `memdio-rs/rust-toolchain.toml:18` still pins `channel = "1.85.0"` (no drift since the toolchain-fix rebuild) |
| `rustup_active_toolchain` value (L31, L47) | ✅ identical to the manifest's `toolchain.rustup_active` string, including the absolute override path; L47 carries the same value under its space-form key |
| `Python 3.11.2`, `.venv/bin/python`, `pytest 9.2.0`, `maturin 1.16.0` (L43, L44, L48, L49) | recorded versions; the interpreter path exists, and the values match the sibling c1/c2/c7 records captured on the same host that morning; **not** re-queried by running the tools |
| The command and the native-required gate (L51, L52) | ✅ `tests/test_native_python_byte_parity.py` exists (17,529 B, tracked-clean), the command's `MEMDIO_PARITY_REQUIRE=1` prefix matches the gate applied on L58, and L52's parenthetical (`native-required gate; missing .so fails hard`) is the file's own statement of what the gate means; the run itself was **not** re-executed |
| Criterion-3 outcome | outside the window: L61 `exit code: 0`, L68 `11 passed in 1.29s`, L72 `output_bytes=793`, L73 `C3-VERDICT=PASS` |

So the *provenance* half of the file — every hash, the toolchain, the pin, the interpreter and the command — still
verifies against the live tree and the manifest (whose build-provenance object is nested at
`native.build_provenance`, not at the manifest's top level); only the pytest run is taken on the record's word.

## 6. What the window is (and what it is not)

It is the **build-provenance tail** of the criterion-3 evidence: how the native extension was built (toolchain, pin,
rustup override), which source inputs it was built from (eight hashes), the tool versions of the test environment,
the exact command and the native-required environment gate.

It is **not** the binding to a revision or to a binary. The capture-time HEAD `64fae9b` is L4, the snapshot id and
manifest digest are L9–L10, and the `.so` identity (path, sha256 `d70bd1e9…`, size 9,188,200, mtime
`2026-12-17T07:47:33Z`, ABI, ELF build id `142fc95a…`, the `dt_needed` list, 81 undefined CPython symbols) is
L16–L24 — all **above** the window. Nor is it the run: the window stops at L54, so the `RUN 1` block, the 11-dot
progress line, `11 passed in 1.29s`, the blank lines and the `C3-VERDICT=PASS` footer are all below it.

Criterion 3 itself is `plans/phase5-exit-criteria.md:7`, tagged **Local-only**:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. This window documents the
required environment and the provenance of the extension that makes the parity meaningful; it does not re-run the
gate.

One cross-file nuance: the earlier c1 record (`phase5-results/c1-goldens-check.txt:30`, captured 03:23Z) still says
the crate is pinned to `1.79.0`. This file is the *post*-toolchain-fix record (L28 names
`P5-C12-TOOLCHAIN-FIX (s24)`) and says `pin=1.85.0`, which is what the live tree now holds. The two are not in
conflict; they are different moments, and neither text may be "corrected" to match the other.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l30-54-bx-s26.md:134,186` | same window; 1,843 B at 2,386–4,228, 25 lines, twenty-four newlines; eight hashes equal the manifest object | ✅ identical numbers and the same manifest object (this report adds the per-line "spaces after `#`" column and pins the object path to `native.build_provenance`) |
| `work-p5-c3-l30-54-bb-s26.md:104` | same window; 1,843 B at 2,386–4,228 | ✅ |
| `work-p5-c3-l30-54-bi-s26.md`, `-bl-s26.md`, `-bt-s26.md` | the same L30–L54 lines as bare quotes | ✅ same content |
| `work-p5-c3-l21-54-bq-s26.md:97,130,132` | L21–L54 = 34 lines / 2,878 B at 1,351–4,228; L21 = 175 B, L54 = 80 B at 4,149–4,228 | ✅ consistent: 2,878 − 1,843 = 1,035 = content of L21–L29 (1,026 B) + their nine newlines, and 1,351 + 1,035 = 2,386 = this window's first byte |
| `work-p5-c3-l21-29-bf-s26.md` | the L21–L29 slice | ✅ non-overlapping; L30 here is the first line after it |
| `work-p5-c3-l1-20-bu-s26.md`, `-bd-s26.md`, `-bk-s26.md`, `-bo-s26.md`, `work-p5-c3-l1-10-bh/bl/br/bw/bz-s26.md` | L1–L20 and L1–L10 header quotes | ✅ non-overlapping; they cover the title, host, HEAD and the snapshot block, which this window does not repeat |
| `work-p5-c3-l55-73-bn-s26.md:83,103` | L55–L73 = 19 lines / 1,285 B at 4,230–5,514; L55 at 4,230 | ✅ exact: this window ends at 4,228, L54's newline is 4,229, L55 starts at 4,230 |
| `work-p5-c3-l55-73-bg-s26.md`, `-bv-s26.md` | further L55–L73 quotes | ✅ same boundary |
| `review-work-p5-c3-approval-status-check-s26.md:26–27` | 5,516 B / 73 lines / sha `7dbc44e7…` / blob `c26f038…` | ✅ |
| `review-work-p5-c3-native-facts-s26.md:13` | same file at 5,516 B, `11 passed in 1.29s`, `C3-VERDICT=PASS` | ✅ (those three facts sit below this window) |
| `review-p5-c3-final-evidence-s24.md:10` | sha `7dbc44e7…`, 5,516 B, mtime 07:52:14Z | ✅ |
| `review-work-p5-c3-hash-s26.md`, `-hash-fix-s26.md`, `review-work-p5-c3-test-count-s26.md`, `-test-lines-s26.md`, `-parity-verify-s26.md` | hash and test-count reviews of this record | ✅ consistent (no differing size, line count or hash claimed) |
| `work-p5-c123-recheck-s26.md:36` | 5,516 B / `7dbc44e7…`; "post-snapshot evidence, not a manifest entry" | ✅ matches the absent manifest entry and the 07:52:14.895Z birth |
| `phase5-results/INDEX.md:13` (row 3) | names `c3-native-python-byte-parity.txt` (without the `-final-s24` suffix) as `PRESENT`, "Proper evidence header; must pair with c8 red leg" | ⚠️ observation only: the row's basename does not carry the `-final-s24` suffix (that 71-line / 4,562-B sibling exists too); the "proper header" and "pair with c8" statements do hold for this file. No edit made |

No record states a different size, line count or hash for this path, and no prior quote of L30–L54 disagrees with the
bytes above.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files`, `git branch --show-current`, `uname -a`,
  plus `hashlib` re-hashing, byte splitting (`split(b"\n")` → 74 parts), offset arithmetic, per-line char/byte
  counts, a "spaces after `#`" census, run-length counts of `;` and `=` on L30, a character-by-character diff of
  L31 against L47, a per-line codepoint census of the window and of the whole file, a manifest JSON read of
  `native.build_provenance` (`build_inputs_sha256`, `toolchain`, `source_matches_build_inputs`) and of `native`
  (`size`, `sha256`, `mtime_utc`), and `sha256sum` of the eight live build inputs, with `.venv/bin/python` and
  coreutils.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live L30–L54
  (1,843 bytes, including the 5-space hash indent, the underscore/space key difference between L31 and L47, the
  nested parentheses and double space on L43, the bare `#` on L53 and the 80-`=` rule on L54); it was not retyped.
- No test, build, benchmark or gate was run; `pytest -q tests/test_native_python_byte_parity.py` was **not**
  re-executed, and no native extension was rebuilt.

Only `plans/work-p5-c3-l30-54-cb-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l30-54-cb-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:01Z; sizes, hashes, offsets and Git states are capture-time.*
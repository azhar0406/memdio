# P5-C2-L61-100-CI-S26 — L61–100 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 61–100 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** the window is **40 lines**, **1,474 bytes** (all ASCII), at byte offsets **4,341–5,814**; it starts with the
record's `stdout+stderr (verbatim, merged; complete):` label and ends on the 32nd `... ok` line,
`test s4_malformed_bad_magic_detected ... ok`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence or fixture file was
edited; no Git-mutating command; no build, no test, **no `cargo test`**, no benchmark; no network call.
**Capture:** **2026-12-17T19:36Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, 30 commits after the record's own `64fae9b`).
Baseline tracked changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`c2-byte-parity-final-s24.txt` resolves to exactly one live path, **`phase5-results/c2-byte-parity-final-s24.txt`**.
A near namesake must not be confused with it: **`phase5-results/c2-byte-parity-s24.txt`** (102 lines / **4,249 B** /
sha `4d16dd2f…5b12` / HEAD blob `9cdf901e…37f2`) is an *earlier, differently formatted* record (its header has no
`# ` prefixes, its HEAD is `64fae9b`, and its manifest is the stable-s24 one); the `final-s24` file is a second,
re-headed run written 07:52:13Z. Both live under `phase5-results/`; the many `plans/work-p5-c2-*` and
`plans/review-work-p5-c2-*` files are reports *about* these records.

The `final-s24` file has **no snapshot copy and no manifest entry**: it was born `2026-12-17 07:52:13.274Z`, i.e. **61 s
after** the final-s24 manifest capture (`2026-12-17T07:51:12Z`), and both manifests (`source-snapshot-s24`,
`04:34:00Z`, 691 entries; `source-snapshot-final-s24`, `07:51:12Z`, 1,542 entries) list only the older
`c2-byte-parity-s24.txt`. That is the documented post-freeze pattern: a record produced immediately after a snapshot
freeze legitimately sits outside it. Its own header fields about that snapshot do verify (see §5), so it is describing
the snapshot correctly — it simply is not *inside* it. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** |
| Lines | **148** (`wc -l` = 148; 148 LF; ends with a newline) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`; last commit touching the path `dfdef82` (`2026-12-17T08:28:07Z`, “wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans”) |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` — the mtime second matches the header's own `UTC evidence header captured: 2026-12-17T07:52:13Z` (L7) |
| Tabs / CR | 0 / 0 (plain LF) |
| Non-ASCII | **1** code point in the whole file: a `—` (U+2014) on **L1** only; the window is pure ASCII |
| Empty lines | **4**: L67 (inside the window), L141, L143, L144 |
| Trailing whitespace | none on any line |
| Longest line | **373 B**, L23 (an `#   dt_needed:` header line, outside the window) |
| Role | criterion-2 evidence record: `# `-prefixed header (snapshot, native build provenance, source hashes, versions), then the merged `cargo test --locked --test byte_parity` output, then a verify summary |

## 2. L61–100, verbatim (byte-exact block)

Line numbers are **61 through 100**; the block below is the file's own bytes, with no line-number prefixes, no
re-wrapping and no whitespace changes.

```
stdout+stderr (verbatim, merged; complete):
   Compiling pyo3-ffi v0.29.3
   Compiling pyo3 v0.29.3
   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s
     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)

running 72 tests
test s1_header_1b_matches_golden_c1_a ... ok
test crc32_computed_correctly_for_test_payloads ... ok
test header_structure_is_correct ... ok
test s1_header_C1_B00 ... ok
test s1_header_C1_BFF ... ok
test s1_header_C0_EMPTY ... ok
test s1_header_C2_B223 ... ok
test s1_header_C2_B222 ... ok
test s1_header_C2_B224 ... ok
test s1_header_C2_B255 ... ok
test s1_header_C2_B446 ... ok
test s1_header_C2_B669 ... ok
test s1_header_C1_A ... ok
test s1_header_C3_RAND64 ... ok
test s1_header_C4_TWO_BLOCKS ... ok
test s1_header_C4_ZERO_RUN ... ok
test s1_header_C4_ALLBYTE_X8 ... ok
test s1_header_C4_ALTERNATING ... ok
test s1_header_C5_COMBINING ... ok
test s1_header_C4_FF_RUN ... ok
test s1_header_C5_EMBEDDED_NUL ... ok
test s1_header_C5_EMOJI ... ok
test s1_header_C5_CJK ... ok
test s1_header_C5_MEMOIRE ... ok
test s1_header_C5_RTL ... ok
test s1_header_C5_U1F3B6 ... ok
test s1_header_empty_bytes_match_golden ... ok
test s1_header_C4_FOUR_BLOCKS ... ok
test s4_malformed_bad_version_detected ... ok
test s4_malformed_crc_flip_detected ... ok
test s4_malformed_length_overrun_detected ... ok
test s4_malformed_bad_magic_detected ... ok
```

## 3. Line map

- **L61** `stdout+stderr (verbatim, merged; complete):` — the record's own label, not cargo output; it makes a
  completeness claim about **L62–L143**.
- **L62–L64** three `   Compiling …` lines (3-space cargo indent): `pyo3-ffi v0.29.3`, `pyo3 v0.29.3`,
  `memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)`.
- **L65** the `Finished` line for the `test` profile, `[unoptimized + debuginfo]`, `target(s) in 1.55s` (4-space
  indent; a wall-clock timing).
- **L66** `     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)` (5-space indent; 82 B,
  the window's longest line).
- **L67** the **empty line** separating the cargo header from pytest-style test output — the only blank in the window.
- **L68** `running 72 tests`.
- **L69–L100** the **first 32 of the 72** `test <name> ... ok` lines, in **completion order** (not source order):
  two bootstrap checks (`s1_header_1b_matches_golden_c1_a`, `crc32_computed_correctly_for_test_payloads`), the
  header-structure check, the `s1_header_*` golden vectors, `s1_header_empty_bytes_match_golden`, and the four
  `s4_malformed_*` tests. The window **stops mid-list**; L101 resumes with `test s1_header_C3_RAND4096 ... ok` and the
  remaining 40 result lines run to L140.

Counts: 1 label + 5 cargo lines + 1 blank + 1 run header + 32 test lines = **40 lines**.

## 4. Per-line measurements (L61–L100)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L61 | 43 | 43 | 4,341–4,383 | 0 | 0 |
| L62 | 29 | 29 | 4,385–4,413 | 3 | 0 |
| L63 | 25 | 25 | 4,415–4,439 | 3 | 0 |
| L64 | 64 | 64 | 4,441–4,504 | 3 | 0 |
| L65 | 72 | 72 | 4,506–4,577 | 4 | 0 |
| L66 | 82 | 82 | 4,579–4,660 | 5 | 0 |
| L67 | 0 | 0 | 4,662–4,662 | 0 | 0 |
| L68 | 16 | 16 | 4,663–4,678 | 0 | 0 |
| L69 | 44 | 44 | 4,680–4,723 | 0 | 0 |
| L70 | 54 | 54 | 4,725–4,778 | 0 | 0 |
| L71 | 39 | 39 | 4,780–4,818 | 0 | 0 |
| L72 | 28 | 28 | 4,820–4,847 | 0 | 0 |
| L73 | 28 | 28 | 4,849–4,876 | 0 | 0 |
| L74 | 30 | 30 | 4,878–4,907 | 0 | 0 |
| L75 | 29 | 29 | 4,909–4,937 | 0 | 0 |
| L76 | 29 | 29 | 4,939–4,967 | 0 | 0 |
| L77 | 29 | 29 | 4,969–4,997 | 0 | 0 |
| L78 | 29 | 29 | 4,999–5,027 | 0 | 0 |
| L79 | 29 | 29 | 5,029–5,057 | 0 | 0 |
| L80 | 29 | 29 | 5,059–5,087 | 0 | 0 |
| L81 | 26 | 26 | 5,089–5,114 | 0 | 0 |
| L82 | 31 | 31 | 5,116–5,146 | 0 | 0 |
| L83 | 35 | 35 | 5,148–5,182 | 0 | 0 |
| L84 | 33 | 33 | 5,184–5,216 | 0 | 0 |
| L85 | 35 | 35 | 5,218–5,252 | 0 | 0 |
| L86 | 36 | 36 | 5,254–5,289 | 0 | 0 |
| L87 | 34 | 34 | 5,291–5,324 | 0 | 0 |
| L88 | 31 | 31 | 5,326–5,356 | 0 | 0 |
| L89 | 37 | 37 | 5,358–5,394 | 0 | 0 |
| L90 | 30 | 30 | 5,396–5,425 | 0 | 0 |
| L91 | 28 | 28 | 5,427–5,454 | 0 | 0 |
| L92 | 32 | 32 | 5,456–5,487 | 0 | 0 |
| L93 | 28 | 28 | 5,489–5,516 | 0 | 0 |
| L94 | 31 | 31 | 5,518–5,548 | 0 | 0 |
| L95 | 46 | 46 | 5,550–5,595 | 0 | 0 |
| L96 | 36 | 36 | 5,597–5,632 | 0 | 0 |
| L97 | 45 | 45 | 5,634–5,678 | 0 | 0 |
| L98 | 42 | 42 | 5,680–5,721 | 0 | 0 |
| L99 | 48 | 48 | 5,723–5,770 | 0 | 0 |
| L100 | 43 | 43 | 5,772–5,814 | 0 | 0 |

Span **bytes 4,341–5,814 = 1,474 bytes**. Its content is **1,435** characters (the window is pure ASCII, so
chars = bytes); the **39** line terminators of L61–L99 make the fenced block
(content + 39 newlines) **1,474 bytes**, identical to the span. L100 is non-empty, so L100's LF at byte **5,815**
is *outside* both the span and the block, and L101 starts at byte **5,816**. Indentation census over the 40 lines:
35 lines with 0 leading spaces, **3** spaces on L62–L64, **4** on L65, **5** on L66; no tabs and no trailing
whitespace anywhere in the range.

## 5. What the window claims, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| `Compiling pyo3-ffi v0.29.3` / `Compiling pyo3 v0.29.3` (L62–L63) | ✅ `memdio-rs/Cargo.lock` pins `pyo3` **0.29.3** (L496–497) and `pyo3-ffi` **0.29.3** (L519–520) |
| `Compiling memdio-rs v0.1.0 …` (L64) | ✅ `memdio-rs/Cargo.toml:3` has `version = "0.1.0"` |
| `Finished … in 1.55s` (L65) | 🔒 record-only: a wall-clock build timing that cannot be re-derived without re-running cargo (not done) |
| `Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)` (L66) | ✅ a binary with exactly that name exists at `memdio-rs/target/debug/deps/byte_parity-b0eef8420fb18c3e` (12,088,408 B) — but its mtime is `2026-12-17 10:12Z`, a later rebuild; the *name/suffix* is the stable evidence, the 07:47 artifact's bytes are not retained |
| `running 72 tests` (L68) | ✅ `memdio-rs/tests/byte_parity.rs` defines **72** tests (52 macro-arm names + 20 explicit `#[test] fn`), and the record's own result line L142 says `test result: ok. 72 passed` |
| The 32 test lines (L69–L100) | ✅ all 32 resolve in `byte_parity.rs`, and they are exactly the **first 32** of the 72-name result list at L69–L140 (prefix comparison true) |
| `stdout+stderr (verbatim, merged; complete):` (L61) | ✅ supporting arithmetic: L62–L143 hold **82** lines whose content sums to **2,928** bytes plus 82 LF = **3,010**, exactly the `output_bytes=3010` recorded at L147; no ANSI escape and no truncation marker occurs in the window |
| Header fields about the final snapshot (L8–L13, outside the window) | ✅ `phase5-results/source-snapshot-final-s24/manifest.json` sha256 is `b3944c7e…5808` and `manifest.sha256` matches it; the manifest has exactly **1,542** entries summing to **30,602,759** bytes; `snapshot_id` = `p5-final-s24-20261217T075112Z-faa149c6` and `identity_digest` = `faa149c6…2e88`, both as quoted; the native `.so` is 9,188,200 B with sha `d70bd1e9…d6a5`, as quoted (L16–L19) |
| Criterion 2 fit (`plans/phase5-exit-criteria.md:6`) | 📄 record-level: criterion 2 requires `cargo test --locked --test byte_parity` to exit 0; the record's own summary (L147–L148) says `run 1: exit code 0; output_bytes=3010` and `C2-VERDICT=PASS`. **No `cargo test` was run for this task** |

So the compile identifiers, the test count, the test names and the snapshot/native metadata all reproduce from the live
tree; only the timing and the exact 07:47 binary bytes are necessarily record-only.

## 6. Byte-exactness traps

- **L61 is a label, not cargo output.** Quoting "the cargo output" and starting at L61 includes a record-authored line;
  starting at L62 drops it. The assigned range is L61–L100, so the label is in.
- **Cargo's indents are 3 / 4 / 5 spaces, not a padding column.** L62–L64 begin with three spaces, L65 with four, L66
  with five. Re-aligning them is silent corruption.
- **L67 is an empty line, and a prior report denies it.** The blank is the only separator between the compile/run
  header and the test list; `work-p5-c2-l61-100-bu-s26.md:60` says “No line in L61-100 is empty”, which is false
  (see §7). Stripping blanks would merge the header into `running 72 tests`.
- **72 is the count; 32 is what is shown.** `running 72 tests` (L68) announces the whole suite, but the window carries
  only the first 32 `... ok` lines. Saying the window shows the run is wrong: it stops after
  `s4_malformed_bad_magic_detected` and resumes at L101 with `s1_header_C3_RAND4096`.
- **The order is completion order, not source order.** The 32 names are not a source-order prefix of the file: threaded
  test execution interleaves groups (`s4_malformed_*` appears before `s1_header_C3_RAND4096`). Re-sorting the block
  breaks it.
- **The test-line grammar is rigid:** `test <name> ... ok` — exactly three dots, one space on each side, lowercase
  `ok`. Any reformat changes bytes on 32 lines.
- **The binary suffix `b0eef8420fb18c3e` is part of the text.** It is a cargo metadata hash; the file with that name
  exists but was rebuilt later (mtime 10:12Z), so only the *name* reproduces, not the artifact.
- **`1.55s` and `output_bytes=3010` are measurements, not constants.** They must be quoted, never normalised.
- **The window is pure ASCII while the file is not.** The file's single em dash sits on L1; a whole-file ASCII
  assumption is false, a window ASCII assumption is true.
- **No trailing whitespace anywhere in this file** (unlike padded evidence tables): adding a space for alignment would
  be a defect here.
- **The fenced block equals the span here only because L100 is non-empty.** Block = content + 39 newlines = 1,474 B;
  the span from the first content byte of L61 to the last of L100 is also 1,474 B. L100's terminator (byte 5,815) is
  outside both, so a block that included it would be 1,475 B.
- **Two records share the stem.** `c2-byte-parity-final-s24.txt` (this file) vs `c2-byte-parity-s24.txt` (102 lines,
  4,249 B, no `# ` header). Their offsets, line numbers and hashes are all different; the manifest and tree copies
  exist only for the older one.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l61-100-bd-s26.md` (70 L / 2,748 B) | 32 test lines; L67 empty; 7,551 B / 148 lines / sha `b3edf050…` | ✅ block identical (1,474 B) and prose correct |
| `work-p5-c2-l61-100-bi-s26.md` (70 L / 2,748 B) | same as `bd`; the two files differ only in their own report name (title line and Files row) | ✅ block identical; prose correct |
| `work-p5-c2-l61-100-bo-s26.md` (131 L / 8,061 B) | table-form report: no fenced block; “first 32 of the 72”; L67 the only empty line; `72 passed` at L142 | ✅ all four statements reproduce; nothing to compare as a block |
| `work-p5-c2-l61-100-bu-s26.md` (70 L / 2,651 B) | quoted block; “first **30** `... ok` test lines”; “**No line** in L61-100 is empty” | ⚠️ block is byte-identical (1,474 B), but both prose claims are wrong: the window holds **32** test lines and **L67 is empty** |
| `work-p5-c2-l61-100-by-s26.md`, `-cc-s26.md` (53 L / 1,888 B each; they differ only in their title line) | fenced block tagged `text` holding the 40 lines | ✅ both blocks identical to live L61–L100 (1,474 chars / 1,474 B) |
| `work-p5-c2-l61-100-ce-s26.md` (264 L / 19,178 B) | 40 lines / 1,474 B at 4,341–5,814; block = span; 32 of 72; `output_bytes=3010` = L62–L143; flags `bu` | ✅ every figure reproduces; its `bu` finding is confirmed above |
| `phase5-results/INDEX.md:12` (row 2) | “Rust byte parity → `c2-byte_parity-{ubuntu,macos}.txt` … **PRESENT (ubuntu)**” | ⚠️ observation only, no edit: the row uses **underscore** names (`c2-byte_parity-*`) that match neither live file (`c2-byte-parity-s24.txt`, `c2-byte-parity-final-s24.txt`); the ubuntu evidence does exist |
| `phase5-results/c2-byte-parity-s24.txt` | the earlier record in the same directory | ✅ distinct file: 4,249 B / 102 lines / sha `4d16dd2f…`; in the final-s24 tree copy and both manifests; not the target here |
| `plans/phase5-exit-criteria.md:6` | criterion 2 text (byte parity via `cargo test --locked --test byte_parity`) | ✅ matches the record's L1 title and its L147–L148 summary |
| Snapshot and header metadata | final-s24 manifest sha, identity digest, 1,542 entries, 30,602,759 bytes, native `.so` 9,188,200 B / `d70bd1e9…` | ✅ all verified live; the record is absent from the manifests only because it was written 61 s after the capture |

No record gives a different span, byte count or line range for L61–L100; the only defects found are the two prose
statements in `bu` (30 vs 32; “no empty line”) and the stale underscore filenames in the INDEX row.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `diff`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, `git merge-base --is-ancestor`, plus a
  `.venv/bin/python` pass that byte-split the file (`split(b"\n")` → 149 parts, last empty), computed per-line
  chars/bytes/offsets and leading/trailing spaces, checked the blank-line and non-ASCII censuses, matched the 32 test
  names against `memdio-rs/tests/byte_parity.rs` (52 macro arms + 20 explicit functions), compared the prefix against
  the 72-name run block at L69–L140, re-derived `output_bytes=3010`, parsed the final-s24 manifest, and re-extracted the
  fenced blocks of the six prior quotes.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L61–L100
  (40 lines, 1,474 B, including the L67 blank and all 39 interior newlines); it was not retyped.
- No cargo, pytest, build or benchmark was run; the compile identifiers, the test count and the test names were checked
  against source and lock files, not by executing the suite.

Only `plans/work-p5-c2-l61-100-ci-s26.md` was written. No source, plan, review, decision, evidence or fixture file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l61-100-ci-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:36Z; sizes, hashes, offsets and Git states are capture-time.*
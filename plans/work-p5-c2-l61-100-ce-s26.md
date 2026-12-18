# P5-C2-L61-100-CE-S26 — L61–100 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 61–100 verbatim of `c2-byte-parity-final-s24.txt`. The window is the opening of the recorded
`cargo test --locked --test byte_parity` output: the stdout banner, the three compile lines, the `Finished`/`Running`
lines, the blank line, `running 72 tests`, and the first **32** of the 72 per-test `... ok` lines.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence or fixture file
was edited; no Git-mutating command; no build, no test, **no `cargo test`, no benchmark**; no network call.
**Capture:** **2026-12-17T19:18Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned basename resolves to exactly one live path, **`phase5-results/c2-byte-parity-final-s24.txt`**. Two things
with similar names exist and must not be confused with it:

- **`phase5-results/c2-byte-parity-s24.txt`** — a *different, earlier* file: **4,249 B / 102 lines**, SHA-256
  `4d16dd2f…f75b12`. It is cited by the final-s24 manifest (`4,249` / `4d16dd2f…`) and has one byte-identical tree
  copy at `phase5-results/source-snapshot-final-s24/tree/phase5-results/c2-byte-parity-s24.txt` (`cmp` equal). Its own
  header is bare (`HEAD: 64fae9b…` with no `# ` prefixes) and it also records a `running 72 tests` run, so a quote
  that only says “the c2 byte-parity file” is ambiguous.
- **`plans/work-p5-c2-*`** and **`plans/review-work-p5-c2-*`** — reports *about* these two evidence files, many of
  them quoting this very window.
- **The target** — **7,551 B / 148 lines**, SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked and clean.

The target has **no snapshot copy in either snapshot tree** and **no manifest entry in either manifest**: it was born
`2026-12-17 07:52:13.274Z`, i.e. **61 s after** the final-s24 capture (`07:51:12Z`) that its own header (L8–L12)
names, so the snapshot it cites could not contain it. That is expected, not a defect — the same finding is recorded
in `plans/work-p5-c2-l101-129-bv-s26.md:17–18` and `plans/work-p5-c123-recheck-s26.md:35` (“post-snapshot evidence,
not a manifest entry”). No file was created, moved or renamed by this task.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** |
| Lines | **148** (`wc -l` = 148; 148 LF; **ends with a newline**, so `splitlines()` = 148 too — no unterminated tail) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Tabs / CR | 0 / 0 (pure LF) |
| Non-ASCII | **1** code point in the whole file: `U+2014` (EM DASH) on **L1** — **none inside L61–L100**, so chars = bytes on every window line |
| Empty lines | 4 in the file: **L67** (inside the window), **L141, L143, L144** (after it) |
| Trailing whitespace | **none on any line** |
| Longest line | **373 B**, L23 (a `dt_needed` line, well above the window) |
| Format | plain text evidence record: `# `-prefixed header, then the raw merged stdout+stderr of one run |

## 2. L61–100, verbatim (byte-exact block)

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

- **L61** `stdout+stderr (verbatim, merged; complete):` — the only banner of the raw-output section; it follows
  `exit code: 0` (L60) and is the first line of the window.
- **L62–L64** three `   Compiling` lines (3 leading spaces): `pyo3-ffi v0.29.3`, `pyo3 v0.29.3`, and
  `memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)`.
- **L65** `    Finished \`test\` profile [unoptimized + debuginfo] target(s) in 1.55s` (4 leading spaces; the word
  `test` is wrapped in **backticks**).
- **L66** `     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)` (5 leading spaces).
- **L67** the **only empty line in the window** (one of four in the file).
- **L68** `running 72 tests`.
- **L69–L100** the first **32** per-test lines, each exactly `test <name> ... ok` — libtest's *completion* order, so
  `s1_header_*` and one `s4_malformed_*` group interleave. L69 is a plain `snake_case` name
  (`s1_header_1b_matches_golden_c1_a`, lower-case `c1`); L70–L71 are two more explicit names; L72–L96 are
  macro-generated `s1_header_<CASE>` names; L97–L100 are four `s4_malformed_*` names.
- The window **stops mid-list**: L101 continues with `test s1_header_C3_RAND4096 ... ok`; the remaining 40 test
  lines run to L140, then L141 is blank, L142 is `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured;
  0 filtered out; finished in 0.04s`.

Above the window: the `# ` header (L1–L52: criterion line, repo/branch/HEAD, host and OS, snapshot id and digest,
native-build provenance with input hashes, versions, commands), an 80-character `=` rule (L53), `RUN 1` (L54), and
the run metadata `command`/`cwd`/`env_extra`/UTC start/end/`exit code: 0` (L55–L60). Below it: the rest of the test
list, the result line, and the verify summary (`output_bytes=3010`, `C2-VERDICT=PASS`).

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

Span **bytes 4,341–5,814 = 1,474 bytes** = 1,435 content bytes + **39** line terminators (the 39 newlines
that follow L61–L99). L100 is non-empty, so the fenced block (lines joined by 39 newlines) is **also 1,474 bytes**;
L100's newline is byte **5,815** and L101 starts at byte **5,816**. The window is pure ASCII, no line carries
trailing whitespace, and the only non-zero leading space counts are the cargo status labels: **3** on L62–L64,
**4** on L65, **5** on L66 — every test line and L61/L67/L68 sit at column 0.

## 5. What the window asserts, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| Cargo compiled `pyo3-ffi v0.29.3` and `pyo3 v0.29.3` (L62–L63) | ✅ `memdio-rs/Cargo.toml:54` declares `pyo3 = { version = "0.29", … }` and `Cargo.lock` pins `name = "pyo3"` → `version = "0.29.3"` |
| The package under test is `memdio-rs v0.1.0` built in `/home/node/work/memdio/memdio-rs` (L64) | ✅ `memdio-rs/Cargo.toml:3` is `version = "0.1.0"`; the absolute path is the live workspace path |
| The test binary is `target/debug/deps/byte_parity-b0eef8420fb18c3e` (L66) | ✅ that exact path exists live (`memdio-rs/target/debug/deps/byte_parity-b0eef8420fb18c3e`, 12,088,408 B, mtime 2026-12-17 10:12 — the suffix is the stable deps hash; the binary was rebuilt later than the 07:52 run) |
| `running 72 tests` (L68) | ✅ the live source defines **exactly 72** tests: **52** names in the `s1_tests!` / `s8_tests!` macro invocations plus **20** explicit `#[test]` functions in `memdio-rs/tests/byte_parity.rs`; the recorded run lists all 72 names, each once, and nothing else |
| 32 test lines inside L61–L100, i.e. the head of the list (L69–L100) | ✅ the file's full list is 72 lines (L69–L140) — 32 in the window + 40 after it — and all 72 are `... ok`, matching `72 passed; 0 failed; 0 ignored` at L142 |
| `RUN 1` exited `0` (L60, immediately above the window) | ✅ record-internal: L55 names the command and L60 records `exit code: 0`; **`cargo test` was not re-run**, so this is quoted, not re-measured |
| `output_bytes=3010` (L147, below the window) | ✅ arithmetic: L62–L143 = 2,928 content bytes + 82 LF = **3,010** exactly |
| Header facts above the window: HEAD `64fae9b`, manifest sha `b3944c7e…`, `identity_digest faa149c6…`, `entries: 1542` | ✅ HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` exists (a commit dated 2026-12-16T13:25:25Z); live `sha256sum` of `source-snapshot-final-s24/manifest.json` is `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; the manifest's `identity_digest` is `faa149c6…2e88` and it holds 1,542 entries (527 tracked, 1,014 untracked, 1 venv-binary `.so` at 9,188,200 B / `d70bd1e9…`) |
| Two run timings: `Finished … in 1.55s` (L65) and `finished in 0.04s` (L142) | ⏱ not reproducible by inspection — wall-clock values of that one run; they are quoted as written |
| The run happened at 07:52:11–07:52:13Z (L58–L59, above the window) | ✅ consistent with the file's own birth `07:52:13.274Z` (written in the same second the run ended) |

So every non-timing claim in this window can be read back out of the live Cargo manifests, the live test source and
the snapshot manifest without compiling or running anything.

## 6. Byte-exactness traps

- **The window starts on a banner and ends mid-list.** L61 is the section header; L100 is the 32nd test line and
  L101 continues the same run. Quoting “the build output” (L62–L66) or “the test list” (L69–L140) instead of exactly
  L61–L100 adds or drops whole lines.
- **Exactly one blank line is inside the window.** L67 separates the `Running …` line from `running 72 tests`. The
  file's other blanks are L141, L143 and L144, all *after* the window; a quote that strips blank lines collapses two
  distinct separations (the pre-list one here, the post-result ones there).
- **There is no `#` and no hex digest anywhere in L61–L100.** This is raw cargo output, unlike every header window:
  the reproducibility anchors are the version strings, the two absolute paths, the test names and the count — not a
  hash. Prior quotes of L1–L60 and L101–L148 do carry hashes; do not expect one here.
- **The 3/4/5-space leads are alignment, not indentation.** `   Compiling`, `    Finished` and `     Running` each
  fill a 12-character right-aligned status column; normalising them to a common indent changes 3 bytes.
- **`test` is wrapped in backticks on L65.** Those are the **only two backtick characters** in the window
  (`Finished \`test\` profile …`); they are not markdown decoration.
- **The separator is three ASCII dots with one space on each side.** ` ... ` appears 32 times; 96 of the window's
  104 periods are those dots. Replacing them with `…` (U+2026) or with ` ...` would change bytes and column counts.
- **115 underscores are load-bearing.** Test names distinguish `C1` from `C0`/`C2`/`C3`… and `B00`, `BFF`, `B223`,
  `B222`, `B224`, `B255`, `B446`, `B669`; L69's `c1` is **lower-case** (`s1_header_1b_matches_golden_c1_a`) while
  L72's `C1_B00` is upper-case. Case-folding or “tidying” names breaks them.
- **The order is libtest's completion order, not source or alphabetical order.** L72–L73 print `C1_B00` before
  `C1_BFF`, but L74 prints `C0_EMPTY`; L97–L100 are `s4_malformed_*` lines interleaved with the `s1_header_*` group,
  while L101 returns to `s1_header_C3_RAND4096`. Any claim that the list is sorted or follows source order is wrong.
- **L64 and L66 carry parentheses and slashes** (`(/home/node/work/memdio/memdio-rs)`,
  `(target/debug/deps/byte_parity-b0eef8420fb18c3e)`): 9 slashes and 4 parentheses in the window, all literal.
  L65 carries the brackets and plus of `[unoptimized + debuginfo]`.
- **No trailing whitespace exists in the file at all**, so there is no trailing-space trap here — but the single
  spaces around `...` and after `test` are significant, and no line in the window has any.
- **The file ends with a newline** (148 LF for 148 lines). This is a different identity shape from the c14 JSON
  fixture, which had an unterminated final line: `wc -l` and `splitlines()` agree here.
- **The name `c2-byte-parity-s24.txt` also exists (4,249 B, 102 L) and also records a 72-test run.** Only the
  `-final-s24` file is 7,551 B / 148 L / `b3edf050…`; naming the wrong sibling invalidates the quote.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l61-100-bd-s26.md`, `-bi-s26.md`, `-bu-s26.md`, `-by-s26.md`, `-cc-s26.md` | the same 40 lines as a fenced block | ✅ all five fenced blocks extracted and compared: **every one is byte-identical** to the live window (1,474 B) |
| `work-p5-c2-l61-100-bu-s26.md` (prose) | “No line in L61-100 is empty”; “the first 30 `... ok` test lines” | ⚠️ both prose statements are wrong while its block is right: **L67 is empty**, and the window holds **32**, not 30, test lines (L69–L100) |
| `work-p5-c2-l61-100-bo-s26.md` | same window described line-by-line (`L61` banner, `L68` `running 72 tests`, `L69` first test …) as tables rather than one block | ✅ assignments agree with the live line numbers |
| `work-p5-c2-l21-60-*.md` (preceding window) | the forty lines immediately before this window, ending at the run metadata (`RUN 1`, `exit code: 0` on L60) | ✅ L60 is `exit code: 0` and L61 is the banner, so the two windows meet exactly, with no gap and no overlap |
| `work-p5-c2-l101-129-bv-s26.md:26–28,17–18` | 7,551 B / 148 lines / sha `b3edf050…`; the file is post-snapshot evidence with no manifest entry | ✅ identical identity; and indeed neither manifest lists `c2-byte-parity-final-s24.txt` |
| `work-p5-c2-l101-148-bj-s26.md`, `-bq-s26.md`, `work-p5-c2-l61-100-*-s26.md` | whole-file identity 7,551 B / 148 L / sha / blob | ✅ same live values |
| `work-p5-c2-l1-20-br-s26.md` | L1–L20; the single non-ASCII code point is L1's em dash | ✅ matches this report's whole-file scan |
| `plans/work-p5-c123-recheck-s26.md:35` | 7,551 B / `b3edf050…` / “post-snapshot evidence, not a manifest entry” | ✅ |
| `phase5-results/INDEX.md:12` (row 2) | criterion 2 present; names `c2-byte_parity-{ubuntu,macos}.txt` with macOS “PENDING” | ⚠️ observation only, no edit: the live filenames are `c2-byte-parity-s24.txt` and `c2-byte-parity-final-s24.txt` (hyphens, no `_parity`), so the row's filename spelling is stale even though its presence claim holds |
| `plans/phase5-exit-criteria.md:6` | criterion 2: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0, **Local-only** | ✅ the window records exactly that command's output for `RUN 1` |

No record states a different size or hash for this path, and no prior quote of L61–L100 disagrees with the bytes
above.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `nl -ba`,
  `grep -n`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, `git cat-file -t`, plus a Python
  pass with `.venv/bin/python` that byte-split the file (`split(b"\n")` → 149 parts, last empty), computed per-line
  chars/bytes/offsets, a leading/trailing-space census, a punctuation and non-ASCII scan, parsed both snapshot
  manifests, parsed `memdio-rs/tests/byte_parity.rs` for `#[test]` functions and macro-invocation names, and
  re-extracted the fenced blocks of the five prior quotes for comparison.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live L61–L100
  (40 lines, 1,474 bytes, including the 3/4/5-space status alignment, the backticks on L65, the blank L67 and the
  three-dot separators); it was not retyped.
- No test, build, benchmark or gate was run: **`cargo test` was not executed**, no Cargo target was rebuilt and no
  evidence file was rewritten, reformatted or re-wrapped.

Only `plans/work-p5-c2-l61-100-ce-s26.md` was written. No source, plan, review, decision, evidence or fixture file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l61-100-ce-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:18Z; sizes, hashes, offsets and Git states are capture-time.*
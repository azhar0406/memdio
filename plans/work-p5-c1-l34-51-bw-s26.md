# P5-C1-L34-51-BW-S26 — L34–51 of `c1-goldens-check.txt`, verbatim

**Task:** quote lines 34–51 verbatim of `c1-goldens-check.txt` (the window ends at L51, which is the file's last
line, so this is the whole tail of the criterion-1 record).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call, and **no `--check` run** — the golden
drift check was not re-executed.
**Capture:** **2026-12-17T18:43Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned basename resolves **uniquely** to **`phase5-results/c1-goldens-check.txt`** — the file whose own L3
reads `Evidence file : phase5-results/c1-goldens-check.txt`. There is no root-level copy. `find` also returns
**three** `source-snapshot-*` copies (final tree, stable tree, and the nested stable copy inside the final tree),
and all three are **byte-identical** to the live file (`cmp`). Both manifests list the path at 3,003 B /
`68f5344e…`: stable-s24 (691 entries) once, final-s24 (1,542 entries) twice.

Two **different** files share the prefix and must not be substituted: `c1-goldens-check-s24.txt` (1,264 B /
22 lines / `17d6f824…`) and `c1-goldens-check-final-s24.txt` (5,093 B / 80 lines / `0b8f76d4…`). Neither is this
window's source. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size | **3,003 bytes** |
| Lines | **51** (51 LF, 0 CR, final `\n` present — `split(b"\n")` gives 52 parts with an empty tail) |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` |
| birth / mtime / mode | `2026-12-16 18:48:16.486135958Z` / `2026-12-17 03:27:59.405045017Z` / `644` |
| Tabs / CR | 0 / 0 |
| Empty lines / trailing whitespace | **none anywhere in the file**, and none in the window |
| Non-ASCII (whole file) | **6** code points on 6 lines: `—` U+2014 on L2, L8 and L27; `–` U+2013 on L5; `·` U+00B7 on L6; `→` U+2192 on L33 |
| Non-ASCII in L34–L51 | **none — the window is pure ASCII**, so chars = bytes on all 18 lines |
| Longest line in the file | **80 B**, reached only by the rules and by L42 |

The arrow on **L33** (`Exit code     : 0  →  PASS`) sits one line above the window, so the window is the only part
of this file that is entirely ASCII apart from the purely ASCII title line L1.

## 2. L34–51, verbatim (byte-exact block)

```
================================================================================
COMMAND OUTPUT
--------------------------------------------------------------------------------
--check OK: no drift
EXIT=0
--------------------------------------------------------------------------------
GOLDEN FILES COMPARED BY --check
  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata
                                             fields are excluded from the stable
                                             comparison, see stable_document())
  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)
  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)
--------------------------------------------------------------------------------
NOTES
  - Re-run in this session against the current source state; previous file
    (2026-12-16T18:47Z) is superseded by this one.
  - No repository source was edited to produce this evidence.
================================================================================
```

Line map — the window is the **command-output section plus the notes plus the closing rule**:

- **L34** the 80-`=` rule that opens the `COMMAND OUTPUT` section (the second such rule in the file, after L1).
- **L35** the `COMMAND OUTPUT` heading.
- **L36** the 80-`-` rule that opens the section body.
- **L37** `--check OK: no drift` — the criterion verdict, echoing the `--check` flag of the command on L31.
- **L38** `EXIT=0` — the exit status, in a different shape from the header's L33 `Exit code     : 0`.
- **L39** the 80-`-` rule that closes the verdict block.
- **L40** `GOLDEN FILES COMPARED BY --check` — the label of the inventory sub-block.
- **L41–L43** the **first** inventory entry, `tests/parity_vectors/codec_vectors.json`, wrapped over **three**
  lines: the path and the opening parenthesis on L41, two continuation lines that are pure parenthetical text.
- **L44** the second entry, `tests/parity_vectors/signals.bin`, on one line.
- **L45** the third entry, `memdio-rs/tests/parity_goldens.rs`, on one line.
- **L46** the 80-`-` rule that closes the inventory.
- **L47** the `NOTES` heading.
- **L48–L49** the first note, wrapped: L48 ends with the words `previous file`, L49 begins with four spaces and the
  parenthesised date `(2026-12-16T18:47Z)` before finishing the sentence.
- **L50** the second note, unwrapped.
- **L51** the closing 80-`=` rule — the file's last line.

Above the window sit the header lines: L1 the top rule, L2 the title, L3 the evidence-file label, L4 host OS, L5 the
UTC window `03:23:47Z`–`03:23:59Z`, L6 repository and branch, L7 the capture-time `HEAD 64fae9be…`, L8–L26 the
dirty-state disclosure (63 entries at run time, 72 while composing; the 13 modified tracked files are listed on
L12–L24), L27 the interpreter, L28–L30 the tool versions and the `1.79.0` rust-toolchain parenthetical, L31 the
exact command, L32 the working directory, L33 the exit line.

## 3. Per-line measurements (L34–L51)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L34 | 80 | 80 | 1,929–2,008 | 0 | 0 |
| L35 | 14 | 14 | 2,010–2,023 | 0 | 0 |
| L36 | 80 | 80 | 2,025–2,104 | 0 | 0 |
| L37 | 20 | 20 | 2,106–2,125 | 0 | 0 |
| L38 | 6 | 6 | 2,127–2,132 | 0 | 0 |
| L39 | 80 | 80 | 2,134–2,213 | 0 | 0 |
| L40 | 32 | 32 | 2,215–2,246 | 0 | 0 |
| L41 | 78 | 78 | 2,248–2,325 | 2 | 0 |
| L42 | 80 | 80 | 2,327–2,406 | 45 | 0 |
| L43 | 79 | 79 | 2,408–2,486 | 45 | 0 |
| L44 | 79 | 79 | 2,488–2,566 | 2 | 0 |
| L45 | 78 | 78 | 2,568–2,645 | 2 | 0 |
| L46 | 80 | 80 | 2,647–2,726 | 0 | 0 |
| L47 | 5 | 5 | 2,728–2,732 | 0 | 0 |
| L48 | 74 | 74 | 2,734–2,807 | 2 | 0 |
| L49 | 50 | 50 | 2,809–2,858 | 4 | 0 |
| L50 | 61 | 61 | 2,860–2,920 | 2 | 0 |
| L51 | 80 | 80 | 2,922–3,001 | 0 | 0 |

Span **bytes 1,929–3,001 = 1,073 bytes** (the eighteen lines joined by seventeen newlines); the L51-terminating
newline is byte **3,002**, which is the file's last byte (size 3,003 = 0-based offsets 0–3,002, and
1,929 + 1,073 + 1 = 3,003). The window is **1,056 content bytes + 17 newline bytes = 1,073 bytes**, and
because it is pure ASCII the character count equals the byte count. **No line in the window is empty** (the file has
no empty lines at all), **no line has trailing whitespace**, and the only indentation is the 2-space entry indent
(L41, L44, L45, L48, L50), the **45-space** continuation indent (L42, L43) and the 4-space continuation indent
(L49).

## 4. Byte-exactness traps

- **"An 80-char rule" is three different objects here.** L34 and L51 are exactly **80 `=`**; L36, L39 and L46 are
  exactly **80 `-`**. Five rules inside an 18-line window, and the file's only other 80-wide rule is L1. Rendering
  the dashes as underscores, or shortening any of them to 79, changes the bytes.
- **L37 starts with two hyphens** because it echoes the CLI flag: `--check OK: no drift`. It is not an em dash, not
  a bullet, and there is exactly **one** space after the colon; `no drift` is lower-case.
- **L38 is `EXIT=0`** — six bytes, upper-case key, `=` with **no surrounding spaces**, no colon — deliberately a
  different shape from L33's `Exit code     : 0  →  PASS` one line above the window. Do not normalise either one.
- **The inventory is hand-aligned to a `(` column.** On L41, L44 and L45 the opening parenthesis sits at index
  **44**, reached with three different gaps (3, 10 and 9 spaces after paths of 39, 31 and 32 characters), and the
  three lines are 78, 79 and 78 bytes. The two continuation lines L42/L43 are indented by exactly **45 spaces**, so
  their text starts one column *past* the parenthesis; they are 80 and 79 bytes. Re-padding, tabifying or
  re-wrapping breaks the block.
- **The first entry's wrap splits a parenthetical**: L41 stops at the hyphenated fragment `host-metadata`, L42
  carries `fields are excluded from the stable`, L43 finishes `comparison, see stable_document())` — note the
  **double closing parenthesis** (the call's own `()` plus the outer one) and that nothing on any single line is a
  complete sentence.
- **L42 is the file's only non-rule line of exactly 80 bytes**, and it ends with the word `stable`; L43 is 79 B and
  L41 is 78 B, so the wrap column is *not* uniform across the three-line entry, and the two one-line entries are 79
  and 78 B. Re-wrapping to a tidy width breaks all five lines.
- **L49's date is 2026-12-16T18:47Z, not this run's date.** The note says the *previous* file is superseded by this
  one; the header's own run window is 2026-12-17T03:23Z (L5). "Correcting" the date, or adding spaces around `T`/`Z`,
  falsifies the record and the sentence.
- **L49 begins with four spaces**: two for the same bullet indent as L48 plus two so the wrapped text aligns under
  the text after `- `. L48 is 74 B and ends mid-clause (`... previous file`), so the two lines are one sentence.
- **L50 is the only unwrapped note** and the only line in the window ending in a full stop (`... evidence.`), 61 B.
- **The window is pure ASCII but the file is not.** Six typographic code points live on L2, L5, L6, L8, L27 and L33:
  three em dashes, one en dash, one middle dot and one arrow (`→`, on L33, flanked by two spaces). A file-wide
  "ASCII" claim would be false; a window-level one is true.
- **L51 is the file's last line and the file ends with exactly one newline**, so the window terminates at the last
  byte and there is no trailing blank line to preserve or drop.
- **Every line in the window is non-empty**, and the section headings (`COMMAND OUTPUT`, `GOLDEN FILES COMPARED BY
  --check`, `NOTES`) are flush left with no colon, unlike the header's `Label : value` style above.

## 5. What the window asserts, and which parts reproduce read-only

| Claim (line) | Live read-only check |
|---|---|
| The three compared golden files are `tests/parity_vectors/codec_vectors.json`, `tests/parity_vectors/signals.bin` and `memdio-rs/tests/parity_goldens.rs` (L41, L44, L45) | ✅ **all three exist and are tracked-clean**: 2,272,381 B / `16a46764…`; 829,440 B / `3c2ad100…`; 324,897 B / `ada1c0a5…` (sizes and hashes from the live files, not from the evidence) |
| `--check OK: no drift` (L37) | ✅ the exact string is emitted by the live generator, `memdio-rs/tests/gen_parity_goldens.py:613` (`print("--check OK: no drift")`), so the verdict text is a script output rather than a hand-written claim; the check itself was **not** re-run |
| `stable_document()` limits the stable comparison by excluding host metadata (L41–L43) | ✅ the function is defined at `memdio-rs/tests/gen_parity_goldens.py:457` with the docstring "Keep parity inputs while excluding host-dependent provenance metadata", so the parenthetical describes real code |
| `EXIT=0` (L38) | recorded verdict of the 03:23Z run; **not re-executed** (a `--check` run is a test of the frozen evidence rather than a quote task, and no Python/pytest/cargo run was performed here) |
| The note's date `(2026-12-16T18:47Z)` and "previous file ... is superseded" (L48–L49) | ✅ internally consistent: the file was born 2026-12-16 18:48:16Z and rewritten at 2026-12-17 03:27:59Z, so an earlier same-day predecessor at 18:47Z is exactly what a re-run would supersede |
| `No repository source was edited to produce this evidence` (L50) | consistent with the header's dirty-state disclosure (L8–L26), which attributes the 63 dirty entries to **pre-existing** state, not to this evidence run; the live worktree is still dirty only in `memdio-issues.md` and `status.md` |

So the *inputs* of the check (three files, the generator's strings and `stable_document()`) still verify, while the
*run* is taken on the record's word.

## 6. What the window is (and what it is not)

It is the **result half** of the criterion-1 evidence: the section heading, the `--check OK: no drift` verdict with
`EXIT=0`, the three-file inventory, and two notes recording that the capture is a re-run against the current source
state and that no source was edited to produce it.

It is **not** the invocation or the binding. The command (`uv run python memdio-rs/tests/gen_parity_goldens.py
--check`, L31), the working directory (L32), the exit line (L33), the UTC window (L5), the capture-time HEAD
`64fae9be…` (L7) and the dirty-state disclosure (L8–L26) all sit **above** the window. The window contains no
command, timestamp, hash or count of its own, so by itself it cannot tie the output to a revision — that binding is
in L5–L7.

Criterion 1 itself is `plans/phase5-exit-criteria.md:5`, tagged **Local-only**: `python
memdio-rs/tests/gen_parity_goldens.py --check` exits 0. This window supplies the verdict text, the exit status and
the file inventory; it does not re-run the gate.

One provenance nuance, outside the window: L29–L30 describe the crate as "pinned to 1.79.0 by
`memdio-rs/rust-toolchain.toml`". That was true at capture; the live `rust-toolchain.toml` now pins **1.85.0**,
after an approved MSRV exception recorded in that file's own header comments and in `decisions.md`. This does not
affect the window (the recorded command does not use the Rust toolchain, and L29–L30 say so), and the quoted text
must stay as written regardless of the later pin.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c1-l34-51-bd-s26.md:21–25` | size 3,003 B, sha `68f5344e…b739`, md5 `2bedd3d2…`, blob `4dea9ae1…`, add `dfdef82`, mtime 03:27:59Z, mode 0644 | ✅ identical |
| `work-p5-c1-l34-51-bj-s26.md:16–18,45` | 3,003 B, sha `68f5344e85b7760d…`, L49 quoted with its four leading spaces | ✅ identical, including the L49 indent |
| `work-p5-c1-l34-51-bn-s26.md:28–50` | per-line content table for the same 18 lines; two 80-`=` borders and three 80-`-` rules; every line newline-terminated | ✅ identical (this report adds the byte offsets, span and column algebra) |
| `work-p5-c1-l34-51-bq-s26.md` | the same 18 lines in a bare `text` fence | ✅ same content |
| `work-p5-c1-l1-19-bt-s26.md`, `-bf-s26.md`, `-bk-s26.md` | L1–L19 header quotes | ✅ non-overlapping; L34 here is the first line after the L20–L33 block |
| `work-p5-c1-l20-33-bu-s26.md`, `-bi-s26.md`, `-bl-s26.md` | L20–L33 quotes, ending on the `Exit code     : 0  →  PASS` line | ✅ consistent: L33 is the last line before this window and carries the arrow |
| `work-p5-c1-tail-lines-ai-s26.md`, `-tail-exact-ay-s26.md` | L47–L51 as the final 5 lines, with identity 3,003 B / 51 lines / `68f5344e…` | ✅ same lines; L51 confirmed as the final line |
| `work-p5-c1-mid-lines-bb-s26.md` | mid-file lines | ✅ overlapping content, same bytes |
| `work-p5-c1-evidence-exit-lines-ao-s26.md:73` | cites **L33, L37, L38** as this file's exit/verdict lines, 3,003 B / 51 lines, one run | ✅ exactly right: L37 and L38 are in this window, L33 immediately above it |
| `review-work-p5-c1-latest-facts-s26.md:7` | 3,003 B / 51 lines / `68f5344e…5b739` / blob `4dea9ae`; the two sibling files at 1,264 B and 5,093 B | ✅ all three confirmed, and the siblings distinguished in §0 |
| `work-p5-c1-manifest-entries-u-s26.md:29–30,40,42` | final manifest lists this path twice; stable manifest once; all entries 3,003 B / `68f5344e…`; all snapshot copies match | ✅ reproduced |
| `review-work-p5-c1-golden-check-s25.md`, `-golden-check-fix-s25.md`, `review-work-p5-c1-check-exit-s26.md`, `-check-facts-s26.md`, `-check-mode-s26.md`, `-check-snapshot-check-s26.md` | C1 check evidence reviews: command echo, exit 0, no drift | ✅ consistent with L31/L33 and L37/L38 |
| `phase5-results/INDEX.md:11` (row 1) | `c1-goldens-check.txt`, **PRESENT**, requires "Command echo + exit 0 + empty diff" and a proper evidence header | ✅ consistent: the command echo is L31, `EXIT=0` is L38, the "no drift" verdict is L37, and the header is L1–L33; no stale wording found in this row |

No record states a different size, line count or hash for this path, and no prior quote of these 18 lines disagrees
with the bytes above.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`, `git log`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 52 parts), offset arithmetic, run-length counts of spaces
  and of `=`/`-` (five 80-wide rules inside the window), a per-line codepoint census, a JSON manifest lookup, and a
  read-only existence/size/hash check of the three golden files and of two identifiers in
  `memdio-rs/tests/gen_parity_goldens.py`, using `.venv/bin/python` and coreutils.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live L34–L51
  (1,073 bytes, including the five 80-wide rules, the 45-space continuation indent, the `host-metadata` wrap
  point, the four-space L49 indent and the final newline); it was not retyped.
- No test, build, benchmark or gate was run; `gen_parity_goldens.py --check` was **not** re-executed and no golden
  file was regenerated.

Only `plans/work-p5-c1-l34-51-bw-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l34-51-bw-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:43Z; sizes, hashes, offsets and Git states are capture-time.*
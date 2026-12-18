# P5-C1-L26-51-CU-S26 — L26–51 of `c1-goldens-check.txt`, verbatim

**Task:** quote lines 26–51 verbatim of `c1-goldens-check.txt`.
**Answer:** the window is **26 lines**, **1,548 bytes** at byte offsets **1,454–3,001** — the file's **whole
tail**: the last line of the dirty-state paragraph, the interpreter/tool/command/exit-code block, the
`COMMAND OUTPUT` section (`--check OK: no drift`, `EXIT=0`), the `GOLDEN FILES COMPARED BY --check` list and the
`NOTES` block, closed by an 80-`=` rule. It ends at L51, the file's last line, so the block ends at the last
content byte before the file's final LF.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call. The
recorded `--check` run was **not** re-executed.
**Capture:** **2026-12-17T20:22Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`c1-goldens-check.txt` resolves to exactly one live path,
**`phase5-results/c1-goldens-check.txt`**. Two similarly named siblings are **different documents** and the
names must not be shortened:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c1-goldens-check.txt`** | **3,003 B** | **51** | **`68f5344e85b7…b739`** | **this file**: the 03:23–03:27Z capture (the target) |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 B | 22 | `17d6f8244275…ecbe` | a short s24 addendum, born 07:45Z |
| `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 B | 80 | `0b8f76d477c1…6aea` | the final-freeze record, born 07:52:11Z |

Snapshot binding: the target was **born `2026-12-16T18:48:16.486Z`**, before the stable capture
(`source-snapshot-s24`, `2026-12-17T04:34:00Z`), which lists it at 3,003 B / `68f5344e85b7…`; the final
manifest lists it as well (plus the stable tree copy), and **three `tree/` copies** exist (stable tree, final
tree, final tree's nested stable tree) — all `cmp`-identical. The `-s24` sibling appears **only** in the final
manifest/tree, and `-final-s24` in none (born 59 s after the final capture closes). No file was created, moved
or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size | **3,003 bytes** |
| Lines | **51** (`wc -l` = 51; 51 LF; **L51 is terminated**, final byte `0x0a`) |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb`; only commit `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-16 18:48:16.486135958Z` / `2026-12-17 03:27:59.405045017Z` / `644` |
| Charset | **6** non-ASCII code points in the whole file (`—` L2, `–` L5, `·` L6, `—` L8, `—` L27, `→` L33); **2** of them are inside the window (L27 em dash, L33 arrow) |
| Blanks / tabs / CR / trailing spaces | **no blank line anywhere**; 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest line | **80 B**, shared by the six rule lines L1, L34, L36, L39, L46, L51 and by the widest golden line, L42 |
| Structure | header L1–L33 (title, evidence path, host/UTC/repo/HEAD/dirty state, interpreter, tools, command, cwd, exit code), output L34–L46, notes L47–L51 |

The window starts **mid-sentence** (L25 carries the first half of “This evidence describes exactly that dirty
state; it is not a / clean-HEAD claim.”) and runs to the file's last line.

## 2. L26–51, verbatim (byte-exact block)

Line numbers are **26 through 51**. The block is the file's own bytes, with no line-number prefixes and no
re-wrapping; it is the whole tail of the file and does **not** include the final LF.

```text
                clean-HEAD claim.
Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python
Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2
                (Rust toolchain not used by this command; the crate side of the
                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)
Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check
Working dir   : /home/node/work/memdio
Exit code     : 0  →  PASS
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

## 3. Line map

- **L26** the tail of the dirty-state paragraph — `                clean-HEAD claim.` (16 leading spaces, 33 B).
- **L27** `Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python` (em dash, 73 B).
- **L28** `Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` (67 B).
- **L29–L30** the 16-space continuation: the Rust toolchain is not used by this command, and the crate side is
  “pinned to 1.79.0 by memdio-rs/rust-toolchain.toml” (see §5/§7: the live pin is now 1.85.0).
- **L31** `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` (75 B).
- **L32** `Working dir   : /home/node/work/memdio` (38 B).
- **L33** `Exit code     : 0  →  PASS` (26 chars / 28 B, two spaces either side of the arrow).
- **L34** an 80-`=` rule.
- **L35** `COMMAND OUTPUT` (14 B); **L36** an 80-`-` rule.
- **L37** `--check OK: no drift` (20 B); **L38** `EXIT=0` (6 B); **L39** an 80-`-` rule.
- **L40** `GOLDEN FILES COMPARED BY --check` (32 B).
- **L41–L43** the `tests/parity_vectors/codec_vectors.json` entry: a 2-space-indented first line and two lines
  indented **45** spaces that continue the parenthetical about `stable_document()`.
- **L44** `tests/parity_vectors/signals.bin` (2-space indent, sha256-pinned raw LE f64 sidecar).
- **L45** `memdio-rs/tests/parity_goldens.rs` (2-space indent, const golden bytes + sha256 pins).
- **L46** an 80-`-` rule; **L47** `NOTES` (5 B).
- **L48–L49** the 2-/4-space-indented supersession note (the 2026-12-16T18:47Z file is superseded).
- **L50** `  - No repository source was edited to produce this evidence.` (61 B).
- **L51** the closing 80-`=` rule (the file's last line, LF-terminated at byte 3,002).

Counts: **26 lines**, **no blanks**, 5 rule lines (L34, L36, L39, L46, L51), 2 command-output lines
(L37–L38), 1 section label pair (L35, L47) and 17 prose/label lines.

## 4. Per-line measurements (L26–L51)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L26 | 33 | 33 | 1,454–1,486 | 16 | 0 |
| L27 | 71 | 73 | 1,488–1,560 | 0 | 0 |
| L28 | 67 | 67 | 1,562–1,628 | 0 | 0 |
| L29 | 79 | 79 | 1,630–1,708 | 16 | 0 |
| L30 | 74 | 74 | 1,710–1,783 | 16 | 0 |
| L31 | 75 | 75 | 1,785–1,859 | 0 | 0 |
| L32 | 38 | 38 | 1,861–1,898 | 0 | 0 |
| L33 | 26 | 28 | 1,900–1,927 | 0 | 0 |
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

Span **bytes 1,454–3,001 = 1,548 bytes**; the fenced block is the same **1,548 bytes**, made of
**1,523 content bytes = 1,519 characters** plus **25** newlines. The 4-byte gap between bytes and
characters is exactly the two non-ASCII code points (the em dash on L27 and the arrow on L33 are 3 B for 1
char each). L25 ends at 1,452 with its LF at 1,453, so the window starts at **1,454**; L51 ends at 3,001, its
LF at 3,002 is the file's last byte, and the 3,003rd byte is that newline. Indentation is 0 on 15 lines,
**2** spaces on L41, L44, L45, L48 and L50, **4** spaces on L49, **16** spaces on L26, L29 and L30, and **45**
spaces on L42 and L43; no tabs, no trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| `Interpreter … Python 3.11.2` (L27) | ✅ the repository interpreter reports `Python 3.11.2` at the same absolute path |
| `uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` (L28) | ✅ `uv --version` prints `uv 0.13.5 (x86_64-unknown-linux-gnu)` and the interpreter is 3.11.2 |
| `The crate side … pinned to 1.79.0 by memdio-rs/rust-toolchain.toml` (L30) | ⚠️ stale now, consistent at capture: the live file pins `channel = "1.85.0"`, changed in commit `dfdef82` (08:28Z) **after** this file was written (03:27Z); the 07:52Z C3 record already shows `rustc 1.85.0`. The quoted bytes are untouched |
| `Exact command … gen_parity_goldens.py --check` (L31) | ✅ the script exists (24,047 B); it documents `--check` and prints `--check OK: no drift` in its source (L613), which is exactly L37 |
| `--check OK: no drift` / `EXIT=0` / `Exit code … 0 → PASS` (L37, L38, L33) | 🔒 record-only: the command was **not** re-executed for this task; the lines are quoted, not reproduced |
| Golden files compared (L41–L45) | ✅ all three exist: `tests/parity_vectors/codec_vectors.json` 2,272,381 B, `tests/parity_vectors/signals.bin` 829,440 B (sha256 `3c2ad100…d1b1`), `memdio-rs/tests/parity_goldens.rs` 324,897 B |
| `host-metadata fields are excluded … see stable_document()` (L41–L43) | ✅ `stable_document(document)` is defined at `memdio-rs/tests/gen_parity_goldens.py:457` and used in the comparison path (L591) |
| Dirty-state context (L26, and L8–L25 outside the window) | 🔒 record-only: 63/72 entries at 03:23Z; the file labels itself “not a clean-HEAD claim”, and today's tree differs (baseline ` M memdio-issues.md`, ` M status.md`) |
| Criterion 1 fit (`plans/phase5-exit-criteria.md:5`) | 📄 record-level: criterion 1 requires `python memdio-rs/tests/gen_parity_goldens.py --check` to exit 0, Local-only; the window carries the command (L31), its `--check OK` line and `Exit code … 0` |
| Repo copy state | ✅ the file is byte-identical in the stable manifest, the final manifest and all three tree copies (3,003 B / `68f5344e85b7…`) |

## 6. Byte-exactness traps

- **The window starts mid-sentence.** L25 (outside) is the first half of “… it is not a”; L26 is the indented
  `clean-HEAD claim.` with **16 leading spaces**. Quoting “the dirty-state paragraph” or starting at the
  sentence beginning both change the range and the 1,548-byte span.
- **The file has no blank lines at all.** A report that inserts an empty line between sections (a common
  markdown habit) moves every offset after it and makes the byte count wrong by one per blank.
- **Two non-ASCII code points, four extra bytes.** L27's em dash and L33's arrow are each 3 B for 1 char, so the
  window is 1,523 B against 1,519 chars; the whole file is 3,003 B against 2,941 characters (five 3-byte code
  points plus one 2-byte middle dot).
- **L33 is `0  →  PASS` with two spaces on each side of the arrow** and is 26 chars / 28 B; normalising the
  spacing or the arrow changes bytes and chars differently.
- **The rules are three different characters.** L34 and L51 are 80 `=`; L36, L39 and L46 are 80 `-`; swapping
  them, or padding to 81, changes bytes on five lines.
- **L41–L43 use a 45-space continuation indent**, not 2 or 16. L42 and L43 are 80 and 79 B; re-wrapping the
  parenthetical rewrites three lines.
- **L48–L49 mix 2- and 4-space indents** (“  - Re-run …” then “    (2026-12-16T18:47Z) …”). Dedenting the
  second line breaks the continuation.
- **The dirty-state sentence and the 1.79.0 pin are record-time truths.** The pin is now 1.85.0; “correcting”
  L30 to the live value would make the quote unfaithful, and leaving the claim unqualified in an analysis would
  be stale — this report quotes and flags instead.
- **The block ends without a newline.** L51 is terminated at byte 3,002; the file's last byte is that LF. Adding
  a newline to the block would make it 1,549 B and the file 3,004 B.
- **Three sibling names differ by a suffix only.** `…check.txt`, `…check-s24.txt` (1,264 B) and
  `…check-final-s24.txt` (5,093 B) are different records; shortening the name silently swaps the document.
- **The window is the tail but not the whole file.** Quoting “the file” as 26 lines drops the dirty-file roster
  (L12–L24) and the HEAD line (L7), which is where the 13 modified paths are listed.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c1-l26-51-co-s26.md` (158 L), `work-p5-c1-l26-51-ct-s26.md` (158 L) | the same L26–51 window | ✅ both fenced blocks are byte-identical to live L26–L51 (**1,548 B**) |
| `work-p5-c1-l26-51-cp-s26.md` (122 L) | L26–51 block | ⚠️ display-prefixed (`NN|`): 1,626 B as shown = 1,548 + 78 (26 × 3 prefix bytes); stripping reproduces the live bytes exactly |
| `work-p5-c1-l26-51-cn-s26.md` (194 L) | L26–51 as a per-line table, not a fence | ✅ its identity facts agree (51 lines, 3,003 B, sha `68f5344e…`, final byte `0x0a`, 2 non-ASCII in the window); no fenced block to compare byte-wise |
| `work-p5-c1-l34-51-bq-s26.md`, `-bw-s26.md`, `-bz-s26.md`, `-cd-s26.md` | L34–51 blocks | ✅ each 1,073 B, byte-identical to live L34–L51 (the tail subset of this window) |
| `work-p5-c1-l34-51-bd-s26.md` (106 L) | L34–51 block | ⚠️ display-prefixed: 1,127 B as shown; stripping reproduces live L34–L51 (1,073 B) |
| `work-p5-c1-l34-51-bj-s26.md`, `-bn-s26.md`, `-ci-s26.md` | L34–51 | ⚠️ no fenced block (table/indented presentation), so no byte-exact claim can be checked against them |
| `work-p5-c1-l1-26-cp-s26.md`, `-ct-s26.md`, `-cu-s26.md` | L1–26 blocks | ✅ each 1,487 B, byte-identical to live L1–L26 — the prefix that ends exactly at this window's first line |
| `work-p5-c1-l1-25-cn-s26.md`, `-co-s26.md` | L1–25 blocks | ✅ each 1,453 B, byte-identical to live L1–L25 (the line immediately above the window) |
| `work-p5-c1-l20-33-bi-s26.md`, `-bl-s26.md`, `-by-s26.md`, `-cc-s26.md`, `-ce-s26.md`, `-ci-s26.md` | L20–33 blocks | ✅ each 811 B, byte-identical to live L20–L33 |
| `work-p5-c1-l20-33-bu-s26.md` (105 L) | L20–33 block | ⚠️ display-prefixed: 853 B as shown; stripping reproduces live L20–L33 (811 B) |
| `work-p5-c1-l1-19-bt-s26.md` | L1–19 block | ✅ 1,116 B, byte-identical to live L1–L19 |
| `work-p5-c1-l1-19-bf-s26.md` | L1–19 block | ⚠️ display-prefixed: 1,164 B as shown; stripping reproduces live L1–L19 (1,116 B) |
| `work-p5-c1-l1-19-bk-s26.md` (33 L) | L1–19 block | ⚠️ 1,107 B, 9 bytes short: its L7 reads `…dc66d3e4_full SHA)` where live L7 has `…dc66d3e42e71062e (full SHA)`, so characters were lost from the HEAD line |
| `work-p5-c1-l1-10-bh-s26.md`, `-bo-s26.md`, `-bx-s26.md`, `-cd-s26.md`, `-cf-s26.md` | L1–10 blocks | ✅ each 706 B, byte-identical to live L1–L10 |
| `phase5-results/INDEX.md:11` (row 1) | evidence `c1-goldens-check.txt`, **PRESENT**, command echo + exit 0 + empty diff, proper header | ✅ the row names this file and every element it lists is in L1–L51 |
| `plans/phase5-exit-criteria.md:5` | criterion 1 text (command, exit 0, Local-only) | ✅ the window carries the same command (L31) and exit 0 (L33/L38) |
| `memdio-rs/rust-toolchain.toml` today | `channel = "1.85.0"` | ⚠️ differs from L30's `1.79.0` claim; the change landed in `dfdef82` after this file's write, so the quote is faithful and the claim is stale |

No record gives a different size, digest or span for L26–L51 of this file. The defects found are all in other
records' presentation (`cp`, `bd`, `bu`, `bf` prefixed; `bk` drops 9 bytes from L7), never in the bytes this
report quotes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -p`, `git show HEAD:<path>`,
  `.venv/bin/python -V`, `uv --version`, plus a `.venv/bin/python` pass that split the file (`split(b"\n")` →
  52 parts, last empty), computed per-line chars/bytes/offsets and leading/trailing spaces, blank/tab/CR/
  non-ASCII censuses, the block/span arithmetic, and extracted/re-compared the fenced blocks and tables of the
  prior `work-p5-c1-l*` reports.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L26–L51
  (26 lines, 1,548 bytes); it was not retyped.
- No test, `--check` run, build, benchmark or gate was executed; the version probes only print local version
  strings, and the toolchain history was read with `git log -p`.

Only `plans/work-p5-c1-l26-51-cu-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l26-51-cu-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:22Z; sizes, hashes, offsets and Git states are capture-time.*
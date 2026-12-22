# P5-C1-L1-26-CZ-S26 — L1–26 of `c1-goldens-check.txt`, verbatim

**Task:** quote lines 1–26 verbatim of `c1-goldens-check.txt`.
**Answer:** the window is **26 lines**, **1,487 bytes** at byte offsets **0–1,486** — the file's whole
**header plus dirty-state block**: the 80-`=` rule, the criterion-1 title, the metadata rows (evidence path,
host OS, UTC start/end, repo and branch, the full 40-hex HEAD on an indented continuation line), the
worktree-dirty paragraph with its **13 modified tracked file paths** (L12–L24), and its two-line closing at
L25–L26. The window contains **4 non-ASCII characters**, so it is **1,462 content bytes = 1,455 characters**
(7 extra bytes); it stops at L26 and does **not** include the LF at byte 1,487.
**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, review, decision, evidence,
index or fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network
call. The recorded `--check` run was **not** re-executed.
**Capture:** **2026-12-17T20:32Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes:
` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The target resolves to exactly one live path: **`phase5-results/c1-goldens-check.txt`**. Two siblings carry
almost the same name and must not be substituted:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c1-goldens-check.txt`** | **3,003 B** | **51** | **`68f5344e85b7…b739`** | **this file**: the one-run record with the 51-line layout |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 B | 22 | `17d6f8244275…` | an earlier two-check summary with a **different layout**; born `07:45:18Z` |
| `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 B | 80 | `0b8f76d4…` | the two-run final-freeze record (`exit code: 0` at **L61** and **L72**); born `07:52:11.608Z` |

Snapshot binding is **present and exact** for the target: it is listed in **both** manifests
(`source-snapshot-s24`, 691 entries, `04:34:00Z`; `source-snapshot-final-s24`, 1,542 entries, `07:51:12Z`) as
**3,003 B / `68f5344e85b7…`**, and every `tree/` copy of that path (three of them, including the nested
snapshot-of-a-snapshot copy) is byte-identical to the live file. The `-s24` sibling is in the final manifest
and its trees only (it did not exist at the `04:34:00Z` capture); the `-final-s24` sibling was born
**59.6 s after** the final capture closed and is therefore in **neither** manifest and **no** tree. No file
was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size | **3,003 bytes** |
| Lines | **51** (`wc -l` = 51; 51 LF; **L51 is terminated**, final byte `0x0a`) |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb`; only commit `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-16 18:48:16.486135958Z` / `2026-12-17 03:27:59.405045017Z` / `644` |
| Non-ASCII code points | **6 in the whole file, 4 of them in the window**: U+2014 `—` ×3 (**L2, L8**, L27), U+2013 `–` ×1 (**L5**), U+00B7 `·` ×1 (**L6**), U+2192 `→` ×1 (L33) |
| Blanks / tabs / CR / trailing spaces | **0 blank lines anywhere**, 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest line | **80 B** (L1, L34, L36, L39, L42, L46, L51 — seven lines; the longest window line is L1 at 80 B) |
| Rules | three 80-`=` rules (**L1, L34, L51**) and three 80-`-` rules (L36, L39, L46) |
| Structure | L1 rule; L2 title; L3–L8 metadata (L7 is an indented continuation); L8–L26 dirty-state paragraph with the 13 paths at L12–L24; L27–L33 interpreter / tool versions / command / working dir / exit code; L34 rule; L35–L51 captured output and NOTES |

Arithmetic that must close: **2,952 content bytes = 2,941 characters + 11** (three U+2014 and one U+2192 at
3 B, one U+2013 at 3 B, one U+00B7 at 2 B: 6 + 2 + 2 + 1 = 11 extra), and **2,952 + 51 newlines = 3,003 B**.
The file's birth (`2026-12-16T18:48:16Z`) precedes its mtime (`2026-12-17T03:27:59Z`) because the path was
first created on 12-16 and rewritten in place after the 12-17 run, which is also what L49 records when it
says an earlier `2026-12-16T18:47Z` file is superseded by this one.

## 2. L1–26, verbatim (byte-exact block)

Line numbers are **1 through 26**. The block is the file's own bytes, with no line-number prefixes and no
re-wrapping; it starts at byte 0 and does **not** include the LF that follows L26 (byte 1,487).

```text
================================================================================
CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
Evidence file : phase5-results/c1-goldens-check.txt
Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
Repository    : /home/node/work/memdio · branch phase5-parity
                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)
Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed
                63 entries just before the run and 72 while composing this file
                (the difference is evidence files created this session). Of
                those entries, 13 are modified tracked files:
                  .github/workflows/parity.yml
                  memdio-rs/src/dsp.rs
                  memdio-rs/src/lib.rs
                  memdio-rs/tests/byte_parity.rs
                  memdio-rs/tests/gen_parity_goldens.py
                  plans/phase5-test-mapping.md
                  scripts/phase5_verify.sh
                  status.md
                  tests/_parity_native.py
                  tests/test_codec_determinism.py
                  tests/test_loader_pipeline_parity.py
                  tests/test_native_python_byte_parity.py
                  tests/test_parity_native_locator.py
                This evidence describes exactly that dirty state; it is not a
                clean-HEAD claim.
```

## 3. Line map

- **L1** the opening 80-`=` rule.
- **L2** the title `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` — 46 chars / **48 B**; the U+2014 em dash
  sits at character 13.
- **L3** `Evidence file : phase5-results/c1-goldens-check.txt` — the self-reference to this path.
- **L4** host OS line: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.
- **L5** the two UTC timestamps `2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)`, joined by a
  U+2013 **en dash** in spaces (73 c / **75 B**).
- **L6** repository and branch, with a U+00B7 middle dot between the path and `branch` (61 c / **62 B**).
- **L7** an **indented continuation** (16 spaces) carrying the **full 40-hex** HEAD
  `64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)`.
- **L8** the dirty-state sentence, with a U+2014 em dash (76 c / **78 B**) and backticks around
  `git status --porcelain`.
- **L9–L11** continuation lines (16 spaces): 63 entries before the run, **72** while composing the file, and
  the lead-in `those entries, 13 are modified tracked files:`.
- **L12–L24** the **13 modified tracked paths**, one per line at **18 spaces** of indent: parity workflow,
  `dsp.rs`, `lib.rs`, `byte_parity.rs`, `gen_parity_goldens.py`, `plans/phase5-test-mapping.md`,
  `scripts/phase5_verify.sh`, `status.md`, `tests/_parity_native.py`, and four `tests/test_*.py` files.
- **L25–L26** the closing pair (16 spaces): `… it is not a` / `clean-HEAD claim.` — the window ends here;
  L27 begins `Interpreter   :` at column 0.

Counts inside the window: **26 lines** = 1 rule (L1) + 1 title (L2) + 4 metadata rows (L3–L6) + 1 metadata
continuation (L7) + 1 dirty-state lead (L8) + 2 dirty-state continuations (L9–L10) + 1 list lead-in (L11)
+ **13 paths** (L12–L24) + 2 closing lines (L25–L26); **0 blank lines**; indentation is **0 on 7 lines**
(L1–L6, L8), **16 spaces on 6 lines** (L7, L9, L10, L11, L25, L26) and **18 spaces on 13 lines** (L12–L24);
no tabs, no CR, no trailing whitespace.

## 4. Per-line measurements (L1–L26)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 80 | 80 | 0–79 | 0 | 0 |
| L2 | 46 | 48 | 81–128 | 0 | 0 |
| L3 | 51 | 51 | 130–180 | 0 | 0 |
| L4 | 77 | 77 | 182–258 | 0 | 0 |
| L5 | 73 | 75 | 260–334 | 0 | 0 |
| L6 | 61 | 62 | 336–397 | 0 | 0 |
| L7 | 72 | 72 | 399–470 | 16 | 0 |
| L8 | 76 | 78 | 472–549 | 0 | 0 |
| L9 | 79 | 79 | 551–629 | 16 | 0 |
| L10 | 75 | 75 | 631–705 | 16 | 0 |
| L11 | 61 | 61 | 707–767 | 16 | 0 |
| L12 | 46 | 46 | 769–814 | 18 | 0 |
| L13 | 38 | 38 | 816–853 | 18 | 0 |
| L14 | 38 | 38 | 855–892 | 18 | 0 |
| L15 | 48 | 48 | 894–941 | 18 | 0 |
| L16 | 55 | 55 | 943–997 | 18 | 0 |
| L17 | 46 | 46 | 999–1,044 | 18 | 0 |
| L18 | 42 | 42 | 1,046–1,087 | 18 | 0 |
| L19 | 27 | 27 | 1,089–1,115 | 18 | 0 |
| L20 | 41 | 41 | 1,117–1,157 | 18 | 0 |
| L21 | 49 | 49 | 1,159–1,207 | 18 | 0 |
| L22 | 54 | 54 | 1,209–1,262 | 18 | 0 |
| L23 | 57 | 57 | 1,264–1,320 | 18 | 0 |
| L24 | 53 | 53 | 1,322–1,374 | 18 | 0 |
| L25 | 77 | 77 | 1,376–1,452 | 16 | 0 |
| L26 | 33 | 33 | 1,454–1,486 | 16 | 0 |

Span **bytes 0–1,486 = 1,487 bytes**; the fenced block is the same **1,487 bytes**, made of
**1,462 content bytes = 1,455 characters** plus **25** newlines. L26 ends at byte 1,486 and its LF sits
at **1,487**; L27 starts at **1,488**. Unlike a pure-ASCII window, content bytes exceed characters here by
**7**: the four non-ASCII characters in L2, L5, L6 and L8 are 3 B, 3 B, 2 B and 3 B instead of 1 B each.
Indentation is **0 on 7 lines**, exactly **16 spaces on 6 lines** and exactly **18 spaces on 13 lines**; no
tabs, no CR, no trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 is an 80-`=` rule (and L34/L51 are the other two) | ✅ exactly three 80-`=` lines exist (L1, L34, L51); three 80-`-` rules exist at L36, L39, L46 |
| L2 title `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` | 📄 record-level title; the U+2014 em dash is real (byte-level check in §4) |
| L3 `Evidence file : phase5-results/c1-goldens-check.txt` | ✅ the cited path is this file's own path, and the name resolves to it uniquely (§0) |
| L4 `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ live `/etc/os-release` gives `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `VERSION_ID="12"`; `uname -r` = `7.0.0-38-generic`, `uname -m` = `x86_64` |
| L5 `2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` | 🔒 record-only timestamps; consistent with the file's mtime `03:27:59Z` (composed right after the run) and with L49 |
| L6 `branch phase5-parity` | ✅ live branch is `phase5-parity` |
| L7 HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | ✅ the full 40-hex object exists (`git cat-file -t` = `commit`), is an ancestor of HEAD `e1b9066`, and was authored `2026-12-16T13:25:25Z` |
| L8–L11 dirty state: `63 entries just before the run and 72 while composing`, `13 are modified tracked files` | 🔒 **record-level only**: the live worktree is a later state (2,154 `git status --porcelain` entries, of which 2 are modified tracked files: `memdio-issues.md`, `status.md`; the rest are untracked `plans/` output), so the 63/72/13 figures cannot be re-derived now |
| L12–L24 the 13 modified paths | ✅ the list has **exactly 13** entries, they are in alphabetical order, and **each one is a tracked path** (`git ls-files --error-unmatch` succeeds for all 13) |
| L25–L26 `This evidence describes exactly that dirty state; it is not a clean-HEAD claim.` | 📄 record-level qualifier; it is arithmetically confirmed by the dirty-state text above it and by the clean/dirty split reported today |
| Exit status (L33, outside the window) `Exit code     : 0  →  PASS` | ✅ the file has exactly one such line, at L33; the `--check` run was **not** repeated |
| `--check OK: no drift` (L37, outside) and command echo (L31, outside) | ✅ each string occurs exactly once (L37 and L31); L31 echoes `uv run python memdio-rs/tests/gen_parity_goldens.py --check` and the script exists (24,047 B, tracked) |
| Golden inputs named at L41–L45 (outside) | ✅ all three exist: `tests/parity_vectors/codec_vectors.json` (2,272,381 B), `tests/parity_vectors/signals.bin` (829,440 B), `memdio-rs/tests/parity_goldens.rs` (324,897 B) |
| Criterion 1 fit (`plans/phase5-exit-criteria.md:5`) | 📄 the criterion asks `python memdio-rs/tests/gen_parity_goldens.py --check` to exit 0, Local-only; this file records the same script under `uv run python` (L31), `Exit code : 0 → PASS` (L33) and `--check OK: no drift` (L37) |
| Hostname string (not in this window) | 📄 the protected-instance name quoted elsewhere in the phase evidence does not appear in L1–L26; nothing was executed on it |

## 6. Byte-exactness traps

- **The window is not ASCII.** Four characters in L2, L5, L6 and L8 are multi-byte (U+2014, U+2013, U+00B7,
  U+2014), so **1,462 bytes ≠ 1,455 characters**. A “chars = bytes” claim is false by 7 bytes here, and by
  11 bytes for the whole file (the remaining U+2014 on L27 and U+2192 on L33 are outside the window).
- **Three confusable dashes/dots**: the title's em dash `—`, the timestamp range's en dash `–`, and the
  middle dot `·`. Substituting `-` or `.` changes both the bytes and the code points; the em dash is the only
  non-ASCII in L2 and the en dash the only one in L5.
- **Two different indents, no uniform block indent.** L7, L9–L11, L25–L26 carry **16** spaces; L12–L24 carry
  **18**. Dedenting the list or re-indenting the continuations breaks the quote; the list items also end
  without punctuation.
- **L7 carries the full 40-hex SHA.** Truncating it to 7 chars (`64fae9b`, the form the `-final-s24` sibling
  uses) changes the bytes; L7 is also the only window line whose content begins with the SHA rather than a
  label.
- **L8 holds inline backticks** around `git status --porcelain`; dropping or re-spacing them changes bytes.
- **No blank line anywhere.** The file has zero empty lines, so any quote that inserts a separator between
  L11 (list lead-in) and L12 (first path) adds a byte and is wrong.
- **The window ends mid-flow at L26.** L27 (`Interpreter   : …`) starts at byte 1,488 at column 0; extending
  the quote by one line adds 73 B and brings in the fifth non-ASCII character (U+2014).
- **Only one 80-B line is inside the window (L1).** L34, L39, L46 and L51 are outside, so quoting “the
  80-byte rule” without a line number is ambiguous: the file has six 80-byte rules in all.
- **Three sibling names**: `c1-goldens-check.txt` (3,003 B), `-s24` (1,264 B) and `-final-s24` (5,093 B);
  the latter two differ only by suffix and have different titles and layouts, so a block quoted from one
  cannot validate the others.
- **The block ends without a newline.** L26's LF at 1,487 is excluded; adding it makes the block 1,488 B.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c1-l1-26-cp-s26.md` (158 L) | L1–26 block | ✅ 1,487 B, byte-identical to live L1–L26 |
| `work-p5-c1-l1-26-ct-s26.md` (39 L) | L1–26 block | ✅ 1,487 B, byte-identical |
| `work-p5-c1-l1-26-cu-s26.md` (56 L) | L1–26 block | ✅ 1,487 B, byte-identical |
| `work-p5-c1-l1-26-cw-s26.md` (39 L) | L1–26 block | ✅ 1,487 B, byte-identical |
| `work-p5-c1-l1-26-cv-s26.md` (222 L) | L1–26 as a 26-row table | ✅ table-based (no fenced block); all **26** backticked cell values equal the live lines byte-for-byte |
| `work-p5-c1-l1-25-cn-s26.md` (38 L), `-co-s26.md` (55 L) | L1–25 blocks | ✅ each 1,453 B, byte-identical to live L1–L25 (= 1,487 − 34 for L26 plus its LF) |
| `work-p5-c1-l1-19-bt-s26.md` (135 L) | L1–19 block | ✅ 1,116 B, byte-identical to live L1–L19 |
| `work-p5-c1-l1-19-bf-s26.md` (106 L) | L1–19 block | ⚠️ display-prefixed (`NNN\|`): 1,164 B as shown = 1,116 + 48 (the 19 prefixes: 9 × 2 B + 10 × 3 B); stripping them reproduces live L1–L19 |
| `work-p5-c1-l1-19-bk-s26.md` (32 L) | L1–19 block | ⚠️ **corrupted at L7**: it reads `…fcbe87dc66d3e4_full SHA)` where the file has `…fcbe87dc66d3e42e71062e (full SHA)`, i.e. `2e71062e (` was replaced by `_`; the block is 1,107 B = 1,116 − 9 |
| `work-p5-c1-l1-10-bh/bo/bx/cd/cf-s26.md` (40/23/23/110/23 L) | L1–10 blocks | ✅ each 706 B, byte-identical to live L1–L10 |
| `phase5-results/INDEX.md:11` (row 1) | evidence `c1-goldens-check.txt`, **PRESENT**, proper header, command echo + exit 0 + empty diff required | ✅ the row names exactly this path; the file carries the command echo (L31), `Exit code : 0 → PASS` (L33) and `--check OK: no drift` (L37) |
| `plans/phase5-exit-criteria.md:5` | criterion 1: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0; Local-only | ✅ same script; the file invokes it as `uv run python …` (L31) and records exit 0 (L33) |
| Snapshot manifests and trees | target 3,003 B / `68f5344e85b7…` in **both** manifests; all three tree copies identical | ✅ reproduced; the `-s24` sibling is final-manifest only and the `-final-s24` sibling is in neither (born after the capture) |

No record gives a different size, digest or span for L1–L26 of this file. The only defect found is the mangled
SHA in `work-p5-c1-l1-19-bk-s26.md` L7, i.e. in **another** report, never in the bytes quoted here.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `grep -c`, `grep -n`,
  `sed -n`, `uname`, `date -u`, `git status --porcelain`, `git ls-files --error-unmatch`,
  `git rev-parse HEAD:<path>`, `git cat-file -t`, `git merge-base --is-ancestor`, `git log`, plus a
  `.venv/bin/python` pass that split the file (`split(b"\n")` → 52 parts, last empty), computed per-line
  chars/bytes/offsets and leading/trailing spaces, the blank/tab/CR/non-ASCII censuses, the block/span
  arithmetic, the 13-path tracked check, the rules census, and extracted/re-compared the fenced blocks or
  tables of every prior `work-p5-c1-l*` report that overlaps L1–L26.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L1–L26
  (26 lines, 1,487 bytes); it was not retyped.
- No test, `--check` run, build, benchmark or gate was executed; the source files were read only, and nothing
  was executed on the hostname quoted elsewhere in the phase evidence.

Only `plans/work-p5-c1-l1-26-cz-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l1-26-cz-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:32Z; sizes, hashes, offsets and Git states are capture-time.*
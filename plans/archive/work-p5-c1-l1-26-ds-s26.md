# P5-C1-L1-26-DS-S26 — L1–26 of `c1-goldens-check.txt`, verbatim

**Task:** quote lines 1–26 verbatim of `c1-goldens-check.txt`.
**Answer:** the window is the **26-line header** of a 51-line file: a **1,487-byte** block at byte
offsets **0–1,486**, made of **1,462 content bytes = 1,455 characters** plus **25** newlines. The
7-byte gap is four non-ASCII characters (U+2014 on L2 and L8, U+2013 on L5, U+00B7 on L6). The header
names the criterion, the evidence file, the Debian host, the run timestamps, the repository/branch and
the full HEAD SHA, then records the **WORKTREE DIRTY** state at run time with the 13 modified tracked
files and the disclaimer that the evidence is not a clean-HEAD claim. The window stops at L26; the
command, tool versions, output and exit code are on L27–L51, outside this window.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded `gen_parity_goldens.py --check` run was **not** re-executed.
**Capture:** **2026-12-17T21:21Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Three files share the `c1-goldens-check` stem; only the first is the target:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c1-goldens-check.txt`** | **3,003 B** | **51** | **`68f5344e85b7…`** | **this file**: the 03:23Z re-run with header, command and output |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 B | 22 | `17d6f8244275…` | the earlier 22-line record superseded by this one (its own L48–L49 note says so) |
| `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 B | 80 | `0b8f76d477c1…` | the later final-freeze record, a different and longer document |

The window ends before any of those distinctions matters, but quoting `-s24` or `-final-s24` instead of
the bare name would produce different bytes. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size | **3,003 bytes** (`wc -c` = `stat` size) |
| Lines | **51** (`wc -l` = 51; 51 LF; L51 terminated; 0 CR) |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-16 18:48:16.486135958Z` / `2026-12-17 03:27:59.405045017Z` / `644` |
| Charset | **17** non-ASCII bytes on 6 lines (L2, L5, L6, L8 inside this window; L27, L33 outside): three U+2014 em dashes, one U+2013 en dash, one U+00B7 middle dot, one U+2192 arrow |
| Blanks / tabs / CR / trailing | no blank lines at all; 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Indentation | the 16-space header continuation (L7, L9–L11) and the 18-space dirty-file list (L12–L24) plus the 16-space disclaimer (L25–L26) |
| Longest lines | 80 B (L1, and several `=` rules later); in this window the widest content line is 79 B (L9) |
| Structure | L1 rule; L2–L8 header; L9–L24 dirty-state detail; L25–L26 disclaimer; L27–L33 interpreter/tools/command/exit; L34–L39 command output; L40–L45 golden files compared; L46–L51 notes |

Arithmetic that closes: **1,462 content bytes = 1,455 characters + 7** (four non-ASCII characters:
three of 3 bytes and one of 2 bytes) for the window; **1,462 + 25 = 1,487 B** for the block, equal to
the span **0–1,486**. The whole file is **2,952 content bytes = 2,941 characters + 11** plus 51 LFs =
**3,003 B**.

## 2. L1–26, verbatim (byte-exact block)

Line numbers are 1 through 26; the block is the file's own bytes with no prefixes and no re-wrapping.
It starts at byte 0 and does **not** include the LF at byte 1,487 that ends L26.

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

- **L1** 80-char `=` rule (80 B) — opens the header.
- **L2** `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` (48 B, 46 chars) — title; one U+2014.
- **L3** `Evidence file : phase5-results/c1-goldens-check.txt` (51 B).
- **L4** `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (77 B).
- **L5** `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` (75 B, 73 chars) — one U+2013 en dash.
- **L6** `Repository    : /home/node/work/memdio · branch phase5-parity` (62 B, 61 chars) — one U+00B7 middle dot.
- **L7** `HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` (72 B, 16 leading spaces).
- **L8** `Dirty state   : WORKTREE DIRTY at run time — \`git status --porcelain\` showed` (78 B, 76 chars) — one U+2014.
- **L9–L11** continuation of the dirty-state sentence, 16-space indent: `63 entries just before the run and 72 while composing this file`, `(the difference is evidence files created this session). Of`, `those entries, 13 are modified tracked files:` (79/75/61 B).
- **L12–L24** the **13** modified tracked files, 18-space indent, one per line: `.github/workflows/parity.yml`, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, `memdio-rs/tests/byte_parity.rs`, `memdio-rs/tests/gen_parity_goldens.py`, `plans/phase5-test-mapping.md`, `scripts/phase5_verify.sh`, `status.md`, `tests/_parity_native.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py` (27–57 B).
- **L25–L26** the disclaimer, 16-space indent: `This evidence describes exactly that dirty state; it is not a` / `clean-HEAD claim.` (77 B + 33 B).

Counts: 26 lines = 1 rule + 7 header lines (L2–L8) + 16 dirty-state lines (L9–L24) + 2 disclaimer
lines (L25–L26). The 13-file list is exactly L12–L24 (13 lines), matching the sentence on L11.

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
**1,462 content bytes = 1,455 characters** plus **25** newlines. L26 ends at byte 1,486; its LF sits
at **1,487** and L27 starts at **1,488**. Four lines carry the window's non-ASCII characters (L2, L5,
L6, L8); every other line has equal char and byte counts. No line has trailing whitespace; L7 and
L9–L11 are indented 16 spaces, L12–L24 18 spaces, L25–L26 16 spaces.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L2 states criterion 1, golden vectors stable, no drift | ✅ criterion 1 is **`plans/phase5-exit-criteria.md:5`**: `**Golden vectors are stable.**` with the proof command `python memdio-rs/tests/gen_parity_goldens.py --check` exiting 0, Local-only |
| L3 names the evidence file | ✅ it is this file's own path |
| L4 host | ✅ live `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; live `uname -r` = `7.0.0-38-generic` |
| L5 run timestamps | ✅ start `03:23:47Z`, end `03:23:59Z`; the file's mtime is `03:27:59.405Z`, i.e. four minutes after the end stamp |
| L6 repository and branch | ✅ `/home/node/work/memdio`, branch `phase5-parity` |
| L7 full HEAD SHA | ✅ `64fae9be3e4e729893fcbe87dc66d3e42e71062e` is the s24 HEAD; it is an ancestor of the current HEAD (merge-base test exit 0) |
| L8–L11 dirty state at run time: 63 entries just before, 72 while composing, 13 modified tracked files | 🔒 record-level snapshot. The 13 listed paths are all tracked and all exist today; the entry counts are historical and cannot be reproduced (the shared worktree now shows **2,296** `git status --porcelain` entries because of untracked `plans/` reports) |
| L12–L24 the 13 modified paths | ✅ 13 lines, 13 paths, each `git ls-files --error-unmatch` succeeds and each file exists |
| L25–L26 “not a clean-HEAD claim” | 📄 disclaimer consistent with L7–L26: the file documents a dirty tree at a named SHA |
| Outside the window: L31 command, L33 exit, L37–L38 output | ✅ L31 is `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check`, i.e. the criterion-1 span with a `uv run ` prefix; L33 `Exit code     : 0  →  PASS`; L37 `--check OK: no drift`; L38 `EXIT=0` (record-level) |
| Golden inputs exist | ✅ `tests/parity_vectors/codec_vectors.json`, `tests/parity_vectors/signals.bin`, `memdio-rs/tests/parity_goldens.rs`, `memdio-rs/tests/gen_parity_goldens.py` all exist |
| Tracking and snapshots | ✅ tracked, blob `4dea9ae1…`; present in the s24 manifest (3,003 B, `68f5344e…`, `04:34:00Z`) and in the final manifest; both `tree/` copies are byte-identical |

## 6. Byte-exactness traps

- **This is the first 26 of 51 lines.** The command, versions, exit code and output are L27–L51; the
  window alone proves nothing about the run, and a quote claiming “the file” would be wrong.
- **Four non-ASCII characters inside the window:** U+2014 on L2 and L8, U+2013 on L5, U+00B7 on L6.
  Together they add 7 bytes over the character count (3 + 3 + 3 + 2 = 11 bytes for 4 chars); replacing
  them with ASCII hyphens or dots changes the bytes and breaks 1,462 = 1,455 + 7.
- **Indentation is payload:** 16 spaces on L7 and L9–L11, **18** on each of the 13 file lines L12–L24,
  16 on L25–L26. Re-indenting the list changes 13 × 18 bytes.
- **The 13-file list is exactly 13 lines (L12–L24).** Adding or dropping a path changes the line count
  and the L11 sentence's count.
- **L7 carries the 40-hex full SHA**, while other c7/c12 records use short SHAs; truncating it changes
  the line.
- **L5 has two timestamps with an en dash between them**, and its parentheses: `(start)` … `(end)`.
- **No blank lines exist in the file.** A separator inserted in the header breaks the 51-line/3,003-B
  arithmetic and this window's 26-line count.
- **The rule lines are 80 `=` characters**, not 79 or 81; L1 is inside the window and must be exact.
- **L26 ends the window mid-thought** (`clean-HEAD claim.`); the next line is `Interpreter`, not a
  continuation.

## 7. Consistency with other records

A scan of every fenced block in `plans/work-p5-c1*.md` against joined L1–L26 finds **11 exact
reports**, each with a 1,487-B block identical to the live window:

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c1-l1-26-cp-s26.md` | L1–26 block | ✅ 1,487 B, byte-identical |
| `work-p5-c1-l1-26-ct-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-cu-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-cw-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-cz-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-de-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-dh-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-di-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-dk-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-dm-s26.md` | L1–26 block | ✅ 1,487 B |
| `work-p5-c1-l1-26-dp-s26.md` | L1–26 block | ✅ 1,487 B |
| `plans/phase5-exit-criteria.md:5` | criterion 1 | ✅ same subject; the command is L31 outside this window, with the `uv run` prefix |
| `phase5-results/INDEX.md:11` (row 1) | `c1-goldens-check.txt` **PRESENT**; requires command echo, exit 0, empty diff, proper header | ✅ the row's requirements are all present in the file: header L1–L8, command L31, `--check OK: no drift` L37, `EXIT=0` L38 |
| Sibling records `-s24` (22 L / 1,264 B) and `-final-s24` (80 L / 5,093 B) | different documents | ✅ distinct sizes, lines and digests from the target |
| Snapshot manifests | s24 and final both 3,003 B / `68f5344e…`; `tree/` copies identical | ✅ reproduced |

No checked record gives a different text, size or digest for L1–L26; the eleven prior reports
reproduce the same 1,487 bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `grep -n`, `sed -n`, `uv --version`,
  `git status --porcelain`, `git rev-parse`, `git cat-file`, `git merge-base --is-ancestor`,
  `git ls-files --error-unmatch`, `git log`, plus a `.venv/bin/python` pass that split the file on `\n`
  (51 parts), computed per-line chars/bytes/offsets/leading/trailing spaces, the non-ASCII census, the
  window/whole-file arithmetic, the 13-path tracked/exists check, the criterion-1 command comparison
  and the extraction/re-comparison of every fenced block in `plans/work-p5-c1*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live
  L1–L26 (1,487 bytes); it was not retyped.
- No `gen_parity_goldens.py`, `pytest`, build, benchmark or gate command was executed; nothing was
  executed on the host quoted inside L4.

Only `plans/work-p5-c1-l1-26-ds-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l1-26-ds-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:21Z; sizes, hashes, offsets and Git states are capture-time.*
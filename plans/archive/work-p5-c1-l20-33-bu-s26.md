# WORK — L20–33 verbatim of c1-goldens-check.txt (s26-BU)

**Task:** quote lines 20–33 verbatim of `phase5-results/c1-goldens-check.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:33:20Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **3,003 B** |
| Lines | **51 lines** (`wc -l` = 51 = `splitlines()`; newline-terminated) — L20–33 is a 14-line interior slice |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git blob / commit / mtime / mode | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / 2026-12-17T03:27:59Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 17 non-ASCII bytes in the file; in this slice: U+2014 em dash (L27) and U+2192 right arrow (L33) |
| Copies | 4 byte-identical copies: the live file plus three snapshot copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L20–33 — verbatim (line number + `|` prefix added only for display)

```
20|                  tests/_parity_native.py
21|                  tests/test_codec_determinism.py
22|                  tests/test_loader_pipeline_parity.py
23|                  tests/test_native_python_byte_parity.py
24|                  tests/test_parity_native_locator.py
25|                This evidence describes exactly that dirty state; it is not a
26|                clean-HEAD claim.
27|Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python
28|Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2
29|                (Rust toolchain not used by this command; the crate side of the
30|                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)
31|Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check
32|Working dir   : /home/node/work/memdio
33|Exit code     : 0  →  PASS
```

L20–33 content bytes (UTF-8, excluding LF) sum to **798 B**. Whitespace and non-ASCII details that
are easy to lose and were preserved: **L20–L24 use an 18-space indent** (continuation list of test
file paths); **L25–L26 and L29–L30 use a 16-space indent** (wrapped prose); L27, L28, L31, L32 and
L33 are at column 0. L27 carries one U+2014 em dash (`Python 3.11.2 — /home/node/...`); L33 carries
one U+2192 right arrow (`0  →  PASS`). No line in this slice has trailing whitespace.

The slice continues the evidence header: L20–L24 the tail of a list of parity test files
(`tests/_parity_native.py`, `tests/test_codec_determinism.py`,
`tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`,
`tests/test_parity_native_locator.py`); L25–L26 the note that this evidence describes the dirty
state and is not a clean-HEAD claim; L27–L28 the interpreter (`Python 3.11.2 —
/home/node/work/memdio/.venv/bin/python`) and tool versions (`uv 0.13.5`, `python 3.11.2`);
L29–L30 the note that the Rust toolchain was not used by this command (crate side pinned to 1.79.0
by `memdio-rs/rust-toolchain.toml`); L31 the exact command `uv run python
memdio-rs/tests/gen_parity_goldens.py --check`; L32 the working directory; L33 `Exit code : 0 → PASS`.

## Byte-exact verification

A programmatic diff of the 14 quoted lines against the source `splitlines()` confirms **L20–L33 are
byte-exact**, including the 18-space list indent (L20–L24), the 16-space wrapped-prose indents
(L25/L26/L29/L30), the column-0 field lines (L27/L28/L31/L32/L33), the U+2014 em dash (L27), the
U+2192 arrow (L33), and the full command line (L31). Line count confirmed two ways: `wc -l` = 51 and
`splitlines()` = 51. L20–33 content = 798 B.

## Consistency with existing reports

- Identity (3,003 B / 51 lines / SHA `68f5344e…5b739` / MD5 `2bedd3d2…dc42` / blob `4dea9ae1` /
  `dfdef82` / mtime 03:27:59Z) matches `review-work-p5-c1-latest-facts-s26.md:7`,
  `work-p5-c1-approval-status-check-s26.md:11`, `work-p5-c1-approval-status-s26.md:62`,
  `work-p5-c1-evidence-check-az-s26.md:65`, `work-p5-c1-evidence-facts-ar-s26.md:105`,
  `work-p5-c1-header-check-an-s26.md:61`, `work-p5-c1-l1-19-bt-s26.md:41,129`,
  `work-p5-c1-l34-51-bj-s26.md:99`, `work-p5-c1-l34-51-bn-s26.md:98`, and the adjacent same-range
  reports `work-p5-c1-l20-33-bi-s26.md` / `-bl-s26.md`.
- Quoted content matches prior line-level quotes in the companion L20–33 reports
  `work-p5-c1-l20-33-bi-s26.md` and `work-p5-c1-l20-33-bl-s26.md`, and the whole-file/adjacent reports
  (`work-p5-c1-l1-19-bt-s26.md`, `work-p5-c1-l34-51-bj-s26.md`). No conflicting quote found.
- Context note: `work-p5-c1-approval-status-s26.md:62` labels this file **HISTORICAL** — the 03:23Z
  dirty-worktree run, superseded by later C1 evidence (`c1-goldens-check-final-s24.txt`). This report
  merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L20–33 of `phase5-results/c1-goldens-check.txt` are quoted verbatim above and verified byte-exact.
Source file: 51 lines / 3,003 B / SHA-256 `68f5344e…5b739` (MD5 `2bedd3d2…dc42`) / blob
`4dea9ae1…32fb`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:27:59Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l20-33-bu-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

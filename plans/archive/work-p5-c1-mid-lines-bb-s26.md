# WORK — L20–33 verbatim + sha/size/lines of c1-goldens-check.txt (s26-BB)

**Task:** quote lines 20–33 verbatim of `phase5-results/c1-goldens-check.txt`, with SHA-256, size and line count.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:28:22Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **3,003 B** |
| Lines | **51 lines** (`wc -l` = 51 = `splitlines()`; newline-terminated) |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git blob / commit / mtime / mode | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / 2026-12-17T03:27:59Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 17 non-ASCII bytes (U+2014 em dash on L27, U+2192 right arrow on L33) |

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

Byte counts (UTF-8, excluding LF): L20 41, L21 49, L22 54, L23 57, L24 53, L25 77, L26 33, L27 73
(3-byte em dash), L28 67, L29 79, L30 74, L31 75, L32 38, L33 28 (3-byte arrow) — **sum 798 B** for
L20–33. Leading indentation is preserved exactly: L20–L24 have 18 leading spaces (a filename list),
L25–L26 and L29–L30 have 16 leading spaces (continuation text), L27–L28 and L31–L33 have none.

The block is the middle of the evidence file: L20–L24 list five `tests/*.py` files, L25–L26 state the
evidence describes a dirty-worktree state (not a clean-HEAD claim), L27–L30 record interpreter and
tool versions (Python 3.11.2; uv 0.13.5; Rust toolchain 1.79.0 by `memdio-rs/rust-toolchain.toml`,
not used by this command), L31 is the exact criterion-1 command
`uv run python memdio-rs/tests/gen_parity_goldens.py --check`, L32 the working dir, and L33 the exit
line `Exit code     : 0  →  PASS`.

## Byte-exact verification

A programmatic diff of the 14 quoted lines against the source `splitlines()` confirms **L20–L33 are
byte-exact**, including the 18- and 16-space indentation, the U+2014 em dash on L27, the U+2192
arrow on L33 with its exact spacing (`0  →  PASS`: 2 spaces before and after the arrow), and the
column alignment (`Interpreter   :`, `Tool versions :`, `Exact command :`, `Working dir   :`,
`Exit code     :`). Line count confirmed two ways: `wc -l` = 51 and `splitlines()` = 51.

## Consistency with existing reports

- Identity (3,003 B / 51 lines / SHA `68f5344e…c5b739` / blob `4dea9ae` / `dfdef82` / mtime 03:27:59Z)
  matches `work-p5-c1-approval-status-check-s26.md:11`, `work-p5-c1-approval-status-s26.md:62`,
  `work-p5-c1-evidence-check-az-s26.md:65`, `work-p5-c1-evidence-facts-ar-s26.md:105`,
  `work-p5-c1-header-check-an-s26.md:61`, `work-p5-c1-latest-facts-check-s26.md:13`,
  `work-p5-c1-latest-facts-s26.md:34,69`, and `work-p5-c1-manifest-diff-ab-s26.md:22,28,30,38`.
- Quoted content matches prior line-level quotes: L31 `Exact command : uv run python
  memdio-rs/tests/gen_parity_goldens.py --check` (`work-p5-c1-evidence-check-az-s26.md:29`); L33
  `Exit code     : 0  →  PASS` with the U+2192 arrow (`work-p5-c1-evidence-exit-lines-ao-s26.md:17`,
  `work-p5-c1-evidence-facts-ap-s26.md:14,24,30`, `work-p5-c1-evidence-facts-ar-s26.md:20`, and the
  spacing-normalisation note at `work-p5-c1-evidence-exit-lines-ao-s26.md:88`). No conflicting
  quote found.
- Context note: this evidence file is labeled **HISTORICAL** and superseded by a later
  current-HEAD rerun (`work-p5-c1-approval-status-s26.md:62`, citing
  `review-p5-c1-c2-rerun-fix2-s24.md:45`); the L33 exit line is also corroborated by machine marker
  L38 `EXIT=0` (`work-p5-c1-evidence-facts-ap-s26.md:14`). This report merely quotes lines; it makes
  no criterion-status claim.

No discrepancy found.

## Verdict

L20–33 of `phase5-results/c1-goldens-check.txt` are quoted verbatim above and verified byte-exact.
Source file: 51 lines / 3,003 B / SHA-256 `68f5344e…c5b739` (MD5 `2bedd3d2…64dc42`) / blob
`4dea9ae1…63f2fb`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:27:59Z. This was a read-only
quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-mid-lines-bb-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

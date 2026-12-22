# WORK — L26–51 verbatim of c1-goldens-check.txt (s26-EG)

**Task:** quote lines 26–51 verbatim of `phase5-results/c1-goldens-check.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the `uv`/`--check` command and output quoted below are evidence text, not checks
executed here).

**Capture:** 2026-12-17T21:41:19Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cn/-co/-cp/-ct/-cu/-cv/-cw/-cz/-db/-de/-dh/-di/-dk/-dp/-ds/-dt`; the live source file is unchanged.

## Source identity (live, named/canonical file)

There are three C1-goldens evidence files with similar names; the task names `c1-goldens-check.txt`,
which is the file quoted here (the 3,003 B canonical file named by `INDEX.md:11`). The other two are
documented below to prevent misattribution.

| Property | Value (named file `c1-goldens-check.txt`) |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **3,003 B** |
| Lines | **51 lines** (`wc -l` = 51 = `splitlines()` = newline count; newline-terminated) — L26–51 is the final 26 lines (tail), ending at the last line |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git blob / commit / mtime / mode | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / 2026-12-17T03:27:59Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 6 non-ASCII characters across the whole file = 17 bytes (em dashes U+2014 on L2/L8/L27, an en dash U+2013 on L5, a middle dot U+00B7 on L6, a rightwards arrow U+2192 on L33); in this slice the non-ASCII characters are the em dash on L27 and the rightwards arrow on L33 (6 bytes) |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies |

Filename variants (all tracked, clean, unchanged since `dfdef82`; **none quoted here**):
`c1-goldens-check-final-s24.txt` = 5,093 B / 80 lines / sha `0b8f76d477c18c27…` / blob `2232c07`;
`c1-goldens-check-s24.txt` = 1,264 B / 22 lines / sha `17d6f8244275c4c8…` / blob `1d18d9d`.
The named file is labeled HISTORICAL by `review-p5-c1-c2-rerun-fix2-s24.md:45` and is the 03:23Z
dirty-worktree run, but it is the file the INDEX row names and the one this task asks for; quoted as
recorded evidence only.

## L26–51 — verbatim (line number + `|` prefix added only for display)

```
26|                clean-HEAD claim.
27|Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python
28|Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2
29|                (Rust toolchain not used by this command; the crate side of the
30|                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)
31|Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check
32|Working dir   : /home/node/work/memdio
33|Exit code     : 0  →  PASS
34|================================================================================
35|COMMAND OUTPUT
36|--------------------------------------------------------------------------------
37|--check OK: no drift
38|EXIT=0
39|--------------------------------------------------------------------------------
40|GOLDEN FILES COMPARED BY --check
41|  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata
42|                                             fields are excluded from the stable
43|                                             comparison, see stable_document())
44|  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)
45|  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)
46|--------------------------------------------------------------------------------
47|NOTES
48|  - Re-run in this session against the current source state; previous file
49|    (2026-12-16T18:47Z) is superseded by this one.
50|  - No repository source was edited to produce this evidence.
51|================================================================================
```

L26–51 content bytes (UTF-8, excluding LF) sum to **1,523 B**. L34 and L51 are 80-character `=`
separators; L39/L46 are 80-character `-` separators; L48/L50 have 2 leading spaces, L49 has 4; all
other lines are at column 0. The `|` prefixes are display-only additions. The em dash on L27
(`Interpreter   : Python 3.11.2 — …`) and the rightwards arrow on L33 (`Exit code     : 0  →  PASS`)
are preserved byte-exact.

The slice is the closing half of the C1 goldens-check evidence: L26 completes the dirty-worktree note
carried over from L25 ("it is not a clean-HEAD claim."); L27–L28 give the interpreter (Python 3.11.2,
`/home/node/work/memdio/.venv/bin/python`) and tool versions (uv 0.13.5, python 3.11.2); L29–L30 note
that the Rust toolchain is not used by this command and the crate side is pinned to 1.79.0 by
`memdio-rs/rust-toolchain.toml`; L31 the exact command `uv run python memdio-rs/tests/gen_parity_goldens.py
--check`; L32 the working directory; L33 `Exit code     : 0  →  PASS`; L34 the 80-char `=` banner;
L35 `COMMAND OUTPUT`; L36 a `-` separator; L37 `--check OK: no drift`; L38 `EXIT=0`; L39 a `-`
separator; L40 the `GOLDEN FILES COMPARED BY --check` heading; L41–L45 the three golden files compared
(`codec_vectors.json`, `signals.bin`, `parity_goldens.rs`, with the metadata-exclusion note); L46 a `-`
separator; L47 `NOTES`; L48–L50 notes (re-run against current source state, superseding the previous
2026-12-16T18:47Z file; no repository source edited); L51 the closing `=` banner. L1–L25 are outside
this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 26 quoted lines against the source `splitlines()` confirms **L26–L51 are
byte-exact**, including the em dash (L27), the rightwards arrow (L33), the exit-code and PASS lines,
the 80-char `=`/`-` separators (L34/L39/L46/L51), the golden-file paths and sha256 pins (L40–L45),
and the indentation of the notes (L48–L50). Line count confirmed three ways for the whole file:
`wc -l` = 51, newline count = 51 and `splitlines()` = 51 (newline-terminated). Slice content =
1,523 B (6 non-ASCII bytes: em dash L27 + rightwards arrow L33). All four copies are
byte-identical (whole file).

## Consistency with existing reports

- Identity (3,003 B / 51 lines / SHA `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` / MD5 `2bedd3d2faa8044b05efbe4ddd64dc42` / blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` /
  mtime 03:27:59Z) matches `review-work-p5-c1-latest-facts-s26.md:7`,
  `review-work-p5-index-c1-row-s26.md:9/15`, `work-p5-c1-approval-facts-bp-s26.md:10`,
  `work-p5-c1-approval-status-check-s26.md:11`, `work-p5-c1-approval-status-s26.md:62/189`,
  `work-p5-c1-evidence-check-az-s26.md:65`,
  `work-p5-c1-evidence-exit-lines-ao-s26.md:73`, `work-p5-c1-evidence-facts-ap-s26.md:98`, and the
  earlier exact-range reports `work-p5-c1-l26-51-cn/co/cp/ct/cu/cv/cw/cz/db/de/dh/di/dk/dp/ds-s26.md`;
  the three filename variants are also recorded in `work-p5-c1-l1-26-db-s26.md`.
- Quoted content matches prior line-level quotes of this tail (versions, exact command, exit 0,
  golden-file checks with sha256 pins, NOTES) in those companions. No conflicting quote found.
- Context note: this named file is the HISTORICAL 03:23Z dirty-worktree C1 goldens run; this report
  merely quotes L26–51 and makes no criterion-status claim.

No discrepancy found.

## Verdict

L26–51 of `phase5-results/c1-goldens-check.txt` are quoted verbatim above and verified byte-exact
(1,523 B tail slice ending at the last line; whole file 3,003 B / 51 lines). Source file: 51 lines /
3,003 B / SHA-256 `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` (MD5 `2bedd3d2faa8044b05efbe4ddd64dc42`) / blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb`, tracked-clean at `dfdef82`, mtime
2026-12-17T03:27:59Z. This was a read-only quote and identity check — no test, build, benchmark,
network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l26-51-eg-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

# WORK — L26–51 verbatim of c1-goldens-check.txt (s26-CP)

**Task:** quote lines 26–51 verbatim of `phase5-results/c1-goldens-check.txt` (the original, INDEX-cited 3,003 B file — not the `-final-s24` or `-s24` variants).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the `--check` command quoted below is evidence text, not a check executed here).

**Capture:** 2026-12-17T20:02:14Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks `-cn`
and `-co`; the source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **3,003 B** |
| Lines | **51 lines** (`wc -l` = 51 = `splitlines()`; newline-terminated) — L26–51 is the final 26 lines (tail), ending at the last line |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git blob / commit / mtime / mode | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / 2026-12-17T03:27:59Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 17 non-ASCII bytes across the whole file, of which **2 are in this slice** — an em dash (U+2014) on L27 and a rightwards arrow (U+2192) on L33 |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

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

L26–51 content bytes (UTF-8, excluding LF) sum to **1,523 B**. L26, L29 and L30 are continuation lines
with 16 leading spaces; L42/L43 have 45 leading spaces (aligned continuation); L48 has 2 and L49 has
4 spaces; all other lines are at column 0. The `|` prefixes are display-only additions.

L27 carries an em dash (U+2014) and L33 a rightwards arrow (U+2192) (`Exit code : 0  →  PASS`) —
both preserved byte-exact.

The slice is the closing header/tooling block and full output of the C1 golden-vectors check: L26 a
continuation of the clean-HEAD claim (from L25 above); L27–L28 interpreter and tool versions; L29–L30
the note that the Rust toolchain (crate pinned to 1.79.0) is not used by this command; L31 the exact
command `uv run python memdio-rs/tests/gen_parity_goldens.py --check`; L32 the working directory; L33
`Exit code : 0  →  PASS`; L34–L36 banners; L37 `--check OK: no drift`; L38 `EXIT=0`; L40–L45 the three
golden files compared by `--check` (codec_vectors.json with a 45-space aligned note about
host-metadata exclusion via `stable_document()`, signals.bin, and parity_goldens.rs); L47–L50 NOTES
(re-run in session, previous file 2026-12-16T18:47Z superseded, no source edited); L51 the closing
`=` banner. L1–L25 (the earlier header/intro) are outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 26 quoted lines against the source `splitlines()` confirms **L26–L51 are
byte-exact**, including the continuation indents (16/45/4/2 spaces), the em dash on L27, the arrow on
L33, the exact command and version strings, the `stable_document()` note and the `=` banner. Line count
confirmed two ways: `wc -l` = 51 and `splitlines()` = 51 (newline-terminated, L51 is the last). Slice
content = 1,523 B. All four copies are byte-identical.

## Consistency with existing reports

- Identity (3,003 B / 51 lines / SHA `68f5344e…5b739` / MD5 `2bedd3d2…d6cd` / blob `4dea9ae` /
  `dfdef82` / mtime 03:27:59Z) matches `review-work-p5-c1-latest-facts-s26.md:7`,
  `review-work-p5-index-c1-row-s26.md:9`, `work-p5-c1-approval-facts-bp-s26.md:10`,
  `work-p5-c1-approval-status-check-s26.md:11`, `work-p5-c1-approval-status-s26.md:62`,
  `work-p5-c1-evidence-check-az-s26.md:65`, `work-p5-c1-evidence-exit-lines-ao-s26.md:73`,
  `work-p5-c1-evidence-facts-ar-s26.md:105` and the earlier exact-range reports `l26-51-cn/co-s26.md`
  and the `l1-26-cp-s26.md` companion. Note this 3,003 B file is distinct from
  `c1-goldens-check-final-s24.txt` (5,093 B / 80 lines) and `c1-goldens-check-s24.txt` (1,264 B / 22 lines).
- Quoted content matches prior line-level quotes: the exit line (L33), `--check OK: no drift` (L37),
  `EXIT=0` (L38) and the golden-files list (L40–L45) are quoted/cited in
  `work-p5-c1-evidence-exit-lines-ao-s26.md`, `work-p5-c1-evidence-facts-ap-s26.md:98` and
  `work-p5-c1-evidence-facts-ar-s26.md`. No conflicting quote found.
- Context note: C1 is the golden-vectors stability evidence (`gen_parity_goldens.py --check`, exit 0,
  no drift at HEAD `64fae9b`); this slice is its tooling/output tail. This report merely quotes lines;
  it makes no criterion-status claim.

No discrepancy found.

## Verdict

L26–51 of `phase5-results/c1-goldens-check.txt` are quoted verbatim above and verified byte-exact.
Source file: 51 lines / 3,003 B / SHA-256 `68f5344e…5b739` (MD5 `2bedd3d2…d6cd`) / blob
`4dea9ae…2fb`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:27:59Z. This was a read-only quote and
identity check — no test, build, benchmark, network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l26-51-cp-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

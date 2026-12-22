# WORK — L1–26 verbatim of c1-goldens-check.txt (s26-DB)

**Task:** quote lines 1–26 verbatim of `phase5-results/c1-goldens-check.txt` (the live, named file).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the command/run details alluded to in the header are evidence text, not checks run
here).

**Capture:** 2026-12-17T20:40:07Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cp/-ct/-cu/-cv/-cw/-cz`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **3,003 B** |
| Lines | **51 lines** (`wc -l` = 51 = `splitlines()`; newline-terminated) — L1–26 is a header slice at the file start |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git blob / commit / mtime / mode | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / 2026-12-17T03:27:59Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 17 non-ASCII bytes in the whole file, of which 11 are in this slice — em dash (U+2014), en dash (U+2013) and middle dot (U+00B7), all preserved byte-exact |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

### Filename-variant note (prevent misattribution)

Three distinct C1 goldens files exist in `phase5-results/`; they are **not** interchangeable. This task
names `c1-goldens-check.txt`, which is the file quoted above and below:

| Variant | Size / lines | SHA-256 (prefix) | Blob (prefix) |
|---|---|---|---|
| `c1-goldens-check.txt` (**this task, live/named**) | 3,003 B / 51 | `68f5344e…5b739` | `4dea9ae` |
| `c1-goldens-check-final-s24.txt` | 5,093 B / 80 | `0b8f76d4…a6aea` | `2232c07` |
| `c1-goldens-check-s24.txt` | 1,264 B / 22 | `17d6f824…4ecbe` | `1d18d9d` |

The L1–26 slice quoted here belongs to the 3,003 B live file only. Context: this live file is labeled
**HISTORICAL** / superseded by the `-final-s24` evidence (`review-p5-c1-c2-rerun-fix2-s24.md:45`,
`work-p5-c1-approval-status-s26.md:62`), yet it is still the file named by `INDEX.md:11`
(`review-work-p5-index-c1-row-s26.md:8–9`). This report merely quotes lines; it makes no
completeness or criterion-status claim.

## L1–26 — verbatim (line number + `|` prefix added only for display)

```
1|================================================================================
2|CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
3|Evidence file : phase5-results/c1-goldens-check.txt
4|Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
6|Repository    : /home/node/work/memdio · branch phase5-parity
7|                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)
8|Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed
9|                63 entries just before the run and 72 while composing this file
10|                (the difference is evidence files created this session). Of
11|                those entries, 13 are modified tracked files:
12|                  .github/workflows/parity.yml
13|                  memdio-rs/src/dsp.rs
14|                  memdio-rs/src/lib.rs
15|                  memdio-rs/tests/byte_parity.rs
16|                  memdio-rs/tests/gen_parity_goldens.py
17|                  plans/phase5-test-mapping.md
18|                  scripts/phase5_verify.sh
19|                  status.md
20|                  tests/_parity_native.py
21|                  tests/test_codec_determinism.py
22|                  tests/test_loader_pipeline_parity.py
23|                  tests/test_native_python_byte_parity.py
24|                  tests/test_parity_native_locator.py
25|                This evidence describes exactly that dirty state; it is not a
26|                clean-HEAD claim.
```

L1–26 content bytes (UTF-8, excluding LF) sum to **1,462 B**. There are no empty lines in the slice.
L1 is an 80-character `=` separator line. L1–L6, L8 are at column 0; L7, L9–L11, L25–L26 have 16
leading spaces; L12–L24 have 18 leading spaces. The `|` prefixes are display-only additions.

Non-ASCII characters in this slice (4 characters / 11 bytes): an em dash (U+2014) on L2 (title) and
L8; an en dash (U+2013) on L5 (UTC run-window separator); a middle dot (U+00B7) on L6 (repo/branch
separator). All are preserved byte-exact. L7 records HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
(full SHA, 16-space indent). The slice is the hand-written provenance header of the C1 golden-vector
record: separator/title/criterion label (L1–L2), the evidence-file path, host OS, UTC start/end window
and repository/branch (L3–L6), the run-time HEAD and dirty-worktree disclosure — 63 entries before the
run and 72 while composing, of which 13 are modified tracked files, listed at L12–L24 — and the
closing note at L25–L26 that the evidence describes exactly that dirty state and is not a clean-HEAD
claim. L27–L51 (the rest of the record) are outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 26 quoted lines against the source `splitlines()` confirms **L1–L26 are
byte-exact**, including the 80-char separator (L1), the em/en dashes and middle dot (L2/L5/L6/L8),
the full 40-hex HEAD (L7), the exact host string (L4) and UTC window (L5), the 16- and 18-space
indents (L7/L9–L11/L12–L24/L25–L26), and the full SHA list of modified files (L12–L24). Line count
confirmed two ways for the whole file: `wc -l` = 51 and `splitlines()` = 51 (newline-terminated).
Slice content = 1,462 B. All four copies are byte-identical (whole file).

## Consistency with existing reports

- Identity (3,003 B / 51 lines / SHA `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` / MD5 `2bedd3d2faa8044b05efbe4ddd64dc42` / blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / mtime 03:27:59Z)
  matches `review-work-p5-index-c1-row-s26.md:9`,
  `work-p5-c1-approval-facts-bp-s26.md:10`, `work-p5-c1-approval-status-check-s26.md:11,62`,
  `work-p5-c1-evidence-check-az-s26.md:65`, `work-p5-c1-evidence-exit-lines-ao-s26.md:73`,
  `review-work-p5-c1-latest-facts-s26.md:7`, `review-work-p5-c1-check-facts-s26.md:14`, and the earlier
  exact-range reports `work-p5-c1-l1-26-cp/ct/cu/cv/cw/cz-s26.md` plus the `l1-25` companions.
- Variant sizes/hashes also match `review-work-p5-c1-latest-facts-s26.md:7` (final-s24 5,093 B /
  `0b8f76d4…`, s24 1,264 B / `17d6f824…`) and `c123-recheck-s26.md:12` (final-s24 5,093 B).
- Quoted content matches prior line-level quotes of this header (separator, criterion-1 title,
  evidence-file path, host OS, UTC window, dirty-worktree disclosure and file list) in the exact-range
  companions. No conflicting quote found.
- No discrepancy found.

## Verdict

L1–26 of `phase5-results/c1-goldens-check.txt` are quoted verbatim above and verified byte-exact
(1,462 B header slice; whole file 3,003 B / 51 lines). Source file: 51 lines / 3,003 B / SHA-256
`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` (MD5 `2bedd3d2faa8044b05efbe4ddd64dc42`) / blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:27:59Z.
This was a read-only quote and identity check — no test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l1-26-db-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

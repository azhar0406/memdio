# WORK — L34–51 verbatim + sha/size/lines of c1-goldens-check.txt (s26-BD)

**Task:** quote lines 34–51 verbatim of `phase5-results/c1-goldens-check.txt`, with SHA-256, size and line count.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:33:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **3,003 B** |
| Lines | **51 lines** (`wc -l` = 51 = `splitlines()`; newline-terminated) — L34–51 is the tail |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git blob / commit / mtime / mode | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / 2026-12-17T03:27:59Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; L34–51 are pure ASCII (the 17 non-ASCII bytes of the file are in L20–33) |

## L34–51 — verbatim (line number + `|` prefix added only for display)

```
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

Byte counts (UTF-8, excluding LF): L34 80, L35 14, L36 80, L37 20, L38 6, L39 80, L40 32, L41 78
(2-space indent), L42 80 (45-space indent), L43 79 (45-space indent), L44 79 (2-space), L45 78
(2-space), L46 80, L47 5, L48 74 (2-space), L49 50 (4-space), L50 61 (2-space), L51 80 —
**sum 1,056 B** for L34–51.

The block is the raw-output tail of the evidence file: L34–L36 a `====`/`----` banner around
`COMMAND OUTPUT`, L37 `--check OK: no drift`, L38 the machine marker `EXIT=0`, L39–L46 a
`GOLDEN FILES COMPARED BY --check` section listing three golden files
(`codec_vectors.json`, `signals.bin`, `parity_goldens.rs`) with the host-metadata exclusion note
continued at 45-space indent on L42–L43, L47–L50 a `NOTES` section (re-run against current source;
prior 2026-12-16T18:47Z file superseded; no repository source edited), and L51 the closing `====`
banner.

## Byte-exact verification

A programmatic diff of the 18 quoted lines against the source `splitlines()` confirms **L34–L51 are
byte-exact**, including the 80-char `=` and `-` rules (L34/L36/L39/L46/L51), the 2-space indent on
L41/L44/L45/L48/L50, the 4-space continuation on L49, and the 45-space continuation on L42–L43.
Line count confirmed two ways: `wc -l` = 51 and `splitlines()` = 51. L34–51 are ASCII only.

## Consistency with existing reports

- Identity (3,003 B / 51 lines / SHA `68f5344e…c5b739` / blob `4dea9ae` / `dfdef82` / mtime
  03:27:59Z) matches `work-p5-c1-approval-status-check-s26.md:11`,
  `work-p5-c1-approval-status-s26.md:62`, `work-p5-c1-evidence-check-az-s26.md:65`,
  `work-p5-c1-evidence-facts-ar-s26.md:105`, `work-p5-c1-header-check-an-s26.md:61`,
  `work-p5-c1-latest-facts-check-s26.md:13`, `work-p5-c1-latest-facts-s26.md:34,69`,
  `work-p5-c1-manifest-diff-ab-s26.md:22,28,30,38`, and the companion mid-lines report
  `work-p5-c1-mid-lines-bb-s26.md` (same file, L20–33).
- Quoted content matches prior line-level quotes: L37 `--check OK: no drift` and L38 `EXIT=0`
  (`review-p5-gap-table-fix-s24.md:11`, `review-p5-c1-c2-rerun-fix2-s24.md:20,42`,
  `review-p5-c1-c2-rerun-s23.md:13`), plus L33 exit line corroborated by L38 `EXIT=0`
  (`work-p5-c1-evidence-facts-ap-s26.md:14`). No conflicting quote found.
- Context note: this evidence file is labeled **HISTORICAL** and superseded by a later current-HEAD
  rerun (`work-p5-c1-approval-status-s26.md:62`, citing `review-p5-c1-c2-rerun-fix2-s24.md:45`);
  the L48–L49 note itself records superseding a prior 2026-12-16T18:47Z file. This report merely
  quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L34–51 of `phase5-results/c1-goldens-check.txt` are quoted verbatim above and verified byte-exact.
Source file: 51 lines / 3,003 B / SHA-256 `68f5344e…c5b739` (MD5 `2bedd3d2…64dc42`) / blob
`4dea9ae1…63f2fb`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:27:59Z. This was a read-only
quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l34-51-bd-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

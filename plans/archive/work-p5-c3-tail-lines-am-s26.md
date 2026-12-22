# WORK — Last 5 lines verbatim of plain and -s24 C3 byte-parity variants (s26-AM)

**Task:** record the last 5 lines verbatim of `phase5-results/c3-native-python-byte-parity.txt`
(plain) and `phase5-results/c3-native-python-byte-parity-s24.txt` (-s24).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:45:48Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identities (live)

| Property | Plain variant | -s24 variant |
|---|---|---|
| File | `phase5-results/c3-native-python-byte-parity.txt` | `phase5-results/c3-native-python-byte-parity-s24.txt` |
| Exists / tracked / clean | yes / yes / empty status | yes / yes / empty status |
| Size | **4,562 B** | **2,919 B** |
| Lines (`wc -l` = `splitlines()`) | **71** (newline-terminated) | **30** (newline-terminated) |
| SHA-256 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T03:46:03Z / `25637f058c167ac5e91f3a6d60708f097c2ebfb0` / `0o644` | `dfdef82` / 2026-12-17T06:52:39Z / `4e11a73a13629324abc7808c7a0f5f1c92a922a3` / `0o644` |
| Byte format | LF-only, 0 tabs, 0 non-ASCII | LF-only, 0 tabs, 0 non-ASCII |

Both identities match the final-s24 manifest entries (verified in `work-p5-c3-manifest-entries-ag-s26.md`).
Both are pure ASCII, so every quoted byte count equals its character count.

## Plain variant — last 5 lines (L67–L71), verbatim

Line number + `|` prefix added only for display.

```
67|during the window; the tracked-source blob set above is unchanged, only
68|evidence files and the listed docs file moved. 11 passed, 0 failed => PASS.
69|Pairing note (review): the independent criterion-8 red leg lives in
70|c8-red-leg-scratch-venv.txt; this file is the positive (extension-present)
71|half of criterion 3.
```

Byte counts (content, excl. LF): L67 71 B, L68 75 B, L69 67 B, L70 74 B, L71 20 B — sum 307 B.
The tail closes the run summary (`11 passed, 0 failed => PASS`) and adds a review pairing note tying
this positive (extension-present) C3 artifact to the independent criterion-8 red leg in
`c8-red-leg-scratch-venv.txt`.

## `-s24` variant — last 5 lines (L26–L30), verbatim

```
26|================================================================================
27|EXIT CODE: 0
28|================================================================================
29|RESULT: PASS - 11 passed, 0 failed, 0 skipped, 0 errors. The "no skips" requirement holds.
30|================================================================================
```

Byte counts (content, excl. LF): L26 80 B, L27 12 B, L28 80 B, L29 90 B, L30 80 B — sum 342 B.
L26/L28/L30 are 80-`=` separator rules; the tail records `EXIT CODE: 0` and the
`RESULT: PASS - 11 passed, 0 failed, 0 skipped, 0 errors.` summary, explicitly noting the "no skips"
requirement holds (this is the interim s24 snapshot variant, 30 lines vs the plain variant's 71).

## Byte-exact verification

A programmatic diff of each quoted block against the source `splitlines()` confirms **all 10 quoted
lines are byte-exact**. Line counts confirmed two ways for each file: plain = 71 (`wc -l` =
`splitlines()`), `-s24` = 30 (`wc -l` = `splitlines()`); both newline-terminated, so the conventions
agree.

## Consistency with existing reports

- `work-p5-c3-evidence-copies-u-s26.md:61` records the `-s24` tail as `EXIT CODE: 0` and
  `RESULT: PASS - 11 passed, 0 failed, 0 skipped, 0 errors.` — exact match with L27/L29 here.
- Sizes/hashes/line counts corroborated by `work-p5-c3-distinct-variants-v-s26.md:14,15,22,23`,
  `work-p5-c3-manifest-diff-ab-s26.md`, `work-p5-c3-manifest-entries-ag-s26.md`,
  `work-p5-c3-approval-status-s26.md:64,65`, and `review-work-p5-c3-hash-s26.md:7`. No conflicting
  tail quote found.

No discrepancy found.

## Verdict

The last 5 lines of both C3 variants are quoted verbatim above and verified byte-exact: the plain
`c3-native-python-byte-parity.txt` (L67–L71, 307 B, 71 lines total) and
`c3-native-python-byte-parity-s24.txt` (L26–L30, 342 B, 30 lines total). Both tracked-clean at
`dfdef82` (plain `e4b223e6…5711`, `-s24` `30b24587…5da8`). This was a read-only quote and identity
check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-tail-lines-am-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md` (concurrent agent / pre-existing), neither made here.

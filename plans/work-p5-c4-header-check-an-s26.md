# WORK — First 5 lines verbatim + sha256/size of both C4 evidence files (s26-AN)

**Task:** quote the first 5 lines verbatim of both C4 evidence files and record each file's SHA-256
and size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:48:25Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identities (live)

| Property | USE_RUST0 | USE_RUST1 |
|---|---|---|
| File | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Exists / tracked / clean | yes / yes / empty status | yes / yes / empty status |
| **Size** | **2,818 B** | **2,817 B** |
| **SHA-256** | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| Lines (`wc -l` = `splitlines()`) | 34 | 34 |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T04:35:42Z / `46270b04…d98` / `0o644` | `dfdef82` / 2026-12-17T04:35:51Z / `0b56d602…717` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 18 non-ASCII bytes, newline-terminated | same |

`sha256sum` and Python `hashlib` agree for both files. Identities match the final-s24 manifest
entries verified in `work-p5-c4-manifest-diff-ad-s26.md` and `work-p5-c4-manifest-entries-v-s26.md`.

## USE_RUST0 — first 5 lines (verbatim)

Line number + `|` prefix added only for display.

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
```

Byte counts (content, excl. LF): L1 88 B, L2 81 B, L3 86 B, L4 81 B, L5 87 B — sum 423 B.

## USE_RUST1 — first 5 lines (verbatim)

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
```

Byte counts identical (L1 88 B, L2 81 B, L3 86 B, L4 81 B, L5 87 B — sum 423 B). The only
difference between the two header blocks is the `USE_RUST=0` vs `USE_RUST=1` value in L1 and the
filename in L2; L3–L5 are identical.

## Byte-exact verification and non-ASCII

A programmatic diff of each quoted block against the source `splitlines()` confirms **all 10 quoted
lines are byte-exact**. In both files the quoted block contains 3 em dashes (U+2014): two in L1
("criterion 4 — codec matrix … — LOCAL") and one in L4 ("passes." — Local-only), each 3 UTF-8
bytes, accounting for the block's non-ASCII bytes. L4's `#   signal…` has a 3-space indent after
`#`. Line counts confirmed two ways for each file: 34 (`wc -l` = `splitlines()`; newline-terminated).

## Consistency with existing reports

- L1 title for both legs is quoted identically in `work-p5-c4-evidence-header-s26.md:40,77,104`,
  `work-p5-c4-evidence-headers-y-s26.md:25,35`, `work-p5-c4-footer-identity-w-s26.md:31,55`,
  and `work-p5-c4-header-lines-s26.md:40,78` (and the `-fix-` variant). No conflicting header text.
- Size/hash/mtime identity corroborated by `work-p5-c4-evidence-facts-s26.md:16,17`,
  `review-work-p5-c4-files-s26.md:9`, `review-work-p5-c4-header-missing-s26.md:7`,
  `work-p5-c4-approval-status-check-s26.md:12,13` (both 34 lines), and
  `work-p5-c4-evidence-header-b-s26.md:19,20`.

No discrepancy found.

**Memory-tool note:** `memdio decode fe8b8f0b-…` (C15 header-check analog note) failed with a
`CRC mismatch` error this run; that note was not used as evidence. All facts come from live reads.

## Verdict

The first 5 lines of both C4 evidence files are quoted verbatim above and verified byte-exact.
`USE_RUST0`: 2,818 B / SHA-256 `8787971e…48b`; `USE_RUST1`: 2,817 B / SHA-256 `8d94c63b…246`;
both 34 lines, tracked-clean at `dfdef82`. This was a read-only quote and identity check — no test,
build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-header-check-an-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

# Review — P5 evidence tree census (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed at branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
Reviewed-plan SHA-256: `ff242a225a1bbba97c361117173b28740aaabf38612177758c097b798a3f3397`.
The live `phase5-results/` tree is clean. No test, build, benchmark, network call, or Git mutation was
run; this review file is the only file written.

The plan largely reproduces the stale `phase5-results/INDEX.md` rather than the live evidence files.
Its current-status rows, rerun recommendations, and counts therefore require substantial correction.

## Required changes

### RC-1 — Replace the false C5/C6/C7 “PENDING / no evidence” rows

Affected lines: 13–15, 39, 46, and 55.

All three criteria have tracked top-level evidence files:

- `phase5-results/c5-codec-determinism-s24.txt`: exact command, host/UTC/tool provenance, **4 passed**,
  exit 0, zero skips/failures.
- `phase5-results/c6-loader-pipeline-parity-s24.txt`: full provenance and output, **12 passed**, exit 0,
  zero skips/failures. A fresh s25 run also passed all 12 tests.
- `phase5-results/c7-optout-leg-s24.txt`: exact opt-out command, host/UTC/tool provenance, **16 passed**,
  exit 0.

Replace the three “PENDING / No evidence yet” rows and remove C5/C6/C7 from the pending-rerun tally and
blanket rerun recommendation. Presence does not by itself prove current-HEAD acceptance, so distinguish
artifact presence from any separately time-bound freshness concern instead of claiming the files do not
exist.

The C16 file is also present, although correctly **PENDING**. Replace its generic “rerun after source
fixes” rationale with the live blocker: the original is truncated and needs the authorized companion /
review and deviation dispositions. See `plans/work-p5-c16-preservation-check-s25.md:32-47,89-107`.

### RC-2 — Correct the C9 command, header, tracking, and rerun claims

Affected lines: 17, 37, 39, 45–46.

`phase5-results/c9-no-tolerance-grep.txt:1-13` already contains the exact inverted criterion-9 command,
the correct scoped file set, grep/bash versions, host OS, UTC timestamp, exit 0, and empty output. It is
tracked and clean, not untracked. The live gate was rerun during this review and exited **0**.

Remove “NOT ACCEPTANCE-GRADE,” “command wrong,” “no inverted `!`,” “wrong file set,” and the associated
rerun/header recommendations. The INDEX statements to that effect are stale and cannot be presented as
current facts.

### RC-3 — Correct the C10/C15 header and C15 set-equality claims

Affected lines: 18, 23, 38, and 45.

- C10 already records its exact command, grep/bash versions, host OS, UTC timestamp, exit 0, and output
  in `c10-no-pymc-grep.txt:1-9`.
- C15 already records both commands, Python/grep/bash versions, host OS, UTC timestamp, both-direction
  `missing=[]` / `extra=[]` output, `SET EQUALITY: PASS`, the forbidden-wording grep, and exit codes in
  `c15-parity-doc-set-equality.txt:1-41`.
- Both files are tracked and clean. C11 also already has the same basic evidence-header fields, so the
  `c11?` header recommendation is unnecessary.

Remove the incomplete-header/untracked claims and header recommendations. Criterion 15 requires set
equality, not a specific `comm` implementation; the existing explicit missing/extra sets satisfy that
requirement, so do not demand “both-direction comm output.”

### RC-4 — Replace the obsolete C12 BLOCKED status

Affected line: 20 and every summary/recommendation derived from it.

The canonical `phase5-results/c12-rust-verification-loop.txt` is the refreshed toolchain-fix evidence,
not the old blocked record. It lists installed clippy/machete/deny versions and exit **0** for fmt,
clippy, test, machete, and deny (`:39-83`), records 115 passing tests, and ends with
`C12-VERDICT=PASS` (`:99-107`). Replace “clippy/machete/deny BLOCKED” and “tools not installed” with the
canonical PASS status and its time/provenance bounds.

The six `c12-raw-*.txt` files still exist with the stated sizes and remain marked stale in INDEX; the
pre-toolchain canonical variant also exists and is non-final. Those narrow orphan/stale observations are
supported.

### RC-5 — Rebuild the counts and stop calling absent files “orphans”

Affected lines: 10, 29, 40, and 51–58.

The live tree has **45 top-level entries: 37 files and 8 directories**, not 16 top-level entries. Sixteen
is the number of criterion rows. Every criterion except C13 has at least one top-level `c<N>-*` artifact,
so 15 criterion rows have some artifact presence; this is not the same as 15 acceptance-grade PASSes.

`c2-byte_parity-macos.txt` and `c13-parity-ci-run.json` are absent. A missing/pending artifact is not an
“orphan present on this host.” Classify them as missing/pending and reserve orphan/stale for files that
actually exist. Recompute Present/Pending/Orphan/Stale totals after RC-1 through RC-4; the current
“Pending rerun: 5” and “Stale count claims identified: 6” totals are not valid live counts. State the
count definitions and commands used.

### RC-6 — Correct the C13 access command/recommendation

Affected lines: 21 and 47.

C13 is CI-only and has no local `c13-*` artifact, but `gh` is not mandatory. The live
`plans/work-p5-c13-ci-status-s25.md` documents successful read-only GitHub REST queries with `curl` and
saved JSON responses on a host without `gh`. Replace “needs `gh run view`” / “verify on a machine with
GitHub CLI” with “capture all run/job conclusions using `gh` or equivalent GitHub REST responses.” Keep
the CI-only criterion and green-run requirement distinct from the choice of client.

### RC-7 — Do not rewrite the historical gate review as though it were a current status file

Affected lines: 35 and 49.

The quotation from `plans/review-phase5-gate-fix4.md:27` is exact: that historical review did call the
then-current “all steps green” summary stale. Preserve that review as a time-bound record. If a current
green summary needs correction, identify the current summary/index to update rather than recommending
that the historical review itself be rewritten.

## Claims independently confirmed

The C1, Ubuntu-only C2, C3, local-Debian C4, C8, and C14 artifact/header descriptions are consistent
with their live files. C14 contains four fixtures with seven checks each and overall PASS. The six raw
C12 filenames and `c12-raw-test.txt` size of 25,155 bytes match. The pre-toolchain variant and the cited
snapshot example exist. C16 remains pending, and C13 remains without a local artifact. These supported
observations do not cure the stale rows and invalid counts above.

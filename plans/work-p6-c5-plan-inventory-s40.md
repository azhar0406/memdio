# WORK — P6-C5 top-level plan inventory (s40) — precondition 3

- Captured: 2026-12-20T10:14:19Z (UTC). HEAD `6942817a9326aef21821532e5dcf4c9c1c8c9f4c`, branch `phase6-archive`.
- Source docs read: work-phase6-c5-contingency-audit-fix2-s24.md §3/§6; phase6-c5-execution-checklist-fix3-s24.md §2; phase6-execution-plan.md §1a/§1e/§2/§4 (C5); phase6-c5-checklist-status-fix-s27.md; frozen manifest table in plans/phase6-c5-prep-s23.md.
- Scope: every regular FILE directly under `plans/` (top level only; subdirectories such as `plans/archive/`, `plans/phase6-c4-validator/` are out of scope for rows; they are noted under subdirs). Frozen rows whose current path no longer exists at top level are reported as missing rows.

## Commands (all read-only)

```
find plans -maxdepth 1 -type f                          # top-level enumeration
git ls-files --error-unmatch -- <quoted-path>            # per-path tracking state (exit+output recorded)
sha256sum <path> ; grep -c "^" <path>                    # hash + line count per path
git rev-parse HEAD ; git rev-parse --abbrev-ref HEAD
git status --short ; git diff --check
awk -F'\t' 'NR==1{if(NF!=11) exit 1} NR>1 && NF!=11 {print "bad line", NR; exit 1}' \
    plans/c5-top-level-plan-inventory-s40.tsv            # TSV parse/validation
```

Path quoting: column 1 stores the POSIX shell-quoted portable form (`shlex`/`shlex`-style single quotes); no field contains a tab or newline, so `awk -F tab` parses every record (both filenames containing literal spaces round-trip: verify with the command below).

## Counts

| metric | value |
|---|---:|
| top-level files enumerated | 3055 |
| role MOVE_SRC | 160 |
| role RESERVED | 2 |
| role LIVE_PROTECTED | 6 |
| role EXTRA_UNCLASSIFIED | 2887 |
| role partition sum | 3055 (equals data-row count: PASS) |
| disposition class ARCHIVE | 160 |
| disposition class RESERVED | 2 |
| disposition class KEEP_LIVE | 9 |
| disposition class ARCHIVE_IN_REVISION | 2877 |
| disposition class DEFER_PENDING_OWNER | 7 |
| tracked | 3038 |
| untracked | 17 |
| frozen manifest rows | 160 |
| frozen rows missing at top level | 0 |
| TSV data rows (must equal enumeration) | 3055 |
| TSV field-count validation (awk) | PASS (rc=0) |

Flag counts: NON_MARKDOWN=13, NOT_IN_FROZEN_MANIFEST=2887, TRACKING_STATE_CHANGED_vs_frozen=9

## Extra dispositions (required change 3)

Every `EXTRA_UNCLASSIFIED` row carries a `disposition_class` column with one of `ARCHIVE_IN_REVISION` (concrete target `plans/archive/<name>` and absorption condition), `KEEP_LIVE` (named current-phase documents: `phase-plan-r5.md` per §1e, `phase6-user-gated-items.md`, `stale-claims-inventory.md`), or `DEFER_PENDING_OWNER` (generated JSON evidence/scratch captures and unmatched names). The 123 rows the review flagged as classification-only now each carry one of these classes with a concrete proposal; class tallies are in the Counts table. C5 execution remains stopped until a manifest revision/approval absorbs or explicitly defers every extra; this inventory moves and edits nothing.

## Self-reference convention (required change 2)

The two s40 output artifacts cannot embed their own final hashes. Deterministic convention: both self rows carry the sentinel `SELF` in the `sha256` and `lines` columns (never a stale value), are flagged `SELF_REFERENTIAL_EXTERNAL_ATTESTATION`, and their true digests and physical line counts are attested externally in the report Postscript below (written after both files exist, so it attests the exact bytes on disk at that moment, including the Postscript itself). Physical line counts are `wc -l`-equivalent (trailing-newline-terminated); verify independently with the attestation command shown there. Any other row's sha/lines is a normal recomputable value.

Working tree at capture (pre-existing, not produced by this run): 8 `M`/`MM` entries and 31 `??` entries in `git status --short` (full list in the pre-capture porcelain snapshot; shared worktree — other streams' edits).

Top-level subdirectories under plans/ (out of scope for rows, listed for scope completeness): `plans/archive/`, `plans/phase6-c4-validator/`, `plans/phase6-c5-validator/`.
Planned/reserved paths absent at capture (counted when created): `plans/reference-manifest.txt`.

## Tracking-state drift vs the frozen manifest (stop/re-review class, audit §3.1)

```
row 54: plans/review-d13-lazy-imports-20261212 2.md — frozen label vs current `git ls-files --error-unmatch` differs
row 67: plans/review-phase2-ci-fix-20261212 2.md — frozen label vs current `git ls-files --error-unmatch` differs
row 112: plans/review-phase5-ci-capture-recipe-session21.md — frozen label vs current `git ls-files --error-unmatch` differs
row 127: plans/review-phase5-harness-chunks-session21.md — frozen label vs current `git ls-files --error-unmatch` differs
row 138: plans/review-phase5-verify-scope-session21.md — frozen label vs current `git ls-files --error-unmatch` differs
row 157: plans/work-c12-audit.md — frozen label vs current `git ls-files --error-unmatch` differs
row 158: plans/work-golden-drift-fix.md — frozen label vs current `git ls-files --error-unmatch` differs
row 159: plans/work-link-check-session21.md — frozen label vs current `git ls-files --error-unmatch` differs
row 160: plans/work-ruff-fix.md — frozen label vs current `git ls-files --error-unmatch` differs
```
The two 20261212 space-containing review files that the audit flagged (rows 54/67) are confirmed TRACKED now; the frozen `no` labels must not be carried forward. Any row whose sha/line count changed is flagged `SHA_CHANGED_vs_frozen` / `LINECOUNT_CHANGED_vs_frozen` in the TSV.

## Frozen rows missing at top level

```
```

## Extra / unclassified top-level files (flagged, nothing modified)

Every enumeration path with role `EXTRA_UNCLASSIFIED` is listed in the TSV with a proposed disposition (archive-in-manifest-revision for review/work/analysis patterns; explicit classification otherwise). Per audit §3.3 these unclassified extras are a stop condition for C5 execution until a reviewed manifest revision absorbs or defers them — this inventory records them; it does not delete or move anything.

## Partition invariant check (audit §3.3)

`current top-level set = MOVE_SRC ∪ RESERVED ∪ LIVE_PROTECTED ∪ EXTRA_UNCLASSIFIED` by construction (first-match assignment, 3055 paths, pairwise disjoint, exact equality). Missing rows and extra files are listed above; they make the partition honest but NOT yet complete for approval — extras/missing are stop conditions for C5 execution.

## Acceptance verification

- `awk -F'\t'` field-count validation over the TSV: PASS
- TSV data-row count 3055 == enumerated files 3055: MATCH
- `git diff --check` (whitespace): exit 0, output: (empty)
- Post-write `git status` delta is recorded in the postscript below; expected additions are exactly this inventory's two s40 outputs.
- Nothing outside the two s40 outputs was created or modified by this run.

## Postscript (written after both outputs existed; attests everything above)

- Enumeration at capture: 3055 files. Reproducible digest (sha256 over the sorted top-level paths joined by newlines): `70d0bf07917ee3b697ace28b27c462468b484e38d4aab86682b0c256984527a3`.
- Post-write re-enumeration: 3055 files; drift beyond expectations: none — no drift; inventory current at acceptance
- Capture boundary: 2026-12-20T10:14:19Z .. 2026-12-20T10:14:25Z (UTC). Every concurrent top-level file present at the boundary received a row and disposition before completion: PASS
- Final TSV digest attestation: sha256 `04f5b01e582e759cde47f9653148ce0e7874c6aab1da70279f2340c3befbfb94`, 971939 bytes, 3056 physical lines (wc -l equivalent; file ends with a newline).
- MD attestation rule: this Postscript is appended after the report body, so the attested MD digest is of the body only (the first N bytes of the file, N attested below). Verify with: `head -c N plans/work-p6-c5-plan-inventory-s40.md | sha256sum` where N = the attested byte count == `0b5c765969ca394f0e6341690f29a8e51afa8a73ae80578c49d66b5bc30028e5` (6997 bytes, 92 lines). Full physical line count including this Postscript: 103 physical lines (report body 92 + postscript 11) — the SELF row points here for both artifacts.
- Porcelain delta vs pre-capture snapshot: (none — outputs already present from the initial write pass)
- s40 entries in `git status --short` (exactly the two outputs of this stream; other s40 entries belong to concurrent streams and are inventoried as extras): 2
- Final capture 2026-12-20T10:14:25Z.

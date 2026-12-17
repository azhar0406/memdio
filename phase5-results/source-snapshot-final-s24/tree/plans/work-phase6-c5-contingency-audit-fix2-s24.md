# Phase 6 C5 contingency audit — revision 2 (session 24)

**Review addressed:** `plans/review-phase6-c5-contingency-audit-s24.md` (CHANGES_REQUESTED)
**Prior audit:** `plans/work-phase6-c5-contingency-audit-s23.md`
**Mode:** read-only plan correction. No moves, source/link edits, or Git mutations were performed.

## 0. Revised disposition

**C5 is not approved or safe to execute as written.** The prior S23 audit's “safe to execute” conclusion
is withdrawn. It inferred fail-closed behavior from validator prose without executing the validators; the
prep's V1 example calls undefined parser functions and is sequenced before the manifest it reads. Other
validators conflate state sets that are expected to differ, compare only a subset of required moves, or
check raw text rather than parsed link targets. These are specification defects, not proof of working
guards.

The historic 160-row list, 94 protected rows, and 69 rewrite rows are inputs for revalidation—not current
execution authority. C5 remains blocked pending corrected, runnable, independently tested validators;
explicit resolution of path/ownership and remediation sequencing; a refreshed exact file/tracking
inventory; and a fresh full link-failure baseline. The absolute strict gate remains blocked until the
actual checker reports `FAIL=0 WARN=0` and exit 0 under an approved policy. No skip, exception, rewrite,
move, or C2 decision is authorized by this audit.

## 1. Validator sequence must match the lifecycle

The audit did **not** run V1–V7 end-to-end, and its row-by-row spot checks do not establish that the
validator commands execute or fail closed. The following ordering and contracts replace the S23 claims.

| Phase | Required check and inputs | Failure disposition |
|---|---|---|
| **A. Before any moves or edits** | Parse the frozen tables directly from the approved prep revision using a real parser. Check exact row grammar, contiguous/unique IDs, unique sources/destinations, valid scope, basename-preserving destinations, current source bytes/hash/line count, source tracking state, and no destination collision. Verify current protected paths and C2 decision status. Capture full checker JSON and exact finding identities (source, line, kind, target, resolved path/status), including warnings and failures. No generated manifest is required at this stage. | Any parse error, stale row, missing source, changed hash/line count/tracking state, protected overlap, collision, missing decision, or incomplete baseline: stop before mutation and request review/re-approval. |
| **B. C3/C1/C2 execution** | Authorized owners execute only the approved rows with path-safe operations. Record a durable execution log for each operation: exact source, destination, whether source was tracked immediately before the operation, operation performed (`git mv` or filesystem move as approved), timestamp, and resulting path state. Preserve filenames and history as required. Do not let a C5 validator execute moves. | Any unexpected state or operation: stop; do not improvise, stage untracked files, overwrite, or continue to manifest emission. |
| **C. After moves, before manifest/summary sign-off** | Compare the **expected approved operations** to the execution log and filesystem mapping. Then validate tracked moves against the recorded Git rename state and untracked moves against the expected untracked filesystem state. Check no source/destination collisions and exact bytes except individually approved rewrites. A manifest can only be validated after it exists; compare it against the approved frozen rows and actual execution log, not an undefined in-file function. | Missing/extra/duplicate operation, wrong state transition, unexplained content difference, or manifest mismatch: no sign-off; preserve evidence and request review. |
| **D. Rewrite and link checks** | Parse each approved rewrite row into source/line/kind/old target/new target and verify it against parsed Markdown links. Confirm new targets resolve from the post-move source path. Compare the full pre/post checker identity inventories and report introduced, repaired, and unchanged findings separately. | Any missing/extra rewrite, target that fails to resolve, unapproved source edit, or new failure: no sign-off. |
| **E. Absolute acceptance** | Run the actual strict checker after all approved actions. Preserve JSON, stdout/stderr, exit code, and full finding identities. | `FAIL>0`, `WARN>0`, or nonzero exit: C5 acceptance remains blocked; do not weaken the gate or count an exclusion as a repair. |

The validator implementation must be supplied as real executable code (or a specified testable tool),
with defined parsing inputs and failure codes. It must be run against fixture cases before being relied on:
clean paths, expected tracked and untracked moves, missing source, missing destination, both source and
destination present, destination collision, changed hash/line count, changed tracking state, duplicate or
malformed rows, filenames containing spaces, changed/absent execution log, missing C2 decision, extra
move, and each rewrite class including R4. Document test output and environment. A prose claim that a
check “asserts” a property is not validation evidence.

### 1.1 V1–V7 corrections required before reuse

- **V1:** replace `parse_this_file_table()` and `parse_manifest()` placeholders with defined, tested
  parsers. Preflight parses the frozen prep table directly and compares it with current filesystem/Git
  facts; it must not require a future manifest. A distinct post-move check may compare an existing
  manifest to the approved rows and actual execution log. Include all applicable C1/C2/C3 rows or
  explicitly distinguish which owner manifests are in scope; a C3-only table comparison cannot validate
  a manifest expected to contain C1/C2 moves.
- **V2:** do not require staged, unstaged, committed, filesystem, and execution-log sets to be identical.
  They describe different states and untracked moves are not Git rename records. Define the expected state
  per row from pre-move tracking status and operation. Reconcile each independent source with the expected
  mapping; permit only documented state transitions. Compare both directions and reject unexplained
  operations, but do not equate unlike datasets.
- **V3:** use exact approved rewrite data and inverse reconstruction to verify content preservation;
  reject every other byte/line change. Run only once the move/rewrite log exists. Keep this distinct from
  preflight hash verification.
- **V4:** parse link destinations rather than require raw old-target text to disappear from a whole line.
  Labels and unrelated prose may legitimately retain a basename. Validate exact source/line/target
  occurrences, the intended new destination, and resolution using checker semantics. R4's link label at
  `plans/phase3-linux-targets.md:320` already has the correct filename; substring absence is not a valid
  test for that row. R2 checks must likewise distinguish label text from the actual link target.
- **V5:** compare full finding identities (including source, line, kind, target, and resolved path/status)
  from complete pre/post checker reports. Counts alone are insufficient. Running `--json` may write a
  useful report even when the checker exits 2; that report is diagnostic evidence, not a passing gate.
- **V6/V7:** validate only paths whose ownership and approved schema are settled (see §2). The C5 summary
  must describe operations that actually occurred, not proposed rows; a validator cannot infer completed
  moves from a draft or from a filename census.

## 2. Path ownership and remediation sequencing are unresolved

### 2.1 Summary-path conflict

The governing documents conflict:

- `plans/phase6-execution-plan.md` §2 rows 12–13 and §3 check 5 name
  `plans/reference-manifest.txt` and `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`.
- The same execution plan §4 C5 file set and check names the flat
  `plans/archive/CONSOLIDATION-SUMMARY.md`.
- `plans/phase6-c5-prep-s23.md` §12 declares the phase0 path governing, while the C3 prep and live tree
  identify the flat file as the existing draft.

Current read-only state verified for this correction: `plans/archive/CONSOLIDATION-SUMMARY.md` exists as
a 2,453-byte untracked file; `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` and
`plans/archive/phase0/` are absent; `plans/reference-manifest.txt` is absent. The S23 audit's assertion
that the phase0 destination is already within C5's declared file set is therefore unsupported.

**Required before writing:** the execution-plan owner must issue an explicit reviewed amendment naming
the single governing summary path, its owner, disposition/preservation of the existing flat draft, and
the exact C5 writable file set. Reconcile all conflicting references/checks in the governing plan and
prep. Preserve the flat draft byte-for-byte unless a separately approved action says otherwise. Until
that amendment exists, C5 writes neither summary path; do not create a directory or file as a test.

### 2.2 Link-remediation ownership and order

`plans/phase6-c5-prep-s23.md` sequencing depends on C6 checker remediation before C5, but the execution
plan describes C6 as read-only and dependent on C5. The 2026-12-17 strict run recorded in
`plans/work-p6-link-baseline-recheck-s24.md` is a current diagnostic, not authorization to edit checker
policy or source links. It reports 892 scanned Markdown files, 436 relative links, `OK=264 WARN=0
FAIL=172`, exit 2; 86 failures are in root `plans/`, and 86 are duplicated under
`phase5-results/source-snapshot-s24/tree/plans/`.

The plan owners must explicitly choose and sequence an authorized remediation route: approved source-side
retirement/repairs, or a separately approved identity-scoped checker policy exception with independent
omitted-finding inventory. Do not assume a broad `.cao-tasks` exclusion, do not downgrade failures to
warnings, and do not call `--json` success on exit 2 a clean gate. Assign an owner and ordering that
resolves the C5/C6 dependency conflict before either makes changes. Until then the absolute gate blocks
C5 acceptance and no remediation is part of this C5 audit.

## 3. Tracking state, path safety, and inventory drift

### 3.1 Correct the frozen tracking labels

The prior audit repeated the prep's assertion that frozen rows 54 and 67 were untracked. The review
rechecked the exact paths with `git ls-files --error-unmatch -- "$path"` and found both are **tracked**:

- `plans/review-d13-lazy-imports-20261212 2.md`
- `plans/review-phase2-ci-fix-20261212 2.md`

Correct the labels in any refreshed approval artifact. Do not carry forward the stale 151 tracked / 9
untracked split or the instruction to use plain `mv` for nine rows. Refresh every frozen row's current
tracking state immediately before execution with the exact quoted path; record command result per path.
Use `git mv` for paths that are tracked at that moment. Any untracked handling must follow an explicitly
approved move procedure that preserves the required Git state and is logged; never stage implicitly.
Changed tracking state since approval is a stop/review condition.

### 3.2 Quote and delimit paths safely

Two frozen filenames contain literal spaces (including the two tracked paths above). Treat quoting as a
required execution-safety rule. Do not use whitespace-split shell loops or unquoted command substitutions.
Use NUL-delimited path enumeration (`find ... -print0` / `read -r -d ''`) or a validated tab-separated
record format with a parser that rejects tabs/newlines in names, and pass each source and destination as a
separately quoted argument. Log the exact source/destination strings. A dry-run parser must demonstrate
correct round-tripping of both space-containing names before any operation.

### 3.3 Refresh the full partition and tracking inventory

The S23 314-file partition is historical. Review observed 347 top-level Markdown files at its audit
time; subsequent concurrent additions make that count time-bound as well. Frozen-row hashes alone do
not reveal newly added or reclassified files. Immediately before a proposed execution, regenerate the
complete top-level `plans/*.md` inventory and classify each path as approved move, protected/live, or
explicitly unclassified/deferred. Recompute the partition invariant:

```text
current live top-level Markdown set = approved move set ∪ protected/live set ∪ known unclassified set
```

Require pairwise-disjoint sets and exact equality with the live inventory. Hash, line count, destination
collision, and tracking state must be refreshed for every approved move row; account for every new path.
Any count-only check, stale partition, unclassified extra, duplicate, or unexplained deletion stops the
run and requires a reviewed refresh/approval. New rows require a new durable manifest revision and
approval; they cannot be silently appended during execution.

## 4. Baseline and failure contingencies

### 4.1 Full current baseline

The earlier `OK=132 WARN=0 FAIL=86` figure is a historical baseline from before the source snapshot
subtree was included in the checker's scan. It must not be treated as current or as an absolute gate
pass. The latest reported live recheck is `OK=264 WARN=0 FAIL=172`, exit 2, with 86 findings under root
`plans/` and 86 mirrored findings in the preserved source snapshot tree. Counts and scanned-file totals
are time-sensitive. Before any future move/rewrite, capture the actual checker JSON, stdout/stderr,
command, tool version, root, UTC time, exit code, and complete per-finding identities—including both
warnings and failures. Independently verify that each snapshot-tree finding is from the snapshot and
classify it; do not hide it by changing the root or silently exclude a directory.

### 4.2 Explicit fail-closed contingency table

| Condition at preflight or execution | Required result |
|---|---|
| Source absent, unreadable, hash/line/tracking mismatch | Stop before operating on that row; preserve output; refresh/reapprove the exact artifact. |
| Destination already exists, both source and destination exist, or destination collision | Stop; do not overwrite, merge, or infer a prior successful move. Require owner review and establish provenance. |
| Source and destination state inconsistent with the per-row tracked/untracked plan | Stop; no fallback from `git mv` to `mv` (or reverse) without approval and a revised log/plan. |
| Manifest or summary path already exists unexpectedly, or is missing when expected | Stop before write; compare path ownership and current bytes; obtain explicit owner disposition. Never overwrite the existing flat draft. |
| C2 decision/ruling missing or contradictory | Do not execute contingent C2 row or emit it as completed; hold C5 sign-off until decision and references are reconciled. |
| Stale inbound link, changed rewrite row, raw label matches old basename but target is correct | Evaluate parsed target and actual resolution. Repair only under approved ownership; a label-only basename is not a broken target. Any unresolved/ambiguous occurrence stops. |
| Strict checker reports failures/warnings or exits nonzero | Preserve full JSON and identity report; absolute acceptance remains blocked. No C5 sign-off, broad skip, or count-delta substitution. |
| New/unclassified top-level plan path or stale partition | Stop; classify and reapprove a new exact inventory before proceeding. |
| Validator code/test missing, undefined function, invalid input, or validator test failure | Treat the validator as unavailable; do not proceed on a prose claim. Repair and test it under approved ownership, then rerun from the correct lifecycle phase. |

All stops are no-write/no-move stops. Capture the failure and request a plan-owner decision; never perform
cleanup to make the validator pass.

## 5. Reclassified evidence and limits

- The review independently confirmed 160 frozen C3 source paths and frozen hashes/line counts, with no
  destination collision at its check time; it also identified the two tracking-label errors. These are
  bounded historical checks, not approval to execute and not a substitute for refreshing the whole live
  inventory.
- Four C1 source paths and the absence of `docs/README.md`/legacy destination were verified in the
  preceding C1 review. The flat C5 summary exists untracked; the phase0 summary destination is absent.
- `phase6-c5-prep-s23.md` §5 still makes contingent C2 actions dependent on recorded user decisions. The
  tree is not a decision. A missing or unresolved decision means defer the row and its manifest entry.
- The 69 rewrite-row audit was a text-on-line spot check. It does not establish parsed-link semantics,
  post-move resolution, or that the old target string must disappear from labels. Re-verify target-aware
  occurrences and the full before/after identity inventory under approved rewrite ownership.
- No V1–V7 validator was run end-to-end in the prior audit. No execution safety claim is made here.

## 6. Preconditions for reconsidering C5

Before changing “blocked” status, require all of the following in durable, reviewed records:

1. A corrected C5 plan with real executable validators, clear preflight/post-move sequencing, and
   fixture-test output covering the conditions in §1.
2. A signed path/ownership amendment resolving the flat-vs-phase0 summary conflict and preserving the
   existing flat draft, plus an explicit C5/C6 remediation owner and ordering decision.
3. A refreshed, durable complete top-level plan inventory with per-row tracking state, hashes, line
   counts, quoted/NUL-safe path representation, and reviewed disposition of every extra.
4. A fresh full checker JSON and identity baseline, including snapshot-tree findings and warnings, plus
   a selected, authorized remediation route. The absolute gate must pass before C5 acceptance; no broad
   exclusion is authorized here.
5. Recorded C2 user decisions and reconciled references for every contingent action.

Until all five conditions are satisfied, C5 is **BLOCKED**. This is a read-only audit correction, not a
move manifest, C5 sign-off, or authorization to edit source, checker, links, summaries, or manifests.

---

*Prepared for session 24 in response to `plans/review-phase6-c5-contingency-audit-s24.md`.*

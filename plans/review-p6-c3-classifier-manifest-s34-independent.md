# Independent review — Phase 6 C3 classifier/manifest (s34)

**Verdict: CHANGES_REQUESTED.** Reviewed developer `8b679668`'s `scripts/c3_classify_plans.py`,
`plans/c3-archive-manifest.json`, and `plans/work-p6-c3-classifier-manifest-s34.md` at HEAD
`ef144c1a474c4feeef9eb176a3a04ad9555e45e9`. This review is read-only over the deliverables; it adds
only this review file. No move is authorized.

## Checks that passed

- `git diff --stat -- plans` is empty and `git status --porcelain -- plans` shows additions only: no
  tracked plan edit, rename, or deletion was found. `plans/README.md` remains absent, and every manifest
  row remains `HOLD — PENDING USER SIGN-OFF`.
- JSON parses (6,003 rows); `python3 -m py_compile scripts/c3_classify_plans.py` passes. The manifest's
  recorded script hash matches the current script.
- Independent link-check rerun: exit 2, 7,596 Markdown files, OK=579, WARN=0, FAIL=392; no broken/WARN
  record has one of the seven current root live documents as its exact source. This does not cure the
  classification and artifact-integrity failures below.
- The other reviewer's 50/50 sample result is consistent with the implemented rules, but that sample did
  not expose the substring false positives or the protected C5 control error below.

## Required changes

### 1. Replace substring citation matching; regenerate and re-review all dispositions

`scripts/c3_classify_plans.py:198-203,219-223` treats any basename substring as a citation. Consequently,
a reference to a review file also marks the differently named underlying work/phase file LIVE. Concrete
example: `status.md:2198` cites only `plans/review-work-p5-api-tests-g-s26.md`, yet the manifest marks both
that review and `plans/work-p5-api-tests-g-s26.md` KEEP LIVE, each with rationale `status.md:1`. Likewise,
`status.md:1235` names `review-phase5-c16-truncation-companion-draft-s24.md`, and the base phase file is
also incorrectly marked cited. A boundary-aware recheck found **92 KEEP rows** whose only support is a
basename occurring inside a longer filename. Use exact relative-path forms and standalone basename/token
matching (with the sanctioned parser/targeted checks for link evidence), add paired `review-...`/`work-...`
regression cases, regenerate the manifest, and repeat the independent classification review.

### 2. Implement the complete protected-control set and the declared live corpus correctly

The governing prep explicitly protects current Phase 6 execution/ops/dry-run/readiness and C3/C4/C5/C6
preparation records (`plans/phase6-c3-prep-fix-s24.md:36-41`; repeated in the stage-1 checklist at
`plans/review-p6-c3-rules-audit-s34.md:19-23`). Nevertheless, `plans/phase6-c5-prep-s23.md` is an
**ARCHIVE CANDIDATE** with no references and rationale `Phase-complete / non-cited`. Protect and reclassify
every applicable control, not only this example.

Also, `APPROVED_LIVE_CONTROLS` contains bare plan basenames (`scripts/c3_classify_plans.py:44-51`), but the
corpus loader opens them at repository root (`:185-194`) instead of under `plans/`. None of the six control
files is actually searched. The emitted `live_docs` has only seven entries, while the report/citation text
claims eight root docs plus controls. Correct the paths and the count/declared predicate, and explicitly
distinguish live evidence citations from historical inventory mentions before regenerating. A diagnostic
application of the currently declared predicate found 203 ARCHIVE rows mentioned by those controls, so this
requires reviewed rule semantics, not a blind bulk flip.

### 3. Complete the required per-row governance and reference-impact data

The signed-artifact format requires source/destination, paired artifact, inbound and outbound references,
C7/other holds, content hash, owner, and rationale (`plans/work-p6-c3-lean-archive-prep-s31.md:33-34`;
`plans/phase6-c3-execution-plan-draft-fix-s27.md:108-126`). All **6,003** rows lack a paired-artifact field,
an outbound-reference field, and a holds field. `inbound_reference_sources` covers only the loaded root
corpus, not all project references. As a concrete cross-check, exact path matching against the root
`verdict-tally-s26.txt` alone finds **232 ARCHIVE rows** omitted from that field. Add the required fields,
reference paths/lines and explicit audit limits; complete or clearly gate the repo-wide inbound/outbound
audit before signature. Do not present corpus-only zeroes as complete reference impact.

The generated scope/owner values also need correction: `scope_tag`/`owner_for` (`:73-85`) produce 5,999
unique scopes for 6,003 rows and pseudo-owners such as `phase3-abi3-decision-owner` and
`review-phase3-ci-matrix-analysis-20261212-owner`. Apply the governing scope vocabulary and assign real,
actionable phase/control owners rather than deriving a new owner from every filename.

### 4. Fix exact-artifact identity and stale report hashes

The on-disk manifest SHA-256 is
`865f2fe0699c659e534b10a5600f7f9f4a71d34682eac57c345d9ef0d1ab97eb`, but both embedded self-hash fields
and report §3 say `9ec34115d9e83a3f2fc36e4313cc09b3eae6d50bd62bb967d3ba8ef2d0a998ae`.
Removing those two embedded fields and serializing reproduces `9ec34115…`, proving it is the pre-insertion
hash, not the file's hash (`scripts/c3_classify_plans.py:367-379`). Remove the self-referential fields or
use a detached/external exact-revision binding, then bind the final checked-in commit at approval as the
governing plan requires. Also update report §2: it records script SHA `39577eff…`, while the actual script
(and manifest field) is `e109d0a254a3b4fd10c511f0dc74541b870a0c576b4ba9cee05430a08c6a6bd9`.

### 5. Correct census provenance/drift detection and refresh the final candidate

`head_commit_ts_utc` (`:102-105,166`) stores HEAD's committer date as `capture_timestamp_utc`; that is not
the actual census capture time required for same-timestamp provenance. Record the real capture time (with an
explicit reproducible override if needed). Drift detection (`:267-279`) hashes only path names, so content or
classification changes are invisible. The report's row content hash is already stale, and the independently
written stage-2 review is absent from the 6,003-row path set, while path-only drift would not flag the former.
Include row content/disposition and relevant live-rule inputs in drift/approval invalidation. Immediately
before signature, regenerate the complete census and reference data, re-run the sample/control/link checks,
and have the reviewer approve the exact refreshed artifact.

### 6. Correct backup-first/rollback evidence before any signature or move

Report §1 says backup was done first, but the sole surviving `plans-backup-c3-s34` contains the generated
manifest and final report; `BACKUP-VERIFY.txt` is timestamped 12:35:49, after the manifest (12:34:16) and
report (12:35:43). Thus it verifies a refreshed post-output snapshot, not a surviving pre-work backup.
Preserve a fresh immutable pre-signature/pre-move backup including all untracked files, verify it, and
accurately document the timeline/limitation. Also replace the manifest's `cp -a backup/. plans/` rollback
recipe (`scripts/c3_classify_plans.py:349-355`) as an exact-rollback claim: it does not remove post-backup
additions. No restoration or deletion is authorized by this review.

## Release gate

The draft must not be presented for user signature, and no `git mv` or content rewrite may run, until items
1–6 are fixed and the refreshed exact artifact passes independent review. Keeping `plans/README.md` as a
planned post-approval C3 action is correct; this review does not request creating it now.

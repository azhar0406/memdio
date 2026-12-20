# Independent review — Phase 6 C5 governing-plan amendments (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `c01f0e2f`  
**Artifacts reviewed:**

- `plans/phase6-execution-plan.md`
- `plans/phase6-c5-prep-s23.md`
- `plans/work-p6-c5-plan-amendments-s40.md`
- governing decisions: `decisions.md` votes v1797758846, v1797758855, v1797759190 (all closed A)

The flat-summary amendments are correct, the existing 2,453-byte draft is unchanged, the new C6 block
states the approved owner/order/source-side route, the scoped diff is limited to the two intended
tracked files, and neither changed file has a link diagnostic. However, the two governing documents
are not yet internally reconciled. Prep §13 still says C5 authors only after C6 remediation, reversing
the approved draft-first order. Execution-plan §8 and residual prep references still instruct checker
`SKIP_DIRS` changes, assign the typo repair to C3, and describe delta-based acceptance, contrary to
the separate-C6/source-only/absolute-gate decisions.

This review was read-only except for this output file. No governing plan, prep, work report, checker,
summary, source, test, or validator was edited.

## Required changes

### 1. Reconcile prep §13 with C5-draft-first ordering

The new execution-plan C6 block correctly states:

```text
plans/phase6-execution-plan.md:182
C5 drafts the manifest + appends the flat summary first;
C6 source repairs follow and must be complete before C5 acceptance.
```

Prep §13 item 3 also correctly puts C6 remediation **before C5 acceptance**. But item 4 then says:

```text
plans/phase6-c5-prep-s23.md:725
4. Only then C5 emits the manifest, writes the summary, and runs V1–V7 + the gate.
```

“Only then” refers to completion of the C6 repairs in item 3. This makes C5 authoring follow C6,
which is the rejected ordering (vote v1797759190 option B), not the approved option A.

**Required:** distinguish C5's initial draft manifest/summary from final validation and acceptance.
Record that C5 drafts first, the separate C6 owner then completes source-side remediation, and C5
acceptance/sign-off occurs only after the absolute strict gate is green. Remove or explicitly
supersede the “Only then C5 emits” dependency; do not merely repeat “before acceptance” in item 3
while item 4 imposes the opposite order.

### 2. Retire or supersede all conflicting remediation, owner, and acceptance instructions

The new C6 block at execution-plan lines 179–185 is conforming: separate verification/remediation
owner, source-side repairs, checker frozen, no broad exclusions, strict gate green before C5
acceptance. The following older operative instructions remain unreconciled:

| Location | Remaining conflict |
|---|---|
| `plans/phase6-execution-plan.md:264` | Assigns the R4 typo content repair to **C3**, while new line 181 assigns it to the separate **C6** remediation owner. |
| `plans/phase6-execution-plan.md:265` | Directs C6 to add `"venv"` to `SKIP_DIRS` in `scripts/check_relative_links.py`. |
| `plans/phase6-execution-plan.md:268-269` | Proposes extending C3 for the typo and says Gap B is resolved by a C6 `SKIP_DIRS` config change. |
| `plans/phase6-execution-plan.md:272` | Retains “C3 judged on FAIL delta = 0 vs 86 baseline” in the acceptance section, conflicting with the absolute/no-delta procedure. |
| `plans/phase6-execution-plan.md:278` | Makes C6's `venv` exclusion and C3's typo repair preconditions for strict exit 0. |
| `plans/phase6-c5-prep-s23.md:698` | Still calls the `.cao-tasks` check “the assumption behind the skip.” |
| `plans/phase6-c5-prep-s23.md:746` | Still describes the referenced link-fix plan as “skip policy, repoints, typo.” |

These are not inert baseline counts: §8.4 is the broken-link-to-chunk ownership map and §8.6 is the
acceptance procedure. They conflict with vote v1797758855 A (source-side only, checker policy
unchanged, no broad exclusions) and v1797759190 A (separate C6 owner/order).

**Required:** reconcile these operative references/checks to the approved route. The historical
baseline evidence in §8.1–§8.3 can remain byte-for-byte historical; add a dated supersession for the
old map/acceptance route or amend those operative instructions so they unambiguously require:

- source-side retirement/repairs under the approved separate C6 ownership;
- no edit to `scripts/check_relative_links.py` and no `SKIP_DIRS`/broad exclusion route;
- absolute strict exit 0 with `FAIL=0 WARN=0` before C5 acceptance, not a count-delta substitute;
- one consistent owner for the R4 typo and repoints.

Update the residual prep “skip” descriptions consistently. This review does not authorize editing the
checker or source links as part of the documentation fix.

## Decision and flat-summary checks that passed

### Supervisor decisions

`decisions.md:389-397` closes v1797758855 as **A**: source-side remediation under approved ownership,
checker policy unchanged, absolute strict gate required. `decisions.md:399-408` closes v1797759190 as
**A**: C5 drafts first, separate C6 remediates before C5 acceptance, and strict green gates acceptance.
Vote v1797758846 at `decisions.md:379-387` selects the flat summary and preservation of its draft.

### Flat path, ownership, and preservation

The execution plan now names `plans/archive/CONSOLIDATION-SUMMARY.md` in:

- §2 row 13 as the C5 append-only execution log;
- §3 check 5 as the governing flat summary;
- §4 C5's disjoint writable file set.

Prep §1 and §12 also name the flat path, C5 append-only ownership, and byte-for-byte preservation of
the existing draft. Prep §12 explicitly retires the phase0 summary path and says not to create its
directory.

Independent protected-file checks:

```text
$ wc -c plans/archive/CONSOLIDATION-SUMMARY.md
2453 plans/archive/CONSOLIDATION-SUMMARY.md

$ sha256sum plans/archive/CONSOLIDATION-SUMMARY.md
10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922

$ git diff --exit-code -- plans/archive/CONSOLIDATION-SUMMARY.md
summary_diff_rc=0

$ git diff --exit-code -- scripts/check_relative_links.py
checker_diff_rc=0
```

Thus the draft and checker are unchanged from `HEAD` in this shared worktree.

### Phase0 summary-path search

The exact former path is absent:

```text
$ rg -n 'plans/archive/phase0/CONSOLIDATION-SUMMARY\.md' \
    plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
exact_old_path_rg_rc=1

$ rg -n 'phase0.*CONSOLIDATION-SUMMARY' \
    plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
work_report_phase0_regex_rc=1
```

A reverse-order search finds prep line 29 only because it says the flat
`CONSOLIDATION-SUMMARY.md` governs and the `plans/archive/phase0/` summary path is **retired and not
created**. Prep lines 705 and 711 are likewise conflict history/retirement language, not operative
references to the old summary file.

## Scoped diff and historical-line evidence

```text
$ git diff --name-only -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
plans/phase6-c5-prep-s23.md
plans/phase6-execution-plan.md

$ git diff --numstat -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
20  21  plans/phase6-c5-prep-s23.md
8   6   plans/phase6-execution-plan.md

$ git diff --check -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
scoped_diff_check_rc=0

$ git diff --check
global_diff_check_rc=0
```

The work report itself is untracked, as declared. Other tracked shared-worktree diffs are
`decisions.md`, `status.md`, and four `phase5-results/` files; they belong to other streams and are
not attributed to this amendment stream. Within the available shared-worktree evidence, the scoped
tracked amendment footprint is exactly the requested two files.

Independent `HEAD`-to-current opcode comparison found only three changed execution-plan regions
(row 13, check 5, and C6) and six prep regions (§0 row 5, §1, §11, §12, and §13 item 3). The following
remained byte-identical to `HEAD`:

```text
execution chunks C1/C2/C3/C4/C5/C7: unchanged
prep sections 2/3/4/5/6/7/8/9/10/14: unchanged
```

This confirms that frozen manifest rows, historical inventories, rewrite rows, and unrelated chunks
were not improperly rewritten. Required change 2 explicitly permits preserving the historical §8
baseline while superseding its conflicting operative route.

## Link-check evidence and concurrent baseline drift

### Amendment-era baseline

A prior independent full checker capture at 2026-12-20T10:01:01Z reproduced the work report's
baseline exactly:

```text
command: python3 scripts/check_relative_links.py --root .
exit_code: 2
OK=595  WARN=0  FAIL=392
plans/phase6-execution-plan.md diagnostic_lines=0
plans/phase6-c5-prep-s23.md diagnostic_lines=0
```

### Fresh rerun at 2026-12-20T10:25:46Z

```text
$ python3 scripts/check_relative_links.py --root .
exit_code=2
Scanned 7724 Markdown files, 991 relative link(s).
OK=596  WARN=0  FAIL=395
plans/phase6-execution-plan.md diagnostic_lines=0
plans/phase6-c5-prep-s23.md diagnostic_lines=0
stderr_len=0

$ python3 scripts/check_relative_links.py --root . --strict
exit_code=2
OK=596  WARN=0  FAIL=395
changed-file diagnostic lines=0 for each
```

The absolute strict gate is therefore still **RED**, not green. The numerical baseline has drifted
since the amendment report, so this review does not falsely claim that the old totals are still the
current repository totals.

An independent JSON identity comparison against the 10:01 capture found three new broken identities
and zero removed identities. All three are in the separate C5 validator stream:

```text
plans/phase6-c5-validator/tests/fixtures/v3_rewrite_ok/archive/rw.md:3  ../../target.md
plans/phase6-c5-validator/tests/fixtures/v4_old_present/plans/test.md:3  target.md
plans/phase6-c5-validator/tests/fixtures/v4_unresolved/plans/test.md:3  ../nonexistent.md
```

Neither amended governing file gained a diagnostic. The +3 FAIL drift is therefore not caused by
these amendments; no exclusion was applied to any reviewer checker run. After the required document
fixes, the acceptance evidence should be rerun at that later capture boundary rather than assuming
the historical 595/392 totals remain current.

## Acceptance matrix

| Requirement | Result |
|---|---|
| Flat governing summary path in plan/prep/checks | PASS |
| Existing 2,453-byte draft preserved | PASS — hash and diff verified |
| Phase0 summary path retired | PASS — exact old path absent; remaining mentions are retirement text |
| Separate C6 owner and source-side route in new C6 block | PASS locally |
| C5 drafts first throughout governing docs | **FAIL — prep §13 item 4 reverses it** |
| Checker unchanged / no broad exclusions throughout | **FAIL — execution §8 still requires `SKIP_DIRS`; stale prep skip references remain** |
| Single consistent remediation owner | **FAIL — new C6 block conflicts with old C3 typo-owner map** |
| Absolute strict gate, no delta substitute | **FAIL — execution §8.6 retains delta language; new C6 strict gate itself passes review** |
| Scoped tracked diff only two intended files | PASS within shared-worktree evidence |
| Historical/unrelated sections preserved | PASS |
| `git diff --check` | PASS — scoped and global exit 0 |
| Amendment-era baseline 595/0/392; no changed-file diagnostics | PASS |
| Fresh link check / strict state | RED exit 2; concurrent 596/0/395 drift is from separate fixtures, not changed files |
| English-only evidence and no unsupported green claim | PASS |

The two required reconciliations must be closed and the checks rerun before these governing-plan
amendments can be approved. This is not C5 execution or acceptance authorization.

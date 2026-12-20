# Independent re-review — Phase 6 C5 governing-plan amendments (s40, round 2)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Developer reviewed:** `c01f0e2f`  
**Artifacts reviewed:**

- `plans/phase6-execution-plan.md`
- `plans/phase6-c5-prep-s23.md`
- `plans/work-p6-c5-plan-amendments-s40.md`
- prior findings: `plans/review-p6-c5-plan-amendments-s40.md`

Both R1 CHANGES_REQUESTED items are closed. Prep §13 now unambiguously orders the initial C5 draft,
separate C6 source-side remediation, and final C5 sign-off after a green absolute strict gate. The
old C3-owner, checker-`SKIP_DIRS`, and delta-acceptance instructions in execution-plan §8.4–§8.6 are
explicitly historical and superseded by a single operative C6/source-only/absolute-gate route.
Historical §8.1–§8.3 and unrelated governing sections remain byte-identical to `HEAD`.

This review was read-only except for this new R2 output file. The R1 review and all developer
artifacts were left unchanged. Approval covers the documentation amendments only; it does not
authorize C5 execution or acceptance, and the independently rerun strict gate remains RED.

## R1 item 1 — C5 draft-first ordering: CLOSED

The former prep §13 item 4, “Only then C5 emits the manifest, writes the summary,” is gone. The
replacement at `plans/phase6-c5-prep-s23.md:723-736` now states:

```text
3. C5 authoring (draft-first ...): C5 issues its initial draft first:
   the manifest + the append-only execution log on the flat summary ...
   This is authoring, not final validation.
4. The separate C6 ... owner then completes the source-side repairs ...
   checker policy is unchanged and no broad exclusions are applied.
5. C5 acceptance/sign-off occurs only after the absolute strict link gate ... is green
   ... exit 0, FAIL=0, WARN=0 ...
   Order (approved): C5 draft → C6 remediation → C5 sign-off after green gate.
```

This exactly implements decision v1797759190 A. It distinguishes initial authoring from final
validation/acceptance and no longer makes C5 authoring depend on completed C6 remediation.

The execution-plan C6 block at lines 179–185 states the same order and owner. There is no remaining
“Only then C5” or “C5 emits” dependency in either governing file.

## R1 item 2 — owner, checker policy, and absolute acceptance reconciled: CLOSED

### Execution-plan §8.4

Lines 262–264 place a dated **Superseded** banner over the historical map, citing votes v1797758855 A
and v1797759190 A. The table headings now say “owned ... (historical)” and “Action (historical,
superseded).” Each old row also carries an inline supersession:

- the former C3 typo repair is explicitly replaced by separate-C6 content ownership;
- the former `venv`/`SKIP_DIRS` checker edit is explicitly replaced by no checker edit, no
  `SKIP_DIRS`, and no broad exclusion.

Lines 271–275 then provide the current operative route: the separate C6 owner performs the R4 typo
and two repoints at their sources under approved ownership, with the checker unchanged.

### Execution-plan §8.5

Lines 278–279 supersede the old “extend C3” and `SKIP_DIRS` gap resolutions. Gap A now names C6 as
the operative typo owner. Gap B expressly rejects checker edits and `SKIP_DIRS`, and sends
`.cao-tasks` findings to source-side retirement rather than skipping them.

### Execution-plan §8.6

Lines 295–296 supersede the old delta and checker-exclusion acceptance procedure. The operative
acceptance text now requires:

```text
broken project files = 0 and warn = 0 under --strict
not a count-delta substitute
exit 0 with FAIL=0 WARN=0
source-side repairs by the separate C6 owner
checker unchanged; no SKIP_DIRS; no broad exclusion
C5 sign-off blocked until the absolute strict gate is green
```

Thus the old instructions are preserved only as clearly labelled history and cannot reasonably be
read as competing operative directions.

### Residual prep references

The two stale descriptions identified in R1 are corrected:

- prep §11 lines 698–699 now say `.cao-tasks` links are retired at their citing sources under the
  source-only route, **not skipped**;
- prep §15 lines 754–756 now describes `phase6-link-fix-plan-s23.md` as the **source-only route**
  (R4 typo, two repoints, `.cao-tasks` retirement), not “skip policy.”

The only remaining `FAIL delta` mentions are explicit deletion/supersession statements, not an
acceptance rule. All remaining `SKIP_DIRS` mentions are in historical/superseded text or explicit
prohibitions. The R1 requirement to preserve historical baseline evidence while superseding its old
route is satisfied.

## Independent acceptance evidence

### Final artifact identity and scoped diff

At 2026-12-20T10:36:34Z the reviewed artifact hashes were:

```text
572c8b52201974b0fe6a2b9892b3a80316a5df0f97793423029fe6483745de3b  plans/phase6-execution-plan.md
b44c6545fa22b7436b92be5303e468a24d47660a538e78c4b7062499a35d9b48  plans/phase6-c5-prep-s23.md
00f92057177db8abc6df186a2164eff6ca16c83c321e694a6c67c34effae4755  plans/work-p6-c5-plan-amendments-s40.md
```

```text
$ git status --short -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md plans/work-p6-c5-plan-amendments-s40.md
 M plans/phase6-c5-prep-s23.md
 M plans/phase6-execution-plan.md
?? plans/work-p6-c5-plan-amendments-s40.md

$ git diff --numstat -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
34  26  plans/phase6-c5-prep-s23.md
48  14  plans/phase6-execution-plan.md

$ git diff --check -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
scoped_diff_check_rc=0

$ git diff --check
global_diff_check_rc=0
```

The scoped tracked footprint is exactly the two intended governing files; the work report is
untracked. Other tracked shared-worktree diffs are `decisions.md`, `status.md`, and four
`phase5-results/` files from separate streams and are not attributed to this developer.

### Historical and unrelated content preserved

An independent `HEAD`-to-current section comparison, rather than relying on the work report's `-L`
claim, returned:

```text
execution sections 8.1 through 8.3 identical to HEAD: True
execution chunks C1/C2/C3/C4/C5/C7 identical to HEAD: True
prep sections 2/3/4/5/6/7/8/9/10/14 identical to HEAD: True
```

The historical 86-failure baseline and its per-file table are therefore preserved byte-for-byte,
while §8.4–§8.6 carry the new supersession and operative route.

### Protected summary and checker

```text
$ git diff --exit-code -- scripts/check_relative_links.py plans/archive/CONSOLIDATION-SUMMARY.md
checker_and_summary_diff_rc=0

$ wc -c plans/archive/CONSOLIDATION-SUMMARY.md
2453 plans/archive/CONSOLIDATION-SUMMARY.md

$ sha256sum plans/archive/CONSOLIDATION-SUMMARY.md
10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922

$ rg -n 'plans/archive/phase0/CONSOLIDATION-SUMMARY\.md' \
    plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md
exact_old_summary_path_rc=1
```

The existing flat-summary draft and checker remain unchanged. The exact retired phase0 summary path
is absent; remaining `plans/archive/phase0/` mentions are explicit conflict/retirement text.

### Fresh link-check rerun

Independent runs at 2026-12-20T10:38:29Z and 10:38:31Z produced:

```text
$ python3 scripts/check_relative_links.py --root .
exit_code=2
Scanned 7725 Markdown files, 991 relative link(s).
OK=596  WARN=0  FAIL=395
plans/phase6-execution-plan.md diagnostic_lines=0
plans/phase6-c5-prep-s23.md diagnostic_lines=0
stderr_len=0

$ python3 scripts/check_relative_links.py --root . --strict
exit_code=2
Scanned 7725 Markdown files, 991 relative link(s).
OK=596  WARN=0  FAIL=395
plans/phase6-execution-plan.md diagnostic_lines=0
plans/phase6-c5-prep-s23.md diagnostic_lines=0
stderr_len=0
```

This matches the corrected work report. Neither amended file has a diagnostic. The gate is still RED
and C5 sign-off remains blocked; the documentation correction neither claims nor creates a green
gate. The previously identified +3 failures belong to separate C5-validator fixtures, not these two
files.

## Acceptance matrix

| R2 requirement | Result |
|---|---|
| C5 drafts manifest/summary first | PASS — prep §13 item 3 |
| Separate C6 remediates after draft | PASS — prep §13 item 4 and execution C6 |
| C5 sign-off only after absolute strict green | PASS — prep §13 item 5 and execution §8.6 |
| Single C6 owner for typo/repoints | PASS — old C3 route explicitly superseded |
| Checker unchanged; no broad exclusions | PASS — old `SKIP_DIRS` route explicitly superseded |
| No delta-based acceptance substitute | PASS — absolute `FAIL=0 WARN=0`, exit 0 required |
| Historical §8.1–§8.3 preserved | PASS — byte-identical to `HEAD` |
| Unrelated chunks/prep sections preserved | PASS |
| Scoped tracked diff only two governing files | PASS within shared-worktree evidence |
| `git diff --check` | PASS — scoped and global exit 0 |
| Flat summary and checker unchanged | PASS |
| Fresh plain/strict link checks; no changed-file diagnostics | PASS — both exit 2, 596/0/395, zero changed-file hits |
| Strict gate represented honestly | PASS — RED; no C5 acceptance authorization |

Both R1 findings are independently verified closed. **No further changes are required for this
governing-plan amendment submission.**

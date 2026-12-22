# Review — C5↔C3 reconciliation memo rev3 (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifact:** `plans/work-p6-c5-c3-reconcile-s40.md` (80 lines, rev3)  
**Artifact SHA-256:** `6db955afe3446b814fac26b6fdb5ad95b6dd0cd10a116bfb5d778579f83b721f`

All three findings in `plans/review-p6-c5-c3-reconcile-s40-r2.md` are substantively fixed: the exact
malformed path is correct, V1 preflight is now truthfully described as failing closed on the executed
tree, and the independent R4/C6 repair is carved out of the 68 move-dependent deferrals. The 93/64/3
census, 3,011+18 execution partition, signature/hold explanation, and core strict-gate counts also
reproduce. One retained baseline citation is inaccurate and must be corrected before approval.

This review changed no source file. Its only repository output is this review file; temporary V1 inputs
and the strict-checker log are under `/home/node/tmp/opencode/`.

## 1. R2 finding 1 — exact malformed filename: PASS

Memo lines 33-35 now use double-backtick fencing and reproduce the literal path without losing the
backtick, comma, or colon. Independent manifest/filesystem probe, exit 0:

```text
malformed_source_repr 'plans/work-p5-c6-exit-claims-s26.md`,content:'
malformed_destination_repr 'plans/archive/work-p5-c6-exit-claims-s26.md`,content:'
malformed_tracked False destination_exists True destination_sha_match True
```

This is exactly the signed source and existing destination, and the memo correctly identifies it as
one of the 18 plain moves. The rev2 `work-p6-c6` typo is gone.

## 2. R2 finding 2 — executed-tree V1 preflight: PASS

Memo lines 45-49 now state that preflight fails closed because the sources are moved and destinations
exist, and they limit preflight to a reconstructed pre-execution fixture or a separately reviewed
post-execution path. I ran the unchanged `v1_preflight` against a temporary copy of the current prep,
the real repository root, the current UTC date, and a temporary valid C2 decision JSON
(`C2-a=A`, `C2-b=A`, `C2-c=A`). The calling probe exited 0 after returning the validator result:

```text
v1_preflight_ok False
V1 FAIL: 3026 preflight stop conditions
  V1 FAIL: source missing: plans/phase5-c16-truncation-companion-draft-s24.md
  V1 FAIL: source missing: plans/phase6-archive-summary-state-check-s27.md
  V1 FAIL: source missing: plans/phase6-c2-disposition-analysis-fix3-s24.md
  ...
v1_actual_probe_rc=0
```

The four C1 source/destination probes likewise returned `False True` for each named source and
legacy-plans destination. The memo's V1 correction is therefore demonstrated, not merely inferred.

## 3. R2 finding 3 — R4/C6 preserved: PASS

The unchanged parser returned:

```text
rewrite_total 69 move_dependent 68 move_sources_live 68 r4_count 1
r4 plans/phase3-linux-targets.md 320 old_present True
old phase3-wheel极matrix.md#L17 new phase3-wheel-matrix.md#L17
class_census {'R1': 57, 'R2': 10, 'R3': 1, 'R4': 1}
rewrite_probe_rc=0
```

Memo lines 50-55 correctly defer only R1/R2/R3's 68 move-dependent edits and preserve R4 as an
independent C6 source repair in the regenerated inventory. `plans/phase6-execution-plan.md:189-190`
independently confirms C6 ownership of the R4 repair and C5 draft-first → C6 ordering. The old R4
typo remains present, so retaining the repair is necessary.

## 4. Retained rev2 evidence: PASS except the baseline citation below

I parsed the pre-amendment prep from `HEAD` to avoid confusing the historical 160 with the concurrently
amended live §2. The join exited 0:

```text
historical_frozen_rows 160 ids_contiguous True joined 160
dispositions {'KEEP LIVE': 64, 'DEFER/USER-GATED': 3, 'ARCHIVE CANDIDATE': 93}
archive 93 external_held 93 sources_live 93
keep_inbound_positive 64
frozen_rename_sources 0 git_renames 3011 commit_additions 77
executed_partition 3029 3011 18 plain_dest_additions 18 plain_untracked 18
historical_join_rc=0
```

The signed manifest remains SHA-256
`bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`; all 93 ARCHIVE rows are in the
external-reference hold set, and the memo correctly says global user sign-off is not outstanding.

The prior review hashes are unchanged:

```text
r1 a108350a6ff9c4f7279f21cb808d58176b5ffa7ab9b585c65e072ec7c03e5a02
r2 ec65b80ddf9f61e6d147d1cbc818274a48dfedaa489bfd03ad47a9822c117b10
```

At `2026-12-20T16:03:40Z` I reran:

```text
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_relative_links.py --root . --strict
Scanned 7781 Markdown files, 1008 relative link(s).
OK=608  WARN=0  FAIL=400
```

End `2026-12-20T16:03:42Z`; **exit 2**. This reproduces the memo's core live RED counts and preserves
the gate. The detailed failing-file distribution drifts in the shared tree; the memo's 15:32:05Z
capture is explicitly timestamped, so that drift does not alter this verdict.

## 5. Required change — distinguish signed-manifest 594 from C5 baseline 595

Memo lines 61-62 say `OK=594 WARN=0 FAIL=392` is both the signed-manifest and C5-captured baseline,
citing `plans/c5-link-baseline-s40.json`. Independent JSON reads show:

```text
manifest acceptance.link_baseline:
  exit=2 OK=594 WARN=0 FAIL=392

plans/c5-link-baseline-s40.json baseline.primary_capture:
  started_utc=2026-12-20T09:37:12Z ended_utc=2026-12-20T09:37:14Z exit_code=2
  counts={'scanned_files': 7689, 'total_targets': 987, 'ok': 595, 'warn': 0, 'fail': 392}

plans/c5-link-baseline-s40.json captures[0].parsed:
  {'scanned_files': 7689, 'total_targets': 987, 'ok': 595, 'warn': 0, 'fail': 392}
```

The C5 artifact's mtime predates rev3, so this is not later shared-tree drift. Correct line 61 to
attribute **594** only to the signed C3 manifest and **595** to the C5 baseline JSON (both with
`WARN=0 FAIL=392`, exit 2). Keep these historical counts distinct from the separately dated live
`OK=608 FAIL=400` measurement. No gate or acceptance semantics need to change.

## 6. Scope and hygiene

The memo is 80 lines at the declared path. The r1/r2 review hashes match the values embedded in rev3,
and `git diff --check` exited 0. The memo and reviews are untracked shared-worktree artifacts; other
streams' concurrent edits are not attributed to this memo-only task. This review created no repository
file other than `plans/review-p6-c5-c3-reconcile-s40-r3.md`.

## Final decision

**CHANGES_REQUESTED.** All three r2 corrections are approved. Make the single remaining evidence
correction: signed C3 baseline `OK=594` versus C5 JSON baseline `OK=595`, both `FAIL=392`. No further
changes are required to the malformed path, V1 analysis, R4/C6 treatment, census, or recommendation.

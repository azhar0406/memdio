# Review — C5↔C3 reconciliation memo (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifact:** `plans/work-p6-c5-c3-reconcile-s40.md`

The 160-row join and the 93/64/3 disposition census are correct, as are the zero overlap with e6e42d8,
the actual C1 state, and the recommendation to reconcile C5 to actual executed moves rather than move
the frozen 160. The memo is not yet gate-safe, however: it gives the wrong reason for the 93 holds,
incorrectly says user sign-off is outstanding, treats 3,011 Git renames as the whole executed evidence,
and materially understates the C5 manifest/validator changes. Correct those statements before using
this memo to amend the governing prep or emit a manifest.

This review made no source changes. Its only repository output is this review file; checker logs were
written under `/home/node/tmp/opencode/`.

## 1. Independently confirmed facts

I parsed prep §2 through the start of §2.1 and joined every source path to
`plans/c3-archive-manifest.json`:

```text
frozen_rows 160 joined 160 sequence_ok True
dispositions {'KEEP LIVE': 64, 'DEFER/USER-GATED': 3, 'ARCHIVE CANDIDATE': 93}
ARCHIVE CANDIDATE count 93 inbound>0 0 sources_present 93 destinations_present 0
KEEP LIVE count 64 inbound>0 64 sources_present 64 destinations_present 0
DEFER/USER-GATED count 3 inbound>0 3 sources_present 3 destinations_present 0
frozen_current_sources 160 frozen_current_dests 0
```

The signed-manifest census is 6,034 rows: 3,308 ARCHIVE CANDIDATE / 2,717 KEEP LIVE /
9 DEFER/USER-GATED. Git evidence and the filesystem join independently give:

```text
git_renames 3011 frozen_rename_sources 0 frozen_rename_dests 0
executed_fs_join 3029 held_fs_join 279
```

Thus the memo's 93/64/3 table, 0/160 execution statement, and 279-held arithmetic are correct. The
representative KEEP LIVE references also match manifest records (for example `decisions.md:51`,
`status.md:308`, `status.md:272`). The three DEFER rows have both `C7-release-gating (prep §5)` and
`strict-link-acceptance-pending-signature` holds.

The four C1 sources are absent and all four `docs/history/legacy-plans/` destinations exist, in commit
`f08c461`; `memdio-issues.md` remains at root with no `docs/history/memdio-issues.md`, consistent with
C2 option A producing no move row. The flat summary remains 2,453 bytes with SHA-256
`10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922`.

## 2. Required change 1 — correct the signature and actual hold predicate

Memo lines 13, 26, 31, and 33 currently use the static manifest fields
`approval_status="HOLD — PENDING USER SIGN-OFF"`, `holds=["strict-link-acceptance-pending-signature"]`,
and `signature.approval_date=null` to say that the 93 were not moved because signature is still
outstanding. That is not the execution evidence.

The detached signature exists and verifies:

```text
$ sha256sum plans/c3-archive-manifest.json
bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab  plans/c3-archive-manifest.json
$ cat /home/node/tmp/opencode/c3-final-manifest.sha256
bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab  plans/c3-archive-manifest.json
```

`decisions.md:333-336` explicitly records **USER SIGNED** for that hash and then orders an
external-reference search; any ARCHIVE row found there is **NOT to be moved**. The signed manifest's
own `signature.binding` is `detached`, so `approval_date: null` is not proof that this detached user
signature is absent. Moreover, the same pending-status/hold fields occur on all 3,308 ARCHIVE rows,
including the 3,029 already executed, so they cannot explain the selective hold.

The actual hold evidence is `plans/c3-external-refs-s35.json` and
`plans/c3-external-hold-list-s35.md`: 279 rows held, 3,029 eligible, with every one of the frozen 93
present in the held set:

```text
external refs: rows_searched=3308 rows_held=279 rows_eligible_to_move=3029
frozen_archive 93 external_held 93 external_eligible 0
manifest_sha_matches True
```

**Required edit:** retain the 93 count, but explain that they remained live under the user's
external-reference hold order (with any separate strict-link acceptance still applicable), not merely
because `approval_date` is null. Remove the blanket “user sign-off outstanding” inference. Revise
option B's prerequisites to name resolution/review of the external references plus the applicable link
gate; keep the 3 DEFER rows user-gated and keep C5 acceptance blocked by the red strict gate. Do not
invent a requirement for a second global signature unless a governing record explicitly requires one.

## 3. Required change 2 — specify all 3,029 executed rows and their evidence

`git show e6e42d8 --name-status -M --format=` yields **3,011**, not 3,029, rename records. The other
18 executed rows were originally untracked and moved by plain `mv`; their destinations appear as
additions rather than Git rename pairs. Joining the signed rows to source/destination existence and the
commit gives the exact partition:

```text
executed 3029
  tracked pre-move:   3011
  untracked pre-move:   18
held 279
  tracked pre-move:    273
  untracked pre-move:    6
executed_git_rename_dest 3011 executed_plain_add_dest 18 executed_other 0
```

Therefore the current phrase “Rows = e6e42d8's committed renames” is incomplete if read literally, and
“≈3033+” hides the required set arithmetic. The mover log at
`/home/node/tmp/opencode/c3-archive-move.log.json` contains summary JSON records, not a per-file
source/destination log; the memo does not identify another concrete per-file log.

**Required edit:** define the C3 basis as exactly **3,029 executed signed rows = 3,011 tracked Git
renames + 18 originally-untracked plain moves**, with 279 held rows excluded. Cite an authoritative
per-file derivation (signed manifest rows joined to the commit and current source/destination state) or
an actual per-file execution log; do not imply that Git rename output alone covers all 3,029. State how
V2's required per-file log will represent both tracking classes. With four C1 moves and no C2/C4 move
rows, the resulting move-manifest basis is exactly **3,033 rows** before any separately approved
change, not an approximate count.

## 4. Required change 3 — replace the “same schema” claim and complete V4 impact

The actual C3 set does not fit the current C5 manifest contract unchanged. I tested every executed row
against `MANIFEST_LINE_RE`, `SCOPE_VOCAB`, basename equality, and wildcard checks from the reviewed C5
validator:

```text
executed 3029
markdown 3020 non_markdown 9
current_manifest_regex_valid 3020
full_parse_predicates_valid 3004 invalid 25
scopes with values outside C5 vocabulary: 17 rows
  phase5=1 phase6=2 phase6-c2=9 phase6-c4=1 phase6-c5=1 phase6-c6=1 other=2
```

The nine non-Markdown paths are six `.txt` files, two `.py` files, and the literal unusual filename
``plans/work-p5-c6-exit-claims-s26.md`,content:``. Sixteen additional Markdown rows have out-of-vocabulary
scopes (one other out-of-scope row is non-Markdown, giving the union of 25 rejected rows). This is not
“same schema, bigger set.”

**Required edit:** specify a reviewed schema/scope mapping for all 3,029 actual rows and corresponding
parser/validator amendments and edge-case tests. Do not silently drop the 25 incompatible rows or
self-approve new scope vocabulary. V1 postmove/manifest parsing and V2/V3 inputs must be included in
this impact analysis, not described as unchanged solely because prep-table parsing still works.

The §7 rewrite impact is also missing. All 69 rewrite-row file paths are prep-move **source** paths and
all 69 still exist there; all 160 frozen sources remain live and none of their archive destinations
exists. Applying R1/R2 archive-depth rewrites to those live files would be incorrect. The current V4
cannot simply be run unchanged against the old 69-row approved table after option A.

**Required edit:** reconcile §7 and V4 with the new dispositions: defer inapplicable rewrites for files
that remain live, derive any required rewrite evidence from the actual executed set, and preserve the
independently required C6 typo/source repairs where applicable. Complete the validator-impact
paragraph for V3 hash authority, V4 rewrites, and V5 pre/post evidence, alongside V1/V2/V6/V7. The V7
“protected list unaffected” statement is supported by my join (0 of the 94 protected paths intersects
the 3,029 executed sources or destinations), so that part can remain with evidence.

## 5. Required change 4 — distinguish captured baseline 392 from the live gate

The memo correctly quotes the signed manifest and C5 captured baseline as `OK=594 WARN=0 FAIL=392`, but
line 33 presents FAIL=392 as the current open count. Counts have drifted in this shared worktree. At
review time the actual strict command was:

```text
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_relative_links.py --root . --strict
OK=608  WARN=0  FAIL=400
live_strict_link_checker_rc=2
```

**Required edit:** label 392 explicitly as the historical signed/C5 captured baseline and either cite a
fresh count with its capture command/time or state only that the current strict gate is red. The red
status and the conclusion that C5 acceptance remains blocked are unchanged.

## 6. Scope and hygiene

The memo is 45 lines and is untracked at its declared path. No tracked checker or source edit is
attributable to this memo stream. Scoped checks:

```text
$ git status --short -- plans/work-p6-c5-c3-reconcile-s40.md
?? plans/work-p6-c5-c3-reconcile-s40.md
$ git diff --check -- plans/work-p6-c5-c3-reconcile-s40.md
<empty>
memo_diff_check_rc=0
```

The shared worktree contains unrelated concurrent changes; this review did not alter them. The memo's
flat-summary integrity claim and read-only scope are consistent with my checks.

## Final decision

**CHANGES_REQUESTED.** Preserve the correct 93/64/3 census and the actual-executed-moves
recommendation, but correct sections 1–3 of the memo as listed above before treating it as a governing
reconciliation: use the real detached-signature/external-hold evidence, account for all 3,029 C3 moves,
specify the 3,033-row schema and V1–V7 impacts accurately, and distinguish baseline 392 from the live
red gate.

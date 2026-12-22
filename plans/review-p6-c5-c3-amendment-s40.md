# Review — C5 governing-plan C3 amendment (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date:** 2026-12-20  
**Assigned developer:** `49142bfb` (replacement for `c01f0e2f`)  
**Reviewed artifacts:** `plans/work-p6-c5-c3-amendment-s40.md`,
`plans/phase6-c5-prep-s23.md`, `plans/phase6-execution-plan.md`

The central §2 replacement is mechanically sound: the unchanged parser returns exactly the 3,020 valid
Markdown moves, all 3,029 executed moves are accounted for, row metadata matches the signed manifest
and archive bytes, the historical 160 rows are preserved but non-parsed, and the unchanged validator
suite passes 94/94 in an isolated copy without parent Git metadata. The amendment nevertheless is not
coherent enough to govern execution: current signature status is contradicted in the amended plan and
report, §2.3 gives the wrong scope total, and §§9–14 still command pre-execution moves and all 69
legacy rewrites. The report also names the wrong developer.

This review changed no source or governing file. Its only repository output is this review file.
Isolated test outputs were written under `/home/node/tmp/opencode/`.

## 1. Authority and signature evidence

`decisions.md:410-417` records vote `v1797778932`, decision **A**, 3 A / 0 B / 0 C: use the actual
executed set, amend prep §2 and the execution plan with dated supersession, leave 93 held / 64 KEEP
LIVE / 3 DEFER unmoved, then C5 draft-first → C6. The amendment follows that set-level authority.

`decisions.md:333-335` records **USER SIGNED** for the C3 manifest. Independent verification:

```text
$ sha256sum plans/c3-archive-manifest.json
bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab  plans/c3-archive-manifest.json
```

The detached sidecar contains the same hash. The actual execution-time hold search has 279 held and
3,029 eligible rows. Thus the signed manifest is not awaiting global user sign-off; the held rows and
C7-gated rows retain their separate controls.

## 2. Independent §2 parser and executed-set verification

I imported the unchanged `plans/phase6-c5-validator/validator.py` with
`PYTHONDONTWRITEBYTECODE=1`, called `parse_frozen_c3` on the amended prep, and joined its rows to the
signed manifest, current source/destination state, archive content, and `e6e42d8` name-status records.
The heredoc exited 0 with:

```text
parsed_rows 3020 ids_contiguous True
parsed_unique_pairs 3020 expected_md_rows 3020 set_exact True omitted 0 extra 0
executed_total 3029 non_manifest 9 non_manifest_suffixes {'.txt': 6, '.py': 2, 'malformed_md': 1}
all_sources_absent True all_destinations_present True
legal_basenames True basename_matches True
tracking_census {('yes', '—'): 3011, ('no', '??'): 9}
tracking_matches_manifest True
sha_matches_signed True
sha_matches_archive_bytes 3020 of 3020
lines_match_archive_bytes 3020 of 3020
out_of_vocab_md 16 by_scope {'phase5': 1, 'phase6': 2, 'phase6-c2': 9,
  'phase6-c4': 1, 'phase6-c5': 1, 'phase6-c6': 1, 'other': 1}
scope_vocab_all True scope_census {'phase-specific': 16, 'review': 780, 'work': 2224}
scope_mapping_correct True
c1_rows 4 c2_contingent_rows 1 protected 94 rewrite_rows 69
historical_old_new 160 160 row_lines_identical True
parser_rc=0
```

The Git/plain-move partition independently reproduced:

```text
git_partition 3011 18 plain_dest_additions 18 plain_untracked 18
plain_classes {'md': 9, 'txt': 6, 'py': 2, 'malformed_md': 1}
```

Therefore the 3,029 accounting is complete: 3,011 tracked `.md` renames plus 9 valid untracked `.md`
moves form the 3,020 parsed rows; 6 `.txt`, 2 `.py`, and the literal malformed
`plans/work-p5-c6-exit-claims-s26.md`,content:` are explicitly listed in §2.4 and are not silently
dropped. The malformed path is not a parsed manifest row.

The 160 historical body rows are byte-for-byte equal to `HEAD:plans/phase6-c5-prep-s23.md`; only the
header changes to prevent parsing. C1 parses to four rows, C2 remains a single contingent row but is
inactive under closed option A, and the protected set remains 94. C4 remains live-only and disjoint
from the executed archive set.

The report's before/after hashes reproduce:

```text
prep before  b44c6545fa22b7436b92be5303e468a24d47660a538e78c4b7062499a35d9b48
prep after   f88abc48411ea927394563e76965d974d011803e6eae17f5c83018142d2bf048
plan before  572c8b52201974b0fe6a2b9892b3a80316a5df0f97793423029fe6483745de3b
plan after   6aa6b66f7eac2e835b09ea826ec39954f87a89bef0ed4de48232b42f4f593f32
report       aeb3b4b5d3d5d85c15aad2ec61cb1548d2bfc56afde4e25e496657d861c2e466
validator    dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632
```

## 3. Independent isolated validator run

At `2026-12-20T15:51:47Z`, I copied only `plans/phase6-c5-validator/` to
`/home/node/tmp/opencode/review-c5-amendment-iso.dG1Lqo`. Neither that directory nor its parents had
`.git` metadata. The copied validator hash matched the working-tree validator above.

```text
$ PYTHONDONTWRITEBYTECODE=1 python3 /home/node/tmp/opencode/review-c5-amendment-iso.dG1Lqo/tests/run_tests.py
Total: 94  Passed: 94  Failed: 0
All tests PASSED
```

Start `2026-12-20T15:51:47Z`; end `2026-12-20T15:51:49Z`; **exit 0**. The generated isolated JSON
also reports `passed=94`, `failed=0`. This establishes regression-suite health, not coherence of the
amended real-tree procedure.

`git diff --exit-code` over the validator, C3 manifest, summary, reference manifest, and `scripts/`
returned 0. The summary remains SHA-256
`10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922`.
Both scoped and full `git diff --check` returned 0. The amendment's two tracked targets match the
allowed scope; unrelated pre-existing modifications to `decisions.md`, `status.md`, and
`phase5-results/*` remain in the shared worktree and are not attributed to this amendment.

## 4. Required change 1 — remove current-signature falsehoods and stale citation

- Prep §2.2 line 3097 still says `approval_status: HOLD — PENDING USER SIGN-OFF` without identifying
  it as a stale pre-signature snapshot field. This directly contradicts the amendment's own signed
  status. State that the manifest was user-signed at s35 and that the 93 remained live because they
  are in the execution-time 279-row external-reference hold set, with any separate strict-link
  acceptance still applicable.
- Prep line 3099 and report line 43 say the DEFER rows have “pending signature.” Preserve their C7 /
  user-gated status, but do not imply that the already-signed global manifest lacks user sign-off.
- Report lines 110-112 cite reconcile memo “line 33” as saying sign-off is outstanding. Current rev2
  lines 19-21 explicitly say the manifest is signed and sign-off is not outstanding; line 33 is about
  `s34` artifacts. Remove this stale accusation or cite the superseded revision precisely.

These corrections must not move or re-gate the 93/64/3 rows contrary to closed vote A.

## 5. Required change 2 — correct the §2.3 scope total

Prep §2.3 line 3117 says **7** mapped rows and **3,013** unchanged rows. It has counted the seven
out-of-vocabulary labels, not rows. Independent parsing gives **16** mapped `.md` rows and **3,004**
unchanged rows, exactly as the report correctly states. Change the prep totals to 16 and 3,004 and
retain the per-label census so the seven-category table cannot be mistaken for a row count.

## 6. Required change 3 — reconcile the post-execution procedure and V1–V7

The executed-set amendment cannot leave the old pre-execution instructions binding:

1. **§9 lines 3639-3647** still require live-tree V1 preflight, C3 move execution, and exactly 69
   rewrites. All C1/C3 sources are absent and destinations exist, so unchanged V1 preflight fails
   closed; rerunning moves also contradicts “nothing moves again.” The statement “`mv` for the nine
   untracked ones” is additionally incomplete: there were 18 untracked moves, 9 valid Markdown plus
   9 non-manifest artifacts. Replace these steps with a draft-first, post-execution procedure and a
   separately reviewed validation route/fixture for historical preflight semantics.
2. **V2 lines 3684-3692** requires `/tmp/opencode/c3-executed-moves.tsv`; neither that path nor the
   approved `/home/node/tmp/opencode/` equivalent exists. It also requires every evidence set to equal
   the manifest even though the executed set has 3,029 rows and the manifest grammar admits 3,020.
   Specify authoritative per-file evidence for 3,011+18 and an explicit fail-closed reconciliation of
   the nine summary-only artifacts; do not claim the existing summary JSON is a per-operation TSV.
3. **§7/V4 and §9** still mandate all 69 frozen rewrites. All 69 source files remain live. Defer the
   68 move-dependent R1/R2/R3 rewrites, regenerate any rewrite evidence needed by the actual executed
   set, and preserve the independent R4/C6 typo repair. R4 row 69's old typo is still present at
   `plans/phase3-linux-targets.md:320`; it must not disappear under a blanket deferral. Update V4's
   exact-set/oracle assertions and §13's “any rewrite row missing/extra” blocker consistently.
4. **Execution-plan row 11** says preserving filenames means “refs still resolve.” Leaf moves preserve
   basenames but do not guarantee parent-relative or inbound link resolution. Replace that assurance
   with verification/remediation through the actual executed-set evidence and absolute gate.
5. **§11 line 3734** still calls `OK=132 FAIL=86` today's state. Label it as its historical capture or
   replace it with a freshly measured, dated result; retain the absolute `FAIL=0 WARN=0` acceptance
   rule unchanged.

Also make §§13–14 consistent with the revised rewrite and no-new-moves procedure. Draft-first C5,
append-only flat-summary ownership, and final acceptance only after C6 and a green strict gate are
otherwise coherent and must remain.

## 7. Required change 4 — correct report attribution

Report line 3 names developer `3d3fc688`, while this amendment was assigned to replacement developer
`49142bfb` (for `c01f0e2f`). Correct the author field or add an explicit, evidenced authorship/handoff
statement. The audit report should not attribute this amendment to the reconcile-memo developer.

## Final decision

**CHANGES_REQUESTED.** The 3,020-row parser result, complete 3,029-move accounting, metadata,
historical snapshot, unchanged protected artifacts, and isolated 94/94 suite are approved evidence.
Before governing C5, correct current signature language and stale citations, change §2.3's totals to
16/3,004, rewrite the stale pre-execution/V2/V4 instructions while preserving R4/C6 and the absolute
gate, and fix report authorship.

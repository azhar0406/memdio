# C4 validator test results (s39, rev 2)

- suite: p6-c4-validator-s39 rev2
- UTC start/end: 2026-12-20T08:13:49Z .. 2026-12-20T08:13:50Z
- root: /home/node/work/memdio | branch: phase6-archive | HEAD: 34e5801e3853b8640c4e6ff9136c6b0827808951
- python: Python 3.11.2 | validator: /home/node/work/memdio/plans/phase6-c4-validator/validator.py (sha256 431cd7199a8815d204baffb4b63612e4eac8725766b65bdbcd3be5d4c364f592)
- working tree: 0 staged, 8 unstaged, 27 untracked entries (full `git status --porcelain` in JSON)
- invalidation: any change to validator, fixture, input doc, authorization or
  acceptance rule invalidates these results and requires a re-run (RC4 rule).

| case | purpose | expected exit | actual exit | expected fails | actual fails | verdict |
|---|---|---:|---:|---|---|---|
| positive_post_addendum | approved block applied: must pass | 0 | 0 | 0 | 0 | PASS |
| positive_decision_id | P6 via parsed decision ID verified in designated record | 0 | 0 | 0 | 0 | PASS |
| pre_addendum_sim | simulated pre-addendum copy on frozen baseline: fail closed | 1 | 1 | 10 | 10 | PASS |
| live_direct_pre | validator vs live tree; recheck §4 already amended (P6 passes) | 1 | 1 | 9 | 9 | PASS |
| usage_missing_date_arg | missing --execution-date is a usage error | 2 | 2 | 0 | 0 | PASS |
| usage_impossible_exec_date | --execution-date 2026-02-30 is a usage error | 2 | 2 | 0 | 0 | PASS |
| usage_unknown_flag | unknown flag is a usage error | 2 | 2 | 0 | 0 | PASS |
| missing_plan_file | PLAN path absent: IO error | 2 | 2 | 0 | 0 | PASS |
| missing_recheck_file | RECHECK path absent: IO error | 2 | 2 | 0 | 0 | PASS |
| missing_decisions_file | DECISIONS path absent: IO error | 2 | 2 | 0 | 0 | PASS |
| not_utf8_input | invalid UTF-8 bytes: exit 2, decode failure reported | 2 | 2 | 0 | 0 | PASS |
| access_err_plan_is_dir | PLAN is a directory (EISDIR, not ENOENT) | 2 | 2 | 0 | 0 | PASS |
| access_err_root_is_file | ROOT is a regular file (ENOTDIR) | 2 | 2 | 0 | 0 | PASS |
| access_eacces_mock | mock EACCES on duplicate path (unreadable, not absent) | 2 | 2 | 0 | 0 | PASS |
| duplicates_present | duplicate + copy dir still present: P1/P2/P8c fail | 1 | 1 | 3 | 3 | PASS |
| dangling_symlink | duplicate as dangling symlink: fail-closed present | 1 | 1 | 2 | 2 | PASS |
| altered_addendum | one-word alteration inside the block fails byte-compare | 1 | 1 | 1 | 1 | PASS |
| duplicate_addendum | second copy of the block: uniqueness cascade fails | 1 | 1 | 9 | 9 | PASS |
| malformed_date | 2026-02-30 inside the block: invalid date + byte diff | 1 | 1 | 3 | 3 | PASS |
| stale_date | valid but stale block date vs captured execution date | 1 | 1 | 1 | 1 | PASS |
| misplaced_addendum | block after the Blocked heading: placement fails | 1 | 1 | 1 | 1 | PASS |
| glued_no_trailer | block glued to the heading: placement fails | 1 | 1 | 1 | 1 | PASS |
| p9_extra_blank_before | extra blank between table and block: placement fails | 1 | 1 | 1 | 1 | PASS |
| p9_intervening_content | intervening line between table and block: placement fails | 1 | 1 | 1 | 1 | PASS |
| fifth_d5_line | extra D5 statement breaks frozen-line preservation | 1 | 1 | 1 | 1 | PASS |
| copies_remain_plan | unqualified 'copies remain': P7a fail + P7b diagnostic | 1 | 1 | 1 | 1 | PASS |
| mapping_only_substring | 'mapping decision' substring cannot satisfy P6 | 1 | 1 | 1 | 1 | PASS |
| wrong_section_id | exact amendment text outside recheck section 4: P6 fails | 1 | 1 | 1 | 1 | PASS |
| p6_negated_markers | negated non-replacement prose in §4 must not pass | 1 | 1 | 1 | 1 | PASS |
| p6_altered_replacement | one-word change to the frozen §4 amendment fails | 1 | 1 | 1 | 1 | PASS |
| bytes_crlf_addendum | CRLF bytes in the addendum block fail byte-compare | 1 | 1 | 1 | 1 | PASS |
| bytes_crlf_historical | CRLF byte on a frozen historical line fails P5 | 1 | 1 | 1 | 1 | PASS |
| bytes_mixed_endings | mixed endings in block + historical line fail both | 1 | 1 | 2 | 2 | PASS |
| tampered_selfhash | tampered frozen-hash constant refuses (exit 2) | 2 | 2 | 0 | 0 | PASS |
| version_flag | --version prints version | 0 | 0 | 0 | 0 | PASS |

## Inputs (path / bytes / sha256)

```
431cd7199a8815d204baffb4b63612e4eac8725766b65bdbcd3be5d4c364f592  13643  plans/phase6-c4-validator/validator.py
10dbc2651bce5a0e088a4453eeb002b61730275a26965f77dbb2bb2d8f4440a2  7245  plans/phase6-c4-validator/tests/build_s39.py
ee5e5c47672e84f37ae972c427c37819d50b9e1e4a59e146c78b7f23d373fbce  15914  plans/phase6-c4-validator/tests/run_tests.py
997c9545ebcb96db87d05939d4cf150d97da5411ee4e700a440d0e8a2c3fbc93  977  plans/phase6-c4-validator/tests/mock_eacces.py
ca80101c98b9e65e1679e2a0ae124eaf4a9efa38c763b5c64e5acab003ca4938  9716  plans/phase6-c4-validator/tests/validator_template.py.tmpl
6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b  13200  plans/phase-plan.md
260e6b63a9ae564892d195d4140c75d7fa23820286442ef775e241d8775cf594  20874  plans/stale-claims-recheck.md
3150c0eece2624bf558027dc5e29a7f01cd406e97959b55786758e39cf0f04d1  54961  decisions.md
e7ade60d3552d350b7aeab06d8595f7b507d4dafbbdfb8db5f6bc03a8897d8f2  18034  plans/phase6-c4-execution-checklist-fix-s24.md
565d48110cf20340e3c6cbdf487d3aac2e79d5b4b669842a5a6790718e30311c  72  plans/phase6-c4-validator/tests/fixtures/decisions_missing.md
097c7260f5e0c211e97ecb3a7b7967ef34065b57ac80c0ea030a7775926594dc  106  plans/phase6-c4-validator/tests/fixtures/decisions_ok.md
1173f6a40fae042bbd9019f46fdab24e867e7f67cc1545874995984470266759  32  plans/phase6-c4-validator/tests/fixtures/fs_clean/.keep
14bca160a84ec9e8e5b25cb86ec8b0945f870b8781c8e94ef883b58d27b508db  8  plans/phase6-c4-validator/tests/fixtures/fs_present/.cao-tasks/20261205-phase0-resume/.keep
6b0128922bde8021a34ca265a8a34b7aa65d55769c0a61157e554be7d3e46822  33  plans/phase6-c4-validator/tests/fixtures/fs_present/e6-gate-run-checklist-draft.md
cf416d3f75bf1a751746d83a541238c6b2fa6dd83c3834f3be35d5dfdba075bb  14560  plans/phase6-c4-validator/tests/fixtures/plan_altered_addendum.md
189c6034e3d59c1473adb20a102cc7ab5cff9157b2a33423c02674daee2df3dc  14617  plans/phase6-c4-validator/tests/fixtures/plan_copies_remain.md
0130718077358d82a6bc8060a7e025cee2f93ea202a177264fe2f84fe1044583  14574  plans/phase6-c4-validator/tests/fixtures/plan_crlf_addendum.md
8365f70f4f7a2541c8a2783b1433614b412594ba613bb4233bd198c4361dda4c  14561  plans/phase6-c4-validator/tests/fixtures/plan_crlf_historical.md
1de562a77f8c3329e85dc0455cc123b516846a292059a55786b0192d40a5a74b  15921  plans/phase6-c4-validator/tests/fixtures/plan_dup_addendum.md
d38c9ce6b8113110232c30181cfa13995bfc6a7b64af469f5b3d415710e5955c  14561  plans/phase6-c4-validator/tests/fixtures/plan_extra_blank.md
28383bdff3f9ab16932122f1c80ffab2a84462c4dc35dbc0a63a0030a0a93320  14602  plans/phase6-c4-validator/tests/fixtures/plan_fifth_d5.md
832c9e7b27fa6a36c1d57b975e8ac7748deef577892318c6a1f80d8bd100b920  14559  plans/phase6-c4-validator/tests/fixtures/plan_glued.md
dfd3bd8e6d8b6d84d06afd58154a718a16cc83d4c6a9203768befa17a436ce07  14584  plans/phase6-c4-validator/tests/fixtures/plan_intervening.md
db5d6e5306d4aac161998e6f7a5b317e1d055393127f6887efd76fce6300a2c0  14560  plans/phase6-c4-validator/tests/fixtures/plan_malformed_date.md
fd9cc5d8bca0b9cb33cb1f16741cc1a23c09987a8fb96d1ea1b9c67215d129ec  14561  plans/phase6-c4-validator/tests/fixtures/plan_misplaced.md
87aa48830b6dfc8ff590c3173d9114d2c190113dd0b18a62461da3632639b728  14562  plans/phase6-c4-validator/tests/fixtures/plan_mixed_endings.md
ce964b16c8c0d5f5c8d72544ca079d355c3d0ac4e1f089b741b60c32ab7374da  904  plans/phase6-c4-validator/tests/fixtures/plan_not_utf8.bin
21fe8781239caa241ecb81afa646509ee1174c865765708516fea376065bdfbb  14560  plans/phase6-c4-validator/tests/fixtures/post_plan.md
6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b  13200  plans/phase6-c4-validator/tests/fixtures/pre_plan.md
699a39b92a4045249f14b9d0db3e8f52be626f477d2d04119ac6082128b88451  20874  plans/phase6-c4-validator/tests/fixtures/recheck_altered_replacement.md
260e6b63a9ae564892d195d4140c75d7fa23820286442ef775e241d8775cf594  20874  plans/phase6-c4-validator/tests/fixtures/recheck_amended.md
d8cb406308b0f2c9cfcdfdba13b7f208e2be9a9ff47522ae24d8dd62b98870d7  19995  plans/phase6-c4-validator/tests/fixtures/recheck_live.md
938e228ad56875cfe435fb3ccad561496a7e849986e8ec2907a1f70768fd3766  20086  plans/phase6-c4-validator/tests/fixtures/recheck_negated.md
102a2b7091bec6f6157db4cea41f2189e024a984c8dedb1d84346320649ac749  20090  plans/phase6-c4-validator/tests/fixtures/recheck_unrelated.md
608841de39e3eb28bdc7bbe52f75d382ca39e350ba53bf8cf64d87c690071e0e  21713  plans/phase6-c4-validator/tests/fixtures/recheck_wrong_section.md
2fa094a71c4db3487671e0e47c06e35146c20603ae81fd2a7b37b60066d4585d  16  plans/phase6-c4-validator/tests/fixtures/seed.txt

```

## Filesystem absence/error evidence (lstat)

```
ENOENT(absent)  /home/node/work/memdio/e4-auth-runbook-path-consistency-review.md
ENOENT(absent)  /home/node/work/memdio/e6-gate-run-checklist-draft.md
ENOENT(absent)  /home/node/work/memdio/manifest-pending-recheck.md
ENOENT(absent)  /home/node/work/memdio/.cao-tasks/20261205-phase0-resume
ENOENT(absent)  /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean/e4-auth-runbook-path-consistency-review.md
ENOENT(absent)  /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean/e6-gate-run-checklist-draft.md
ENOENT(absent)  /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean/manifest-pending-recheck.md
ENOENT(absent)  /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean/.cao-tasks/20261205-phase0-resume
```

## Per-case command output

### positive_post_addendum (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=0
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: PASS

--- stderr ---
(empty)
````

### positive_decision_id (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_unrelated.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=0
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: PASS

--- stderr ---
(empty)
````

### pre_addendum_sim (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/pre_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_live.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
FAIL P4a exactly one addendum block  count=0
FAIL P4b addendum block bytes match approved block  no single block
FAIL P4c addendum date is a real calendar date  no single block
FAIL P4d addendum date equals captured execution date  no single block
PASS P5 frozen D5 historical lines preserved exactly
FAIL P6 recheck section 4 exact approved amendment or verified decision reference  section4_exact=False actual_sha=41dd0a19d759 expected_sha=d62256d54fac parsed_ids=[] unverified=[]
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
FAIL P8a addendum names e4-auth-runbook-path-consistency-review.md
FAIL P8a addendum names e6-gate-run-checklist-draft.md
FAIL P8a addendum names manifest-pending-recheck.md
FAIL P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
FAIL P9 addendum at approved insertion point with approved context  start=-1 end=-1 heading=58 table_end=56
RESULT: FAIL ['P4a exactly one addendum block', 'P4b addendum block bytes match approved block', 'P4c addendum date is a real calendar date', 'P4d addendum date equals captured execution date', 'P6 recheck section 4 exact approved amendment or verified decision reference', 'P8a addendum names e4-auth-runbook-path-consistency-review.md', 'P8a addendum names e6-gate-run-checklist-draft.md', 'P8a addendum names manifest-pending-recheck.md', 'P8b absence claims qualified in block', 'P9 addendum at approved insertion point with approved context']

--- stderr ---
(empty)
````

### live_direct_pre (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --root .
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=.
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
FAIL P4a exactly one addendum block  count=0
FAIL P4b addendum block bytes match approved block  no single block
FAIL P4c addendum date is a real calendar date  no single block
FAIL P4d addendum date equals captured execution date  no single block
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
FAIL P8a addendum names e4-auth-runbook-path-consistency-review.md
FAIL P8a addendum names e6-gate-run-checklist-draft.md
FAIL P8a addendum names manifest-pending-recheck.md
FAIL P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
FAIL P9 addendum at approved insertion point with approved context  start=-1 end=-1 heading=58 table_end=56
RESULT: FAIL ['P4a exactly one addendum block', 'P4b addendum block bytes match approved block', 'P4c addendum date is a real calendar date', 'P4d addendum date equals captured execution date', 'P8a addendum names e4-auth-runbook-path-consistency-review.md', 'P8a addendum names e6-gate-run-checklist-draft.md', 'P8a addendum names manifest-pending-recheck.md', 'P8b absence claims qualified in block', 'P9 addendum at approved insertion point with approved context']

--- stderr ---
(empty)
````

### usage_missing_date_arg (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR --execution-date is required (usage: c4-validator --execution-date YYYY-MM-DD [--plan P] [--recheck P] [--decisions P] [--root DIR])

--- stderr ---
(empty)
````

### usage_impossible_exec_date (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-02-30 --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR invalid --execution-date '2026-02-30': day is out of range for month

--- stderr ---
(empty)
````

### usage_unknown_flag (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean --nope
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
(empty)
--- stderr ---
usage: c4-validator [-h] [--execution-date YYYY-MM-DD] [--plan PLAN]
                    [--recheck RECHECK] [--decisions DECISIONS] [--root ROOT]
                    [--version]
c4-validator: error: unrecognized arguments: --nope

````

### missing_plan_file (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/does-not-exist.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_live.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR cannot read plan '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/does-not-exist.md': [Errno 2] No such file or directory: '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/does-not-exist.md'

--- stderr ---
(empty)
````

### missing_recheck_file (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/nope-recheck.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR cannot read recheck '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/nope-recheck.md': [Errno 2] No such file or directory: '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/nope-recheck.md'

--- stderr ---
(empty)
````

### missing_decisions_file (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_live.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/nope-decisions.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR cannot read decisions '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/nope-decisions.md': [Errno 2] No such file or directory: '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/nope-decisions.md'

--- stderr ---
(empty)
````

### not_utf8_input (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_not_utf8.bin --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_live.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR plan '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_not_utf8.bin' is not valid UTF-8: 'utf-8' codec can't decode byte 0xff in position 900: invalid start byte

--- stderr ---
(empty)
````

### access_err_plan_is_dir (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_live.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR cannot read plan '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures': [Errno 21] Is a directory: '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures'

--- stderr ---
(empty)
````

### access_err_root_is_file (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_live.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/seed.txt
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/seed.txt
ERROR cannot stat '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/seed.txt/e4-auth-runbook-path-consistency-review.md': [Errno 20] Not a directory: '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/seed.txt/e4-auth-runbook-path-consistency-review.md' (absence is ENOENT only)

--- stderr ---
(empty)
````

### access_eacces_mock (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/tests/mock_eacces.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
ERROR cannot stat '/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean/e4-auth-runbook-path-consistency-review.md': [Errno 13] Permission denied (mock EACCES on duplicate path) (absence is ENOENT only)

--- stderr ---
(empty)
````

### duplicates_present (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_present
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_present
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
FAIL P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
FAIL P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
FAIL P8c filesystem state matches block absence claims  present=['e6-gate-run-checklist-draft.md', '.cao-tasks/20261205-phase0-resume']
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P1 absent: e6-gate-run-checklist-draft.md', 'P2 .cao-tasks/20261205-phase0-resume absent', 'P8c filesystem state matches block absence claims']

--- stderr ---
(empty)
````

### dangling_symlink (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:49Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_dangling
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_dangling
FAIL P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
FAIL P8c filesystem state matches block absence claims  present=['e4-auth-runbook-path-consistency-review.md']
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P1 absent: e4-auth-runbook-path-consistency-review.md', 'P8c filesystem state matches block absence claims']

--- stderr ---
(empty)
````

### altered_addendum (PASS, 2026-12-20T08:13:49Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_altered_addendum.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
FAIL P4b addendum block bytes match approved block  first-diff-line=14
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P4b addendum block bytes match approved block']

--- stderr ---
(empty)
````

### duplicate_addendum (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_dup_addendum.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
FAIL P4a exactly one addendum block  count=2
FAIL P4b addendum block bytes match approved block  no single block
FAIL P4c addendum date is a real calendar date  no single block
FAIL P4d addendum date equals captured execution date  no single block
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
FAIL P8a addendum names e4-auth-runbook-path-consistency-review.md
FAIL P8a addendum names e6-gate-run-checklist-draft.md
FAIL P8a addendum names manifest-pending-recheck.md
FAIL P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
FAIL P9 addendum at approved insertion point with approved context  start=-1 end=-1 heading=72 table_end=56
RESULT: FAIL ['P4a exactly one addendum block', 'P4b addendum block bytes match approved block', 'P4c addendum date is a real calendar date', 'P4d addendum date equals captured execution date', 'P8a addendum names e4-auth-runbook-path-consistency-review.md', 'P8a addendum names e6-gate-run-checklist-draft.md', 'P8a addendum names manifest-pending-recheck.md', 'P8b absence claims qualified in block', 'P9 addendum at approved insertion point with approved context']

--- stderr ---
(empty)
````

### malformed_date (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_malformed_date.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
FAIL P4b addendum block bytes match approved block  first-diff-line=1
FAIL P4c addendum date is a real calendar date  day is out of range for month
FAIL P4d addendum date equals captured execution date  block=None captured=2026-12-17
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P4b addendum block bytes match approved block', 'P4c addendum date is a real calendar date', 'P4d addendum date equals captured execution date']

--- stderr ---
(empty)
````

### stale_date (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-18 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-18 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
FAIL P4d addendum date equals captured execution date  block=2026-12-17 captured=2026-12-18
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P4d addendum date equals captured execution date']

--- stderr ---
(empty)
````

### misplaced_addendum (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_misplaced.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
FAIL P9 addendum at approved insertion point with approved context  start=60 end=74 heading=58 table_end=56
RESULT: FAIL ['P9 addendum at approved insertion point with approved context']

--- stderr ---
(empty)
````

### glued_no_trailer (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_glued.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
FAIL P9 addendum at approved insertion point with approved context  start=57 end=71 heading=71 table_end=56
RESULT: FAIL ['P9 addendum at approved insertion point with approved context']

--- stderr ---
(empty)
````

### p9_extra_blank_before (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_extra_blank.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
FAIL P9 addendum at approved insertion point with approved context  start=58 end=72 heading=73 table_end=56
RESULT: FAIL ['P9 addendum at approved insertion point with approved context']

--- stderr ---
(empty)
````

### p9_intervening_content (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_intervening.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
FAIL P9 addendum at approved insertion point with approved context  start=58 end=72 heading=73 table_end=56
RESULT: FAIL ['P9 addendum at approved insertion point with approved context']

--- stderr ---
(empty)
````

### fifth_d5_line (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_fifth_d5.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
FAIL P5 frozen D5 historical lines preserved exactly  got=5
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P5 frozen D5 historical lines preserved exactly']

--- stderr ---
(empty)
````

### copies_remain_plan (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_copies_remain.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
FAIL P7a no unqualified 'copies remain' in phase plan (whole file)  lines=[201]
DIAG P7b plan L201: The copies remain in the archive (fixture P7a trigger).
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ["P7a no unqualified 'copies remain' in phase plan (whole file)"]

--- stderr ---
(empty)
````

### mapping_only_substring (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_unrelated.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_missing.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
FAIL P6 recheck section 4 exact approved amendment or verified decision reference  section4_exact=False actual_sha=156b4284dff0 expected_sha=d62256d54fac parsed_ids=['D-006'] unverified=['D-006']
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P6 recheck section 4 exact approved amendment or verified decision reference']

--- stderr ---
(empty)
````

### wrong_section_id (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_wrong_section.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_missing.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
FAIL P6 recheck section 4 exact approved amendment or verified decision reference  section4_exact=False actual_sha=41dd0a19d759 expected_sha=d62256d54fac parsed_ids=['D-006'] unverified=['D-006']
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P6 recheck section 4 exact approved amendment or verified decision reference']

--- stderr ---
(empty)
````

### p6_negated_markers (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_negated.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_missing.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
FAIL P6 recheck section 4 exact approved amendment or verified decision reference  section4_exact=False actual_sha=6cdaa14a4b5b expected_sha=d62256d54fac parsed_ids=['D-006'] unverified=['D-006']
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P6 recheck section 4 exact approved amendment or verified decision reference']

--- stderr ---
(empty)
````

### p6_altered_replacement (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_altered_replacement.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_missing.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
FAIL P6 recheck section 4 exact approved amendment or verified decision reference  section4_exact=False actual_sha=c9ca01616e55 expected_sha=d62256d54fac parsed_ids=['D-006'] unverified=['D-006']
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P6 recheck section 4 exact approved amendment or verified decision reference']

--- stderr ---
(empty)
````

### bytes_crlf_addendum (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_crlf_addendum.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
FAIL P4b addendum block bytes match approved block  first-diff-line=1
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P4b addendum block bytes match approved block']

--- stderr ---
(empty)
````

### bytes_crlf_historical (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_crlf_historical.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
FAIL P5 frozen D5 historical lines preserved exactly  got=4
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P5 frozen D5 historical lines preserved exactly']

--- stderr ---
(empty)
````

### bytes_mixed_endings (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/plan_mixed_endings.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=1
--- stdout ---
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=/home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
FAIL P4b addendum block bytes match approved block  first-diff-line=4
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
FAIL P5 frozen D5 historical lines preserved exactly  got=4
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: FAIL ['P4b addendum block bytes match approved block', 'P5 frozen D5 historical lines preserved exactly']

--- stderr ---
(empty)
````

### tampered_selfhash (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/tmp/opencode/c4val-s39/validator_tampered.py --execution-date 2026-12-17 --plan /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/post_plan.md --recheck /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/recheck_amended.md --decisions /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/decisions_ok.md --root /home/node/work/memdio/plans/phase6-c4-validator/tests/fixtures/fs_clean
(cwd: /home/node/work/memdio)
exit=2
--- stdout ---
ERROR internal self-check failed: embedded addendum bytes do not match the frozen hash

--- stderr ---
(empty)
````

### version_flag (PASS, 2026-12-20T08:13:50Z..2026-12-20T08:13:50Z)

````
$ /usr/bin/python3 /home/node/work/memdio/plans/phase6-c4-validator/validator.py --version
(cwd: /home/node/work/memdio)
exit=0
--- stdout ---
c4-validator 1.1.0-s39r2

--- stderr ---
(empty)
````


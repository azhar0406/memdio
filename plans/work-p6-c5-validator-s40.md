# Phase 6 C5 validator — stream s40, round-4 remediation report (rev 4)

Author: developer 3d3fc688 (C5 precondition-1 validator stream). Timestamp: 2026-12-20T13:54:09Z.
Branch `phase6-archive`, HEAD `6942817`. Artifacts uncommitted/untracked by design; no commits/tags.

## Verdict

**R4 groups 6, 8, 9, 10 closed; R3-closed groups 1-5,7 unchanged.** Suite: **94/94 PASS**, exit 0 —
in-tree and from an isolated copy (`/home/node/tmp/opencode/iso-c5-r4`, `git rev-parse --git-dir`
→ none, `isolated_rc=0`). Real-prep V1 parses the full prep and truthfully FAILs on filesystem
checks (rc=1); a missing authoritative input blocks with rc=2. All R4 probes from
`plans/review-p6-c5-validator-s40-r4.md` are now executed regression cases (prefix `R4-`).

## What changed since rev 3 (per review r4 group)

- **§6 / G4 — execution ownership.** `v4_rewrite_identity` no longer compares flat owner-equal sets.
  Rows are keyed by `num`; all shared fields must match; ownership predicate:
  submitted row with `owner_open=True` is **rejected** (open assignment is not an executed owner);
  against an authoritative OPEN approved row the submitted executed owner must be one of the
  documented alternatives (`C3`/`C4` for row 68, extracted from the open state); against a settled
  approved row owners must be equal. Independent approved/submitted wiring and all mismatch checks
  retained. New CLI cases: settled-C3 and settled-C4 positives (rc 0), unresolved-submitted and
  wrong-owner-C6 negatives (rc 1) — `R4-G4-CLI-*`.
- **§8 / G6 — proposed-only is forbidden evidence.** Proposed records are now a list (duplicates
  visible) and EVERY proposed record in the final summary is a failure — extra, coexisting with a
  complete settled set, proposed-only replacement, or duplicate — not an annotation. Settled-set
  comparison and mandatory link checks unchanged. CLI matrix additions: `R4-G6-CLI-proposed-coexisting-exit1`,
  `-proposed-only-replacement-exit1`, `-proposed-duplicate-exit1`, `-extra-settled-exit1`.
- **§9 / G7 — baseline-ranged hygiene + allowed/protected.** `v7_tree_hygiene` now REQUIRES a
  declared authoritative `baseline` (rev/range; CLI `--baseline`; missing → exit 2). Committed and
  worktree evidence = `git status --porcelain=v2 -z` ∪ `git diff --name-status -M -z <baseline> --`
  (NUL field walker; additions, modifications, deletions AND renames — both rename endpoints — not
  the old rename-only `--diff-filter=RM` scan). Both-direction approved-set checks retained. A
  protected∩allowed path may change ONLY when its exact authoritative content (evidence sha)
  matches the worktree bytes; every other protected modification still fails. New cases:
  committed-addition/-modification/-deletion negatives (rc 1), protected∩allowed exact-content
  positive (rc 0), protected∩allowed wrong-content negative (rc 1) — `R4-G7-*`.
- **§10 / G8 — explicit error class mandatory.** `TestCase` gained a ctor `expected_error`; the
  message-text `ERROR` inference is deleted (a defined error can never be inferred from arbitrary
  text). Direct exit-2 cases pass ONLY if a `ValidatorError` is raised AND the case declared
  `expected_error="ValidatorError"`; unspecified or mismatched class = FAIL (probe
  `R4-G8-unspecified-error-class-fails`). 22 pre-existing direct exit-2 cases annotated with the
  declared class. Incidental exceptions still FAIL with `actual_exit=None`, never masquerading as
  exit 2; CLI exits remain exact; fixtures remain hermetic temp Git repos.

## Commands, UTC stamps, outputs, exit codes (this round)

| # | Command | Result |
|---|---|---|
| 1 | `python3 plans/phase6-c5-validator/tests/run_tests.py` | `Total: 94  Passed: 94  Failed: 0`, rc=0 (13:5xZ) |
| 2 | `cp -a plans/phase6-c5-validator /home/node/tmp/opencode/iso-c5-r4/` → run suite there | 94/94, `isolated_rc=0`; `parent-git? none` |
| 3 | `python3 -m py_compile plans/phase6-c5-validator/validator.py` | COMPILE_OK |
| 4 | V1 preflight vs real prep + `--c2-decisions` (tmp json) | rc=**1** — fails only on fs checks (`source missing: docs/history/memdio-complete-plan.md`), zero parse/owner errors |
| 5 | same without `--c2-decisions` | rc=**2** — `V1 ERROR: V1: C2 decisions path is required` (truthful block) |
| 6 | `git diff --check` | clean |
| 7 | `git status --porcelain` (my paths) | only `?? plans/phase6-c5-validator/`, `?? plans/work-p6-c5-validator-s40.md` |

## Case census (results-s40.json)

total **94** · passed **94** · failed **0** · CLI **22** · direct **72** (all 62 direct non-exit-2
plus 22 direct exit-2 cases each declaring `expected_error="ValidatorError"`) · groups:
V1 7, V2 6, V3 4, V4 8, V5 7, V6 5, V7 6, CLI 9, G1 4, G2 4, G3 5, G4 3, G6 5, G7 5, G8 2, R4 14.

## Full case matrix (94)

| Case | Exp | Act | Verdict | Kind | Err-decl | Description |
|---|---|---|---|---|---|---|
| V1-preflight-ok | 0 | 0 | PASS | direct | - | Preflight all stop conditions pass |
| V1-hash-mismatch | 1 | 1 | PASS | direct | - | Hash mismatch fails preflight |
| V1-dst-collision | 1 | 1 | PASS | direct | - | Destination collision fails preflight |
| V1-missing-c2-exit2 | 2 | 2 | PASS | direct | - | Missing C2 decisions exits 2 |
| V1-no-root-exit2 | 2 | 2 | PASS | direct | - | Missing root exits 2 |
| V1-no-date-exit2 | 2 | 2 | PASS | direct | - | Missing expected date exits 2 |
| V1-postmove-wrong-date | 1 | 1 | PASS | direct | - | Wrong manifest date fails |
| V2-clean | 0 | 0 | PASS | direct | - | All sources reconciled |
| V2-missing-log-exit2 | 2 | 2 | PASS | direct | - | Missing exec log exits 2 |
| V2-short-log-exit2 | 2 | 2 | PASS | direct | - | Two-column log exits 2 |
| V2-dup-exec-exit2 | 2 | 2 | PASS | direct | - | Duplicate exec op exits 2 |
| V2-wrong-op-exit2 | 2 | 2 | PASS | direct | - | Untracked with git mv exits 2 |
| V2-no-root-exit2 | 2 | 2 | PASS | direct | - | Missing root exits 2 |
| V3-exact-content-ok | 0 | 0 | PASS | direct | - | Exact hash match passes |
| V3-mismatch | 1 | 1 | PASS | direct | - | Hash mismatch no rewrites fails |
| V3-dst-absent | 1 | 1 | PASS | direct | - | Destination absent fails |
| V3-no-root-exit2 | 2 | 2 | PASS | direct | - | Missing root exits 2 |
| V4-R1-link-ok | 0 | 0 | PASS | direct | - | R1 link rewrite passes |
| V4-image-ok | 0 | 0 | PASS | direct | - | Image rewrite passes |
| V4-definition-ok | 0 | 0 | PASS | direct | - | Definition rewrite passes |
| V4-old-present | 1 | 1 | PASS | direct | - | Old target present fails |
| V4-wrong-kind | 1 | 1 | PASS | direct | - | Wrong kind fails |
| V4-unresolved | 1 | 1 | PASS | direct | - | Unresolved new target fails |
| V4-empty-exit2 | 2 | 2 | PASS | direct | - | Empty rewrite set exits 2 |
| V4-old-in-unlisted | 1 | 1 | PASS | direct | - | Old target in unlisted file fails |
| V5-clean | 0 | 0 | PASS | direct | - | No new identities, FAIL=0 WARN=0 |
| V5-new-fail | 1 | 1 | PASS | direct | - | New broken identity fails |
| V5-malformed-exit2 | 2 | 2 | PASS | direct | - | Malformed JSON exits 2 |
| V5-missing-exit2 | 2 | 2 | PASS | direct | - | Missing report exits 2 |
| V5-counter-exit2 | 2 | 2 | PASS | direct | - | Counter mismatch exits 2 |
| V5-warn-absolute-gate | 1 | 1 | PASS | direct | - | Unchanged warning fails absolute gate |
| V5-wrong-schema-exit2 | 2 | 2 | PASS | direct | - | Wrong schema (findings not broken) exits 2 |
| V6-valid | 0 | 0 | PASS | direct | - | Valid summary with operations+links |
| V6-token-only | 1 | 1 | PASS | direct | - | Token-only summary fails |
| V6-missing-c2 | 1 | 1 | PASS | direct | - | Missing C2 decision id fails |
| V6-missing-operation | 1 | 1 | PASS | direct | - | Missing operation row fails |
| V6-broken-link | 1 | 1 | PASS | direct | - | Broken relative link fails |
| V7-clean | 0 | 0 | PASS | direct | - | Approved change present, evidence matches |
| V7-untracked-extra | 1 | 1 | PASS | direct | - | Unapproved untracked extra fails |
| V7-protected-modified | 1 | 1 | PASS | direct | - | Protected file modified fails |
| V7-no-root-exit2 | 2 | 2 | PASS | direct | - | Missing root exits 2 |
| V7-no-protected-exit2 | 2 | 2 | PASS | direct | - | Missing protected exits 2 |
| V7-no-approved-exit2 | 2 | 2 | PASS | direct | - | Missing approved changes exits 2 |
| CLI-no-inputs-exit2 | 2 | 2 | PASS | CLI | - | No inputs exits 2 |
| CLI-V1-no-root-exit2 | 2 | 2 | PASS | CLI | - | V1 preflight no root exits 2 |
| CLI-V1-no-date-exit2 | 2 | 2 | PASS | CLI | - | V1 preflight no date exits 2 |
| CLI-V1-preflight-ok | 0 | 0 | PASS | CLI | - | V1 preflight exits 0 |
| CLI-V2-no-root-exit2 | 2 | 2 | PASS | CLI | - | V2 no root exits 2 |
| CLI-V5-malformed-exit2 | 2 | 2 | PASS | CLI | - | V5 malformed exits 2 |
| CLI-V5-wrong-schema-exit2 | 2 | 2 | PASS | CLI | - | V5 wrong schema exits 2 |
| CLI-V7-no-approved-exit2 | 2 | 2 | PASS | CLI | - | V7 no approved changes exits 2 |
| CLI-live-preflight-exit2 | 2 | 2 | PASS | CLI | - | Live preflight truthfully blocked exit 2 |
| G1-V6-omitted-c2-exit2 | 2 | 2 | PASS | direct | - | Omitted expected C2 set cannot pass |
| G1-V6-omitted-c4-exit2 | 2 | 2 | PASS | direct | - | Omitted expected C4 set cannot pass |
| G1-CLI-V6-omitted-c2-exit2 | 2 | 2 | PASS | CLI | - | CLI without --expected-c2-ids exits 2 |
| G1-CLI-V6-omitted-c4-exit2 | 2 | 2 | PASS | CLI | - | CLI without --expected-c4-edits exits 2 |
| G6-V6-wrong-date | 1 | 1 | PASS | direct | - | Summary without expected date fails |
| G6-V6-flat-pointer-missing | 1 | 1 | PASS | direct | - | Missing flat-draft pointer fails |
| G6-V6-duplicate-op | 1 | 1 | PASS | direct | - | Duplicate settled operation record fails |
| G6-V6-extra-op | 1 | 1 | PASS | direct | - | Extra unapproved operation record fails |
| G6-V6-proposed-only | 1 | 1 | PASS | direct | - | Proposed-only record is not settled |
| G2-real-prep-sec7-grammar | 0 | 0 | PASS | direct | - | Real prep parses incl open owner row 68 |
| G2-CLI-V1-real-prep-past-sec7 | 1 | 1 | PASS | CLI | - | Real-prep V1 parses fully and fails on fs checks, not pars |
| G2-C1-malformed-table-exit2 | 2 | 2 | PASS | direct | - | Malformed C1 table is fail-closed, not skipped |
| G2-sec7-bad-owner-exit2 | 2 | 2 | PASS | direct | - | Unknown owner token rejected |
| G3-V2-no-rename-exit1 | 1 | 1 | PASS | direct | - | No rename evidence for tracked git mv fails |
| G3-V2-staged-rename-ok | 0 | 0 | PASS | direct | - | Staged rename evidence satisfies V2 |
| G3-V2-untracked-mv-ok | 0 | 0 | PASS | direct | - | Untracked plain mv passes without rename |
| G3-V2-legal-space-rename-ok | 0 | 0 | PASS | direct | - | Rename with spaces round-trips NUL-safe |
| G3-V2-git-failure-exit2 | 2 | 2 | PASS | direct | - | Git command failure is hard error |
| G4-V4-independent-owner-mismatch | 1 | 1 | PASS | direct | - | Independent approved set rejects owner change |
| G4-CLI-V4-missing-approved-exit2 | 2 | 2 | PASS | CLI | - | Submitted table cannot approve itself |
| G4-CLI-V4-owner-mismatch-exit1 | 1 | 1 | PASS | CLI | - | CLI compares approved vs submitted both ways |
| G7-V7-approved-missing-exit1 | 1 | 1 | PASS | direct | - | Approved-but-absent change fails |
| G7-V7-wrong-content-exit1 | 1 | 1 | PASS | direct | - | Allowed label cannot bless arbitrary content |
| G7-V7-deletion-unapproved-exit1 | 1 | 1 | PASS | direct | - | Unapproved deletion fails |
| G7-V7-rename-ok | 0 | 0 | PASS | direct | - | Rename approved on both sides passes |
| G7-V7-committed-unapproved-exit1 | 1 | 1 | PASS | direct | - | Committed rename without approval fails |
| G8-R8-incidental-runtime-fails | 0 | 0 | PASS | direct | - | Incidental RuntimeError can never pass as exit 2 |
| G8-R8-expected-error-maps | 0 | 0 | PASS | direct | - | Defined ValidatorError maps to exit 2 with class assert |
| R4-G4-CLI-CLI-settled-C3-vs-open-approved | 0 | 0 | PASS | CLI | - | Open approved row accepts executed C3 |
| R4-G4-CLI-settled-C4-vs-open-approved | 0 | 0 | PASS | CLI | - | Open approved row accepts executed C4 |
| R4-G4-CLI-unresolved-submitted-exit1 | 1 | 1 | PASS | CLI | - | Open submitted execution owner rejected |
| R4-G4-CLI-wrong-owner-vs-open-exit1 | 1 | 1 | PASS | CLI | - | Executed C6 owner outside open C3/C4 alternatives rejected |
| R4-G6-CLI-proposed-coexisting-exit1 | 1 | 1 | PASS | CLI | - | Extra proposed record alongside all settled rows fails |
| R4-G6-CLI-proposed-only-replacement-exit1 | 1 | 1 | PASS | CLI | - | Proposed-only replacing settled row fails |
| R4-G6-CLI-proposed-duplicate-exit1 | 1 | 1 | PASS | CLI | - | Duplicate proposed records fail |
| R4-G6-CLI-extra-settled-exit1 | 1 | 1 | PASS | CLI | - | Settled record extra to manifest fails |
| R4-G7-committed-addition-exit1 | 1 | 1 | PASS | direct | - | Committed unapproved addition fails |
| R4-G7-committed-modification-exit1 | 1 | 1 | PASS | direct | - | Committed unapproved modification fails |
| R4-G7-committed-deletion-exit1 | 1 | 1 | PASS | direct | - | Committed unapproved deletion fails |
| R4-G7-allowed-protected-exact-content | 0 | 0 | PASS | direct | - | Protected path with exact allowed content passes |
| R4-G7-allowed-protected-wrong-content-exit1 | 1 | 1 | PASS | direct | - | Protected allowed-path edit with wrong content fails |
| R4-G8-unspecified-error-class-fails | 0 | 0 | PASS | direct | - | Undeclared error class cannot pass an exit-2 case |

## Known gaps handed forward (unchanged from rev 3, source-side)

1. Prep §5 C2-b row uses scope `tracker` while prep §8 vocabulary omits it; validator accepts the
   vocabulary prep actually uses (prep text fix belongs to its owner/C6 stream).
2. `--content-evidence` and `--baseline` are inputs the C5 execution plan supplies at move time.
3. Real-prep CLI case skips (rc=1 path with note) in isolated copies by design.

## Scope confirmation

Only `plans/phase6-c5-validator/**` and this report changed. No deletions, no commits, no tags;
`git diff --check` clean.

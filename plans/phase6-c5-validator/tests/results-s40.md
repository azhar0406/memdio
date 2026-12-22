# C5 Validator Test Results (s40, revision 3)

**Generated:** 2026-12-20T13:53:20Z
**Total:** 94  **Passed:** 94  **Failed:** 0
**CLI cases:** 22  **Direct cases:** 72
**All pass:** True

| # | Case | Exp | Act | Pass? | CLI? | Description |
|---:|---|---:|---:|---|---|---|
| 1 | V1-preflight-ok | 0 | 0 | ✅ | fn | Preflight all stop conditions pass |
| 2 | V1-hash-mismatch | 1 | 1 | ✅ | fn | Hash mismatch fails preflight |
| 3 | V1-dst-collision | 1 | 1 | ✅ | fn | Destination collision fails preflight |
| 4 | V1-missing-c2-exit2 | 2 | 2 | ✅ | fn | Missing C2 decisions exits 2 |
| 5 | V1-no-root-exit2 | 2 | 2 | ✅ | fn | Missing root exits 2 |
| 6 | V1-no-date-exit2 | 2 | 2 | ✅ | fn | Missing expected date exits 2 |
| 7 | V1-postmove-wrong-date | 1 | 1 | ✅ | fn | Wrong manifest date fails |
| 8 | V2-clean | 0 | 0 | ✅ | fn | All sources reconciled |
| 9 | V2-missing-log-exit2 | 2 | 2 | ✅ | fn | Missing exec log exits 2 |
| 10 | V2-short-log-exit2 | 2 | 2 | ✅ | fn | Two-column log exits 2 |
| 11 | V2-dup-exec-exit2 | 2 | 2 | ✅ | fn | Duplicate exec op exits 2 |
| 12 | V2-wrong-op-exit2 | 2 | 2 | ✅ | fn | Untracked with git mv exits 2 |
| 13 | V2-no-root-exit2 | 2 | 2 | ✅ | fn | Missing root exits 2 |
| 14 | V3-exact-content-ok | 0 | 0 | ✅ | fn | Exact hash match passes |
| 15 | V3-mismatch | 1 | 1 | ✅ | fn | Hash mismatch no rewrites fails |
| 16 | V3-dst-absent | 1 | 1 | ✅ | fn | Destination absent fails |
| 17 | V3-no-root-exit2 | 2 | 2 | ✅ | fn | Missing root exits 2 |
| 18 | V4-R1-link-ok | 0 | 0 | ✅ | fn | R1 link rewrite passes |
| 19 | V4-image-ok | 0 | 0 | ✅ | fn | Image rewrite passes |
| 20 | V4-definition-ok | 0 | 0 | ✅ | fn | Definition rewrite passes |
| 21 | V4-old-present | 1 | 1 | ✅ | fn | Old target present fails |
| 22 | V4-wrong-kind | 1 | 1 | ✅ | fn | Wrong kind fails |
| 23 | V4-unresolved | 1 | 1 | ✅ | fn | Unresolved new target fails |
| 24 | V4-empty-exit2 | 2 | 2 | ✅ | fn | Empty rewrite set exits 2 |
| 25 | V4-old-in-unlisted | 1 | 1 | ✅ | fn | Old target in unlisted file fails |
| 26 | V5-clean | 0 | 0 | ✅ | fn | No new identities, FAIL=0 WARN=0 |
| 27 | V5-new-fail | 1 | 1 | ✅ | fn | New broken identity fails |
| 28 | V5-malformed-exit2 | 2 | 2 | ✅ | fn | Malformed JSON exits 2 |
| 29 | V5-missing-exit2 | 2 | 2 | ✅ | fn | Missing report exits 2 |
| 30 | V5-counter-exit2 | 2 | 2 | ✅ | fn | Counter mismatch exits 2 |
| 31 | V5-warn-absolute-gate | 1 | 1 | ✅ | fn | Unchanged warning fails absolute gate |
| 32 | V5-wrong-schema-exit2 | 2 | 2 | ✅ | fn | Wrong schema (findings not broken) exits 2 |
| 33 | V6-valid | 0 | 0 | ✅ | fn | Valid summary with operations+links |
| 34 | V6-token-only | 1 | 1 | ✅ | fn | Token-only summary fails |
| 35 | V6-missing-c2 | 1 | 1 | ✅ | fn | Missing C2 decision id fails |
| 36 | V6-missing-operation | 1 | 1 | ✅ | fn | Missing operation row fails |
| 37 | V6-broken-link | 1 | 1 | ✅ | fn | Broken relative link fails |
| 38 | V7-clean | 0 | 0 | ✅ | fn | Approved change present, evidence matches |
| 39 | V7-untracked-extra | 1 | 1 | ✅ | fn | Unapproved untracked extra fails |
| 40 | V7-protected-modified | 1 | 1 | ✅ | fn | Protected file modified fails |
| 41 | V7-no-root-exit2 | 2 | 2 | ✅ | fn | Missing root exits 2 |
| 42 | V7-no-protected-exit2 | 2 | 2 | ✅ | fn | Missing protected exits 2 |
| 43 | V7-no-approved-exit2 | 2 | 2 | ✅ | fn | Missing approved changes exits 2 |
| 44 | CLI-no-inputs-exit2 | 2 | 2 | ✅ | CLI | No inputs exits 2 |
| 45 | CLI-V1-no-root-exit2 | 2 | 2 | ✅ | CLI | V1 preflight no root exits 2 |
| 46 | CLI-V1-no-date-exit2 | 2 | 2 | ✅ | CLI | V1 preflight no date exits 2 |
| 47 | CLI-V1-preflight-ok | 0 | 0 | ✅ | CLI | V1 preflight exits 0 |
| 48 | CLI-V2-no-root-exit2 | 2 | 2 | ✅ | CLI | V2 no root exits 2 |
| 49 | CLI-V5-malformed-exit2 | 2 | 2 | ✅ | CLI | V5 malformed exits 2 |
| 50 | CLI-V5-wrong-schema-exit2 | 2 | 2 | ✅ | CLI | V5 wrong schema exits 2 |
| 51 | CLI-V7-no-approved-exit2 | 2 | 2 | ✅ | CLI | V7 no approved changes exits 2 |
| 52 | CLI-live-preflight-exit2 | 2 | 2 | ✅ | CLI | Live preflight truthfully blocked exit 2 |
| 53 | G1-V6-omitted-c2-exit2 | 2 | 2 | ✅ | fn | Omitted expected C2 set cannot pass |
| 54 | G1-V6-omitted-c4-exit2 | 2 | 2 | ✅ | fn | Omitted expected C4 set cannot pass |
| 55 | G1-CLI-V6-omitted-c2-exit2 | 2 | 2 | ✅ | CLI | CLI without --expected-c2-ids exits 2 |
| 56 | G1-CLI-V6-omitted-c4-exit2 | 2 | 2 | ✅ | CLI | CLI without --expected-c4-edits exits 2 |
| 57 | G6-V6-wrong-date | 1 | 1 | ✅ | fn | Summary without expected date fails |
| 58 | G6-V6-flat-pointer-missing | 1 | 1 | ✅ | fn | Missing flat-draft pointer fails |
| 59 | G6-V6-duplicate-op | 1 | 1 | ✅ | fn | Duplicate settled operation record fails |
| 60 | G6-V6-extra-op | 1 | 1 | ✅ | fn | Extra unapproved operation record fails |
| 61 | G6-V6-proposed-only | 1 | 1 | ✅ | fn | Proposed-only record is not settled |
| 62 | G2-real-prep-sec7-grammar | 0 | 0 | ✅ | fn | Real prep parses incl open owner row 68 |
| 63 | G2-CLI-V1-real-prep-past-sec7 | 1 | 1 | ✅ | CLI | Real-prep V1 parses fully and fails on fs checks, not parsing |
| 64 | G2-C1-malformed-table-exit2 | 2 | 2 | ✅ | fn | Malformed C1 table is fail-closed, not skipped |
| 65 | G2-sec7-bad-owner-exit2 | 2 | 2 | ✅ | fn | Unknown owner token rejected |
| 66 | G3-V2-no-rename-exit1 | 1 | 1 | ✅ | fn | No rename evidence for tracked git mv fails |
| 67 | G3-V2-staged-rename-ok | 0 | 0 | ✅ | fn | Staged rename evidence satisfies V2 |
| 68 | G3-V2-untracked-mv-ok | 0 | 0 | ✅ | fn | Untracked plain mv passes without rename |
| 69 | G3-V2-legal-space-rename-ok | 0 | 0 | ✅ | fn | Rename with spaces round-trips NUL-safe |
| 70 | G3-V2-git-failure-exit2 | 2 | 2 | ✅ | fn | Git command failure is hard error |
| 71 | G4-V4-independent-owner-mismatch | 1 | 1 | ✅ | fn | Independent approved set rejects owner change |
| 72 | G4-CLI-V4-missing-approved-exit2 | 2 | 2 | ✅ | CLI | Submitted table cannot approve itself |
| 73 | G4-CLI-V4-owner-mismatch-exit1 | 1 | 1 | ✅ | CLI | CLI compares approved vs submitted both ways |
| 74 | G7-V7-approved-missing-exit1 | 1 | 1 | ✅ | fn | Approved-but-absent change fails |
| 75 | G7-V7-wrong-content-exit1 | 1 | 1 | ✅ | fn | Allowed label cannot bless arbitrary content |
| 76 | G7-V7-deletion-unapproved-exit1 | 1 | 1 | ✅ | fn | Unapproved deletion fails |
| 77 | G7-V7-rename-ok | 0 | 0 | ✅ | fn | Rename approved on both sides passes |
| 78 | G7-V7-committed-unapproved-exit1 | 1 | 1 | ✅ | fn | Committed rename without approval fails |
| 79 | G8-R8-incidental-runtime-fails | 0 | 0 | ✅ | fn | Incidental RuntimeError can never pass as exit 2 |
| 80 | G8-R8-expected-error-maps | 0 | 0 | ✅ | fn | Defined ValidatorError maps to exit 2 with class assert |
| 81 | R4-G4-CLI-CLI-settled-C3-vs-open-approved | 0 | 0 | ✅ | CLI | Open approved row accepts executed C3 |
| 82 | R4-G4-CLI-settled-C4-vs-open-approved | 0 | 0 | ✅ | CLI | Open approved row accepts executed C4 |
| 83 | R4-G4-CLI-unresolved-submitted-exit1 | 1 | 1 | ✅ | CLI | Open submitted execution owner rejected |
| 84 | R4-G4-CLI-wrong-owner-vs-open-exit1 | 1 | 1 | ✅ | CLI | Executed C6 owner outside open C3/C4 alternatives rejected |
| 85 | R4-G6-CLI-proposed-coexisting-exit1 | 1 | 1 | ✅ | CLI | Extra proposed record alongside all settled rows fails |
| 86 | R4-G6-CLI-proposed-only-replacement-exit1 | 1 | 1 | ✅ | CLI | Proposed-only replacing settled row fails |
| 87 | R4-G6-CLI-proposed-duplicate-exit1 | 1 | 1 | ✅ | CLI | Duplicate proposed records fail |
| 88 | R4-G6-CLI-extra-settled-exit1 | 1 | 1 | ✅ | CLI | Settled record extra to manifest fails |
| 89 | R4-G7-committed-addition-exit1 | 1 | 1 | ✅ | fn | Committed unapproved addition fails |
| 90 | R4-G7-committed-modification-exit1 | 1 | 1 | ✅ | fn | Committed unapproved modification fails |
| 91 | R4-G7-committed-deletion-exit1 | 1 | 1 | ✅ | fn | Committed unapproved deletion fails |
| 92 | R4-G7-allowed-protected-exact-content | 0 | 0 | ✅ | fn | Protected path with exact allowed content passes |
| 93 | R4-G7-allowed-protected-wrong-content-exit1 | 1 | 1 | ✅ | fn | Protected allowed-path edit with wrong content fails |
| 94 | R4-G8-unspecified-error-class-fails | 0 | 0 | ✅ | fn | Undeclared error class cannot pass an exit-2 case |

# Phase 6 — C5 Prep, revision 2 (session 23)

**Status:** revised to address every blocker in `plans/review-phase6-c5-prep-s23.md`
(CHANGES_REQUESTED → resubmitted). Supersedes the first draft in place; the review remains the
governing critique.
**Date:** 2026-12-17 (~03:35Z) · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** READ-ONLY prep. No file was moved, renamed or deleted by this revision; no source or plan
was edited except this file; no git mutating command (no add/commit/checkout/restore/stash/clean/
switch/mv) was run. All analysis was done with read-only `find`/`git ls-files`/`git status`/Python.
**Owns:** this file only. **Inputs:** `plans/phase6-execution-plan.md`,
`plans/phase6-c3-prep-s23.md` (snapshot + §3 link audits + §4 scope map),
`plans/review-phase6-c3-prep-s23.md`, `plans/review-phase6-execution-plan-s23.md`,
`plans/phase6-link-fix-plan-s23.md`, `plans/phase6-link-checker-audit-s23.md`,
`plans/archive/CONSOLIDATION-SUMMARY.md`, live tree at `64fae9b`.
**Purpose:** give C5 an executable, reviewable audit-trail procedure: a frozen per-file manifest, full
C1–C4 coverage (C2 contingent), a complete reference-rewrite inventory, fail-closed set/content
verification, the absolute link gate, and the resolved summary path.

---

## 0. How this revision answers the five blockers

| # | review blocker | resolution in this revision |
|---|---|---|
| 1 | explicit reviewed move manifest, no wildcards, protect active plans, handle untracked, collisions | §2: 160 frozen rows, one per file, each with source → destination, scope, tracked/dirty, line count and sha256; the former exclusion-`find` is deleted as a generation source. §3 lists the 94 protected live files with a reason class. §2.2–§2.3 cover untracked files and collision rules. Any change to the set requires renewed approval (§2.5). |
| 2 | C5 record from actual completed work, all chunks, contingent C2, pre-move vs actual log | §4 C1, §5 C2 (contingent), §6 C4, plus §2 for C3. §9 requires a C3-produced per-file execution log and compares it three ways with the frozen table and the tree. §12 records real dates only. |
| 3 | every impacted reference rewrite, incl. the 10 newly found sibling links | §7: 67 outbound rewrites (57 `../` + the 10 sibling links, exact file:line rows), 1 inbound rewrite, 1 typo repair, C1 = 0, C2 = 0 links, plus the non-link path-mention audit the checker cannot see. |
| 4 | replace count/regex checks with fail-closed set/content checks | §10: seven validators (V1–V7) that parse the frozen table and the manifest by exact grammar, compare (source, destination) sets in both directions, reject duplicates/extras/omissions/invalid lines, verify destination existence, source disposition and content by sha256 *including exact inverse-rewrite reconstruction*, and verify rewrite identity and resolvability. `git status | grep R | wc -l` and the permissive `.*` regex are removed entirely. |
| 5 | keep absolute gate, reconcile summary path/ownership | §11: the gate is `--root . --strict` **exit 0 with FAIL=0 WARN=0**; no delta language. §12 resolves the path conflict (decision v1797758846, closed A): the flat `plans/archive/CONSOLIDATION-SUMMARY.md` governs; C5 owns an append-only execution log on it and preserves the existing 2,453 B draft byte-for-byte. The `plans/archive/phase0/` summary path is retired and not created. |

---

## 1. Governing rules

1. C5 owns exactly two writable paths (execution plan §4, chunk C5): `plans/reference-manifest.txt`
   and `plans/archive/CONSOLIDATION-SUMMARY.md` (decision v1797758846, closed A: flat governs). It creates no other file and preserves the existing draft byte-for-byte.
2. C5 never moves anything. C1/C2/C3 move; C4 edits claims. C5 records, verifies, and refuses to
   sign off when the tree disagrees with the approved set.
3. C5 is blocked until C1–C4 have completed or been explicitly waived, the C2 user decisions (§5)
   are recorded, and the absolute link gate (§11) can pass. A green C5 record is not evidence that
   C1–C4 were correct; it is evidence of what was actually done.
4. Every recorded fact needs an actual date (execution day), not the plan date; a planned row is
   never written into the manifest as if executed.

---

## 2. Frozen C3 move manifest (160 files, one row per file)

**Snapshot:** flat `plans/` Markdown files at 2026-12-17 03:35Z = 254 files; 94 are protected live (§3); the
remaining **160** are the frozen C3 move set. Every row is explicit; **there are no wildcard,
glob, directory or pattern entries anywhere in the manifest**, and the generation procedure no
longer runs `find … ! -name …` (§9).

**Scope tags** are the reviewed vocabulary of `plans/phase6-c3-prep-s23.md` §4, inherited from its
snapshot; all 160 rows appear in that snapshot, so every scope tag is inherited verbatim. Destination is always the flat `plans/archive/<same filename>` (leaf move, filenames
preserved, per D-006 move-not-delete).

**Freeze semantics:** sha256 and line count are of the *current* bytes. If any listed file's content
changes before C3 executes, the row is stale: C3 must stop and request a refreshed manifest review
(§2.5). That is deliberate — a silent content drift is exactly what the review asked to prevent.

| # | source → destination (owner C3) | scope | tracked | dirty | lines | sha256 |
|---:|---|---|---|---|---:|---|
| 1 | `plans/action-items.md` → `plans/archive/action-items.md` | `analysis` | yes | — | 101 | `6fc2ca7c24c3f5da01a835cafe83a3ff2929b4f08003470035dd9c84c881e4fb` |
| 2 | `plans/d-mac-doc-addendum.md` → `plans/archive/d-mac-doc-addendum.md` | `addenda` | yes | — | 316 | `7027cef05fa325658bd35cd577329a14a6cbabbf95c2115b50cd0c57285d7244` |
| 3 | `plans/e6-acceptance-checklist.md` → `plans/archive/e6-acceptance-checklist.md` | `verification` | yes | — | 55 | `aeafc29ad492aa9689e912ad1aba67a15259bfbdd8676711a04b05e6944fd7bd` |
| 4 | `plans/e6-completion-template.md` → `plans/archive/e6-completion-template.md` | `gates` | yes | — | 211 | `77b38f5490b9984136b5e78971d7d65f7ba8a6d616b8d1c140914882cbd8eea3` |
| 5 | `plans/e6-gate-contract-decision.md` → `plans/archive/e6-gate-contract-decision.md` | `gates` | yes | — | 512 | `d17ceb60b27d0dee134b4e85bd82d39ca366a3d693a6c527a4b376fa3de6e154` |
| 6 | `plans/e6-locale-ruling-analysis.md` → `plans/archive/e6-locale-ruling-analysis.md` | `gates` | yes | — | 268 | `a476705bbae177b41e285ed3fb7c4a52ecb363f7a903af677b3ee1bdc53c3548` |
| 7 | `plans/e6-reviewer-a-protocol.md` → `plans/archive/e6-reviewer-a-protocol.md` | `gates` | yes | — | 149 | `633d3a36be8d7805776a4626ecd65cdfacdec19a5492c2589262ac119764080c` |
| 8 | `plans/e6-staging-integrity.md` → `plans/archive/e6-staging-integrity.md` | `gates` | yes | — | 131 | `01c7f57645c7e0b5ae1f3c381b6d21a11171108d8c6ddb671fe155ed5937e32f` |
| 9 | `plans/e6-verify-a37.md` → `plans/archive/e6-verify-a37.md` | `verification` | yes | — | 93 | `9c94bced08e60e367c206f1c7efa0a294a7b531e55c18b5915731db55eee1fb8` |
| 10 | `plans/e6-verify-completion.md` → `plans/archive/e6-verify-completion.md` | `verification` | yes | — | 68 | `98d9bd1858301b77dd811bbd3e57c3e70d9738e35d99c958d3fea93a87dacf74` |
| 11 | `plans/e6-verify-mac.md` → `plans/archive/e6-verify-mac.md` | `verification` | yes | — | 89 | `52bad46a8c21c209a740ad0edc0a7e87506dc0fac45e4029e4d763b5df0140b3` |
| 12 | `plans/evidence-index.md` → `plans/archive/evidence-index.md` | `evidence` | yes | — | 843 | `6d3825d8b21f469d350c417a24d54c065643b36a5ca2a18d6f9ee7f03425d504` |
| 13 | `plans/flake-recall-test-analysis.md` → `plans/archive/flake-recall-test-analysis.md` | `verification` | yes | — | 255 | `e4b36d329c37bab101b23b113002d917ab4d8c75acccb6032bf32a17befbb65e` |
| 14 | `plans/open-items-register.md` → `plans/archive/open-items-register.md` | `analysis` | yes | — | 76 | `1564a3c4bfee937e2723f7dc483ec72aca39e9338d1e0ccbedd7194c7ec520a1` |
| 15 | `plans/phase-plan-evidence-audit.md` → `plans/archive/phase-plan-evidence-audit.md` | `evidence` | yes | — | 156 | `3f66a6939c086e1dfb59980b78397fba97d7b2ac244219600a19378e7c097031` |
| 16 | `plans/phase-plan-r2.md` → `plans/archive/phase-plan-r2.md` | `phase-plans` | yes | — | 254 | `c5dd6d48fedda249f7408ffc016aee2301ae23f784c421ba3fa511108490ac56` |
| 17 | `plans/phase-plan-r3.md` → `plans/archive/phase-plan-r3.md` | `phase-plans` | yes | — | 342 | `51bb3efa677dc31dcf907698719d14901c209b166551db702e3716f5d33c6fe7` |
| 18 | `plans/phase-plan-r4.md` → `plans/archive/phase-plan-r4.md` | `phase-plans` | yes | — | 366 | `4e6f42b1c87904b62aecc7749585f8ea34b3fb7e55340de8d91820c321143fb2` |
| 19 | `plans/phase0-risk-register.md` → `plans/archive/phase0-risk-register.md` | `gates` | yes | — | 415 | `059f002980b35d6dce00f6452f854a5a669948cb3d5f7d698f985430de6d97f0` |
| 20 | `plans/phase1-exit-audit-20261212.md` → `plans/archive/phase1-exit-audit-20261212.md` | `phase-specific` | yes | — | 142 | `d2ba485522124234d06fdd66683aba081b74243e9d87061449e3daedd986cacc` |
| 21 | `plans/phase1-gate-execution.md` → `plans/archive/phase1-gate-execution.md` | `gates` | yes | — | 349 | `d7521e33a9d0681afc954b34ebe67860af357dd310c8211183381b5143097f3d` |
| 22 | `plans/phase2-failure-inventory.md` → `plans/archive/phase2-failure-inventory.md` | `evidence` | yes | — | 55 | `6bccbdbacd25ebd0f9768942878f2d44043d38ca2380884da4265b38b5010b99` |
| 23 | `plans/phase2-python-ci.md` → `plans/archive/phase2-python-ci.md` | `phase-specific` | yes | — | 199 | `c10bfb30367d534b91db9a8e34ed3a8758755f1d31179a0fd00a8878b0dae071` |
| 24 | `plans/phase3-abi3-decision.md` → `plans/archive/phase3-abi3-decision.md` | `phase-specific` | yes | — | 143 | `c2556350562fb31b1ae98e925c5041e5769ab19657d05ec975421a4a160757c8` |
| 25 | `plans/phase3-build-config-audit.md` → `plans/archive/phase3-build-config-audit.md` | `phase-specific` | yes | — | 299 | `399ac6578d4d56adc72a763ac16345bb9a66763f796422ac52e597b1b06aa050` |
| 26 | `plans/phase3-ci-matrix-analysis.md` → `plans/archive/phase3-ci-matrix-analysis.md` | `evidence` | yes | — | 61 | `bf6694c1537463f368b005e82c2b634574b2c42e26af884790264d1926f1f3a4` |
| 27 | `plans/phase3-consistency-check.md` → `plans/archive/phase3-consistency-check.md` | `phase-specific` | yes | — | 152 | `c4b8725d3766b9d289ee13fea0f12af12f0939b2a62e29e5713d5d3ef0ced8d9` |
| 28 | `plans/phase3-install-matrix-test-plan.md` → `plans/archive/phase3-install-matrix-test-plan.md` | `evidence` | yes | — | 745 | `20ddba16c366245ba7770da8036e0e87f29560c3c3ce156b2a6aedcc394f3c5f` |
| 29 | `plans/phase3-linux-targets.md` → `plans/archive/phase3-linux-targets.md` | `phase-specific` | yes | — | 378 | `e9ca134b534666615ca34740c01a8b83bd350764c3ced8ac8c9a46af71e10bad` |
| 30 | `plans/phase3-remote-runbook-agent37.md` → `plans/archive/phase3-remote-runbook-agent37.md` | `workflows` | yes | — | 391 | `b47aa094185dd9c1debc8b25f2cb49ece9b225c662ce3fdeeb15fb0b2273d3cf` |
| 31 | `plans/phase3-remote-runbook-mac.md` → `plans/archive/phase3-remote-runbook-mac.md` | `workflows` | yes | — | 609 | `afcd5ecad62371234dbb1b88cddf0be79110acb42ddf431fd78cc4d9c9e2dd24` |
| 32 | `plans/phase3-wheel-evidence-inventory.md` → `plans/archive/phase3-wheel-evidence-inventory.md` | `evidence` | yes | — | 127 | `32b3c50efa85dac35dda9ab96bbfc45672123cee75a2de49f1de4bee47f735de` |
| 33 | `plans/phase3-wheel-matrix.md` → `plans/archive/phase3-wheel-matrix.md` | `evidence` | yes | — | 61 | `feb8f81f231d75a4fb7d5ec67b85eb7c312879c383a54104c2db77168d6a6346` |
| 34 | `plans/phase3-workflow-verification.md` → `plans/archive/phase3-workflow-verification.md` | `phase-specific` | yes | — | 215 | `d32727595e16d590215e38c8a379e204b6bf5f6f636e5e4fc96e3a47dd74d4d1` |
| 35 | `plans/phase4-bench-parity.md` → `plans/archive/phase4-bench-parity.md` | `phase-specific` | yes | — | 141 | `6a934d8dcee0cdea99efd41c3c2ea3b2bb8e9e20d2390e1c81ada4c7e79be344` |
| 36 | `plans/phase4-claims-audit.md` → `plans/archive/phase4-claims-audit.md` | `phase-specific` | yes | — | 208 | `bcac03685ff608a0db805c0b0a509b97f267768257bc07adc3e9e62cfe6c2b17` |
| 37 | `plans/phase4-claims-remediation.md` → `plans/archive/phase4-claims-remediation.md` | `phase-specific` | yes | — | 142 | `a19928331defe5e733665c7bf7fb320370f18f76302ffe19baa62e755ed5c95d` |
| 38 | `plans/phase4-consistency-check.md` → `plans/archive/phase4-consistency-check.md` | `phase-specific` | yes | — | 141 | `039329cefd00026e94a7603c55800eccab35b0542184549178882154c6be3eab` |
| 39 | `plans/phase4-exit-audit.md` → `plans/archive/phase4-exit-audit.md` | `gates` | yes | — | 160 | `7bfd988e9a67ef55becb77e6b3bde9882e53655b506d4b85502c4eae4089972e` |
| 40 | `plans/phase4-orchestration-cli-check.md` → `plans/archive/phase4-orchestration-cli-check.md` | `phase-specific` | yes | — | 116 | `dbdef3aabac06a276bf563714b524b5772f9fcd929b9725021ce52f8c126ee91` |
| 41 | `plans/phase4-orchestration-spec.md` → `plans/archive/phase4-orchestration-spec.md` | `phase-specific` | yes | — | 557 | `ee31bc31a1fe63b93f19fba97133ed28e02bf9e8a554e1620fa4361edf35768b` |
| 42 | `plans/phase4-repeat-protocol.md` → `plans/archive/phase4-repeat-protocol.md` | `phase-specific` | yes | — | 755 | `3995c05949c9b67d4ece40540e280631a61ba4e6a17b8de58047e8ff6c601d1e` |
| 43 | `plans/phase4-requirements-map.md` → `plans/archive/phase4-requirements-map.md` | `evidence` | yes | — | 165 | `bdc4099a043691466ab8b93b794f9800b125ce2561b1df3b49b31c58f0205d82` |
| 44 | `plans/phase4-runbook-agent37.md` → `plans/archive/phase4-runbook-agent37.md` | `workflows` | yes | — | 381 | `aa95ffced7ff6a0c3215a4647c059feb99d1c39184886365342a60e4989dbee3` |
| 45 | `plans/phase4-runbook-mac.md` → `plans/archive/phase4-runbook-mac.md` | `workflows` | yes | — | 531 | `d1e716cc1cbfaff98342f81833b9f96c26d14c4bf911b95589af5a6600527d25` |
| 46 | `plans/phase4-stats-spec.md` → `plans/archive/phase4-stats-spec.md` | `phase-specific` | yes | — | 1198 | `39d0a0522f3042db592ebbc38cecf6369a2cd55adda87d09ba36d6378dc3a4d6` |
| 47 | `plans/phase4-verification-refresh-summary.md` → `plans/archive/phase4-verification-refresh-summary.md` | `phase-specific` | yes | — | 70 | `446b668f74f0e3737126b1d31a2bd1a5345bd73f4aebbf298773e38e2d0fa3e6` |
| 48 | `plans/phase6-consolidation-dryrun.md` → `plans/archive/phase6-consolidation-dryrun.md` | `phase-specific` | yes | — | 88 | `092408665241aee20925ccd36794f99db3f30165456140e1365d9d8a66695a1a` |
| 49 | `plans/phase6-f3-claims-hygiene.md` → `plans/archive/phase6-f3-claims-hygiene.md` | `phase-specific` | yes | — | 162 | `733072ba7c7aa51680d54dc74bd73bd04eb3eed33024856ad2611c4de20f3c24` |
| 50 | `plans/phase6-release-checklist.md` → `plans/archive/phase6-release-checklist.md` | `phase-specific` | yes | — | 124 | `71394b7b73bc2f5a84c29c9f616528958f627515341be30e10003b33e6e499e9` |
| 51 | `plans/phase6-stale-claims-20261212.md` → `plans/archive/phase6-stale-claims-20261212.md` | `phase-specific` | yes | — | 85 | `c2b7c088ecbd49a9f75f14f1b1a8250dbefb7757b238a8c12dcc0987c5652f4d` |
| 52 | `plans/release-cut-workflow.md` → `plans/archive/release-cut-workflow.md` | `workflows` | yes | — | 67 | `297ae3d601f47e98996ae2e6affc30cec0936671b1f73114888bd060ba61ef15` |
| 53 | `plans/review-a37-provenance-check.md` → `plans/archive/review-a37-provenance-check.md` | `review` | yes | — | 66 | `b86bea12dedd0ff2646ce0193622de8fdbfe4695607b726366b4acfa2e1abd98` |
| 54 | `plans/review-d13-lazy-imports-20261212 2.md` → `plans/archive/review-d13-lazy-imports-20261212 2.md` | `review` | no | — | 533 | `96a82ec39216deb3de891b41d3023f6f0bde86fceb0663857bb37471767eac23` |
| 55 | `plans/review-d13-lazy-imports-20261212.md` → `plans/archive/review-d13-lazy-imports-20261212.md` | `review` | yes | — | 533 | `96a82ec39216deb3de891b41d3023f6f0bde86fceb0663857bb37471767eac23` |
| 56 | `plans/review-e6-runbook.md` → `plans/archive/review-e6-runbook.md` | `review` | yes | — | 134 | `83cca07e593624161c74783c75059d822c81402c3f96d6e343b3a39a4c8d20a2` |
| 57 | `plans/review-exit-audit-promotion-mac2-20261212.md` → `plans/archive/review-exit-audit-promotion-mac2-20261212.md` | `review` | yes | — | 42 | `0bdc2b1a2cbef403a668a3f0a104ff4cc18c9624d040b5a1f02e69571b6c1e9f` |
| 58 | `plans/review-exit-audit-r5-20261212.md` → `plans/archive/review-exit-audit-r5-20261212.md` | `review` | yes | — | 56 | `6a64e60c0494491f00457443601500b497341194fc44a0210cc70a0bf4a6e001` |
| 59 | `plans/review-exitcode-table-45f533b9-20261212.md` → `plans/archive/review-exitcode-table-45f533b9-20261212.md` | `review` | yes | — | 63 | `9d7bc53db678fd42416242ca696197c110857bcba3807bb9b7b1679c56f91b0f` |
| 60 | `plans/review-final-evidence-20261212.md` → `plans/archive/review-final-evidence-20261212.md` | `review` | yes | — | 36 | `6e3991040fc0ad9dd6b625a43128d9e7b5de3ffb0630832de285083565a4d64f` |
| 61 | `plans/review-mac-cleanup-contract-20261212.md` → `plans/archive/review-mac-cleanup-contract-20261212.md` | `review` | yes | — | 38 | `c7d49fa8f7fb425a6b596259f153909afbf1616acdc5be2084e89b5eaa9abe9c` |
| 62 | `plans/review-phase-plan-evidence.md` → `plans/archive/review-phase-plan-evidence.md` | `review` | yes | — | 158 | `fcf5e54e04eb0a381b9bc161241eccda6a31f682a58dcb370d24d33d24034183` |
| 63 | `plans/review-phase-plan-r2-detailed.md` → `plans/archive/review-phase-plan-r2-detailed.md` | `review` | yes | — | 146 | `14a6af16dc3f273ad1f3f23d544dc09028dfc3e051ba511659eb057d940f8430` |
| 64 | `plans/review-phase-plan-r2.md` → `plans/archive/review-phase-plan-r2.md` | `review` | yes | — | 148 | `9352eaaa22ba2af6bde7c41c6f3a9fe5692e2cf3b1181b620df3022c5a3b8aab` |
| 65 | `plans/review-phase-plan-r4-staleness-20261212.md` → `plans/archive/review-phase-plan-r4-staleness-20261212.md` | `review` | yes | — | 102 | `18c9a8449ffb9432edd0c2e5201d2f9fded1d1d017f960ea2b0a8b40e95d434f` |
| 66 | `plans/review-phase1-gate-execution-20261212.md` → `plans/archive/review-phase1-gate-execution-20261212.md` | `review` | yes | — | 64 | `61d2b64755e9e4607861d7032cdad0da5556d92c48b637675d8bf46c159e46f4` |
| 67 | `plans/review-phase2-ci-fix-20261212 2.md` → `plans/archive/review-phase2-ci-fix-20261212 2.md` | `review` | no | — | 257 | `341b5324cff2ed53fd9e811c3d449e9118086309eb5f1da7f384005f4e2c84a4` |
| 68 | `plans/review-phase2-ci-fix-20261212.md` → `plans/archive/review-phase2-ci-fix-20261212.md` | `review` | yes | — | 257 | `341b5324cff2ed53fd9e811c3d449e9118086309eb5f1da7f384005f4e2c84a4` |
| 69 | `plans/review-phase2-python-ci-20261212.md` → `plans/archive/review-phase2-python-ci-20261212.md` | `review` | yes | — | 194 | `562b8b6daaf99024c082e3e61b35833bb567787bdfd676e8c26a61763b666659` |
| 70 | `plans/review-phase3-abi3-buildconfig-20261212.md` → `plans/archive/review-phase3-abi3-buildconfig-20261212.md` | `review` | yes | — | 32 | `94bbac63983b6f0b4c67853b8598f9705894667a0366ba0931908dc0691f6e70` |
| 71 | `plans/review-phase3-abi3-r2-20261212.md` → `plans/archive/review-phase3-abi3-r2-20261212.md` | `review` | yes | — | 36 | `be99c8403d2392461106306c2336d3458035d1173f367a642834bcc6f8fe27b1` |
| 72 | `plans/review-phase3-abi3-r3-20261212.md` → `plans/archive/review-phase3-abi3-r3-20261212.md` | `review` | yes | — | 33 | `e9f25d7d274f288ea024366054c562ed0b6c9c7895b754e610a53aad7483a5b8` |
| 73 | `plans/review-phase3-build-config-20261212.md` → `plans/archive/review-phase3-build-config-20261212.md` | `review` | yes | — | 43 | `970899f148faeb4784677bf27c6ddca7ec89d8f8030d44728ccb3b3c362c4cec` |
| 74 | `plans/review-phase3-build-config-r2-20261212.md` → `plans/archive/review-phase3-build-config-r2-20261212.md` | `review` | yes | — | 40 | `83574fd958dcd41c894de9910b4a721a3c898c397a67ca30e4cf4da6a7cd7b27` |
| 75 | `plans/review-phase3-ci-matrix-analysis-20261212.md` → `plans/archive/review-phase3-ci-matrix-analysis-20261212.md` | `review` | yes | — | 23 | `667559a91cd7ca572ed03922371b04429e292aadfaa2ec3854bb8023cb63590c` |
| 76 | `plans/review-phase3-linux-workflow-20261212.md` → `plans/archive/review-phase3-linux-workflow-20261212.md` | `review` | yes | — | 90 | `8d460a2078dfe23e30fe04a789f222fd2403d0b9bea213fab8abb97fa774eb63` |
| 77 | `plans/review-phase3-linux-workflow-r2-20261212.md` → `plans/archive/review-phase3-linux-workflow-r2-20261212.md` | `review` | yes | — | 67 | `3e15994ad69bee0539e9fa317bdf18db14984dbd85c6a385f21aa8b6c4dff7e7` |
| 78 | `plans/review-phase3-runbook-mac-20261212.md` → `plans/archive/review-phase3-runbook-mac-20261212.md` | `review` | yes | — | 175 | `4d16fd63498754eb04afea654a200b6f0de838a43544f9381b41d814bc814410` |
| 79 | `plans/review-phase3-runbook-mac-r2-20261212.md` → `plans/archive/review-phase3-runbook-mac-r2-20261212.md` | `review` | yes | — | 63 | `35c0356846bb8d7b0830d8bd302054865343164044f975c3e8374dcc7c973fbe` |
| 80 | `plans/review-phase3-rust-matrix-fix-20261212.md` → `plans/archive/review-phase3-rust-matrix-fix-20261212.md` | `review` | yes | — | 23 | `ded87ef471e7e5829bde5dda602a753bb7100306f21fefcbe7771f99b486454e` |
| 81 | `plans/review-phase3-wheel-matrix-20261212.md` → `plans/archive/review-phase3-wheel-matrix-20261212.md` | `review` | yes | — | 94 | `6083f34958f0818e8ab7156efe9555ecab7afe29cb56b4f742fe8889c79b6944` |
| 82 | `plans/review-phase4-a37-results-20261212.md` → `plans/archive/review-phase4-a37-results-20261212.md` | `review` | yes | — | 186 | `43b00831e9449e9c24c55ce28c0d7f28c6a744ab4a6b3a957f52ba74b761e85d` |
| 83 | `plans/review-phase4-a37-runner-20261212.md` → `plans/archive/review-phase4-a37-runner-20261212.md` | `review` | yes | — | 32 | `f0c5ac7414185a98d9fe2097594c9595c4fce611a069b098b0022b38479f91f8` |
| 84 | `plans/review-phase4-a37-runner-r2-20261212.md` → `plans/archive/review-phase4-a37-runner-r2-20261212.md` | `review` | yes | — | 206 | `f30fbb060537dfdef85710417e75221bd47368a5699fa2903ba66a49b5882cdd` |
| 85 | `plans/review-phase4-claims-tool-20261212.md` → `plans/archive/review-phase4-claims-tool-20261212.md` | `review` | yes | — | 136 | `ec58607ad9f220435648ffec143db22ef9c40e4d9ebbbcd81cb4542c2e6bfd24` |
| 86 | `plans/review-phase4-claims-tool-r2-20261212.md` → `plans/archive/review-phase4-claims-tool-r2-20261212.md` | `review` | yes | — | 109 | `d39338ec4adb204a0a6f8666637079ad6709bf44f2c7f4c21c8e0d73545179ed` |
| 87 | `plans/review-phase4-compose-parity-20261212.md` → `plans/archive/review-phase4-compose-parity-20261212.md` | `review` | yes | — | 98 | `360e45bdaffce43e8213c52211c86ebe072b2d4bba0f971d36e457b00b24b093` |
| 88 | `plans/review-phase4-compose-parity-r2-20261212.md` → `plans/archive/review-phase4-compose-parity-r2-20261212.md` | `review` | yes | — | 30 | `bd1d0a18b4254fba295fec4d1b8ffc203f06a16daa43819938139c45ba4679d8` |
| 89 | `plans/review-phase4-compose-parity-r3-20261212.md` → `plans/archive/review-phase4-compose-parity-r3-20261212.md` | `review` | yes | — | 27 | `fc68401a0e6cc4361aed1871a71b4579c6e15b75b99cd61c1cf7b204979ca3c1` |
| 90 | `plans/review-phase4-compose-parity-r4-20261212.md` → `plans/archive/review-phase4-compose-parity-r4-20261212.md` | `review` | yes | — | 32 | `350d0453bb8a512fc7957b5d03c718738b4d2de37afa9d86236d98461f6ab25c` |
| 91 | `plans/review-phase4-composed2-20261212.md` → `plans/archive/review-phase4-composed2-20261212.md` | `review` | yes | — | 68 | `73f091e135855955ddfb2aec5004d360d5e9c7b3fc4f0ca45608991a7620fc65` |
| 92 | `plans/review-phase4-exit-audit-20261212.md` → `plans/archive/review-phase4-exit-audit-20261212.md` | `review` | yes | — | 95 | `b0633faf7f49728b7d30addd86fda6f38969fc380ca18e79762aba8c3c8db1c3` |
| 93 | `plans/review-phase4-exit-audit-r6-20261212.md` → `plans/archive/review-phase4-exit-audit-r6-20261212.md` | `review` | yes | — | 37 | `91e022012cad8c74caec9285bd198696a6d86519713e4130cd0ccf741e2f02d9` |
| 94 | `plans/review-phase4-mac-results-20261212.md` → `plans/archive/review-phase4-mac-results-20261212.md` | `review` | yes | — | 150 | `679ff1691e28e7268735f23fa31099dd4ba3befa3659d796f2602bccf166cf3d` |
| 95 | `plans/review-phase4-mac-run-20261212.md` → `plans/archive/review-phase4-mac-run-20261212.md` | `review` | yes | — | 256 | `8a9286063b5f84d99a5a164cafda3e1aa390b57ed13b1812e0a8b4b92d8d4b2c` |
| 96 | `plans/review-phase4-mac-runner-r2-20261212.md` → `plans/archive/review-phase4-mac-runner-r2-20261212.md` | `review` | yes | — | 94 | `1f1edebba0e9d7caa1aea2ee4c39c4f7c459c1c863ee935fd5786ec6c778bf50` |
| 97 | `plans/review-phase4-mac-runner-r2b-20261212.md` → `plans/archive/review-phase4-mac-runner-r2b-20261212.md` | `review` | yes | — | 138 | `1b218e7eb99ecdb681412dfec42443ae6b0257703d1c8c8a4b59326a7a9460e5` |
| 98 | `plans/review-phase4-manifest-tooling-20261212.md` → `plans/archive/review-phase4-manifest-tooling-20261212.md` | `review` | yes | — | 164 | `acf09ac11372b4ba8f6c3448c682c81cb537c656c0d9feb82d614a324c250899` |
| 99 | `plans/review-phase4-manifest-tooling-r2-20261212.md` → `plans/archive/review-phase4-manifest-tooling-r2-20261212.md` | `review` | yes | — | 61 | `3f3a354aaa0e63a55c8e8f4f565aa11b8133d4e61c4f3f3fd806383d1d3a25ba` |
| 100 | `plans/review-phase4-promotion-commands-902911fe-20261212.md` → `plans/archive/review-phase4-promotion-commands-902911fe-20261212.md` | `review` | yes | — | 111 | `c2d07b7e3c8cc3e6ad0213501541e1f96b5edc41799e89ef70b15e73d748b80f` |
| 101 | `plans/review-phase4-promotion-commands-902911fe-r2-20261212.md` → `plans/archive/review-phase4-promotion-commands-902911fe-r2-20261212.md` | `review` | yes | — | 83 | `b24aa6446e01090bc7d2ed1160a4b8557f405b2e720003eb61b4eb13bf6de83a` |
| 102 | `plans/review-phase4-protocol-conformance-20261212b.md` → `plans/archive/review-phase4-protocol-conformance-20261212b.md` | `review` | yes | — | 235 | `87a5d462217c9a2ca4e75e5eac990df03c569e7039bd8f828200dfc055e9b188` |
| 103 | `plans/review-phase4-requirements-map-20261212.md` → `plans/archive/review-phase4-requirements-map-20261212.md` | `review` | yes | — | 48 | `feb00dbc3b59ae7ff55d83cdefe6951935ff6becb1d5a21c3cedd7d69aa52062` |
| 104 | `plans/review-phase4-run_repeats-20261212.md` → `plans/archive/review-phase4-run_repeats-20261212.md` | `review` | yes | — | 104 | `8c38756939c7eb2d435682e58a7aae9da196d1475c3009c7be9904edc089db85` |
| 105 | `plans/review-phase4-run_repeats-r2-20261212.md` → `plans/archive/review-phase4-run_repeats-r2-20261212.md` | `review` | yes | — | 92 | `3be3fb688c2015b01d132a3b35c889122a1f06f5e4ca2666470a1abded711720` |
| 106 | `plans/review-phase4-run_repeats-r3-20261212.md` → `plans/archive/review-phase4-run_repeats-r3-20261212.md` | `review` | yes | — | 146 | `e3961516149f7c7da440afe5b415dc820d884c4e1ded0d292ad2410513facfb6` |
| 107 | `plans/review-phase4-run_repeats-r4-20261212.md` → `plans/archive/review-phase4-run_repeats-r4-20261212.md` | `review` | yes | — | 41 | `25a606a9fa200f78bd46e56069f7d49134ebb7a738efdb3f78dc3c8da12d00d9` |
| 108 | `plans/review-phase4-runner-fix-20261212.md` → `plans/archive/review-phase4-runner-fix-20261212.md` | `review` | yes | — | 47 | `14d09c9e70b0503304e0454e784a23395eac92640b9c1bab7270864fd2dad2ff` |
| 109 | `plans/review-phase4-stats-spec-20261212.md` → `plans/archive/review-phase4-stats-spec-20261212.md` | `review` | yes | — | 83 | `8f5ad37b346b6f32e0a42bda8d4ef5714da9a0b28374a4ffcbd3e2338474dbd2` |
| 110 | `plans/review-phase4-stats-spec-r2-20261212.md` → `plans/archive/review-phase4-stats-spec-r2-20261212.md` | `review` | yes | — | 108 | `a066648abe847c0deec7ad7b4c8695d89edd212d86de7036830b179907109451` |
| 111 | `plans/review-phase4-stats-spec-r3-20261212.md` → `plans/archive/review-phase4-stats-spec-r3-20261212.md` | `review` | yes | — | 76 | `cb66a3c637dc3b3fffd1c7b4a020b0a8edd599c7845b85d91f479c358ff18800` |
| 112 | `plans/review-phase5-ci-capture-recipe-session21.md` → `plans/archive/review-phase5-ci-capture-recipe-session21.md` | `review` | no | ?? | 11 | `625325bf42e6387ca09a953dcfe1eae4e9403eb836f957b85d06dc9c8808ca25` |
| 113 | `plans/review-phase5-determinism-tests.md` → `plans/archive/review-phase5-determinism-tests.md` | `review` | yes | — | 62 | `7914952421fc571c612fb10407eeea575ef63e3bf5eb7fe6c68ba386c65e7805` |
| 114 | `plans/review-phase5-exit-criteria.md` → `plans/archive/review-phase5-exit-criteria.md` | `review` | yes | — | 53 | `1623a8f994093a9f8ffa94dd68ec02d374f64ddc6879af3faa51369a41fc8802` |
| 115 | `plans/review-phase5-final-r2.md` → `plans/archive/review-phase5-final-r2.md` | `review` | yes | — | 59 | `995b4cba574f330032ca24be5f09f58a1663346bdd1e374c248e157b3c2810c6` |
| 116 | `plans/review-phase5-final-r3.md` → `plans/archive/review-phase5-final-r3.md` | `review` | yes | — | 45 | `3e70834e2fc7f91a1114345b47ac1316596e4121ee3ceaf85d68bc58b7ab14b6` |
| 117 | `plans/review-phase5-final.md` → `plans/archive/review-phase5-final.md` | `review` | yes | — | 54 | `b179fcd7857da9075b1d74ee3c810288cd72b4e1bf8a0aa78f57624c29fabafc` |
| 118 | `plans/review-phase5-gate-fix4.md` → `plans/archive/review-phase5-gate-fix4.md` | `review` | yes | — | 37 | `6cadb0e30cab355ef6cbb29f80cacf84be2d50c1c480412396ea40a97a5c8fea` |
| 119 | `plans/review-phase5-h1a-ext-generator.md` → `plans/archive/review-phase5-h1a-ext-generator.md` | `review` | yes | — | 42 | `3e29a50a6ed4e1736a13ad705cf6bdedd59c48b50e18cd80bbf37e642d21a032` |
| 120 | `plans/review-phase5-h1a-fix-generator.md` → `plans/archive/review-phase5-h1a-fix-generator.md` | `review` | yes | — | 42 | `905cb4029bf2aa42377af3afc84787679064ba3ddf763870f0fdd1361b1e421f` |
| 121 | `plans/review-phase5-h1a-generator.md` → `plans/archive/review-phase5-h1a-generator.md` | `review` | yes | — | 53 | `ffc52fe6b6f5ea76a12313525ba555ec524de6f79e7caf495353ddf34a247052` |
| 122 | `plans/review-phase5-h2-debug.md` → `plans/archive/review-phase5-h2-debug.md` | `review` | yes | — | 47 | `638c9ec5d547111eeacec38e46b8f605296ebbbd746ea13f4a190c73221a2ce4` |
| 123 | `plans/review-phase5-h2-source-fix.md` → `plans/archive/review-phase5-h2-source-fix.md` | `review` | yes | — | 46 | `bec0ca96bc3adf239947830a42fa0b59c79c12ebb4cc19efe3860b0f33386b77` |
| 124 | `plans/review-phase5-h3a-byte-parity.md` → `plans/archive/review-phase5-h3a-byte-parity.md` | `review` | yes | — | 52 | `b91f895fcdfc838f849ffec7aa283a7e7a6f5b70e897ddfefd6ee37e5bafe3c4` |
| 125 | `plans/review-phase5-harness-chunks-20261212.md` → `plans/archive/review-phase5-harness-chunks-20261212.md` | `review` | yes | — | 74 | `1fad9920c8a4abd25029f2cb4c039705da1028307d58005a93411c465602fb73` |
| 126 | `plans/review-phase5-harness-chunks-r2-20261212.md` → `plans/archive/review-phase5-harness-chunks-r2-20261212.md` | `review` | yes | — | 45 | `5ee7050c213595e867c2604f78a8789f28e47e7d04f14c56c63b60016db98be2` |
| 127 | `plans/review-phase5-harness-chunks-session21.md` → `plans/archive/review-phase5-harness-chunks-session21.md` | `review` | no | ?? | 28 | `95fd72755c6a785d5d4fa3163d151722291343df36d364a4cfebc123a342817b` |
| 128 | `plans/review-phase5-harness-citations.md` → `plans/archive/review-phase5-harness-citations.md` | `review` | yes | — | 135 | `c95b570d01410db76029d57843422b1d6bca1490467fbe36ad14b804237f2d42` |
| 129 | `plans/review-phase5-loader-tests.md` → `plans/archive/review-phase5-loader-tests.md` | `review` | yes | — | 65 | `eddd42fb72379f29a71072b7f5fcfdd50ad45707b1ac9600ae1b1b8998b73124` |
| 130 | `plans/review-phase5-normalization-trio.md` → `plans/archive/review-phase5-normalization-trio.md` | `review` | yes | — | 41 | `4ddf9bed1ddfabcb08367febfc58c10863604b8f5591b59290c53527e5296bd3` |
| 131 | `plans/review-phase5-parity-doc-locator.md` → `plans/archive/review-phase5-parity-doc-locator.md` | `review` | yes | — | 36 | `fa1c0dcbd1bc23164ce9d4b1e086d8f6955d3246bd395620298608da16b6a00f` |
| 132 | `plans/review-phase5-parity-precheck-20261212.md` → `plans/archive/review-phase5-parity-precheck-20261212.md` | `review` | yes | — | 62 | `a9248814c7c0fc3b59cb6fab43900e6ae57fb94d60d896f60e30bd0ced5c229c` |
| 133 | `plans/review-phase5-parity-precheck-r2-20261212.md` → `plans/archive/review-phase5-parity-precheck-r2-20261212.md` | `review` | yes | — | 53 | `89ed06783e924c90352dcbcabdc8a37f474b103517b0dd023d5c5089a5b4e4a6` |
| 134 | `plans/review-phase5-parity-preflight-20261212.md` → `plans/archive/review-phase5-parity-preflight-20261212.md` | `review` | yes | — | 139 | `1d045c338f2f0a5f928544277143670a17099dde60cfa4369481a9786931595b` |
| 135 | `plans/review-phase5-parity-workflow.md` → `plans/archive/review-phase5-parity-workflow.md` | `review` | yes | — | 65 | `1ac224b27f901da1d7ebfa2856845e88c7d017ab88916f588b1616b685fbe891` |
| 136 | `plans/review-phase5-rust-parity-plan-20261212.md` → `plans/archive/review-phase5-rust-parity-plan-20261212.md` | `review` | yes | — | 350 | `553258bb28b71f9bfc9fa617c3491168359674d55aac88003d168ff7dcc8f22a` |
| 137 | `plans/review-phase5-schema-consistency.md` → `plans/archive/review-phase5-schema-consistency.md` | `review` | yes | — | 93 | `5032b9a1bca1afb3329a4e5630f87484d36d6b65902dc222e082ac8354e21e4e` |
| 138 | `plans/review-phase5-verify-scope-session21.md` → `plans/archive/review-phase5-verify-scope-session21.md` | `review` | no | ?? | 47 | `0d3b49e8267f66d5494b9702d42a9bd4b19fe7b14ec561794a79bb36e3be8fd7` |
| 139 | `plans/review-phase6-chunk-precheck-20261212.md` → `plans/archive/review-phase6-chunk-precheck-20261212.md` | `review` | yes | — | 32 | `526b29d648519d00ac25f22eab2cd80d9277f527c585390b5095b8eacf66101c` |
| 140 | `plans/review-phase6-consolidation-20261212.md` → `plans/archive/review-phase6-consolidation-20261212.md` | `review` | yes | — | 87 | `5070397fe32a7b4a3ec7005149951161674c66b8a2e46395d79ff18cbda0804c` |
| 141 | `plans/review-r10-fixes.md` → `plans/archive/review-r10-fixes.md` | `review` | yes | — | 122 | `9171d585b43c6b7e793adf87a04eefa080cffdd307b177375869574cda6dcf92` |
| 142 | `plans/review-r11-phase-plan-r3.md` → `plans/archive/review-r11-phase-plan-r3.md` | `review` | yes | — | 94 | `352c84850aebf0c3951843088c2cc3a728338415500c01953fa75d1638d65e17` |
| 143 | `plans/review-r12-phase-plan-r4.md` → `plans/archive/review-r12-phase-plan-r4.md` | `review` | yes | — | 79 | `f6260999bb5e6d6049828318cec12174ab03c35ae3f7a1a94e3a6d332016d397` |
| 144 | `plans/review-r13a-e6-runbook-final.md` → `plans/archive/review-r13a-e6-runbook-final.md` | `review` | yes | — | 96 | `7fc20b5a04d41027267f7215a5bc1f93706040a08d24762797f90a36e17da5cf` |
| 145 | `plans/review-r13b-e6-runbook-final.md` → `plans/archive/review-r13b-e6-runbook-final.md` | `review` | yes | — | 95 | `31d3ca5a9cb6583935b0142d471ba5df9234f9569900a5e33612467c753a996c` |
| 146 | `plans/review-r5-state-docs-verify.md` → `plans/archive/review-r5-state-docs-verify.md` | `review` | yes | — | 119 | `b23c855ab38083c2f523c86a452d669b175393b0e664c03b259d30a779a6d0e5` |
| 147 | `plans/review-r6-e6-runbook-baseline.md` → `plans/archive/review-r6-e6-runbook-baseline.md` | `review` | yes | — | 107 | `d8136f93a8b88c61978156b7a88f0999d76d2cad81bff12f070ac4d9cb50dc7e` |
| 148 | `plans/review-r7-phase-plan.md` → `plans/archive/review-r7-phase-plan.md` | `review` | yes | — | 92 | `d6cefd6489d113d4a16d883fc5e15b5ca242b3cf57cd01f4a2f10eb1c37fc554` |
| 149 | `plans/review-r8-evidence-index.md` → `plans/archive/review-r8-evidence-index.md` | `review` | yes | — | 114 | `cf0b0ef4047eb8d11b8188bee936568f8f32a5606b9a72a69308ff389dbaa2be` |
| 150 | `plans/review-r9-phase-plan-r2.md` → `plans/archive/review-r9-phase-plan-r2.md` | `review` | yes | — | 104 | `b9a65ea974cf1a69b5dd413381be70db94afb29a715418a9476762931bed84f1` |
| 151 | `plans/review-recall-silent-failure-20261212.md` → `plans/archive/review-recall-silent-failure-20261212.md` | `review` | yes | — | 69 | `0eb617f910582c28843bfe4dbec91e9b818607315d7054d24beb8f80dbbb1caf` |
| 152 | `plans/review-runner-refusal-tests-20261212.md` → `plans/archive/review-runner-refusal-tests-20261212.md` | `review` | yes | — | 393 | `d01d179d4857e5713f2df8a05f8985804fff50ff9eeea39e9e4203664b0d6a08` |
| 153 | `plans/review-state-docs.md` → `plans/archive/review-state-docs.md` | `review` | yes | — | 113 | `196b936131e5c2de3e261a9e550a8b5b68fb081e750316010823f80936dba239` |
| 154 | `plans/review-verification-d-c.md` → `plans/archive/review-verification-d-c.md` | `review` | yes | — | 152 | `9d9de347b46f4d424a8742e61a142268554339d51afc104a2e2e8cda71a99c02` |
| 155 | `plans/state-docs-fixes.md` → `plans/archive/state-docs-fixes.md` | `analysis` | yes | — | 217 | `042a86d38412f6786545ac3162f90ce5c8ce6432f726cb1cc6ed0d3b371585f4` |
| 156 | `plans/untracked-inventory.md` → `plans/archive/untracked-inventory.md` | `evidence` | yes | — | 129 | `db09dcfc4dc967d308b17289c7874e06ef803e51d248b6cbaff1ceacda7c2e8e` |
| 157 | `plans/work-c12-audit.md` → `plans/archive/work-c12-audit.md` | `work` | no | ?? | 125 | `cecc9ebafbf06ba7d2e245122a95b1c66f7d54ebbe9dff631d993c479131970d` |
| 158 | `plans/work-golden-drift-fix.md` → `plans/archive/work-golden-drift-fix.md` | `work` | no | ?? | 66 | `24e45181e437091604d395073193c1636e95e5d17086fd246a8c4b2b1bbac103` |
| 159 | `plans/work-link-check-session21.md` → `plans/archive/work-link-check-session21.md` | `work` | no | ?? | 90 | `80e2d8add1b1f7a965297d73755a12bc1631d06c36ea0e241edc801be3cfebb5` |
| 160 | `plans/work-ruff-fix.md` → `plans/archive/work-ruff-fix.md` | `work` | no | ?? | 61 | `bd3ea1409cc41ed2427e2c7060df720468f778cd6fe4ccc507205601205ac324` |

### 2.1 Reconciliation with the C3 prep snapshot (203 rows, 2026-12-16)

`plans/phase6-c3-prep-s23.md` §2.3 lists 203 files. The difference is **43 files that are now
protected** (and **0 additions**), i.e. this manifest is a strict subset:

| protection class | files removed from the C3 set | why |
|---|---:|---|
| `phase5-*.md` | 27 | Phase 5 exit gate is still open (criteria 1–16, CI matrix pending); archiving open-gate evidence now would move files the active Phase 5 work cites. |
| `phase9-wheel-staging.md` | 1 | open future-phase staging doc, not a closed-phase record. |
| Phase 6 control/execution docs (`phase6-chunk-precheck.md`, `phase6-docs-merge-map.md`, `phase6-user-gated-items.md`) | 3 | `plans/review-phase6-c3-prep-s23.md` items 2–3 require the current control chain and user-gated items to stay live unless a reviewed replacement exists. |
| session-23 work/review products (`review-*-s23.md`, `work-*-s23.md`) | 12 | active outputs of in-flight Phase 5/6 tasks; several are direct inputs to open gates. |
| **total** | **43** | 203 − 43 = 160 |

This is the reviewer's "freeze and review each proposed source, destination, owner, scope, tracked/
dirty status and intended disposition" applied to the live tree; the C3 prep's historical 203 count
is retained only as provenance, never as the execution input.

### 2.2 Untracked files in the move set

Nine of the 160 are untracked at freeze time (shown `tracked = no` in the table). They move by
ordinary filesystem rename; the execution plan's `git status`-based checks cannot see them, which is
why §10 compares the filesystem and C3's execution log, not `git status` counts. A moved untracked
file stays untracked until someone adds it; C5 records that fact and does not `git add`.

### 2.3 Destination collisions

`plans/archive/` currently contains one file: `CONSOLIDATION-SUMMARY.md` (§12). No move destination
exists today, so no collision is expected. Rule if one appears at execution: **stop**; a collision
needs an approved rename, and filenames may not be changed to resolve it (leaf-move rule).

### 2.4 What is NOT in this manifest

- No new files: `docs/README.md` (C1) and `plans/README.md` (C3) are creations, recorded in the
  summary (§12), not as moves.
- No C4 edits, no C2 dispositions (§5), no `.cao-tasks` artifacts, no `docs/releases/phase0/`
  (frozen), no deletions (D-006: moves archive; deletion is user-gated).

### 2.5 Change control

The approved set is the 160 rows above plus the four C1 rows (§4) and any C2 row that a recorded
decision activates (§5). Adding, removing, renaming or re-scoping any row requires a new review of
this file; C5 must not "reconcile" a difference by editing the manifest to match the tree.

---

## 3. Protected LIVE set (94 files, never moved)

These stay at `plans/` root; C5 asserts their presence and, except for C4's declared edits, their
content equality with the frozen hashes (V7). The "in C3 snapshot?" column proves the delta in §2.1.

| # | protected at `plans/` (never moved) | protection class | in C3 snapshot? |
|---:|---|---|---|
| 1 | `plans/phase-plan-r5.md` | current-phase plan (C4 edits phase-plan.md D5) | no |
| 2 | `plans/phase-plan.md` | current-phase plan (C4 edits phase-plan.md D5) | no |
| 3 | `plans/phase5-byte-parity-status.md` | open Phase 5 gate / evidence input | yes |
| 4 | `plans/phase5-c6-slow-path.md` | open Phase 5 gate / evidence input | yes |
| 5 | `plans/phase5-ci-capture-recipe.md` | open Phase 5 gate / evidence input | yes |
| 6 | `plans/phase5-ci-consistency-check.md` | open Phase 5 gate / evidence input | yes |
| 7 | `plans/phase5-ci-cost-flake-analysis.md` | open Phase 5 gate / evidence input | yes |
| 8 | `plans/phase5-ci-evidence-plan.md` | open Phase 5 gate / evidence input | yes |
| 9 | `plans/phase5-ci-workflow-audit.md` | open Phase 5 gate / evidence input | yes |
| 10 | `plans/phase5-dsp-test-inventory.md` | open Phase 5 gate / evidence input | yes |
| 11 | `plans/phase5-exception-ledger.md` | open Phase 5 gate / evidence input | yes |
| 12 | `plans/phase5-exit-criteria.md` | open Phase 5 gate / evidence input | yes |
| 13 | `plans/phase5-golden-consumer-map.md` | open Phase 5 gate / evidence input | yes |
| 14 | `plans/phase5-harness-chunks.md` | open Phase 5 gate / evidence input | yes |
| 15 | `plans/phase5-harness-verify.md` | open Phase 5 gate / evidence input | yes |
| 16 | `plans/phase5-index-task-report.md` | open Phase 5 gate / evidence input | yes |
| 17 | `plans/phase5-local-run-matrix.md` | open Phase 5 gate / evidence input | yes |
| 18 | `plans/phase5-locator-contract.md` | open Phase 5 gate / evidence input | yes |
| 19 | `plans/phase5-normalization-audit.md` | open Phase 5 gate / evidence input | yes |
| 20 | `plans/phase5-parity-precheck.md` | open Phase 5 gate / evidence input | yes |
| 21 | `plans/phase5-parity-test-matrix.md` | open Phase 5 gate / evidence input | yes |
| 22 | `plans/phase5-parity.md` | open Phase 5 gate / evidence input | yes |
| 23 | `plans/phase5-red-inventory.md` | open Phase 5 gate / evidence input | yes |
| 24 | `plans/phase5-rust-coverage-gaps.md` | open Phase 5 gate / evidence input | yes |
| 25 | `plans/phase5-rust-parity-plan.md` | open Phase 5 gate / evidence input | yes |
| 26 | `plans/phase5-signal-golden-contract.md` | open Phase 5 gate / evidence input | yes |
| 27 | `plans/phase5-test-mapping.md` | open Phase 5 gate / evidence input | yes |
| 28 | `plans/phase5-verify-script-map.md` | open Phase 5 gate / evidence input | yes |
| 29 | `plans/phase5-zlib-evidence.md` | open Phase 5 gate / evidence input | yes |
| 30 | `plans/phase6-archive-summary-prep-s23.md` | Phase 6 control/execution chain | no |
| 31 | `plans/phase6-c1-prep-s23.md` | Phase 6 control/execution chain | no |
| 32 | `plans/phase6-c2-rulings-brief.md` | Phase 6 control/execution chain | no |
| 33 | `plans/phase6-c2-vote-prep-s23-detail.md` | Phase 6 control/execution chain | no |
| 34 | `plans/phase6-c2-vote-prep-s23.md` | Phase 6 control/execution chain | no |
| 35 | `plans/phase6-c3-live-inventory-s23.md` | Phase 6 control/execution chain | no |
| 36 | `plans/phase6-c3-prep-s23.md` | Phase 6 control/execution chain | no |
| 37 | `plans/phase6-c4-prep-s23.md` | Phase 6 control/execution chain | no |
| 38 | `plans/phase6-c5-prep-s23.md` | Phase 6 control/execution chain | no |
| 39 | `plans/phase6-c6-checker-fix-prep-s23.md` | Phase 6 control/execution chain | no |
| 40 | `plans/phase6-chunk-precheck.md` | Phase 6 control/execution chain | yes |
| 41 | `plans/phase6-docs-consolidation-plan.md` | Phase 6 control/execution chain | no |
| 42 | `plans/phase6-docs-merge-map.md` | Phase 6 control/execution chain | yes |
| 43 | `plans/phase6-dryrun-path-audit.md` | Phase 6 control/execution chain | no |
| 44 | `plans/phase6-execution-plan.md` | Phase 6 control/execution chain | no |
| 45 | `plans/phase6-link-baseline-s23.md` | Phase 6 control/execution chain | no |
| 46 | `plans/phase6-link-checker-audit-s23.md` | Phase 6 control/execution chain | no |
| 47 | `plans/phase6-link-fix-plan-s23.md` | Phase 6 control/execution chain | no |
| 48 | `plans/phase6-ops-docs.md` | Phase 6 control/execution chain | no |
| 49 | `plans/phase6-readiness-s23.md` | Phase 6 control/execution chain | no |
| 50 | `plans/phase6-user-gated-items.md` | Phase 6 control/execution chain | yes |
| 51 | `plans/phase9-wheel-staging.md` | open future-phase staging | yes |
| 52 | `plans/readme-link-check-20261212.md` | active audit input | no |
| 53 | `plans/review-p5-evidence-c123-s23.md` | session-23 work/review product | yes |
| 54 | `plans/review-phase5-ci-workflow-s23.md` | session-23 work/review product | yes |
| 55 | `plans/review-phase5-golden-ruff-fix-s23.md` | session-23 work/review product | yes |
| 56 | `plans/review-phase5-wording-s23.md` | session-23 work/review product | no |
| 57 | `plans/review-phase6-c1-prep-s23.md` | session-23 work/review product | no |
| 58 | `plans/review-phase6-c2-live-check-s23.md` | session-23 work/review product | no |
| 59 | `plans/review-phase6-c3-prep-s23.md` | session-23 work/review product | no |
| 60 | `plans/review-phase6-c4-prep-s23.md` | session-23 work/review product | no |
| 61 | `plans/review-phase6-c5-prep-s23.md` | session-23 work/review product | no |
| 62 | `plans/review-phase6-execution-plan-s23.md` | session-23 work/review product | yes |
| 63 | `plans/review-phase6-link-baseline-s23.md` | session-23 work/review product | no |
| 64 | `plans/review-phase6-readiness-s23.md` | session-23 work/review product | no |
| 65 | `plans/stale-claims-inventory.md` | active audit input | no |
| 66 | `plans/stale-claims-recheck.md` | active audit input | no |
| 67 | `plans/work-p5-c12-source-s23.md` | session-23 work/review product | yes |
| 68 | `plans/work-p5-c12-tools-s23.md` | session-23 work/review product | no |
| 69 | `plans/work-p5-c13-prep-s23.md` | session-23 work/review product | no |
| 70 | `plans/work-p5-c13-script-draft-s23.md` | session-23 work/review product | no |
| 71 | `plans/work-p5-c14-revalidate-s23.md` | session-23 work/review product | no |
| 72 | `plans/work-p5-c14-s23.md` | session-23 work/review product | yes |
| 73 | `plans/work-p5-c4-c7-mapping-s23.md` | session-23 work/review product | no |
| 74 | `plans/work-p5-c8-s23.md` | session-23 work/review product | yes |
| 75 | `plans/work-p5-c9101115-audit-s23.md` | session-23 work/review product | no |
| 76 | `plans/work-p5-ci-audit-correction-s23.md` | session-23 work/review product | no |
| 77 | `plans/work-p5-evidence-c123-s23.md` | session-23 work/review product | yes |
| 78 | `plans/work-p5-evidence-c7891015-s23.md` | session-23 work/review product | yes |
| 79 | `plans/work-p5-full-tests-s23.md` | session-23 work/review product | yes |
| 80 | `plans/work-p5-golden-crosscheck-s23.md` | session-23 work/review product | no |
| 81 | `plans/work-p5-golden-reapply-s23.md` | session-23 work/review product | no |
| 82 | `plans/work-p5-index-sync-s23.md` | session-23 work/review product | no |
| 83 | `plans/work-p5-loader-native-test-s23.md` | session-23 work/review product | no |
| 84 | `plans/work-p5-native-locator-s23.md` | session-23 work/review product | no |
| 85 | `plans/work-p5-parity-workflow-s23.md` | session-23 work/review product | no |
| 86 | `plans/work-p5-rerun-checklist-s23.md` | session-23 work/review product | no |
| 87 | `plans/work-p5-ruff-reapply-s23.md` | session-23 work/review product | no |
| 88 | `plans/work-p5-rust-warnings-reapply-s23.md` | session-23 work/review product | no |
| 89 | `plans/work-p5-test-mapping-s23.md` | session-23 work/review product | yes |
| 90 | `plans/work-p5-verify-script-s23.md` | session-23 work/review product | no |
| 91 | `plans/work-p5-wording-audit-s23.md` | session-23 work/review product | yes |
| 92 | `plans/work-phase6-c2-live-check-s23.md` | session-23 work/review product | no |
| 93 | `plans/work-phase6-merge-map-fix-s23.md` | session-23 work/review product | no |
| 94 | `plans/work-phase6-plan-gap-check-s23.md` | session-23 work/review product | no |

---

## 4. C1 coverage (actual state, not assumed)

Execution plan chunk C1 (`plans/phase6-execution-plan.md` §4) owns four leaf moves plus one new file.

| item | planned | actual at 2026-12-17 03:35Z | C5 consequence |
|---|---|---|---|
| 4 roadmap moves | `docs/history/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md` → `docs/history/legacy-plans/<same>` | **not executed**: all four still at `docs/history/`; `docs/history/legacy-plans/` does not exist | four C1 manifest rows, hashes frozen below |
| `docs/README.md` | new index of `history/`, `releases/`, `legacy-plans/` | **absent** | recorded as a creation in the summary; must be listed with its own hash after creation (C5 re-reads it, it is not a move row) |
| relative links inside the four sources | none should break | **0 relative links** in all four (checked with the checker's own extraction rules) | no rewrite rows |
| inbound Markdown links to the four | repoint to `legacy-plans/` | **0 Markdown links** in the whole repo resolve to them | no rewrite rows; the execution plan's "2/3/11/10 refs" are plain-text mentions — audit them by grep (§7.5), not by rewrites |
| checker effect | moving into `docs/history/legacy-plans/` is the WARN directory (`scripts/check_relative_links.py` L33) | moving them removes no link and creates no FAIL; any *new* link into the directory would WARN, and `--strict` fails on WARN | C5 requires WARN=0; do not add links into `legacy-plans/` |

Frozen C1 rows (destination identical filename; D-006 move-not-delete; C1 owns `git mv`):

| source → destination (owner C1) | chunk | scope | lines | sha256 |
|---|---|---|---:|---|
| `docs/history/IMPLEMENTATION_PLAN.md` → `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | `C1` | `legacy-roadmap` | 67 | `325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343` |
| `docs/history/MVP_PLAN.md` → `docs/history/legacy-plans/MVP_PLAN.md` | `C1` | `legacy-roadmap` | 77 | `0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b` |
| `docs/history/memdio-complete-plan.md` → `docs/history/legacy-plans/memdio-complete-plan.md` | `C1` | `legacy-roadmap` | 1162 | `1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a` |
| `docs/history/progress-checklist.md` → `docs/history/legacy-plans/progress-checklist.md` | `C1` | `legacy-roadmap` | 89 | `83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c` |

---

## 5. C2 coverage — contingent, decision-gated

C2 owns three dispositions and **no unconditional move**. C5 records whichever decision is approved;
until a decision exists, nothing C2-related is written to the manifest.

| # | subject | options (execution plan §2 row 6–8 / §5 items 1–2) | state today | if chosen, C5 records |
|---|---|---|---|---|
| C2-a | `GEMINI.md` | (A) delete → single-pointer convention, update 16 text refs; (B) banner as secondary pointer | **absent from the tree**, untracked and gitignored (`.gitignore` L199) | no move row in either case; record the decision id and the ref-update evidence |
| C2-b | `memdio-issues.md` | (A) keep at root as live tracker; (B) move to `docs/history/` | present, 376 B, **tracked**; 0 Markdown links to it (text refs only) | only option B produces a move row (below); option A produces none |
| C2-c | `README.md` L18–26 perf table | inline-source the numbers **or** add an "UNVERIFIED" banner | present; no relative links in the table | no move row; C5 records the edit + verification method only |

Contingent row — emitted **only** if option B for C2-b is approved, with `chunk=C2` and the actual
execution date:

| source → destination (owner C2, contingent) | chunk | scope | lines | sha256 |
|---|---|---|---:|---|
| `memdio-issues.md` → `docs/history/memdio-issues.md` | `C2` | `tracker` | 4 | `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f` |

C5 must not infer the decision from the tree: it requires the recorded decision (user gate in
`plans/phase6-execution-plan.md` §5 items 1–2, and the C2 rulings brief) and cites it in the summary.
If a decision changes a file's destination, §2.5 change control applies.

---

## 6. C4 coverage (no moves)

C4 owns content corrections only: the D5 row in `plans/phase-plan.md` and any kept-live doc whose
re-grep finds a stale claim; it never edits `README.md` or archived files. Live markers at freeze:

| marker | location | state |
|---|---|---|
| `READY, NOT DELETED` | `plans/phase-plan.md:55` | still present |
| `D5 Deletion Status` | `plans/stale-claims-recheck.md:76` | still present |

C5 requires C4's re-grep output (the `plans/stale-claims-recheck.md` ACTIVE checks plus the
execution plan §3 command) and records the actual edits by path and line in the summary. C4 edits do
**not** produce manifest rows, but they do invalidate a frozen hash for any *moved* file they touch;
the C4 file set is live-only, so the two sets are disjoint by construction (V7 checks this).

---

## 7. Complete reference-rewrite inventory (69 edits)

Method: the checker's own extraction (inline links, images, reference definitions; fenced code and
inline code stripped), applied to every file in the move set; a row is emitted only when the target
**currently resolves** and the move would break it. This is the reviewer's 68-link set
(57 parent + 10 sibling + 1 inbound), plus the typo repair, which does not resolve today.
Classes:

| class | rows | rule |
|---|---:|---|
| R1 — parent shift | 57 | `../X` → `../../X` in a file moving from `plans/` to `plans/archive/` |
| R2 — live sibling | 10 | `X` → `../X` where `X` stays live at `plans/` (the newly found sibling links) |
| R3 — inbound | 1 | a live file's link to a moved file: `./phase-plan-r4.md` → `./archive/phase-plan-r4.md` |
| R4 — typo repair | 1 | `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` (L320, currently broken) |
| **total** | **69** | |

| # | class | file | line | kind | old target → new target | owner |
|---:|---|---|---:|---|---|---|
| 1 | R1 | `plans/e6-acceptance-checklist.md` | 40 | link | `../memdio-rs/bench/run_bench.py` → `../../memdio-rs/bench/run_bench.py` | C3 |
| 2 | R1 | `plans/e6-verify-completion.md` | 37 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 3 | R1 | `plans/phase3-abi3-decision.md` | 17 | link | `../memdio-rs/Cargo.toml` → `../../memdio-rs/Cargo.toml` | C3 |
| 4 | R1 | `plans/phase3-abi3-decision.md` | 19 | link | `../memdio-rs/Cargo.lock` → `../../memdio-rs/Cargo.lock` | C3 |
| 5 | R1 | `plans/phase3-abi3-decision.md` | 19 | link | `../memdio-rs/Cargo.lock` → `../../memdio-rs/Cargo.lock` | C3 |
| 6 | R1 | `plans/phase3-abi3-decision.md` | 19 | link | `../memdio-rs/Cargo.lock` → `../../memdio-rs/Cargo.lock` | C3 |
| 7 | R1 | `plans/phase3-abi3-decision.md` | 19 | link | `../memdio-rs/Cargo.toml` → `../../memdio-rs/Cargo.toml` | C3 |
| 8 | R1 | `plans/phase3-abi3-decision.md` | 20 | link | `../pyproject.toml` → `../../pyproject.toml` | C3 |
| 9 | R1 | `plans/phase3-abi3-decision.md` | 21 | link | `../memdio-rs/build.rs` → `../../memdio-rs/build.rs` | C3 |
| 10 | R1 | `plans/phase3-abi3-decision.md` | 50 | link | `../memdio-rs/Cargo.lock` → `../../memdio-rs/Cargo.lock` | C3 |
| 11 | R1 | `plans/phase3-abi3-decision.md` | 50 | link | `../memdio-rs/Cargo.lock` → `../../memdio-rs/Cargo.lock` | C3 |
| 12 | R1 | `plans/phase3-abi3-decision.md` | 50 | link | `../memdio-rs/Cargo.lock` → `../../memdio-rs/Cargo.lock` | C3 |
| 13 | R1 | `plans/phase3-abi3-decision.md` | 50 | link | `../memdio-rs/Cargo.toml` → `../../memdio-rs/Cargo.toml` | C3 |
| 14 | R1 | `plans/phase3-abi3-decision.md` | 50 | link | `../memdio-rs/Cargo.toml` → `../../memdio-rs/Cargo.toml` | C3 |
| 15 | R1 | `plans/phase3-abi3-decision.md` | 50 | link | `../memdio-rs/Cargo.toml` → `../../memdio-rs/Cargo.toml` | C3 |
| 16 | R1 | `plans/phase3-abi3-decision.md` | 50 | link | `../memdio-rs/rust-toolchain.toml` → `../../memdio-rs/rust-toolchain.toml` | C3 |
| 17 | R1 | `plans/phase3-abi3-decision.md` | 111 | link | `../memdio-rs/build.rs` → `../../memdio-rs/build.rs` | C3 |
| 18 | R1 | `plans/phase3-abi3-decision.md` | 131 | link | `../memdio-rs/build.rs` → `../../memdio-rs/build.rs` | C3 |
| 19 | R1 | `plans/phase3-abi3-decision.md` | 141 | link | `../memdio-rs/build.rs` → `../../memdio-rs/build.rs` | C3 |
| 20 | R1 | `plans/phase3-linux-targets.md` | 9 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 21 | R1 | `plans/phase3-linux-targets.md` | 9 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 22 | R1 | `plans/phase3-linux-targets.md` | 377 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 23 | R1 | `plans/phase3-linux-targets.md` | 378 | link | `../memdio-rs/Cargo.toml` → `../../memdio-rs/Cargo.toml` | C3 |
| 24 | R1 | `plans/phase3-linux-targets.md` | 378 | link | `../memdio_rs/_loader.py` → `../../memdio_rs/_loader.py` | C3 |
| 25 | R1 | `plans/phase3-wheel-matrix.md` | 3 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 26 | R1 | `plans/phase3-wheel-matrix.md` | 15 | link | `../pyproject.toml` → `../../pyproject.toml` | C3 |
| 27 | R1 | `plans/phase3-wheel-matrix.md` | 19 | link | `../memdio-rs/Cargo.toml` → `../../memdio-rs/Cargo.toml` | C3 |
| 28 | R1 | `plans/phase3-wheel-matrix.md` | 21 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 29 | R1 | `plans/phase3-wheel-matrix.md` | 21 | link | `../memdio-rs/rust-toolchain.toml` → `../../memdio-rs/rust-toolchain.toml` | C3 |
| 30 | R1 | `plans/phase3-wheel-matrix.md` | 25 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 31 | R1 | `plans/phase3-wheel-matrix.md` | 25 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 32 | R1 | `plans/phase3-wheel-matrix.md` | 32 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 33 | R1 | `plans/phase3-wheel-matrix.md` | 33 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 34 | R1 | `plans/phase3-wheel-matrix.md` | 33 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 35 | R1 | `plans/phase3-wheel-matrix.md` | 34 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 36 | R1 | `plans/phase3-wheel-matrix.md` | 50 | link | `../memdio_rs/_loader.py` → `../../memdio_rs/_loader.py` | C3 |
| 37 | R1 | `plans/phase3-wheel-matrix.md` | 50 | link | `../pyproject.toml` → `../../pyproject.toml` | C3 |
| 38 | R1 | `plans/phase3-wheel-matrix.md` | 57 | link | `../memdio_rs/_loader.py` → `../../memdio_rs/_loader.py` | C3 |
| 39 | R1 | `plans/phase4-orchestration-spec.md` | 11 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 40 | R1 | `plans/phase4-orchestration-spec.md` | 11 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 41 | R1 | `plans/phase4-orchestration-spec.md` | 556 | link | `../docs/releases/phase0/provenance.md` → `../../docs/releases/phase0/provenance.md` | C3 |
| 42 | R1 | `plans/phase4-runbook-mac.md` | 25 | link | `../docs/releases/phase0/provenance.md` → `../../docs/releases/phase0/provenance.md` | C3 |
| 43 | R1 | `plans/release-cut-workflow.md` | 3 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 44 | R1 | `plans/release-cut-workflow.md` | 3 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 45 | R1 | `plans/release-cut-workflow.md` | 14 | link | `../status.md` → `../../status.md` | C3 |
| 46 | R1 | `plans/release-cut-workflow.md` | 18 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 47 | R1 | `plans/release-cut-workflow.md` | 18 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 48 | R1 | `plans/release-cut-workflow.md` | 21 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 49 | R1 | `plans/release-cut-workflow.md` | 21 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 50 | R1 | `plans/release-cut-workflow.md` | 25 | link | `../.gitignore` → `../../.gitignore` | C3 |
| 51 | R1 | `plans/release-cut-workflow.md` | 25 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 52 | R1 | `plans/release-cut-workflow.md` | 26 | link | `../status.md` → `../../status.md` | C3 |
| 53 | R1 | `plans/release-cut-workflow.md` | 55 | link | `../pyproject.toml` → `../../pyproject.toml` | C3 |
| 54 | R1 | `plans/release-cut-workflow.md` | 57 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 55 | R1 | `plans/release-cut-workflow.md` | 62 | link | `../backlog.md` → `../../backlog.md` | C3 |
| 56 | R1 | `plans/release-cut-workflow.md` | 67 | link | `../decisions.md` → `../../decisions.md` | C3 |
| 57 | R1 | `plans/review-phase3-ci-matrix-analysis-20261212.md` | 7 | link | `../.github/workflows/rust.yml` → `../../.github/workflows/rust.yml` | C3 |
| 58 | R2 | `plans/phase3-linux-targets.md` | 9 | link | `phase-plan-r5.md` → `../phase-plan-r5.md` | C3 |
| 59 | R2 | `plans/phase3-linux-targets.md` | 372 | link | `phase-plan-r5.md` → `../phase-plan-r5.md` | C3 |
| 60 | R2 | `plans/phase3-wheel-matrix.md` | 3 | link | `phase-plan-r5.md` → `../phase-plan-r5.md` | C3 |
| 61 | R2 | `plans/phase3-wheel-matrix.md` | 3 | link | `phase-plan-r5.md` → `../phase-plan-r5.md` | C3 |
| 62 | R2 | `plans/phase3-wheel-matrix.md` | 21 | link | `phase-plan-r5.md` → `../phase-plan-r5.md` | C3 |
| 63 | R2 | `plans/phase3-wheel-matrix.md` | 61 | link | `phase-plan-r5.md` → `../phase-plan-r5.md` | C3 |
| 64 | R2 | `plans/release-cut-workflow.md` | 3 | link | `phase-plan.md` → `../phase-plan.md` | C3 |
| 65 | R2 | `plans/release-cut-workflow.md` | 14 | link | `phase-plan.md` → `../phase-plan.md` | C3 |
| 66 | R2 | `plans/release-cut-workflow.md` | 19 | link | `phase-plan.md` → `../phase-plan.md` | C3 |
| 67 | R2 | `plans/release-cut-workflow.md` | 57 | link | `phase-plan.md` → `../phase-plan.md` | C3 |
| 68 | R3 | `plans/phase6-docs-consolidation-plan.md` | 300 | link | `./phase-plan-r4.md` → `./archive/phase-plan-r4.md` | C3 or C4 (assignment open) |
| 69 | R4 | `plans/phase3-linux-targets.md` | 320 | link | `phase3-wheel极matrix.md#L17` → `phase3-wheel-matrix.md#L17` | C3 |
### 7.1 The inbound link (R3)

`plans/phase6-docs-consolidation-plan.md:300` → `./phase-plan-r4.md` must become
`./archive/phase-plan-r4.md`. `phase-plan-r4.md` is in the move set, so the link breaks otherwise.
C3 owns the edit only if the supervisor assigns it; otherwise C4 does (C3 prep §3.3 left this open).
C5 records the owner and verifies the result either way.

### 7.2 The typo (R4)

`plans/phase3-linux-targets.md:320` currently contains `phase3-wheel极matrix.md#L17` (broken; the real
file `plans/phase3-wheel-matrix.md` is 11 426 B). Fix the path only; the line's label
(`#L17-L21`) and fragment (`#L17`) are out of scope. Verified broken at freeze.

### 7.3 C1 and C2 rewrites: none

C1's four sources contain no relative links (checked), and no Markdown link anywhere resolves to
them — so C1 needs **zero** rewrites; its "refs" are plain text (§7.5). C2-b's contingent move needs
zero link rewrites for the same reason (0 Markdown links). If either count changes before execution,
the frozen inventory is stale and §2.5 applies.

### 7.4 Why 10 sibling links were missed before

The original prep only looked for `../` targets. A bare sibling name (`phase-plan-r5.md`) resolves
inside `plans/` today and would resolve inside `plans/archive/` after the move, where it does not
exist — it breaks without ever containing `../`. R2 covers every such link that points at a file
that stays live; links to files that move with the source are correctly unchanged.

### 7.5 Non-link path mentions (the checker cannot see these)

Plain-text and backticked paths (`plans/foo.md`, `` `phase-plan.md` ``) are not resolved by
`scripts/check_relative_links.py`. C5 therefore runs a text audit and records it *as text*, never as
a successful link check:

```bash
# References that will be *historically* wrong after the move (record only; no fabrication):
git grep -n -E 'plans/(action-items|e6-verify-completion|phase4-exit-audit)\.md' -- '*.md' '*.py' '*.sh'
# Destination-dir sanity: nothing may already claim the archive path.
git grep -n 'plans/archive/' -- '*.md' '*.py' '*.sh' | grep -v 'CONSOLIDATION-SUMMARY'
```

The rule: preserved historical statements stay as they were; only *links* are rewritten, and only
the rows above. Do not rewrite prose paths to match the new tree.

---

## 8. Manifest format v2 (exact grammar, fail-closed)

`plans/reference-manifest.txt` — one line per move, no headers, no comments, no blank lines:

```
plans/<file> -> plans/archive/<file>  chunk=C3  scope=<tag>  date=<YYYY-MM-DD>  sha256=<64 hex>  lines=<n>
docs/history/<file> -> docs/history/legacy-plans/<file>  chunk=C1  scope=legacy-roadmap  date=<YYYY-MM-DD>  sha256=<64 hex>  lines=<n>
```

- Fields are separated by exactly **two spaces**; ` -> ` by exactly one on each side.
- `<file>` matches `[A-Za-z0-9._ -]+\.md`; the destination basename **must equal** the source
  basename; no `*`, `?`, `[`, `]`, glob, directory or empty field is accepted.
- `scope` ∈ {`review`, `evidence`, `analysis`, `verification`, `gates`, `phase-plans`,
  `phase-specific`, `workflows`, `addenda`, `work`, `legacy-roadmap`}; `chunk` ∈ {`C1`, `C3`}
  (`C2` is allowed **only** after the C2-b option-B decision, §5).
- `sha256` is the pre-move content hash; `lines` the pre-move line count. Both must reproduce the
  frozen table row exactly, so the manifest is verifiable against this file.
- Example (C3):
  `plans/action-items.md -> plans/archive/action-items.md  chunk=C3  scope=analysis  date=2026-12-18  sha256=<64>  lines=147`

Creations (`docs/README.md`, `plans/README.md`) and edits are recorded in the summary, not here.

---

## 9. Generation procedure (at execution, after C1–C3)

1. **Pre-flight (read-only):** re-run the §10 V1 parser against the live tree; if any frozen
   sha256/lines differs, stop and request re-approval. Capture
   `python3 scripts/check_relative_links.py --root . --json /tmp/opencode/c5-pre.json` *before* any
   move (the identity baseline, not a count).
2. **C3 move execution** (C3's job): `git mv` for tracked files, `mv` for the nine untracked ones,
   leaf-move only; C3 emits `/tmp/opencode/c3-executed-moves.tsv` with `source<TAB>destination<TAB>utc`
   per file as it goes. C5 never runs `find` at C5 time to infer what moved — after the move that
   would list what is *left*, not what moved.
3. **Rewrite execution** (C3/C4 per §7.1 ownership): apply exactly the 69 rows; no other content
   edits.
4. **Manifest emission (C5):** for each executed row, emit the §8 line with the frozen scope and the
   actual date; `sha256`/`lines` stay the frozen pre-move values. Sort order: C1 rows first, then C3
   rows by source path. Register the optional C2 row last.
5. **Summary emission (C5):** §12.
6. **Verification:** run V1–V7 (§10) and the absolute gate (§11). Any failure = no sign-off; the
   file is not "fixed up" to pass.

---

## 10. Fail-closed verification (replaces the old count/regex checks)

All validators exit non-zero on any deviation. `set` comparisons are two-directional (omissions and
extras both fail); duplicates fail; invalid lines fail.

**V1 — manifest ↔ frozen table (exact set + fields).**
Parse the §2 table from this file (columns `source → destination`, `scope`, `lines`, `sha256`) and
`plans/reference-manifest.txt` by the §8 grammar; assert equal tuple sets, no duplicates, no
wildcard characters, destination basename == source basename, every `scope` in the vocabulary,
one single `date` value equal to the recorded execution day, and `sha256`/`lines` equal to the
frozen row.

```bash
python3 - <<'PY'
import re,sys
frozen=parse_this_file_table(); man=parse_manifest('plans/reference-manifest.txt')
assert len(man)==len(set(man)), "duplicate manifest rows"
assert set(man)==set(frozen), ("omitted",set(frozen)-set(man),"extra",set(man)-set(frozen))
for src,dst,scope,date_,sha,lines in man:
    assert re.fullmatch(r'[A-Za-z0-9._ -]+\.md', src.split('/')[-1])
    assert src.split('/')[-1]==dst.split('/')[-1]
    assert '*' not in src+dst and '?' not in src+dst
print("V1 ok", len(man))
PY
```

**V2 — actual moves ↔ approved set (three-way).**
Sources: (a) `git status --porcelain=v2 -z` (staged **and** unstaged renames, parsed as pairs, not
counted); (b) `git diff --cached --name-status -M` **and** `git diff --name-status -M` on
`plans docs`; (c) `git log --diff-filter=R --name-status -M <pre-move-SHA>..HEAD -- plans docs` for
moves already committed; (d) the filesystem: every destination exists, every source path is absent;
(e) C3's `/tmp/opencode/c3-executed-moves.tsv`. Assert all five describe the **same** (source,
destination) set, equal to the manifest set, and that the Markdown files under `plans/archive/` contain no `.md` outside
`{frozen destinations} ∪ {CONSOLIDATION-SUMMARY.md}`. Untracked moves appear only in (d) and (e);
that is expected and must still match exactly.

**V3 — content preservation (hash, with exact rewrite allowance).**
For each row: if `sha256(dst) == frozen sha256`, pass. Otherwise the file must be one with approved
rewrite rows; reconstruct the pre-move content by inverse-applying exactly those rows
(`../../`→`../` for R1, `../phase-plan…`→`phase-plan…` for R2) on the named lines, then require
`sha256(reconstructed) == frozen`, and require that a `difflib.unified_diff` between reconstructed
and frozen shows **no other** changed line. Any other difference = fail (unexpected modification).

**V4 — rewrite identity + resolvability.**
For each of the 69 rows: the old target string is absent at that line, the new target is present,
and it resolves (checker resolution semantics: file-relative, fragment/query stripped). Assert the
verified row set equals §7 exactly (identity, not count). Then the aggregate assertion: each of the
classes R1/R2/R3/R4 has zero remaining occurrences in the moved tree (0/57, 0/10, 0/1, 0/1), and
no rewrite was applied to a file outside the two owner sets.

**V5 — link-failure identity, not count.**
Compare the pre-move JSON (`/tmp/opencode/c5-pre.json`) with the post-move JSON: the set of broken
`(path, line, target)` triples must contain **no new member**; repairs are allowed and listed. A
count that stays equal while identities change is a failure (the old `FAIL delta = 0` is deleted).

**V6 — summary content.**
The governing summary (§12) exists, contains one row per manifest line, the creation records
(`docs/README.md`, `plans/README.md`), the C2 decision ids, the C4 edit list, the actual dates, and
a pointer to the preserved flat draft. Its own relative links resolve (it sits inside
`plans/archive/`, so the checker scans it).

**V7 — tree hygiene.**
`git status --short` shows only: the C1/C3 moves, C4's declared edits, the two new indexes, the
manifest, the summary. No protected LIVE file (§3) is modified or deleted except C4's declared edits;
`git diff --name-status HEAD -- plans docs` intersects the LIVE set only at C4's paths.

---

## 11. Absolute link gate (no delta)

```bash
python3 scripts/check_relative_links.py --root . --strict   # must print FAIL=0 WARN=0, exit 0
```

- The gate is absolute: **exit 0 with `FAIL=0` and `WARN=0`**. A non-increasing count is not
  acceptance and no longer appears in this procedure.
- Today the tree is `OK=132 WARN=0 FAIL=86` (85 vanished `.cao-tasks` targets + the §7.2 typo).
  Exit 0 therefore requires the reviewed source-side repairs in `plans/phase6-link-fix-plan-s23.md`
  under approved ownership — the typo R4 repair, the two repoints, and retirement of the `.cao-tasks`
  links at their citing sources — while checker policy stays unchanged and no broad exclusions are
  applied. Until those land, **C5 sign-off is blocked**; the correct action is to report blocked, not
  to weaken the gate.
- After the gate passes, V5 still runs: no new broken identities may appear even while the count
  moves from 86 to 0. `git ls-files .cao-tasks | wc -l` must be 0 (the `.cao-tasks` links are retired
  at their citing sources under the source-only route, not skipped).

---

## 12. `CONSOLIDATION-SUMMARY.md` — path and ownership resolution

**Conflict:** `plans/phase6-execution-plan.md` (§2 row 13, §3 check 5, §4 chunk C5) and this prep
named the phase0 summary path under `plans/archive/phase0/`, while the tree ships the flat
`plans/archive/CONSOLIDATION-SUMMARY.md` (2 453 B, tracked, already cataloguing 11 rows).

**Resolution (governing — decision v1797758846, closed A):** the single governing path is the flat
`plans/archive/CONSOLIDATION-SUMMARY.md`. C5 owns an **append-only** execution log on it and
**preserves the existing draft byte-for-byte** (no edit, no delete; its 11 catalogued rows are carried
forward verbatim under a "carried forward" note). The `plans/archive/phase0/` summary path is
**retired** and the `phase0/` directory is **not** created. Execution-plan §2 row 13, §3 check 5, §4
chunk C5, and prep §1 now name the flat path. Ownership: C5 alone edits the flat draft (append-only);
C3 never touches it; no other chunk writes either path.

---

## 13. Sequencing and blocking conditions

1. C1–C3 executed against the frozen sets in this file; C4 completed; C2 decisions recorded.
2. C3's execution log exists and matches §10 V2.
3. **C5 authoring (draft-first, decision v1797759190 A).** C5 **issues its initial draft first**:
   the manifest + the append-only execution log on the flat summary
   (`plans/archive/CONSOLIDATION-SUMMARY.md`, decision v1797758846), and runs the V1–V7 validator
   suite (§10). This is **authoring**, not final validation — see item 5.
4. The separate **C6 (verification & remediation)** owner then completes the source-side repairs in
   `plans/phase6-link-fix-plan-s23.md` (typo R4 repair, the two repoints, `.cao-tasks` link retirement
   at their citing sources) under approved ownership; checker policy is unchanged and no broad
   exclusions are applied.
5. **C5 acceptance/sign-off** occurs **only after** the absolute strict link gate (§11) is green
   (`python3 scripts/check_relative_links.py --root . --strict` → exit 0, `FAIL=0`, `WARN=0`). C5
   **refuses** (reports blocked, no partial sign-off) if: a frozen hash is stale, the executed set
   differs, a protected file changed unexpectedly, any rewrite row is missing/extra, or the gate
   cannot reach exit 0. Order (approved): C5 draft (item 3) → C6 remediation (item 4) → C5 sign-off
   after green gate (item 5).

## 14. Non-goals

No moves by C5; no content rewrite beyond the 69 rows; no deletion (D-006: move-not-delete, deletion
user-gated); no edits under `docs/releases/phase0/`; no edits to `README.md` (C2) or
`plans/phase-plan.md` (C4); no `.cao-tasks` recovery; no commit/push (D-010/D-011 local-only until
the user authorises).

## 15. Grounding and cross-references

- `plans/phase6-execution-plan.md` §2 rows 5–13, §3 checks 1–6, §4 chunks C1–C5, §5 user gates 1–4.
- `plans/phase6-c3-prep-s23.md` §2.1 (regeneration command — now provenance only), §2.2 LIVE set,
  §2.3 snapshot (203), §3.1–3.5 link audits, §4 scope vocabulary.
- `plans/review-phase6-c3-prep-s23.md` items 1–7 (dynamic set, control chain, ownership, link
  delta, inaccuracies, manifest sequencing, gate statement) — this revision adopts items 1, 3, 4, 6
  and 7 as binding for C5.
- `plans/review-phase6-c5-prep-s23.md` blockers 1–5 (mapped in §0).
- `plans/phase6-link-fix-plan-s23.md` (source-only route: typo R4 repair, the two repoints,
  `.cao-tasks` link retirement) and
  `plans/phase6-link-checker-audit-s23.md` (checker semantics used by V4/V5).
- Live reads at `64fae9b`: `git ls-files plans`, `git status --porcelain`, file bytes/hashes, the
  checker's extraction rules; no mutating command.

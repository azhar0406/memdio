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

## 2. Executed C3 move manifest (3020 .md rows, one per executed move)

**Supersession (2026-12-20, vote **v1797778932** option A; decisions.md s35 user signature `bfa34125…f1ab`).** The frozen 160-row C3 move premise published here on 2026-12-17 (prep revision 2) is **superseded** by the executed set below. The C5 manifest basis is the *actual executed* C3 moves, not the frozen list. The user signed the C3 classifier-manifest at s35 (`decisions.md` s35, SHA-256 `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`, detached whole-file binding); `git show e6e42d8 --name-status -M` (pilot 100 + remainder 2929, per `plans/work-p6-c3-remainder-s38-result.md`) executed **3,029** leaf moves into `plans/archive/` and **0/160** of the frozen rows. The 160 frozen rows classify as **93 ARCHIVE CANDIDATE held** (strict-link-acceptance-pending-signature — stale snapshot label, see §2.2), **64 KEEP LIVE** (inbound references) and **3 DEFER/USER-GATED** (prep §5 / C7 gating); they are left **unmoved** and preserved verbatim in §2.6 as historical (non-parsed) evidence. **This amendment moves nothing** — it records what C3 already executed, exactly as required by option A. `parse_frozen_c3` (validator.py, unchanged) now parses this executed set.

**Snapshot:** the executed C3 set = the files physically present in `plans/archive/` whose source path is absent from `plans/` (verified: 0 archive sources remain; every destination exists). Of the 3,029 executed moves, **3,020 are valid `.md` manifest rows** (table below) and **9 are summary-only non-manifest artifacts** — 6 `.txt`, 2 `.py`, 1 malformed `.md` filename — recorded in §2.4. The flat `plans/archive/` holds 3,030 tracked files (3,021 `.md` including the pre-existing `CONSOLIDATION-SUMMARY.md`, 6 `.txt`, 2 `.py`) = 3,020 executed `.md` rows + `CONSOLIDATION-SUMMARY.md` (not a move) + the 9 non-manifest artifacts.

**Scope tags** are the reviewed vocabulary of `plans/phase6-c3-prep-s23.md` §4 plus the signed manifest's Phase-5/Phase-6 control labels; every scope in this table is in the validator `SCOPE_VOCAB` (`plans/phase6-c5-validator/validator.py`). The signed manifest labels some Phase 5/6 control docs with phase-scoped scopes (`phase5`, `phase6`, `phase6-c2`, `phase6-c4`, `phase6-c5`, `phase6-c6`, `other`) that are outside `SCOPE_VOCAB`; per §2.3 they map to the canonical `phase-specific` bucket. Destination is always the flat `plans/archive/<same filename>` (leaf move, filenames preserved, per D-006 move-not-delete).

**Freeze semantics:** sha256 and line count are the **pre-move** values. The files were moved unchanged, so the on-disk archive bytes equal the pre-move bytes; each sha256 is the manifest `content_sha256` and was re-verified against the HEAD Git blob (3,020/3,020 match) and against `git show e6e42d8`. A tracked row is `tracked = yes` / `dirty = —` (clean in Git); an untracked row is `tracked = no` / `dirty = ??` (the 9 untracked `.md` adds per the manifest `pre_execution_handling`). No wildcard, glob, directory or pattern entry appears anywhere; generation no longer runs `find …` (§9).

| # | source → destination (owner C3) | scope | tracked | dirty | lines | sha256 |
| 1 | `plans/phase5-c16-truncation-companion-draft-s24.md` → `plans/archive/phase5-c16-truncation-companion-draft-s24.md` | `phase-specific` | yes | — | 494 | `7fd5e929ec78183ef1f4ac76d159c63072a53126f5601e55319f60787385af01` |
| 2 | `plans/phase6-archive-summary-state-check-s27.md` → `plans/archive/phase6-archive-summary-state-check-s27.md` | `phase-specific` | yes | — | 58 | `339b33daf5840412e7a1dcc27f3424539d75c39e74f292979c090f6aadcfa433` |
| 3 | `plans/phase6-c2-disposition-analysis-fix3-s24.md` → `plans/archive/phase6-c2-disposition-analysis-fix3-s24.md` | `phase-specific` | yes | — | 582 | `780ab7834e22f050b76b06d2b6e94fb7c12f79935e3a942a95f755a5106256f5` |
| 4 | `plans/phase6-c2-q1-execution-plan-draft-s25.md` → `plans/archive/phase6-c2-q1-execution-plan-draft-s25.md` | `phase-specific` | yes | — | 45 | `032f27433ed461dd68e897270012b431d9260eae6430b116e135a5559921f4d4` |
| 5 | `plans/phase6-c2-q1-gemini-options-fix-s24.md` → `plans/archive/phase6-c2-q1-gemini-options-fix-s24.md` | `phase-specific` | yes | — | 235 | `2b8b4fa258c423c85ed9e7d6fe56d5b940734a591736211e3e7867aac06d3cbf` |
| 6 | `plans/phase6-c2-q2-execution-plan-draft-fix-s24.md` → `plans/archive/phase6-c2-q2-execution-plan-draft-fix-s24.md` | `phase-specific` | yes | — | 210 | `b768368c2ae00e91f815fcf3b27e348265eecce46eb0ddb394257b89353e5ed9` |
| 7 | `plans/phase6-c2-q2-memdio-issues-options-fix-s24.md` → `plans/archive/phase6-c2-q2-memdio-issues-options-fix-s24.md` | `phase-specific` | yes | — | 40 | `90eb71820a12aa5964524e3b70662f11cd028fe2253814bb4e4aad6d45507314` |
| 8 | `plans/phase6-c2-q5-execution-plan-draft-fix-s26.md` → `plans/archive/phase6-c2-q5-execution-plan-draft-fix-s26.md` | `phase-specific` | yes | — | 265 | `805ff0b73ad126fd2e0851d2ff0ff4c529ec9cfb1d3ae65cf50dbddc010acf3b` |
| 9 | `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md` → `plans/archive/phase6-c2-q5-execution-plan-draft-fix3-s26.md` | `phase-specific` | yes | — | 348 | `e40b60ab492576dc7077f6ce4c2cad91d01156ca632ac782a8369e172f60fde5` |
| 10 | `plans/phase6-c2-q5-execution-plan-draft-s25.md` → `plans/archive/phase6-c2-q5-execution-plan-draft-s25.md` | `phase-specific` | yes | — | 246 | `cfe8a05deb5fff40c138fa9c4681d49774715ecc93a7bea0d5a3871745e45434` |
| 11 | `plans/phase6-c2-q5-state-verify-s27.md` → `plans/archive/phase6-c2-q5-state-verify-s27.md` | `phase-specific` | yes | — | 21 | `d98ea2bb7d6909726cb43a2993e661b619e71304ed06218db5eb9723e06ff3ae` |
| 12 | `plans/phase6-c4-execution-checklist-rewrite-s24.md` → `plans/archive/phase6-c4-execution-checklist-rewrite-s24.md` | `phase-specific` | yes | — | 182 | `34af1566705d80afad50a37adcc312b8eeafdb1e2723b89768a5e6510731f4c3` |
| 13 | `plans/phase6-c5-checklist-verify-s27.md` → `plans/archive/phase6-c5-checklist-verify-s27.md` | `phase-specific` | yes | — | 29 | `24260be4a569dc3f10f077e4c119150919847c231a707d8e1485a24d0040efb7` |
| 14 | `plans/phase6-c6-execution-checklist-fix-s27.md` → `plans/archive/phase6-c6-execution-checklist-fix-s27.md` | `phase-specific` | yes | — | 100 | `f2b4fea545e81acdd25921ae18d55fedece7224eaa4eb512a31070e6303626f6` |
| 15 | `plans/phase6-vote-report.md` → `plans/archive/phase6-vote-report.md` | `phase-specific` | yes | — | 9 | `ed40869bac6f521f4fc57954242686bfba3e902f5cc35796b17bd21b3fb1f8fb` |
| 16 | `plans/resolution-phase5-exit-audit-s30.md` → `plans/archive/resolution-phase5-exit-audit-s30.md` | `phase-specific` | yes | — | 44 | `571d5f1d71ccdc2eb8e8e5b08d4c46b703275cd987d6e80fda01e88baca9af9d` |
| 17 | `plans/review-c13-capture-acceptance-fix-s24.md` → `plans/archive/review-c13-capture-acceptance-fix-s24.md` | `review` | yes | — | 13 | `66c1d58cbdc436d21eb9b9e333db44b40f0f093d736fe368051da124f2dff0ec` |
| 18 | `plans/review-index-update-proposal-fix2-s24.md` → `plans/archive/review-index-update-proposal-fix2-s24.md` | `review` | yes | — | 54 | `50b1aca247a9e9c9bade617ccd318c5d82f04ada9103109b3b3c6aa2017d7f2f` |
| 19 | `plans/review-linkgate-approved-note-s24.md` → `plans/archive/review-linkgate-approved-note-s24.md` | `review` | yes | — | 15 | `5f98253b8c9db2337bde823ede521dc4bc18876710a7ea6081c58dc4c41cad42` |
| 20 | `plans/review-p5-c10-c11-status-recheck-fix-s24.md` → `plans/archive/review-p5-c10-c11-status-recheck-fix-s24.md` | `review` | yes | — | 15 | `9f7132892a3769cc33c5c9d6d5d00a5c78700260e38a9f84b342864508877e74` |
| 21 | `plans/review-p5-c10-c11-status-recheck-s24.md` → `plans/archive/review-p5-c10-c11-status-recheck-s24.md` | `review` | yes | — | 54 | `c40f693c638909292c7793ef60759617e27b80a558b608be895eca547248c3c9` |
| 22 | `plans/review-p5-c11-test-evidence-s24.md` → `plans/archive/review-p5-c11-test-evidence-s24.md` | `review` | yes | — | 5 | `8a644e1e0588c5c2d38d65e39904e785707a091339ebe2603d5ef90ef19b1378` |
| 23 | `plans/review-p5-c12-evidence-header-check-fix-s24.md` → `plans/archive/review-p5-c12-evidence-header-check-fix-s24.md` | `review` | yes | — | 12 | `a5d7b57f5a56e87f059a11ab129fc9f1b9fa44c644070441da5c6add7ac0693e` |
| 24 | `plans/review-p5-c12-evidence-header-check-s24.md` → `plans/archive/review-p5-c12-evidence-header-check-s24.md` | `review` | yes | — | 47 | `db8f58fb89bec3a86d6630bc4355bb1754bba3cd74e17bf3ab231982d4e2012e` |
| 25 | `plans/review-p5-c12-replayability-check-s24.md` → `plans/archive/review-p5-c12-replayability-check-s24.md` | `review` | yes | — | 13 | `f52b8d402ca078c7fdf61ec0c3b0169185cc7f5e9218d05f13250f4291e96049` |
| 26 | `plans/review-p5-c12-versions-reconcile-s24.md` → `plans/archive/review-p5-c12-versions-reconcile-s24.md` | `review` | yes | — | 13 | `923d77d324844eec4b54736597505d3595fb18241e6af1478a6074426f7569ec` |
| 27 | `plans/review-p5-c13-capture-acceptance-s24.md` → `plans/archive/review-p5-c13-capture-acceptance-s24.md` | `review` | yes | — | 13 | `e3f43fbf9bf41764954685bcea65998dc6d20ef26fc6c117e0b29478e4df4cf7` |
| 28 | `plans/review-p5-c13-latest-run-track-s24.md` → `plans/archive/review-p5-c13-latest-run-track-s24.md` | `review` | yes | — | 21 | `61684b4fb203d9cc724d0c94fe20165c33bbc00eb6a35d6f57f8f7cecd0fdfc9` |
| 29 | `plans/review-p5-c13-post-push-summary-s24.md` → `plans/archive/review-p5-c13-post-push-summary-s24.md` | `review` | yes | — | 13 | `fc126d8f55cb872f6ee0e52c1959150d191938c59e04d8863a0e7df2a739deb9` |
| 30 | `plans/review-p5-c13-status-fix-s24.md` → `plans/archive/review-p5-c13-status-fix-s24.md` | `review` | yes | — | 12 | `58419bf7161d3d6d37b627ac770781e3608e16f4ab9932bccd388a31f9a0acf4` |
| 31 | `plans/review-p5-c14-parta-exit-audit-s24.md` → `plans/archive/review-p5-c14-parta-exit-audit-s24.md` | `review` | yes | — | 15 | `62faaa04bd31aaac23ca77f45509e9cd4600b6354008bcb77c042b0771ef272c` |
| 32 | `plans/review-p5-c14-repro-recheck-s24.md` → `plans/archive/review-p5-c14-repro-recheck-s24.md` | `review` | yes | — | 19 | `d50626d54f533df25eb980bf56ff6a9c845abed9aeca59f99b67870df0e3e794` |
| 33 | `plans/review-p5-c16-crosscheck-s24.md` → `plans/archive/review-p5-c16-crosscheck-s24.md` | `review` | yes | — | 14 | `3472af2555fa3c13a57bcf43860c443339929f33780e1b3124245baffc37fa2e` |
| 34 | `plans/review-p5-c16-deviation-disposition-s24.md` → `plans/archive/review-p5-c16-deviation-disposition-s24.md` | `review` | yes | — | 13 | `491a4b5883662c1eb255ef752f9271114cf141d3533ec091440a8a03e4ed8361` |
| 35 | `plans/review-p5-c16-orig-identity-s27.md` → `plans/archive/review-p5-c16-orig-identity-s27.md` | `review` | yes | — | 34 | `7c035b59fac6efc8b73a21b8bd9157805253c6b61a063751cb33219bba64348e` |
| 36 | `plans/review-p5-c16-truncation-repair-plan-s24.md` → `plans/archive/review-p5-c16-truncation-repair-plan-s24.md` | `review` | yes | — | 13 | `52e7f285588e4498112c00a77ad442e771c1491783864651c4606d36a84f744c` |
| 37 | `plans/review-p5-c3-pairing-recheck-s24.md` → `plans/archive/review-p5-c3-pairing-recheck-s24.md` | `review` | yes | — | 21 | `46c0ffbdac78e15f488380e46d58ac00d1ea63f8e2682bcc51e8684e2d4e7a85` |
| 38 | `plans/review-p5-ci-capture-recipe-fix2-s24.md` → `plans/archive/review-p5-ci-capture-recipe-fix2-s24.md` | `review` | yes | — | 51 | `cae02c0243aaef0ff2404beab41cae036b4fc8a6449134cd12166a92fc9fb89e` |
| 39 | `plans/review-p5-citations-noncn-s24.md` → `plans/archive/review-p5-citations-noncn-s24.md` | `review` | yes | — | 49 | `c2d806b9c20ae1cc289db423fbfea06cf67632b0e426bf3c625f924023d4e1ff` |
| 40 | `plans/review-p5-evidence-file-audit-fix-s24.md` → `plans/archive/review-p5-evidence-file-audit-fix-s24.md` | `review` | yes | — | 13 | `856d26c9c7102f6867ee059a3085adca447ab7cdfc8eac31d28ec2de05de4bd4` |
| 41 | `plans/review-p5-evidence-file-audit-s24.md` → `plans/archive/review-p5-evidence-file-audit-s24.md` | `review` | yes | — | 13 | `9ec9e8ebd2fd6247df962313b89bd2a6639d7753b43b1d77deb864a55e20c377` |
| 42 | `plans/review-p5-evidence-header-audit-final-s24.md` → `plans/archive/review-p5-evidence-header-audit-final-s24.md` | `review` | yes | — | 14 | `f151a095b8c687e96ab0b9d47a33ab275006f75919c6b85f0b2993ffe3a4c0c7` |
| 43 | `plans/review-p5-final-evidence-citation-check-fix-s24.md` → `plans/archive/review-p5-final-evidence-citation-check-fix-s24.md` | `review` | yes | — | 61 | `38b82c20a133f2aed2a2c675401e2d84e66f4de9b13c369050e8d1c2f1fe2220` |
| 44 | `plans/review-p5-final-evidence-citation-check-s24.md` → `plans/archive/review-p5-final-evidence-citation-check-s24.md` | `review` | yes | — | 13 | `60a069f1431371dbf3848313a74cdf3a8d0e3a88743e0d205f26cd79d76466fa` |
| 45 | `plans/review-p5-final-freeze-audit-s24.md` → `plans/archive/review-p5-final-freeze-audit-s24.md` | `review` | yes | — | 13 | `3c7a1963add8e69412581a0826d5147d989756f8ce58240fb11bdace55d5dc74` |
| 46 | `plans/review-p5-gap-table-fix-s24.md` → `plans/archive/review-p5-gap-table-fix-s24.md` | `review` | yes | — | 72 | `a540ac625cd5d29a223832c070b27b640dc68725d747477fd4c2dd18b975d926` |
| 47 | `plans/review-p5-index-audit-fix-s24.md` → `plans/archive/review-p5-index-audit-fix-s24.md` | `review` | yes | — | 119 | `61a16f28d1bc10b322cf32807636fcdb8f9712f5435a44dc318c49c0f5151656` |
| 48 | `plans/review-p5-index-audit-s24.md` → `plans/archive/review-p5-index-audit-s24.md` | `review` | yes | — | 62 | `d05db735ced344728097dde678b4d72ae02a70fb1889481eed78314fc411f34e` |
| 49 | `plans/review-p5-index-update-proposal-a7cccead-s24.md` → `plans/archive/review-p5-index-update-proposal-a7cccead-s24.md` | `review` | yes | — | 9 | `8a6ccb1eadee86fe94b03a6d5f570051f81b9dbb84bc26f76f6872ae797370f6` |
| 50 | `plans/review-p5-index-update-proposal-fix-s24.md` → `plans/archive/review-p5-index-update-proposal-fix-s24.md` | `review` | yes | — | 14 | `984dd8912901e4c4fd8f081b301039143edf96fa5d6b29adb605eb6bfe3f2a81` |
| 51 | `plans/review-p5-index-update-proposal-retry-fix-s24.md` → `plans/archive/review-p5-index-update-proposal-retry-fix-s24.md` | `review` | yes | — | 14 | `a94a42da0e3fd1ef90c890f3a4aed1c7d19cef739dc8a4d088f67a126af92d58` |
| 52 | `plans/review-p5-index-update-proposal-retry-s24.md` → `plans/archive/review-p5-index-update-proposal-retry-s24.md` | `review` | yes | — | 64 | `3f3f9707a9a6cf53180c01f82c1ba800255845b806c3731c7099ae0c09274d7b` |
| 53 | `plans/review-p5-open-review-triage-fix-s24.md` → `plans/archive/review-p5-open-review-triage-fix-s24.md` | `review` | yes | — | 18 | `071aa4aa5d086aee1ebf52748fe510aa9a47b89425493dea9cb2d93283866f1f` |
| 54 | `plans/review-p5-open-review-triage-s24.md` → `plans/archive/review-p5-open-review-triage-s24.md` | `review` | yes | — | 13 | `d10995fbf88190a651ec378cbf97d8460c73e6ad948870202ba3f219975bb746` |
| 55 | `plans/review-p5-s24-approved-ledger-fix-s24.md` → `plans/archive/review-p5-s24-approved-ledger-fix-s24.md` | `review` | yes | — | 13 | `3d4bff247addd2c34b2986fcf50be15e73b6fcc6118c9aaebbbeac0f87014dea` |
| 56 | `plans/review-p5-s24-approved-ledger-s24.md` → `plans/archive/review-p5-s24-approved-ledger-s24.md` | `review` | yes | — | 13 | `8affe508befa87b4bad385d86a9e1810af5a05fcbcd7f2152bf4b0404122f9e8` |
| 57 | `plans/review-p5-snapshot-final-integrity-fix-s24.md` → `plans/archive/review-p5-snapshot-final-integrity-fix-s24.md` | `review` | yes | — | 13 | `9dc282f6e9190776d496b9c9eb12b26d5b18a45ed84ce30a98eb66f66c93d70a` |
| 58 | `plans/review-p5-snapshot-final-integrity-s24.md` → `plans/archive/review-p5-snapshot-final-integrity-s24.md` | `review` | yes | — | 13 | `2cf67fbc8c3c4d068569f539b776d11785add2ed23f6f06c6bc8c28834b3d7be` |
| 59 | `plans/review-p5-tool-versions-audit-fix-s24.md` → `plans/archive/review-p5-tool-versions-audit-fix-s24.md` | `review` | yes | — | 62 | `f284f1a38b7e7a8fb600f8eafdb75d62cdc9425f16e6e050ccf3349289db06a4` |
| 60 | `plans/review-p6-c1-checker-path-audit-fix-recheck-s24.md` → `plans/archive/review-p6-c1-checker-path-audit-fix-recheck-s24.md` | `review` | yes | — | 12 | `6c29d31c38e6f407eea67ba722d664787d4da55d745e50aa17f52ed9cd0953b9` |
| 61 | `plans/review-p6-c1-checker-path-audit-fix-s24.md` → `plans/archive/review-p6-c1-checker-path-audit-fix-s24.md` | `review` | yes | — | 54 | `5f47b7b87edc4d92868cf6d8372eb89d0e80c85095a1ca50c77c19988581fd4b` |
| 62 | `plans/review-p6-c1-checker-path-audit-fix2-recheck-s24.md` → `plans/archive/review-p6-c1-checker-path-audit-fix2-recheck-s24.md` | `review` | yes | — | 12 | `3c22445ea88daecbaf6227c2eea3a262238cc8642395743f1b8fcbb4538cda70` |
| 63 | `plans/review-p6-c1-checker-path-audit-fix2-s24.md` → `plans/archive/review-p6-c1-checker-path-audit-fix2-s24.md` | `review` | yes | — | 24 | `e677b4a2087c11af6b1b795dc17e3f4ab13077861ebe76c1ab1196d033c00fbc` |
| 64 | `plans/review-p6-c1-checker-path-audit-s24.md` → `plans/archive/review-p6-c1-checker-path-audit-s24.md` | `review` | yes | — | 11 | `d702323e7f467881909560366ff278abcf96f8b045d9bf72f282d0963dbe9343` |
| 65 | `plans/review-p6-c2-disposition-final-table-s24.md` → `plans/archive/review-p6-c2-disposition-final-table-s24.md` | `review` | yes | — | 59 | `b27e8cdc5c008f61b2b590e28c955567ec8fa99f778f024f2952baca2c615354` |
| 66 | `plans/review-p6-c3-classifier-manifest-s34.md` → `plans/archive/review-p6-c3-classifier-manifest-s34.md` | `review` | no | ?? | 72 | `ca17123eace98ff6e1361d6a4e43e41a7d1dc67f9d28dd6d2733551431fd902a` |
| 67 | `plans/review-p6-c3-prep-final-recheck-fix-s24.md` → `plans/archive/review-p6-c3-prep-final-recheck-fix-s24.md` | `review` | yes | — | 13 | `25a466a9f08f4209501e1cf4055916e07e703571747cab4e1d51da3f3eea556c` |
| 68 | `plans/review-p6-c3-prep-final-recheck-fix2-s24.md` → `plans/archive/review-p6-c3-prep-final-recheck-fix2-s24.md` | `review` | yes | — | 11 | `25bf056ca9bd5cc333fbd2cd4cec745c0862f5744125396acce732508e79a912` |
| 69 | `plans/review-p6-c3-prep-final-recheck-s24.md` → `plans/archive/review-p6-c3-prep-final-recheck-s24.md` | `review` | yes | — | 14 | `aa0759644a03d6dd6601f135ab8b1edf3c4b0f6395446cfbd3031442cd4ccca1` |
| 70 | `plans/review-p6-c3-readme-draft-s34.md` → `plans/archive/review-p6-c3-readme-draft-s34.md` | `review` | no | ?? | 87 | `8d4ddd3ae563221314f81e64fbdffcd8b3a9eef3ba489432ead8dd2ededa4076` |
| 71 | `plans/review-p6-c3-recount-fix-s24.md` → `plans/archive/review-p6-c3-recount-fix-s24.md` | `review` | yes | — | 15 | `9637ee194186c11e511ef2b99ec0ef4f83ba005d86806cf589cd00675914e023` |
| 72 | `plans/review-p6-c3-rules-audit-s34.md` → `plans/archive/review-p6-c3-rules-audit-s34.md` | `review` | no | ?? | 55 | `29f1bb3c8a3e98c34e6c900b5694a5d7c537aca0ef0dc3e5242648fb758edfec` |
| 73 | `plans/review-p6-c4-addendum-verify-s24.md` → `plans/archive/review-p6-c4-addendum-verify-s24.md` | `review` | yes | — | 14 | `54bce36ca900d107689039096fecba6f3882fb7703ccc6f243c5e74e81296886` |
| 74 | `plans/review-p6-c4-consolidated-fix-s24.md` → `plans/archive/review-p6-c4-consolidated-fix-s24.md` | `review` | yes | — | 12 | `eb533ec0349b737e357e3b3759d7c7cccd49f6248c00e452831b91d365dde53b` |
| 75 | `plans/review-p6-c4-consolidated-s24.md` → `plans/archive/review-p6-c4-consolidated-s24.md` | `review` | yes | — | 18 | `84446659a6985f9af946ab3e53e3b90f17fa03a1fc5e9188f98c768ca5989a6f` |
| 76 | `plans/review-p6-c4-d5-line-recheck-fix-s24.md` → `plans/archive/review-p6-c4-d5-line-recheck-fix-s24.md` | `review` | yes | — | 12 | `39fe2cdc530b07dedf4985a283ebe05f80fe5cb920ba036f8e4e085f50df7067` |
| 77 | `plans/review-p6-c4-d5-line-recheck-fix2-s24.md` → `plans/archive/review-p6-c4-d5-line-recheck-fix2-s24.md` | `review` | yes | — | 54 | `b1a3bcfe0ca3ef9b1f8c42d420af3fd606752c882ebd1580f966e74eaec50044` |
| 78 | `plans/review-p6-c4-d5-line-recheck-s24.md` → `plans/archive/review-p6-c4-d5-line-recheck-s24.md` | `review` | yes | — | 16 | `97c28be751da1a7efe6890e0559f8f2d7856e69bf2d21704f5dbedd886d2d08a` |
| 79 | `plans/review-p6-c4-linkgate-analysis-s24.md` → `plans/archive/review-p6-c4-linkgate-analysis-s24.md` | `review` | yes | — | 28 | `72bc61e5dd854936ee4e2644c3793b268195cd84c9f2256a5527157a42c55d05` |
| 80 | `plans/review-p6-link-baseline-live2-s24.md` → `plans/archive/review-p6-link-baseline-live2-s24.md` | `review` | yes | — | 53 | `7205777d13358ceec1a17a17b18040d0c8c192c2b21ee49ded1a9fd1e07aec6e` |
| 81 | `plans/review-p6-phase2-scaffold-s24.md` → `plans/archive/review-p6-phase2-scaffold-s24.md` | `review` | yes | — | 13 | `91b643859833b6f22b2e2963dad0c20d03bffffbb585b903fd5188a60a15b006` |
| 82 | `plans/review-phase5-ci-capture-recipe-fix-s24.md` → `plans/archive/review-phase5-ci-capture-recipe-fix-s24.md` | `review` | yes | — | 14 | `92143e3e0de5b50e03dcf0733521f634c490f54809a37813d6e35217a57317ca` |
| 83 | `plans/review-phase6-c2-disposition-analysis-fix3-s24.md` → `plans/archive/review-phase6-c2-disposition-analysis-fix3-s24.md` | `review` | yes | — | 12 | `a553e04312e691ecc44a49a3ca9f6fa6611dca4e4d9fbfe067c87d54a879afb1` |
| 84 | `plans/review-phase6-c2-q1-status-s27.md` → `plans/archive/review-phase6-c2-q1-status-s27.md` | `review` | yes | — | 9 | `9549396bec1bcae33b5393b04fca098a8061ce244ab0125320f414bb75bd855b` |
| 85 | `plans/review-phase6-c2-q2-execution-plan-draft-s24.md` → `plans/archive/review-phase6-c2-q2-execution-plan-draft-s24.md` | `review` | yes | — | 20 | `25be71340e53013af39914f94557394deb0c9e18c3dd678f3fc2d2230fab80ad` |
| 86 | `plans/review-phase6-c2-q2-memdio-issues-options-fix-s24.md` → `plans/archive/review-phase6-c2-q2-memdio-issues-options-fix-s24.md` | `review` | yes | — | 12 | `057b57bb13ebdd9043569eb0ba054aaa8c72131f2d946986ca6f63b42fceb474` |
| 87 | `plans/review-phase6-c2-q2-memdio-issues-options-fix2-s24.md` → `plans/archive/review-phase6-c2-q2-memdio-issues-options-fix2-s24.md` | `review` | yes | — | 13 | `5b2e821c4bfc8c8609e897c705e080d9cc88233b93159b928b71dec1f5b819cf` |
| 88 | `plans/review-phase6-c2-q2-memdio-issues-options-s24.md` → `plans/archive/review-phase6-c2-q2-memdio-issues-options-s24.md` | `review` | yes | — | 23 | `d2d1733e9b31e82b0d89355ed838ecccfee07ce2da606ef7c0ebe9b412e78ce8` |
| 89 | `plans/review-phase6-c2-q5-execution-plan-draft-fix-s26.md` → `plans/archive/review-phase6-c2-q5-execution-plan-draft-fix-s26.md` | `review` | yes | — | 36 | `31d7f3ec593da6cf5c34a725e1de2082cbb7751dfcc64eaf3ac52b5d28084b6d` |
| 90 | `plans/review-phase6-c2-q5-execution-plan-draft-fix3-s26.md` → `plans/archive/review-phase6-c2-q5-execution-plan-draft-fix3-s26.md` | `review` | yes | — | 34 | `c833e98a1edbf699265578c8b8f5af5e6c9723e2574e48345e324095068b11ef` |
| 91 | `plans/review-phase6-c4-checklist-status-s27.md` → `plans/archive/review-phase6-c4-checklist-status-s27.md` | `review` | yes | — | 11 | `403ebe0ab299de5698da9c0e01f38d269ec941c7c8747f1e03366907c8f133f9` |
| 92 | `plans/review-phase6-c4-execution-checklist-fix-s24.md` → `plans/archive/review-phase6-c4-execution-checklist-fix-s24.md` | `review` | yes | — | 65 | `fc3852ec78367405abd4247aa7dc608d08d73e6185c69b5c16410976b4c05e06` |
| 93 | `plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` → `plans/archive/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` | `review` | yes | — | 12 | `d252cf086217a67f2d33f79b1285da750a56d8b65d1b6c663e9355c9c8aa8e0b` |
| 94 | `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` → `plans/archive/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` | `review` | yes | — | 16 | `5bf274ad536f36672206a7b947767d42362846905a96e7571672dc42b3a05186` |
| 95 | `plans/review-phase6-c4-execution-checklist-rewrite-s24.md` → `plans/archive/review-phase6-c4-execution-checklist-rewrite-s24.md` | `review` | yes | — | 14 | `cb1ce4a1a2c7c214e3df2bc6072193dd8963bfa6d955f6fbc4c139193c9ddaa2` |
| 96 | `plans/review-phase6-c4-execution-checklist-s24.md` → `plans/archive/review-phase6-c4-execution-checklist-s24.md` | `review` | yes | — | 55 | `9c7d171c748924a43f083c3095595eb57e4004e9099ba0bf59e1bbd80401aa28` |
| 97 | `plans/review-phase6-c4-validator-route-draft-s24.md` → `plans/archive/review-phase6-c4-validator-route-draft-s24.md` | `review` | yes | — | 22 | `fbe68333a73a686316d898e05f7aa4aa579aa8303c9addc4e4d147d975088c17` |
| 98 | `plans/review-phase6-c5-execution-checklist-fix2-s24.md` → `plans/archive/review-phase6-c5-execution-checklist-fix2-s24.md` | `review` | yes | — | 12 | `524687a58d4e339c168226cecb4e658812cc8d94721710e4af5da788ef901ce5` |
| 99 | `plans/review-phase6-c6-execution-checklist-fix-s24.md` → `plans/archive/review-phase6-c6-execution-checklist-fix-s24.md` | `review` | yes | — | 18 | `586a3bcf14a0a71043a4478b2d99d2f791e683b601f9a482e713f366617c6fd3` |
| 100 | `plans/review-phase6-c7-deferred-plan-fix2-s24.md` → `plans/archive/review-phase6-c7-deferred-plan-fix2-s24.md` | `review` | yes | — | 13 | `0bf1df1e9fe0465d536d32a80810792cca6bc1edbcafaeb48a4a46aad1e9957a` |
| 101 | `plans/review-phase6-c7-deferred-plan-fix3-s24.md` → `plans/archive/review-phase6-c7-deferred-plan-fix3-s24.md` | `review` | yes | — | 13 | `c7acd63b7d65bd2ca0a6df6cbe1363c2c9f1ec9cc66bcc3287e1f19ab563a6bf` |
| 102 | `plans/review-phase6-merge-map-fix5-s24.md` → `plans/archive/review-phase6-merge-map-fix5-s24.md` | `review` | yes | — | 14 | `9fb91742e6b9903d804d0fddf5467646c2b264030527bb429381f03ab23c1071` |
| 103 | `plans/review-versions-provenance-digest-s24.md` → `plans/archive/review-versions-provenance-digest-s24.md` | `review` | yes | — | 14 | `6125710c78f8369933850a93dad4b9d8e3720d8e9932ac3f0cdb17b383260268` |
| 104 | `plans/review-work-p5-approvals-ledger-s26.md` → `plans/archive/review-work-p5-approvals-ledger-s26.md` | `review` | yes | — | 14 | `5ca3b00cb5dee8ad90c0fde71166a9bd31cdd10f9053483b871a8e5f296d23f3` |
| 105 | `plans/review-work-p5-auth-tests-g-s26.md` → `plans/archive/review-work-p5-auth-tests-g-s26.md` | `review` | yes | — | 14 | `ffaeff04647b058da3e222b3a46ccef1cbee59f7ca0da09d18927399770583bd` |
| 106 | `plans/review-work-p5-c1-check-exit-s26.md` → `plans/archive/review-work-p5-c1-check-exit-s26.md` | `review` | yes | — | 39 | `6efa82254238b9aa9c6a43804a708cfd82caeff8ad45e6e99dc92af21487eb35` |
| 107 | `plans/review-work-p5-c1-check-mode-s26.md` → `plans/archive/review-work-p5-c1-check-mode-s26.md` | `review` | yes | — | 16 | `34d0082e789b7f08424bd8473fc94d9fcb1c9c6a863e65d9eea0c6e453f6c159` |
| 108 | `plans/review-work-p5-c1-check-snapshot-check-s26.md` → `plans/archive/review-work-p5-c1-check-snapshot-check-s26.md` | `review` | yes | — | 17 | `47cf456c332a5e2a3abb6fc5ef5115e716319004ab14ea596b39dd7d3952094c` |
| 109 | `plans/review-work-p5-c1-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c1-criteria-exact-ad-s26.md` | `review` | yes | — | 22 | `4f3f70aae7c8b3e8bbe642479998d6fe4d37a6d29a6c36a949b51028700005ac` |
| 110 | `plans/review-work-p5-c1-diff-tests-d-s26.md` → `plans/archive/review-work-p5-c1-diff-tests-d-s26.md` | `review` | yes | — | 12 | `a9e1183dfdd10ad04382b2a7e29594220cee6a49129febef37352e3f0c9f04e2` |
| 111 | `plans/review-work-p5-c1-evidence-check-az-s26.md` → `plans/archive/review-work-p5-c1-evidence-check-az-s26.md` | `review` | yes | — | 15 | `160efe6caaba81e6dbc09fe170194fad1e5f528b27a97227a84116e532524727` |
| 112 | `plans/review-work-p5-c1-evidence-exit-lines-ao-s26.md` → `plans/archive/review-work-p5-c1-evidence-exit-lines-ao-s26.md` | `review` | yes | — | 41 | `2e963cc405a3e4cafc95a18ab80decf12be4ccae2627aa2851d7a2b72b702360` |
| 113 | `plans/review-work-p5-c1-evidence-facts-ap-s26.md` → `plans/archive/review-work-p5-c1-evidence-facts-ap-s26.md` | `review` | yes | — | 28 | `5c743a99e750b40d66fb0f0a428817c73dadbff226b9954fa82f06ca8370d954` |
| 114 | `plans/review-work-p5-c1-evidence-facts-ar-s26.md` → `plans/archive/review-work-p5-c1-evidence-facts-ar-s26.md` | `review` | yes | — | 12 | `e285b817e28f1378797828879e36bbec1882cf3687fcfa76fde1f072087d0c89` |
| 115 | `plans/review-work-p5-c1-evidence-header-b-s26.md` → `plans/archive/review-work-p5-c1-evidence-header-b-s26.md` | `review` | yes | — | 18 | `dc92621df2fd95180f6cfeb058002c8b0dd71955e9cd84eccc8d0be0163efa82` |
| 116 | `plans/review-work-p5-c1-evidence-header-s-s26.md` → `plans/archive/review-work-p5-c1-evidence-header-s-s26.md` | `review` | yes | — | 33 | `2b1a668e8e379e6872590d8770c9ad73cce4ee60b17647f075a93d8e610492ff` |
| 117 | `plans/review-work-p5-c1-golden-check-fix-s25.md` → `plans/archive/review-work-p5-c1-golden-check-fix-s25.md` | `review` | yes | — | 12 | `9b2725b3e4bcc161b07294abe7e66b9eeb566958343af29ffdb1b8fe6c4b2fe0` |
| 118 | `plans/review-work-p5-c1-golden-check-s25.md` → `plans/archive/review-work-p5-c1-golden-check-s25.md` | `review` | yes | — | 38 | `aac0d1876cf7d313264f17fe43905287abf38370e3ce0e7b4562450fec50b11d` |
| 119 | `plans/review-work-p5-c1-goldens-lines-q-s26.md` → `plans/archive/review-work-p5-c1-goldens-lines-q-s26.md` | `review` | yes | — | 18 | `2718d52827a77db0bf6cec5b23e11e84275bb4498a940e81bcdee9f87bc78c65` |
| 120 | `plans/review-work-p5-c1-header-check-an-s26.md` → `plans/archive/review-work-p5-c1-header-check-an-s26.md` | `review` | yes | — | 13 | `05847955becce3dcc1848f1e8938596f93d68826dd527fca694f7c0cc3783719` |
| 121 | `plans/review-work-p5-c1-inputs-facts-s26.md` → `plans/archive/review-work-p5-c1-inputs-facts-s26.md` | `review` | yes | — | 11 | `719cbce35adf41803d1a2c21fce4b3ad7aef5ebe7a176636c8161c540e624ced` |
| 122 | `plans/review-work-p5-c1-inputs-s25.md` → `plans/archive/review-work-p5-c1-inputs-s25.md` | `review` | yes | — | 17 | `ca960f8fd5ae60ff01ff22ae98db323c2d6f6d2c205ead6394ff56ef4527eef7` |
| 123 | `plans/review-work-p5-c1-inputs-verify-s26.md` → `plans/archive/review-work-p5-c1-inputs-verify-s26.md` | `review` | yes | — | 25 | `763e9e2555469958a837d9094547d2d1108726811f3feb5947c6d26663f6401d` |
| 124 | `plans/review-work-p5-c1-l1-19-bf-s26.md` → `plans/archive/review-work-p5-c1-l1-19-bf-s26.md` | `review` | yes | — | 12 | `e938e532afea1b643d22fdebf7ab7e0bcd55513cc45789a616a293706b09aa13` |
| 125 | `plans/review-work-p5-c1-l1-19-bk-s26.md` → `plans/archive/review-work-p5-c1-l1-19-bk-s26.md` | `review` | yes | — | 15 | `2e65e1584627021ebfb5646a6c8318989a1ed51bb3261bcce4c903bb72216c98` |
| 126 | `plans/review-work-p5-c1-l20-33-bl-s26.md` → `plans/archive/review-work-p5-c1-l20-33-bl-s26.md` | `review` | yes | — | 16 | `ea8f5ab1f8b848261f73d6e7e78679d186ddc78fb0006f6ff49b3791e0116965` |
| 127 | `plans/review-work-p5-c1-l34-51-bd-s26.md` → `plans/archive/review-work-p5-c1-l34-51-bd-s26.md` | `review` | yes | — | 16 | `c5f1c51f625eeb8b76bc354b15fff94550199b35182cb71624917a3c0063d2aa` |
| 128 | `plans/review-work-p5-c1-l34-51-bj-s26.md` → `plans/archive/review-work-p5-c1-l34-51-bj-s26.md` | `review` | yes | — | 20 | `9f68ad2b2cdf2d67b4ced35f18755dfc362b4642e81b9ca43af11dfde5474bd8` |
| 129 | `plans/review-work-p5-c1-l34-51-bn-s26.md` → `plans/archive/review-work-p5-c1-l34-51-bn-s26.md` | `review` | yes | — | 12 | `055593a1a2904a678bb117942eccebe0d5d928ef5b161bb1a8c7bdaaadcac467` |
| 130 | `plans/review-work-p5-c1-manifest-diff-ab-s26.md` → `plans/archive/review-work-p5-c1-manifest-diff-ab-s26.md` | `review` | yes | — | 21 | `79caca48acbeb80acc3f1a1488733d8f552232df7adea310f2dcfd2e5d3cc0ee` |
| 131 | `plans/review-work-p5-c1-snapshot-diff-z-s26.md` → `plans/archive/review-work-p5-c1-snapshot-diff-z-s26.md` | `review` | yes | — | 13 | `7aaf8fa47fe6babf0fe8e80e57fc8e790e30e26b6ba2211b1a10523357bb08c9` |
| 132 | `plans/review-work-p5-c1-tail-lines-ai-s26.md` → `plans/archive/review-work-p5-c1-tail-lines-ai-s26.md` | `review` | yes | — | 26 | `31b44f69208a2b5b2a35418e4077ccfc4d2afd43241ae8164e4fa03970fd2557` |
| 133 | `plans/review-work-p5-c10-c15-status-s25.md` → `plans/archive/review-work-p5-c10-c15-status-s25.md` | `review` | yes | — | 90 | `a402af686bd796ec26aa71ef11c9352c806b4d185135ab9fe218a942e00bf783` |
| 134 | `plans/review-work-p5-c10-c15-verify-s26.md` → `plans/archive/review-work-p5-c10-c15-verify-s26.md` | `review` | yes | — | 22 | `dfd670292387a659a408f95b1bd5bfb74826d4265566988af348896e879fd166` |
| 135 | `plans/review-work-p5-c10-claims-s26.md` → `plans/archive/review-work-p5-c10-claims-s26.md` | `review` | yes | — | 14 | `6f0630fb1ba70d15fc4c7404a3698c0a80eb61e45cc617af870d054411676896` |
| 136 | `plans/review-work-p5-c10-command-exit-verify-y-s26.md` → `plans/archive/review-work-p5-c10-command-exit-verify-y-s26.md` | `review` | yes | — | 20 | `1ae108b678d304e1041bf180ca3d59919699ba07380c993ed3d69f9dfe72003a` |
| 137 | `plans/review-work-p5-c10-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c10-criteria-exact-aa-s26.md` | `review` | yes | — | 29 | `1be50dab5ed74c80728e45b64cbab3242bfecf859d4c9735408df62553b99e2b` |
| 138 | `plans/review-work-p5-c10-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c10-criteria-exact-ab-s26.md` | `review` | yes | — | 17 | `869584c27efa076006af2ddc3cc395fa76a97bd9c1d923862917a0d2e2dfa2ff` |
| 139 | `plans/review-work-p5-c10-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c10-criteria-exact-ad-s26.md` | `review` | yes | — | 41 | `ceb463f2fcb38ad61ea653454d8888fddd986662a365064fcf369b2d335c55f9` |
| 140 | `plans/review-work-p5-c10-exit-facts-fix-s26.md` → `plans/archive/review-work-p5-c10-exit-facts-fix-s26.md` | `review` | yes | — | 12 | `f07b0ec8b839687985b243fbef0a7e02a0ddb404863ac7499ee1727a3b91f76a` |
| 141 | `plans/review-work-p5-c10-exit-facts-s26.md` → `plans/archive/review-work-p5-c10-exit-facts-s26.md` | `review` | yes | — | 34 | `bf027640b7dbf22535d162a45c26ddbaeaa3c8e360483839094c27d25a9b6fde` |
| 142 | `plans/review-work-p5-c10-header-check-s26.md` → `plans/archive/review-work-p5-c10-header-check-s26.md` | `review` | yes | — | 17 | `a9217e1d62d42e019adf25528a387048023d02429515333b31d1bf67dbb87967` |
| 143 | `plans/review-work-p5-c10-header-verify-s26.md` → `plans/archive/review-work-p5-c10-header-verify-s26.md` | `review` | yes | — | 16 | `8e10f9e0cef92d5342a28bdfeb563746cc3f3f8bcc173f53762001b86e87894a` |
| 144 | `plans/review-work-p5-c10-l1-9-bc-s26.md` → `plans/archive/review-work-p5-c10-l1-9-bc-s26.md` | `review` | yes | — | 11 | `40ce7ccea3d426a4facda0eeb90bf1b5f3531429c22ad3b885fbc4c23530c708` |
| 145 | `plans/review-work-p5-c10-l1-9-bl-s26.md` → `plans/archive/review-work-p5-c10-l1-9-bl-s26.md` | `review` | yes | — | 19 | `0411a3f48943edd996a637f4011bc8f5a232ef1e8240b68891eaa7b98b0ec754` |
| 146 | `plans/review-work-p5-c10-l1-9-bm-s26.md` → `plans/archive/review-work-p5-c10-l1-9-bm-s26.md` | `review` | yes | — | 11 | `d1d13b8c992d13c989861b4b36d7b6110f439d3e781d17450c1a86dee5c68af3` |
| 147 | `plans/review-work-p5-c10-l1-9-facts-az-s26.md` → `plans/archive/review-work-p5-c10-l1-9-facts-az-s26.md` | `review` | yes | — | 16 | `0f614c69fc49252ebf9a7634634a5cf10a5d296ad36ff235c93cea82e07ff649` |
| 148 | `plans/review-work-p5-c10-lastline-s26.md` → `plans/archive/review-work-p5-c10-lastline-s26.md` | `review` | yes | — | 13 | `aee1a5c586a7e2e454e081ba16ef4359e57afcb5818f11ec02ac2e12dba33ba0` |
| 149 | `plans/review-work-p5-c10-lastline-verify-fix-s26.md` → `plans/archive/review-work-p5-c10-lastline-verify-fix-s26.md` | `review` | yes | — | 57 | `4c5a87350000f698db9c5b25b10a688ae2c86480b369714eec385d4de75f9930` |
| 150 | `plans/review-work-p5-c10-manifest-entries-u-s26.md` → `plans/archive/review-work-p5-c10-manifest-entries-u-s26.md` | `review` | yes | — | 12 | `538fbfc827f263c3cee9517793b14c4227c532f5e65318c3953db98f754fecd2` |
| 151 | `plans/review-work-p5-c10-proof-check-s26.md` → `plans/archive/review-work-p5-c10-proof-check-s26.md` | `review` | yes | — | 15 | `8191cffebc5fe2344f9e8f05f025524babb818d4998b72d97d3ef2bb4aa20147` |
| 152 | `plans/review-work-p5-c10-proof-s26.md` → `plans/archive/review-work-p5-c10-proof-s26.md` | `review` | yes | — | 50 | `474be8ffc21b239f0fb38b179ee54d1d561d33111676c9becb2eec861ccd8e1b` |
| 153 | `plans/review-work-p5-c10-snapshot-copies-t-s26.md` → `plans/archive/review-work-p5-c10-snapshot-copies-t-s26.md` | `review` | yes | — | 20 | `900de10247a37bfedd4062e8da2f3c3304b8b533066f5c8778b8d40062518748` |
| 154 | `plans/review-work-p5-c10-tail-exact-ay-s26.md` → `plans/archive/review-work-p5-c10-tail-exact-ay-s26.md` | `review` | yes | — | 15 | `f64aee740acde99758f6756274b7f74b65b82baeb413d93974a048dcb263f2fd` |
| 155 | `plans/review-work-p5-c10-tail-lines-ai-s26.md` → `plans/archive/review-work-p5-c10-tail-lines-ai-s26.md` | `review` | yes | — | 11 | `c05890bfd1fc54b1c46e14974f0296f0e553c6b76ab82bc72490022c2047fa97` |
| 156 | `plans/review-work-p5-c11-command-exit-verify-y-s26.md` → `plans/archive/review-work-p5-c11-command-exit-verify-y-s26.md` | `review` | yes | — | 38 | `86c8fb98cab11eba8450c9bd50e9e4237d81e6329645d3bc617fd3a909836640` |
| 157 | `plans/review-work-p5-c11-conditional-check-s25.md` → `plans/archive/review-work-p5-c11-conditional-check-s25.md` | `review` | yes | — | 34 | `a6cf588da7a6acf57ab2738ecdf5bec5f0a63bd085b00ff521542533b594692a` |
| 158 | `plans/review-work-p5-c11-conditional-fix-s26.md` → `plans/archive/review-work-p5-c11-conditional-fix-s26.md` | `review` | yes | — | 12 | `cf0086a4eb511ad7d34e3fd57d8eae2d83ee967732e83b141566904ae6d4892f` |
| 159 | `plans/review-work-p5-c11-conditional-s26.md` → `plans/archive/review-work-p5-c11-conditional-s26.md` | `review` | yes | — | 12 | `935000a1bc3735e82f7ce44e03d1b5f5326077043993fc615816ac53b55e9233` |
| 160 | `plans/review-work-p5-c11-criteria-bytes-ad-s26.md` → `plans/archive/review-work-p5-c11-criteria-bytes-ad-s26.md` | `review` | yes | — | 11 | `7953a4b1b0e73aefc3b9c52d918260cccc035b2cb81bd32431ec56ae07e99e9e` |
| 161 | `plans/review-work-p5-c11-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c11-criteria-exact-aa-s26.md` | `review` | yes | — | 15 | `6d9bc1dab8057f85e2f227479946884cf8b0e2b9859d33f452f123ca35d8ee76` |
| 162 | `plans/review-work-p5-c11-criteria-exact-ac-s26.md` → `plans/archive/review-work-p5-c11-criteria-exact-ac-s26.md` | `review` | yes | — | 18 | `b5a2fc77ec481fe8bac98a05a945ed9c4e6f46702ce169945e3413e70b9a5d0f` |
| 163 | `plans/review-work-p5-c11-evidence-command-lines-aw-s26.md` → `plans/archive/review-work-p5-c11-evidence-command-lines-aw-s26.md` | `review` | yes | — | 23 | `9a3e082e6c568968d8b08258f95e3535d920aabeedc4bf639f00fb423bd8b6ce` |
| 164 | `plans/review-work-p5-c11-evidence-facts-aq-s26.md` → `plans/archive/review-work-p5-c11-evidence-facts-aq-s26.md` | `review` | yes | — | 15 | `02a545f3dbc06ea26d8e2cc1ac2cf59089634e0b631a1cea9cb1ba908444f50d` |
| 165 | `plans/review-work-p5-c11-evidence-facts-ar-s26.md` → `plans/archive/review-work-p5-c11-evidence-facts-ar-s26.md` | `review` | yes | — | 15 | `85bdc4c360a09be6b502bbe06fad01ed21b882b6d02b9e351d1ee4a1414705ce` |
| 166 | `plans/review-work-p5-c11-evidence-sha-s26.md` → `plans/archive/review-work-p5-c11-evidence-sha-s26.md` | `review` | yes | — | 16 | `8eb7fc8800e138180e4af7b5d316f6f9eb2bf57b150f85f126f129fbb4dd66ce` |
| 167 | `plans/review-work-p5-c11-evidence-size-s26.md` → `plans/archive/review-work-p5-c11-evidence-size-s26.md` | `review` | yes | — | 22 | `b7cd5358cb0e1faf89d39dc756a6cc58e4f8ed37d5ef9376dea857b0a1addbcd` |
| 168 | `plans/review-work-p5-c11-footer-j-s26.md` → `plans/archive/review-work-p5-c11-footer-j-s26.md` | `review` | yes | — | 14 | `7100eb542a5ebbc6469235a215d949745ae1c51d34c538b9e827487394cc8369` |
| 169 | `plans/review-work-p5-c11-header-exact-au-s26.md` → `plans/archive/review-work-p5-c11-header-exact-au-s26.md` | `review` | yes | — | 30 | `c82fb69533bae7d1cea5558e2709af9a77a287d2426c880859a06cfbf56b20bc` |
| 170 | `plans/review-work-p5-c11-header-facts-s26.md` → `plans/archive/review-work-p5-c11-header-facts-s26.md` | `review` | yes | — | 27 | `2722fbfde3bc28324b337535662021c94bc0155c0ef2dc55b2edf6f3b582c5dd` |
| 171 | `plans/review-work-p5-c11-header-lines-q-s26.md` → `plans/archive/review-work-p5-c11-header-lines-q-s26.md` | `review` | yes | — | 18 | `cfde3c0f9807206a1a4bbe52a3f3e097ca7a8daca9f539a0a0b61d21d3cfaeab` |
| 172 | `plans/review-work-p5-c11-header-verify-fix-s26.md` → `plans/archive/review-work-p5-c11-header-verify-fix-s26.md` | `review` | yes | — | 11 | `b301ef12230c1fed8b0eb521fdf1f26d73c5598399e597e65acded9ddc3bf93a` |
| 173 | `plans/review-work-p5-c11-header-verify-s26.md` → `plans/archive/review-work-p5-c11-header-verify-s26.md` | `review` | yes | — | 28 | `12b2c5c6eaf2c4cd21c05b48d73156eda2bdc75ae5438afc818af830a056b246` |
| 174 | `plans/review-work-p5-c11-interpretation-crosscheck-s24.md` → `plans/archive/review-work-p5-c11-interpretation-crosscheck-s24.md` | `review` | yes | — | 16 | `b0443d8be9ce7897cba6a503cd7784e2084df913da042cdd41d4118f554a7121` |
| 175 | `plans/review-work-p5-c11-l1-9-bm-s26.md` → `plans/archive/review-work-p5-c11-l1-9-bm-s26.md` | `review` | yes | — | 17 | `4889f2b763cf7af0602e5a97d93852ee9378f7d5e2db6ad997987bf6f2c400cb` |
| 176 | `plans/review-work-p5-c11-l1-9-bo-s26.md` → `plans/archive/review-work-p5-c11-l1-9-bo-s26.md` | `review` | yes | — | 26 | `f92757c62c482128d446a8aafb00cce9728f2688e969ce9d35bd488c3ec0df76` |
| 177 | `plans/review-work-p5-c11-l1-9-facts-az-s26.md` → `plans/archive/review-work-p5-c11-l1-9-facts-az-s26.md` | `review` | yes | — | 11 | `ad353ce0a8a4b7d7fad280f5019eea5536d3db13b45787ce17bb1fbea9bdedc6` |
| 178 | `plans/review-work-p5-c11-snapshot-copies-s-s26.md` → `plans/archive/review-work-p5-c11-snapshot-copies-s-s26.md` | `review` | yes | — | 16 | `dcd48e008691bf76c4eaaefd9e497eac5785ee3b39256a400c4b6549f17ac904` |
| 179 | `plans/review-work-p5-c12-approval-status-s26.md` → `plans/archive/review-work-p5-c12-approval-status-s26.md` | `review` | yes | — | 24 | `bb307a15739d60167c231734e440ddad5e2c5e744e11abbde0ed39e4d67b4abe` |
| 180 | `plans/review-work-p5-c12-canonical-repro-au-s26.md` → `plans/archive/review-work-p5-c12-canonical-repro-au-s26.md` | `review` | yes | — | 14 | `0889bceae6b184fb64b95341d3911839f32f760cdcf41d0333a0ac8348a9a34e` |
| 181 | `plans/review-work-p5-c12-command-line-w-s26.md` → `plans/archive/review-work-p5-c12-command-line-w-s26.md` | `review` | yes | — | 14 | `f807398a6173406258c03f70bdf964ded0e13bcee274791b77cbaf979ab3e8fb` |
| 182 | `plans/review-work-p5-c12-criteria-byte-len-ar-s26.md` → `plans/archive/review-work-p5-c12-criteria-byte-len-ar-s26.md` | `review` | yes | — | 36 | `3b143af71cf3ababdde2caa884b08f37beea9ad638a11ae043d65c8307abfbac` |
| 183 | `plans/review-work-p5-c12-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c12-criteria-exact-aa-s26.md` | `review` | yes | — | 15 | `02ad4d6b80c7ef6d0947a884d91f0e588fcb0dd9b794ba7cd105a508be570c4d` |
| 184 | `plans/review-work-p5-c12-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c12-criteria-exact-ab-s26.md` | `review` | yes | — | 16 | `8fc29a2971d4a69cb69651e821f9d1e50e83aa607d19ff7601218268fe314180` |
| 185 | `plans/review-work-p5-c12-criteria-exact-ac-s26.md` → `plans/archive/review-work-p5-c12-criteria-exact-ac-s26.md` | `review` | yes | — | 15 | `d853df2998d824d58b7d8e106515c76d5be84954e8ce0de602939b9318d0757c` |
| 186 | `plans/review-work-p5-c12-criteria-exact-ae-s26.md` → `plans/archive/review-work-p5-c12-criteria-exact-ae-s26.md` | `review` | yes | — | 14 | `b66c02495cd879b27d959186a9d241339c9b5b9dd2bcc8752da85c26dc287355` |
| 187 | `plans/review-work-p5-c12-doc-link-check-s24.md` → `plans/archive/review-work-p5-c12-doc-link-check-s24.md` | `review` | yes | — | 13 | `61891e188421359b79d8816bfac6a879b058c765cf06a81d8af9ea78c73f1703` |
| 188 | `plans/review-work-p5-c12-evidence-command-lines-av-s26.md` → `plans/archive/review-work-p5-c12-evidence-command-lines-av-s26.md` | `review` | yes | — | 11 | `adc010d27b2d7b188fd13ffde5597606053b109b9b79077327d1d26750fb6314` |
| 189 | `plans/review-work-p5-c12-evidence-command-y-s26.md` → `plans/archive/review-work-p5-c12-evidence-command-y-s26.md` | `review` | yes | — | 11 | `b567376fe547835e236550c9b4750a2eda91400b093a6a87537824fabcababe3` |
| 190 | `plans/review-work-p5-c12-evidence-exist-s26.md` → `plans/archive/review-work-p5-c12-evidence-exist-s26.md` | `review` | yes | — | 11 | `2530181f78e0fca256a71c90b2f185a6cc64deeefa3fe90a0e5d48a3dac73cd8` |
| 191 | `plans/review-work-p5-c12-evidence-facts-ap-s26.md` → `plans/archive/review-work-p5-c12-evidence-facts-ap-s26.md` | `review` | yes | — | 21 | `eff2eb2adf87d8ccec20fbad8efbedf3262c502a5b74650a408f7cf14ca0fcb1` |
| 192 | `plans/review-work-p5-c12-evidence-header-b-s26.md` → `plans/archive/review-work-p5-c12-evidence-header-b-s26.md` | `review` | yes | — | 40 | `dcc6144458cee360f224c4d2e9ddf71ad8fed3d65fb2eb3843b310f048e29c55` |
| 193 | `plans/review-work-p5-c12-evidence-paths-s26.md` → `plans/archive/review-work-p5-c12-evidence-paths-s26.md` | `review` | yes | — | 11 | `e76b6f3df78a294af1a961ad5429e54307b0f113fd06e3ed189f0433a9c0bff2` |
| 194 | `plans/review-work-p5-c12-evidence-reverify-bh-s26.md` → `plans/archive/review-work-p5-c12-evidence-reverify-bh-s26.md` | `review` | yes | — | 40 | `8c035879a295fe22f687aee13f57905622a0b8b4f0d1a722953d7d40a539407b` |
| 195 | `plans/review-work-p5-c12-evidence-sha-check-s26.md` → `plans/archive/review-work-p5-c12-evidence-sha-check-s26.md` | `review` | yes | — | 17 | `e543b204576ddb71bb86a5b06b2c246f87d9b78e0cb25b903604844ce7ab3470` |
| 196 | `plans/review-work-p5-c12-evidence-sha-fix-s26.md` → `plans/archive/review-work-p5-c12-evidence-sha-fix-s26.md` | `review` | yes | — | 17 | `dfa974f21101378e08ad462aa8922be9fd35639a39a47065574433edd8a67437` |
| 197 | `plans/review-work-p5-c12-evidence-sha-s26.md` → `plans/archive/review-work-p5-c12-evidence-sha-s26.md` | `review` | yes | — | 12 | `053ace50e211a913bfe5ebbd0ebd329fc08e94655cbfe999f8657b19130dd496` |
| 198 | `plans/review-work-p5-c12-file-lines-s26.md` → `plans/archive/review-work-p5-c12-file-lines-s26.md` | `review` | yes | — | 15 | `710bd540276e4470015fb27788c71fc5423a6b7e37d89df0c02dd0d41a64c64b` |
| 199 | `plans/review-work-p5-c12-files-s26.md` → `plans/archive/review-work-p5-c12-files-s26.md` | `review` | yes | — | 25 | `8603f1147dc1c671decfe680327e03be566426d5408457884039fe9df78d4e93` |
| 200 | `plans/review-work-p5-c12-header-lines-ah-s26.md` → `plans/archive/review-work-p5-c12-header-lines-ah-s26.md` | `review` | yes | — | 33 | `53eed86836086bcf6a28550852668b41926da34d0178a2aefb627b11a7220ab9` |
| 201 | `plans/review-work-p5-c12-l1-20-facts-ba-s26.md` → `plans/archive/review-work-p5-c12-l1-20-facts-ba-s26.md` | `review` | yes | — | 27 | `ba6edc5977e1fa4be61fe91ae52763688b77c869b773b4923c1e2af8798098a7` |
| 202 | `plans/review-work-p5-c12-l1-44-bf-s26.md` → `plans/archive/review-work-p5-c12-l1-44-bf-s26.md` | `review` | yes | — | 15 | `540f752408da8b16c37266d8fa99a77abad250b5e1eb3450c20459a5d599f89b` |
| 203 | `plans/review-work-p5-c12-l1-44-bo-s26.md` → `plans/archive/review-work-p5-c12-l1-44-bo-s26.md` | `review` | yes | — | 11 | `33c4980d3a404c00b2760a9e0518cf03513dd5c30af75e39504cf508a6ddb09f` |
| 204 | `plans/review-work-p5-c12-l21-44-bn-s26.md` → `plans/archive/review-work-p5-c12-l21-44-bn-s26.md` | `review` | yes | — | 12 | `54ea46bdaca009354a677124cfb9716ecca86bc27acbe74c29727859a75b694f` |
| 205 | `plans/review-work-p5-c12-l45-70-bh-s26.md` → `plans/archive/review-work-p5-c12-l45-70-bh-s26.md` | `review` | yes | — | 14 | `cd697985959bd2be334cb259c4fb72506766412267b48d963b23cbf3bc036ff9` |
| 206 | `plans/review-work-p5-c12-l45-90-bb-s26.md` → `plans/archive/review-work-p5-c12-l45-90-bb-s26.md` | `review` | yes | — | 36 | `0455e289828db6c205299ebef5dcae798394fc1e78ae418d9c070918ead8f0d9` |
| 207 | `plans/review-work-p5-c12-l71-90-bm-s26.md` → `plans/archive/review-work-p5-c12-l71-90-bm-s26.md` | `review` | yes | — | 15 | `a79b54d292f980a1a816f7a2cf80aca8f72f3ea727ce0e1bceb6ae1eba1f6d28` |
| 208 | `plans/review-work-p5-c12-l91-107-bo-s26.md` → `plans/archive/review-work-p5-c12-l91-107-bo-s26.md` | `review` | yes | — | 28 | `71cbdf6b02f0eec69c1094b132c64b5f9ee711d3ec0a663ee902bd605f9e35fb` |
| 209 | `plans/review-work-p5-c12-latest-facts-s26.md` → `plans/archive/review-work-p5-c12-latest-facts-s26.md` | `review` | yes | — | 15 | `9155388e43b3c8298b83a84f542f85caf00a7a644a6de3537d508ba872495b01` |
| 210 | `plans/review-work-p5-c12-latest-state-s26.md` → `plans/archive/review-work-p5-c12-latest-state-s26.md` | `review` | yes | — | 15 | `5069bf8433cfe20487dc1dba50274afa334aad271dd3073eb722e9a410bedf16` |
| 211 | `plans/review-work-p5-c12-loop-check-s26.md` → `plans/archive/review-work-p5-c12-loop-check-s26.md` | `review` | yes | — | 19 | `3a89d2e7c4312f444027c243ff3205c918d9929571334c02ab88cc822122b2cc` |
| 212 | `plans/review-work-p5-c12-loop-count-s26.md` → `plans/archive/review-work-p5-c12-loop-count-s26.md` | `review` | yes | — | 16 | `30f6eeaa750c4553b9fd2b2b43a95f10edb3235e761b19d78ae98a01afc29521` |
| 213 | `plans/review-work-p5-c12-loop-facts-s26.md` → `plans/archive/review-work-p5-c12-loop-facts-s26.md` | `review` | yes | — | 44 | `73317c25efab4e8f518f9d8523f88983c05494edbb33e56c0fd56e3c863b8c42` |
| 214 | `plans/review-work-p5-c12-manifest-entries-u-s26.md` → `plans/archive/review-work-p5-c12-manifest-entries-u-s26.md` | `review` | yes | — | 16 | `98c51221b717720e3175784b2aab6cabc017b58c321ff0a93fb662a699ade447` |
| 215 | `plans/review-work-p5-c12-mid-lines-ax-s26.md` → `plans/archive/review-work-p5-c12-mid-lines-ax-s26.md` | `review` | yes | — | 16 | `131c91103b39ef93fbfee4ccb6292174dcc83f9d1f56eb066e02a251010b35b7` |
| 216 | `plans/review-work-p5-c12-raw-counts-w-s26.md` → `plans/archive/review-work-p5-c12-raw-counts-w-s26.md` | `review` | yes | — | 15 | `d83f4bee5ffe1659745cb29e78221d3f8de1eca63407444dc475fdbe98d48092` |
| 217 | `plans/review-work-p5-c12-raw-dir-count-e-s26.md` → `plans/archive/review-work-p5-c12-raw-dir-count-e-s26.md` | `review` | yes | — | 12 | `ed1c3c413aeda8631d28557901e792f6bf839a7c2738e5b3ab74513638f7aedf` |
| 218 | `plans/review-work-p5-c12-raw-list-i-s26.md` → `plans/archive/review-work-p5-c12-raw-list-i-s26.md` | `review` | yes | — | 15 | `821cf52028880e44ae8349c86d3f4ba0a8767a443b28700c4076826a21523f91` |
| 219 | `plans/review-work-p5-c12-raw-log-audit-fix-s25.md` → `plans/archive/review-work-p5-c12-raw-log-audit-fix-s25.md` | `review` | yes | — | 41 | `b47b472eca62d183fbfc875c8235d6f542618efc46559ae4d4dcd50aa5dfcb6d` |
| 220 | `plans/review-work-p5-c12-raw-log-audit-s25.md` → `plans/archive/review-work-p5-c12-raw-log-audit-s25.md` | `review` | yes | — | 15 | `fe167de16588c5317e0ebf39c78528334dcb7f5a1c54b7e40ff64a348392e0e3` |
| 221 | `plans/review-work-p5-c12-raw-repro-ag-s26.md` → `plans/archive/review-work-p5-c12-raw-repro-ag-s26.md` | `review` | yes | — | 34 | `e3c3ee2f2924cf4ebe443976ab2b3892eaf0827e887f0e4cd7d36ed41c637685` |
| 222 | `plans/review-work-p5-c12-rawlog-facts-fix-s26.md` → `plans/archive/review-work-p5-c12-rawlog-facts-fix-s26.md` | `review` | yes | — | 34 | `49ec2f2be326ceb207529442537a4459236ad6f2ea67eef87390e45aec071d74` |
| 223 | `plans/review-work-p5-c12-rawlog-facts-s26.md` → `plans/archive/review-work-p5-c12-rawlog-facts-s26.md` | `review` | yes | — | 12 | `3b61e33a047c488b83385150806e3012b87ec1eb294554ffaea0563691747847` |
| 224 | `plans/review-work-p5-c12-record-lines-s26.md` → `plans/archive/review-work-p5-c12-record-lines-s26.md` | `review` | yes | — | 11 | `2dc4a0dd1c54a2ecc777cd9959959576646b7099c6255dfaf3dd93c19e80e39d` |
| 225 | `plans/review-work-p5-c12-replayability-recheck-fix-prep-s24.md` → `plans/archive/review-work-p5-c12-replayability-recheck-fix-prep-s24.md` | `review` | yes | — | 22 | `49cfec8bf0962ce841849df6aa0965f8ad06000e96a7cc8ea1576f23379a5c0a` |
| 226 | `plans/review-work-p5-c12-replayability-recheck-fix-s24.md` → `plans/archive/review-work-p5-c12-replayability-recheck-fix-s24.md` | `review` | yes | — | 15 | `a5d3931dacf6868dbc9dae34e2fda812555252e136b959050015c193fa6165f9` |
| 227 | `plans/review-work-p5-c12-replayability-recheck-s24.md` → `plans/archive/review-work-p5-c12-replayability-recheck-s24.md` | `review` | yes | — | 13 | `025e9dfbb05df58fe99ac132a71e1c65dec04bcb66970d545d45adf1b0a06669` |
| 228 | `plans/review-work-p5-c12-rust-loop-facts-s26.md` → `plans/archive/review-work-p5-c12-rust-loop-facts-s26.md` | `review` | yes | — | 31 | `38e5caf0b955d9aa24cdc0cc3f1ca48acf3a98a14bb599d0d31ccc144bebd169` |
| 229 | `plans/review-work-p5-c12-snapshot-copies-s-s26.md` → `plans/archive/review-work-p5-c12-snapshot-copies-s-s26.md` | `review` | yes | — | 15 | `88d105c5efe80787aafea039441592b6fa27a068d6cf1726c9d13348d3f57158` |
| 230 | `plans/review-work-p5-c12-snapshot-copies-t-s26.md` → `plans/archive/review-work-p5-c12-snapshot-copies-t-s26.md` | `review` | yes | — | 15 | `5752555040d1f7c71dc36ea1760bca0f2454eac9d0582847b3ba60aae1bb13ff` |
| 231 | `plans/review-work-p5-c12-status-lines-s26.md` → `plans/archive/review-work-p5-c12-status-lines-s26.md` | `review` | yes | — | 22 | `f686fa346df8843f07a20546697543c024fb4bfce84cda3144a7f0f6f08a2158` |
| 232 | `plans/review-work-p5-c12-status-s25.md` → `plans/archive/review-work-p5-c12-status-s25.md` | `review` | yes | — | 17 | `83533b0c901b925b8ddc102ed3669ccc3ae7a85ad91a7e512ec4c041ae92ca37` |
| 233 | `plans/review-work-p5-c12-versions-facts-s26.md` → `plans/archive/review-work-p5-c12-versions-facts-s26.md` | `review` | yes | — | 15 | `ebcfd0ffe165dcb579a323599563ac5dc080959b34dc726f6258e9598c64a606` |
| 234 | `plans/review-work-p5-c12-versions-fix-s25.md` → `plans/archive/review-work-p5-c12-versions-fix-s25.md` | `review` | yes | — | 12 | `f7108972d41b0f800458349174c0016579501ef05ef2b97ac56d6cedc0effeb3` |
| 235 | `plans/review-work-p5-c12-versions-s25.md` → `plans/archive/review-work-p5-c12-versions-s25.md` | `review` | yes | — | 19 | `001a2f493322bf9acf64f65143b50b4a1849c3ab35db963123f4ce725143a0fb` |
| 236 | `plans/review-work-p5-c13-absence-summary-be-s26.md` → `plans/archive/review-work-p5-c13-absence-summary-be-s26.md` | `review` | yes | — | 21 | `44a5fa6fc675df25f00cb2783acbc8d3d0254ae9bdc97a809beb119df3615557` |
| 237 | `plans/review-work-p5-c13-artifact-names-fix-s25.md` → `plans/archive/review-work-p5-c13-artifact-names-fix-s25.md` | `review` | yes | — | 36 | `ac5009d1cfcc1e8dc54d226ee1f56b4e7aa63fb1b2ed6293c02138f610f5349e` |
| 238 | `plans/review-work-p5-c13-artifact-names-s25.md` → `plans/archive/review-work-p5-c13-artifact-names-s25.md` | `review` | yes | — | 36 | `cf5c43cbe92c96bb9a6c6808b37ab562d7b6fdf731167da9fe4990664be1b970` |
| 239 | `plans/review-work-p5-c13-capture-acceptance-fix2-s24.md` → `plans/archive/review-work-p5-c13-capture-acceptance-fix2-s24.md` | `review` | yes | — | 15 | `6a430c3d08463dae3f2b9676c53f5581101ac413b0b113eca3c9e36c2f68a52e` |
| 240 | `plans/review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md` → `plans/archive/review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md` | `review` | yes | — | 9 | `3716e918df13b86940f03faf2e5588d80949327b9b1f7cb73675e24975987247` |
| 241 | `plans/review-work-p5-c13-capture-recipe-files-w-s26.md` → `plans/archive/review-work-p5-c13-capture-recipe-files-w-s26.md` | `review` | yes | — | 16 | `a10dea184bc39111a31b2ace824b80d93f51f7c2631f8c99ff235b1eb16daed7` |
| 242 | `plans/review-work-p5-c13-capture-stageB-done-s24.md` → `plans/archive/review-work-p5-c13-capture-stageB-done-s24.md` | `review` | yes | — | 42 | `31b15ab3a5bbc5a452fad3dd4faeeb49e167a4b23e5d2eca63132ef3b28ea144` |
| 243 | `plans/review-work-p5-c13-ci-capture-runbook-verify-s24.md` → `plans/archive/review-work-p5-c13-ci-capture-runbook-verify-s24.md` | `review` | yes | — | 14 | `c4fddc7e43bbf9be4704526ce13cbb999dce91079ea232d9c3dce98c193436c3` |
| 244 | `plans/review-work-p5-c13-ci-evidence-s26.md` → `plans/archive/review-work-p5-c13-ci-evidence-s26.md` | `review` | yes | — | 14 | `d474e711643c615e44e06ae9e3d5ea3790fa0e0e1bf9dfc41784ccc0c6d6c9e8` |
| 245 | `plans/review-work-p5-c13-ci-run-json-absent-am-s26.md` → `plans/archive/review-work-p5-c13-ci-run-json-absent-am-s26.md` | `review` | yes | — | 36 | `bde69176b22d88a759aa6336ddc0d1a13e64ab0ec19d8a059807e733517f3aab` |
| 246 | `plans/review-work-p5-c13-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c13-criteria-exact-aa-s26.md` | `review` | yes | — | 15 | `9641e90dfb9378cec2552c4c2cdb91a48d2241814aef43c6b424b478e6e17018` |
| 247 | `plans/review-work-p5-c13-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c13-criteria-exact-ab-s26.md` | `review` | yes | — | 15 | `f9c4889a4d3d81821b7a884e2d0f2885f33dacfdc519036f5a19dfe2687edd96` |
| 248 | `plans/review-work-p5-c13-criteria-exact-ac-s26.md` → `plans/archive/review-work-p5-c13-criteria-exact-ac-s26.md` | `review` | yes | — | 17 | `1fcae6c9b8eb1cccff3633d1b0c02bffc19cabe3272304cf18ade190b4a103dd` |
| 249 | `plans/review-work-p5-c13-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c13-criteria-exact-ad-s26.md` | `review` | yes | — | 15 | `e95fb39f5b549e0d42da3c30ecb7e49a29926ce219e307738dfb57f02e6a2718` |
| 250 | `plans/review-work-p5-c13-criteria-exact-ae-s26.md` → `plans/archive/review-work-p5-c13-criteria-exact-ae-s26.md` | `review` | yes | — | 25 | `cd5c5821d45b989c2ef4ace9155feeac8c22b35e94fba3ab65222beea50551f0` |
| 251 | `plans/review-work-p5-c13-evidence-absence-repro-aq-s26.md` → `plans/archive/review-work-p5-c13-evidence-absence-repro-aq-s26.md` | `review` | yes | — | 35 | `3a89b1072a99aa7081334fd41df065a936946d37ad1549005c6adfe990b999ea` |
| 252 | `plans/review-work-p5-c13-evidence-absence-z-s26.md` → `plans/archive/review-work-p5-c13-evidence-absence-z-s26.md` | `review` | yes | — | 16 | `9e6dca544953670819701be491a25def73eefa8cf268d7102298791bed2475fb` |
| 253 | `plans/review-work-p5-c13-evidence-present-u-s26.md` → `plans/archive/review-work-p5-c13-evidence-present-u-s26.md` | `review` | yes | — | 16 | `ef1caff82a139d5b58d2340612e7536870a9de6b9f9c0153ba1a28d74c1f58b4` |
| 254 | `plans/review-work-p5-c13-expected-k-s26.md` → `plans/archive/review-work-p5-c13-expected-k-s26.md` | `review` | yes | — | 40 | `c5ec8a8efac6e07a0e1cef19e47a2f16ddf87c3fa0f251932ec1e16833ea7ac4` |
| 255 | `plans/review-work-p5-c13-final-approval-s26.md` → `plans/archive/review-work-p5-c13-final-approval-s26.md` | `review` | yes | — | 21 | `c57cf2ab06d5c5df246ed75520f180277d6ae8a6d9bfd6d312c72048187445fc` |
| 256 | `plans/review-work-p5-c13-index-row-bg-s26.md` → `plans/archive/review-work-p5-c13-index-row-bg-s26.md` | `review` | yes | — | 16 | `96f0a87ee1abba140186187aba050d85839787c49ee3f8aa61e716e0e0b6d807` |
| 257 | `plans/review-work-p5-c13-latest-state-s26.md` → `plans/archive/review-work-p5-c13-latest-state-s26.md` | `review` | yes | — | 26 | `5df809c7b95bbb03b3f502617a687179c26e5a3e2246dc0e9192c3ba7411df15` |
| 258 | `plans/review-work-p5-c13-matrix-jobs-absent-aa-s26.md` → `plans/archive/review-work-p5-c13-matrix-jobs-absent-aa-s26.md` | `review` | yes | — | 15 | `20c183356148bb0de11e79cc4c8c60a0956dc90d49326c784812215b6c89a3a1` |
| 259 | `plans/review-work-p5-c13-workflow-audit-s25.md` → `plans/archive/review-work-p5-c13-workflow-audit-s25.md` | `review` | yes | — | 29 | `be21bbf828b9f1f6fc699d8bb344f1adc55deab7333347195b4d9a1621a31ed2` |
| 260 | `plans/review-work-p5-c14-aggregate-count-s26.md` → `plans/archive/review-work-p5-c14-aggregate-count-s26.md` | `review` | yes | — | 19 | `77eb8755112f85f2095cde07be8d158a7d2656509a8b7b9c20ffa3b6412c1e34` |
| 261 | `plans/review-work-p5-c14-aggregate-count-w-s26.md` → `plans/archive/review-work-p5-c14-aggregate-count-w-s26.md` | `review` | yes | — | 15 | `66205f5c04f0ef55549b1ba14db2995298b68eb504de078fc96d093ec8b5b38b` |
| 262 | `plans/review-work-p5-c14-cli-contract-s25.md` → `plans/archive/review-work-p5-c14-cli-contract-s25.md` | `review` | yes | — | 15 | `df271993ddaa90c5f063ecf290c38f8099a02d123a738f80d35fce3ce3f97d8b` |
| 263 | `plans/review-work-p5-c14-consistency-s26.md` → `plans/archive/review-work-p5-c14-consistency-s26.md` | `review` | yes | — | 21 | `71ea50444f2353a40017eecdbd3bd88be57cfcffa9f98d30ae9e883d1e3bc996` |
| 264 | `plans/review-work-p5-c14-count-s26.md` → `plans/archive/review-work-p5-c14-count-s26.md` | `review` | yes | — | 12 | `f113cc5b7aec12de521fe4406281e9cf0c65a474004b75f0f241177683911059` |
| 265 | `plans/review-work-p5-c14-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c14-criteria-exact-aa-s26.md` | `review` | yes | — | 38 | `74b795200a1be4d7b5b72110fca1288c64cd05db6d0e07e1954e5f19ca9473cf` |
| 266 | `plans/review-work-p5-c14-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c14-criteria-exact-ab-s26.md` | `review` | yes | — | 35 | `b0454378ac1d0b09dbc62f38e9bc0702db85a7465e36b2a3d587f0d560bc5dd1` |
| 267 | `plans/review-work-p5-c14-evidence-copies-u-s26.md` → `plans/archive/review-work-p5-c14-evidence-copies-u-s26.md` | `review` | yes | — | 21 | `fe161dc823292f8105ec5d43ba0697c5e387a3bbf5768f8a9628a4f38b0a6508` |
| 268 | `plans/review-work-p5-c14-fixture-first-ax-s26.md` → `plans/archive/review-work-p5-c14-fixture-first-ax-s26.md` | `review` | yes | — | 16 | `c9562d6e472d70f613fef460146f2bc7ee47ac6710e1f9c3f57d01e628f36349` |
| 269 | `plans/review-work-p5-c14-fixture-hash-final-census-s24.md` → `plans/archive/review-work-p5-c14-fixture-hash-final-census-s24.md` | `review` | yes | — | 12 | `a819f3d6d159e48615d2dd213c2fe0e889d629fbacbe330b6833e896d2113d38` |
| 270 | `plans/review-work-p5-c14-fixture-head-lines-aw-s26.md` → `plans/archive/review-work-p5-c14-fixture-head-lines-aw-s26.md` | `review` | yes | — | 44 | `bcaa795115b7c90830e79d741d3ecda01f9606ca3e3f95f607bef070f9a90744` |
| 271 | `plans/review-work-p5-c14-fixture-identity-s-s26.md` → `plans/archive/review-work-p5-c14-fixture-identity-s-s26.md` | `review` | yes | — | 12 | `c28b01e5a3aa1a46732e210b5d297ce2abbabf099801331d081b31eca9958417` |
| 272 | `plans/review-work-p5-c14-hash-crosscheck-fix-s24.md` → `plans/archive/review-work-p5-c14-hash-crosscheck-fix-s24.md` | `review` | yes | — | 15 | `8a54d1f2efdad73259b72c05b39be30b00dbb814b149ca80932358aba5d73749` |
| 273 | `plans/review-work-p5-c14-hash-crosscheck-s24.md` → `plans/archive/review-work-p5-c14-hash-crosscheck-s24.md` | `review` | yes | — | 12 | `a629a81b0dab6f1e7dee31459bda987885903bd21ec29eca69ecca048d4296ae` |
| 274 | `plans/review-work-p5-c14-hash-fix-verify-prep-s24.md` → `plans/archive/review-work-p5-c14-hash-fix-verify-prep-s24.md` | `review` | yes | — | 15 | `4959ccd5694b0dd9da5905b24d32e79309087b7b3e49ed6810e5f258d10309ad` |
| 275 | `plans/review-work-p5-c14-l1-10-bn-s26.md` → `plans/archive/review-work-p5-c14-l1-10-bn-s26.md` | `review` | yes | — | 20 | `34ed3daf2492e6d4a56d48631b8ff565688ab7066dff4908e0f9340478bbaf29` |
| 276 | `plans/review-work-p5-c14-l1-30-facts-ba-s26.md` → `plans/archive/review-work-p5-c14-l1-30-facts-ba-s26.md` | `review` | yes | — | 15 | `b05117348c3cbe67e68b2986ef567fdb6c3d04251ef204c6ca28dec380d3671e` |
| 277 | `plans/review-work-p5-c14-l161-220-bg-s26.md` → `plans/archive/review-work-p5-c14-l161-220-bg-s26.md` | `review` | yes | — | 21 | `6f07e0c9c40e7021d126bc1ec034e8b8648aa41eddcf51258fb5e73c62651b9e` |
| 278 | `plans/review-work-p5-c14-l221-275-bh-s26.md` → `plans/archive/review-work-p5-c14-l221-275-bh-s26.md` | `review` | yes | — | 19 | `73b6fa56619cc312fefcf8d51fc6619c3d3a958c6b5af7d0c581a07a597c711d` |
| 279 | `plans/review-work-p5-c14-l221-275-bl-s26.md` → `plans/archive/review-work-p5-c14-l221-275-bl-s26.md` | `review` | yes | — | 35 | `33a3ca5ce5d87ced1852425724db0b80c6a48c5b35f2fd6fcd6aabf6cd271a82` |
| 280 | `plans/review-work-p5-c14-l25-60-bc-s26.md` → `plans/archive/review-work-p5-c14-l25-60-bc-s26.md` | `review` | yes | — | 27 | `7052ccd20f9a3d32f6670a69716255f0c47e6af927d283c96fab2793ff0e6dea` |
| 281 | `plans/review-work-p5-c14-l260-275-az-s26.md` → `plans/archive/review-work-p5-c14-l260-275-az-s26.md` | `review` | yes | — | 16 | `c09693e8303cbf82ca79deb1887edeaf7c8c25823c321acb28ba3bbf1d4ab367` |
| 282 | `plans/review-work-p5-c14-l61-100-bd-s26.md` → `plans/archive/review-work-p5-c14-l61-100-bd-s26.md` | `review` | yes | — | 11 | `a0c85d069596aefe0daef0f2eb7d8c2e295297bc4dc51f671ee3dcf5e290c88f` |
| 283 | `plans/review-work-p5-c14-manifest-entries-ag-s26.md` → `plans/archive/review-work-p5-c14-manifest-entries-ag-s26.md` | `review` | yes | — | 15 | `1fa04721d48bea8adde266f9db9827cad355824602df7bc086366822f0fbd088` |
| 284 | `plans/review-work-p5-c14-measures-s26.md` → `plans/archive/review-work-p5-c14-measures-s26.md` | `review` | yes | — | 11 | `500a9e76ba1a94cfc021292c18472e617aee1d323fc151b4d74d2f336bd90a0f` |
| 285 | `plans/review-work-p5-c14-median-recheck-s26.md` → `plans/archive/review-work-p5-c14-median-recheck-s26.md` | `review` | yes | — | 7 | `23268862e5ab8ebf03363cdff35dc887927af4bd2fa28d78065e4c878e26053d` |
| 286 | `plans/review-work-p5-c14-round-check-s26.md` → `plans/archive/review-work-p5-c14-round-check-s26.md` | `review` | yes | — | 43 | `95d6840084b6c6c924b659f9cc5e5ab4d800586dd8325e760be20d6bdba47dff` |
| 287 | `plans/review-work-p5-c14-round-consistency-s25.md` → `plans/archive/review-work-p5-c14-round-consistency-s25.md` | `review` | yes | — | 28 | `c8e564bcf9cbe5945fea6f04b3c5cc6e2491db2e6d4a99dc1f70171aa7e6c7d5` |
| 288 | `plans/review-work-p5-c14-round-names-s26.md` → `plans/archive/review-work-p5-c14-round-names-s26.md` | `review` | yes | — | 12 | `f0002d3308860dd662e70850a539e249d821f597b662f77f2987f0822e2c4d63` |
| 289 | `plans/review-work-p5-c14-round-speedups-s26.md` → `plans/archive/review-work-p5-c14-round-speedups-s26.md` | `review` | yes | — | 19 | `44ea42103c0f4b83e5632780e373cc14bc9e2a6dec70be1bfb68ebee31c98381` |
| 290 | `plans/review-work-p5-c14-rounds-verify-s26.md` → `plans/archive/review-work-p5-c14-rounds-verify-s26.md` | `review` | yes | — | 22 | `200086bc997f8a0edcea5ae7837f839d2b673b91687a57b96b7e2c6ec0082858` |
| 291 | `plans/review-work-p5-c14-tail-exact-ay-s26.md` → `plans/archive/review-work-p5-c14-tail-exact-ay-s26.md` | `review` | yes | — | 17 | `a10aeba41519bd85c27667bab2a84879d569b8e25855460ef6aa23953278b73d` |
| 292 | `plans/review-work-p5-c14-tail-lines-am-s26.md` → `plans/archive/review-work-p5-c14-tail-lines-am-s26.md` | `review` | yes | — | 41 | `a6eb675e6040de2a4c3a126e1c978b4b0c62da43dcaf4eaeffd1fde70f59c67b` |
| 293 | `plans/review-work-p5-c15-approval-status-fix-s26.md` → `plans/archive/review-work-p5-c15-approval-status-fix-s26.md` | `review` | yes | — | 16 | `6ebbcf04b596e331f72664ce29116d0865c7469fdb2208a31258fafc37bb0c53` |
| 294 | `plans/review-work-p5-c15-approval-status-s26.md` → `plans/archive/review-work-p5-c15-approval-status-s26.md` | `review` | yes | — | 21 | `5a35cb9dede8bb707e418cf5679014258fcc8c6f1cb722093809d4bc318101be` |
| 295 | `plans/review-work-p5-c15-cmd-exit-s26.md` → `plans/archive/review-work-p5-c15-cmd-exit-s26.md` | `review` | yes | — | 15 | `9a1c98906683c1b314ec9b67b32e5ac871f2f7d6e903cbdcfcf54f3627f6f625` |
| 296 | `plans/review-work-p5-c15-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c15-criteria-exact-aa-s26.md` | `review` | yes | — | 21 | `f8e350a3b2d08dabbef18640ace9c732f1dd832db4b21a054e5195c2c229d68c` |
| 297 | `plans/review-work-p5-c15-criteria-exact-ac-s26.md` → `plans/archive/review-work-p5-c15-criteria-exact-ac-s26.md` | `review` | yes | — | 15 | `d8010d02a21cf72c9c069fd05691cca5cc5880564218d13e7804eba38c1124c9` |
| 298 | `plans/review-work-p5-c15-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c15-criteria-exact-ad-s26.md` | `review` | yes | — | 16 | `62db439d2b051f3c9e40d45dbe8db3dfd36761d65998c911bf5397a420004a49` |
| 299 | `plans/review-work-p5-c15-evidence-exit-lines-ao-s26.md` → `plans/archive/review-work-p5-c15-evidence-exit-lines-ao-s26.md` | `review` | yes | — | 15 | `3d805d9cda29b3c011d3e91f3a9a7034eda8c16d3fcf3ae2445737e852fd26d5` |
| 300 | `plans/review-work-p5-c15-evidence-facts-ap-s26.md` → `plans/archive/review-work-p5-c15-evidence-facts-ap-s26.md` | `review` | yes | — | 44 | `e3ce738bc6f47183185502b2154db9d3062cc4ee074a8d79e2ec1dd12cb13538` |
| 301 | `plans/review-work-p5-c15-file-ls-s26.md` → `plans/archive/review-work-p5-c15-file-ls-s26.md` | `review` | yes | — | 11 | `3bc3c929ae3fa747eb203e6b29714730aeaaff7be148f53a827662a522119f99` |
| 302 | `plans/review-work-p5-c15-files-s26.md` → `plans/archive/review-work-p5-c15-files-s26.md` | `review` | yes | — | 32 | `662e6e10c8f1f7af6d4322d9e83f0b85a4622f13bc94b60196f24fe61b797ce5` |
| 303 | `plans/review-work-p5-c15-final-approval-s26.md` → `plans/archive/review-work-p5-c15-final-approval-s26.md` | `review` | yes | — | 51 | `d8615dfe11eafbb112404f8a81ee6572c9321f6224ee0f9c3809489365de0b2d` |
| 304 | `plans/review-work-p5-c15-full-facts-az-s26.md` → `plans/archive/review-work-p5-c15-full-facts-az-s26.md` | `review` | yes | — | 17 | `efca895d54118843c15261c2464a41803e520a2e2e974c0872717db3d49e5266` |
| 305 | `plans/review-work-p5-c15-header-check-an-s26.md` → `plans/archive/review-work-p5-c15-header-check-an-s26.md` | `review` | yes | — | 16 | `381d20aa2697a68e347d816f800e7f1ec8caf17e3613844db453ed5b909372dc` |
| 306 | `plans/review-work-p5-c15-header-lines-ah-s26.md` → `plans/archive/review-work-p5-c15-header-lines-ah-s26.md` | `review` | yes | — | 12 | `9443d03b8723602ae03effbb0f00e2d260d39fd08027975c9567134414066ecf` |
| 307 | `plans/review-work-p5-c15-l25-41-bb-s26.md` → `plans/archive/review-work-p5-c15-l25-41-bb-s26.md` | `review` | yes | — | 17 | `a2f20ea4b83ce37eeeff1a6fd20286ad6a31105792d2ddf4898dc44139ffc863` |
| 308 | `plans/review-work-p5-c15-lastline-s26.md` → `plans/archive/review-work-p5-c15-lastline-s26.md` | `review` | yes | — | 14 | `f126cdb4b41ff60c158811c0d4b330ff41d2a535403919c1d52e23708131c0d8` |
| 309 | `plans/review-work-p5-c15-manifest-entries-ag-s26.md` → `plans/archive/review-work-p5-c15-manifest-entries-ag-s26.md` | `review` | yes | — | 14 | `fa4cbcce241c1487bdfab17ff43748b20166aed1dd6d1b901e9b86f081889783` |
| 310 | `plans/review-work-p5-c15-mid-lines-ax-s26.md` → `plans/archive/review-work-p5-c15-mid-lines-ax-s26.md` | `review` | yes | — | 20 | `0a844ac6f51026a5f4b72c5b2d2e339e282774ebb512ac69fbaccb0708d355fe` |
| 311 | `plans/review-work-p5-c15-set-check-s26.md` → `plans/archive/review-work-p5-c15-set-check-s26.md` | `review` | yes | — | 19 | `d82f08a5b2975376820ad21baa03cb89179cb8c807a5e5eecf5fc813294213f4` |
| 312 | `plans/review-work-p5-c15-snapshot-copies-s-s26.md` → `plans/archive/review-work-p5-c15-snapshot-copies-s-s26.md` | `review` | yes | — | 14 | `dfa547497f7417bebe09f129a2bc9703ccfa73ee8c116923d1731a8d1ba088cc` |
| 313 | `plans/review-work-p5-c15-snapshot-copies-t-s26.md` → `plans/archive/review-work-p5-c15-snapshot-copies-t-s26.md` | `review` | yes | — | 27 | `6c540569a2b89a47047b8c31d3046b0e62cfb8d1a03466cba2a8fba857639b00` |
| 314 | `plans/review-work-p5-c15-snapshot-diff-z-s26.md` → `plans/archive/review-work-p5-c15-snapshot-diff-z-s26.md` | `review` | yes | — | 31 | `be2700ddb06d358a337fab67873ea98abf08ff0dac101e94540833486a52f38a` |
| 315 | `plans/review-work-p5-c15-tail-lines-am-s26.md` → `plans/archive/review-work-p5-c15-tail-lines-am-s26.md` | `review` | yes | — | 18 | `baf1ffeca7284d89651d8f686575fae05903bf1f7346faeab9a43f916bf50c67` |
| 316 | `plans/review-work-p5-c16-approval-status-s26.md` → `plans/archive/review-work-p5-c16-approval-status-s26.md` | `review` | yes | — | 19 | `e6a2b8b39ef6a94cae1e6f4379db2a8317d0e5c297056e282e6445388f610b2c` |
| 317 | `plans/review-work-p5-c16-brief-facts-s26.md` → `plans/archive/review-work-p5-c16-brief-facts-s26.md` | `review` | yes | — | 21 | `f27500b273a2267f367b26123297028645bb44dc4d51f3c38f45cf6ab47b6e3c` |
| 318 | `plans/review-work-p5-c16-brief-repro-ag-s26.md` → `plans/archive/review-work-p5-c16-brief-repro-ag-s26.md` | `review` | yes | — | 26 | `b274913cb50c797d719d738cd25b718dd199bbeeab7f6d85e97d618ccf17268e` |
| 319 | `plans/review-work-p5-c16-brief-s26.md` → `plans/archive/review-work-p5-c16-brief-s26.md` | `review` | yes | — | 15 | `fb61aef2f93d281bfc66c1ece91b7437fcb9a5e3ad545cd74415f4e226b6e7ca` |
| 320 | `plans/review-work-p5-c16-brief-verify-ax-s26.md` → `plans/archive/review-work-p5-c16-brief-verify-ax-s26.md` | `review` | yes | — | 13 | `b60af4ec96f9de2ceb5c555df98975cfa726aea408653a34e722cb85b95c57d5` |
| 321 | `plans/review-work-p5-c16-companion-check-s26.md` → `plans/archive/review-work-p5-c16-companion-check-s26.md` | `review` | yes | — | 40 | `9d618e021bb3f02d414e0beba58b1794bfe66a0f02e5bc3dccbb1ae179054661` |
| 322 | `plans/review-work-p5-c16-companion-count-s26.md` → `plans/archive/review-work-p5-c16-companion-count-s26.md` | `review` | yes | — | 40 | `7b30ee6e966a18584f8711d181b4394a9f518650f1cc01a7d4a4ad2ffd24f845` |
| 323 | `plans/review-work-p5-c16-companion-precheck-s27.md` → `plans/archive/review-work-p5-c16-companion-precheck-s27.md` | `review` | yes | — | 42 | `462532d5a16f582de7543cde8210f17d80b4d9d489c8fb1209c785eb08c2bca4` |
| 324 | `plans/review-work-p5-c16-companion-shas-s26.md` → `plans/archive/review-work-p5-c16-companion-shas-s26.md` | `review` | yes | — | 30 | `426092d394f12eb711b19d9a5b82583943c9f5db7c00715862ba9a54818796d3` |
| 325 | `plans/review-work-p5-c16-completion-sections-s25.md` → `plans/archive/review-work-p5-c16-completion-sections-s25.md` | `review` | yes | — | 15 | `9e98ec0104ad8871fce3d893976ab64a8b771c5f5f28e6e3d26021e98638886f` |
| 326 | `plans/review-work-p5-c16-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c16-criteria-exact-ab-s26.md` | `review` | yes | — | 21 | `ed291878cf0ef08c0c09151b1bdeb1718cf7e49dc1331e73849c013df12d03c5` |
| 327 | `plans/review-work-p5-c16-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c16-criteria-exact-ad-s26.md` | `review` | yes | — | 30 | `20d10faaadccf6554244d3d35ce00728178998c05405e43c633021db3ea60ac8` |
| 328 | `plans/review-work-p5-c16-crosscheck-audit-s24.md` → `plans/archive/review-work-p5-c16-crosscheck-audit-s24.md` | `review` | yes | — | 12 | `be639a5bfa64fea75f7b2c0464fd558717e3ae9a4d6402cb8519a9530d923da3` |
| 329 | `plans/review-work-p5-c16-d3-live-experiment-s27.md` → `plans/archive/review-work-p5-c16-d3-live-experiment-s27.md` | `review` | yes | — | 49 | `f4a687502a82a5c4e1028339755467eb755d24c3254a60f7a1886929689bfa26` |
| 330 | `plans/review-work-p5-c16-d3ecc-decision-scope-s24.md` → `plans/archive/review-work-p5-c16-d3ecc-decision-scope-s24.md` | `review` | yes | — | 14 | `1695c790ef2248b709be37b1ca5047bf808fe7d243d91513b58968ebe0616f85` |
| 331 | `plans/review-work-p5-c16-ecc-probe-fix-s25.md` → `plans/archive/review-work-p5-c16-ecc-probe-fix-s25.md` | `review` | yes | — | 13 | `4750a0464d74c67f8f7f07582ccdf3f63c4532ce64bb0891e44e8c09fd4df449` |
| 332 | `plans/review-work-p5-c16-ecc-probe-s25.md` → `plans/archive/review-work-p5-c16-ecc-probe-s25.md` | `review` | yes | — | 41 | `53dfef020c3336ac7baea700e5f0be63f3488b89f9c7604c53d05215ea92a944` |
| 333 | `plans/review-work-p5-c16-ecc-test-coverage-s27.md` → `plans/archive/review-work-p5-c16-ecc-test-coverage-s27.md` | `review` | yes | — | 37 | `efb6a8959969106b46551f8ae10a5caf47161dde669650ca8906031445e7fd18` |
| 334 | `plans/review-work-p5-c16-evidence-lines-f-s26.md` → `plans/archive/review-work-p5-c16-evidence-lines-f-s26.md` | `review` | yes | — | 39 | `1d2435367ce53acd8b24a8d49f5d6b9507243bf54dd13b3e1f2440d99628a97d` |
| 335 | `plans/review-work-p5-c16-evidence-lines-s-s26.md` → `plans/archive/review-work-p5-c16-evidence-lines-s-s26.md` | `review` | yes | — | 31 | `9e7ba047dae9b5b75184ee73a2d09adc4b6369bc393c257468c2ea8ee5f81ab7` |
| 336 | `plans/review-work-p5-c16-evidence-recheck-bc-s26.md` → `plans/archive/review-work-p5-c16-evidence-recheck-bc-s26.md` | `review` | yes | — | 30 | `201a37063463111e46791b0bd3fb6387f431a1a400ffb823e444bda30818839e` |
| 337 | `plans/review-work-p5-c16-evidence-reverify-bh-s26.md` → `plans/archive/review-work-p5-c16-evidence-reverify-bh-s26.md` | `review` | yes | — | 43 | `547439dea8f0e63df48f88baba9017ced5282f298e426a9fb8ded8a53622e129` |
| 338 | `plans/review-work-p5-c16-evidence-roster-s24.md` → `plans/archive/review-work-p5-c16-evidence-roster-s24.md` | `review` | yes | — | 13 | `b64511dbb68ed56f2b6e6a9b29f76905b805a6e1458d77402a4c073fd28db936` |
| 339 | `plans/review-work-p5-c16-final-approval-s26.md` → `plans/archive/review-work-p5-c16-final-approval-s26.md` | `review` | yes | — | 17 | `0ccd73e314e89927dfc08eeefc4d8564ab5d2939d88696daea2858728e3764ba` |
| 340 | `plans/review-work-p5-c16-header-check-an-s26.md` → `plans/archive/review-work-p5-c16-header-check-an-s26.md` | `review` | yes | — | 37 | `34f5f7cc855c5b4e26a78c2153b9b98a6d29498ee21a9ee0dd40cf2a04229363` |
| 341 | `plans/review-work-p5-c16-header-lines-ah-s26.md` → `plans/archive/review-work-p5-c16-header-lines-ah-s26.md` | `review` | yes | — | 15 | `b5d55bee4d7e5095cdafa6a1b507364eb82c27b44262c859c0ce4e88844f26dd` |
| 342 | `plans/review-work-p5-c16-l1-20-bk-s26.md` → `plans/archive/review-work-p5-c16-l1-20-bk-s26.md` | `review` | yes | — | 19 | `11afdecd26a35943866130f9b06a0bf512e552ad345dcfd66074c1a76a0d7ea2` |
| 343 | `plans/review-work-p5-c16-l1-40-facts-ba-s26.md` → `plans/archive/review-work-p5-c16-l1-40-facts-ba-s26.md` | `review` | yes | — | 15 | `b1967a484cf05bf8136c475619c54cb547e82c8a3f337a2837efd5ae781b8b34` |
| 344 | `plans/review-work-p5-c16-l120-180-bf-s26.md` → `plans/archive/review-work-p5-c16-l120-180-bf-s26.md` | `review` | yes | — | 27 | `aa1e16ab56523b149be591ea66d9ed0e95c281ec5b19f694d016246d2d94c13c` |
| 345 | `plans/review-work-p5-c16-l140-200-bb-s26.md` → `plans/archive/review-work-p5-c16-l140-200-bb-s26.md` | `review` | yes | — | 17 | `d3cc7caae048a113ce136b4717b0698f9b19ae3c0f34fa6e4e45f9749d10c011` |
| 346 | `plans/review-work-p5-c16-l181-243-bl-s26.md` → `plans/archive/review-work-p5-c16-l181-243-bl-s26.md` | `review` | yes | — | 13 | `94770f250e88e443fd48e9f13d6803a5c9b3920051284b43dc60ec655c33c7ec` |
| 347 | `plans/review-work-p5-c16-l200-244-az-s26.md` → `plans/archive/review-work-p5-c16-l200-244-az-s26.md` | `review` | yes | — | 15 | `337e24104a17dbb9748fad4be70e38607578647a2f488668023db3f9e3feb48a` |
| 348 | `plans/review-work-p5-c16-l40-80-bc-s26.md` → `plans/archive/review-work-p5-c16-l40-80-bc-s26.md` | `review` | yes | — | 27 | `c5f07703ac559b6a7991fbf9a4a30fd5d9316237e575fb9796002739e1d2d298` |
| 349 | `plans/review-work-p5-c16-l80-120-bd-s26.md` → `plans/archive/review-work-p5-c16-l80-120-bd-s26.md` | `review` | yes | — | 15 | `67fbb922f71a7aca0165dd456a96066482c4489890bdd4d367d04b05ead7b58e` |
| 350 | `plans/review-work-p5-c16-latest-check-s26.md` → `plans/archive/review-work-p5-c16-latest-check-s26.md` | `review` | yes | — | 24 | `44497d8e64edd5253fb20697c9c2eaf6ff86f3dba2083447c8e2889aee961e72` |
| 351 | `plans/review-work-p5-c16-latest-facts-s26.md` → `plans/archive/review-work-p5-c16-latest-facts-s26.md` | `review` | yes | — | 18 | `7e97f358719ce96fa8292b3a38aee83bf6f0975ed139f9df7fb3a8475956b80c` |
| 352 | `plans/review-work-p5-c16-latest-state-s26.md` → `plans/archive/review-work-p5-c16-latest-state-s26.md` | `review` | yes | — | 30 | `c0aa575c2de9bfcddf48d4126eed9df7facfba1650726b3007ce679f5223002f` |
| 353 | `plans/review-work-p5-c16-manual-sync-fix-verify-s24.md` → `plans/archive/review-work-p5-c16-manual-sync-fix-verify-s24.md` | `review` | yes | — | 12 | `68085c64b01ef9118f88f348c236f3681d5cc206d3cc2d76d11917ed9740594f` |
| 354 | `plans/review-work-p5-c16-manual-sync-s24.md` → `plans/archive/review-work-p5-c16-manual-sync-s24.md` | `review` | yes | — | 13 | `f2dd67dd985abcc86c2b8cc3dc53e2dc7b503311b9949dc30e87825d8d68d72f` |
| 355 | `plans/review-work-p5-c16-mid-lines-ax-s26.md` → `plans/archive/review-work-p5-c16-mid-lines-ax-s26.md` | `review` | yes | — | 18 | `d558003123b77a614850de9079468e11a78f3161bdfaec79c687549610f019d3` |
| 356 | `plans/review-work-p5-c16-native-surface-list-fix-s27.md` → `plans/archive/review-work-p5-c16-native-surface-list-fix-s27.md` | `review` | yes | — | 11 | `b8cb42dbd0150f2e35383b5d23f98fdc407e58494c022859b316ea471fd956cb` |
| 357 | `plans/review-work-p5-c16-native-surface-list-fix2-s27.md` → `plans/archive/review-work-p5-c16-native-surface-list-fix2-s27.md` | `review` | yes | — | 13 | `eb6a52b6124631709ba53e8c423d76549c6656b0a52c8111abc1ce437bfc9567` |
| 358 | `plans/review-work-p5-c16-native-surface-list-s27.md` → `plans/archive/review-work-p5-c16-native-surface-list-s27.md` | `review` | yes | — | 31 | `773e313ca4d0d9fa8eb953568bab9572f524bc1ad18d998e10e25f23123cbd18` |
| 359 | `plans/review-work-p5-c16-orig-check-s26.md` → `plans/archive/review-work-p5-c16-orig-check-s26.md` | `review` | yes | — | 35 | `ed4caedcd7d5a1374751ff5100c824a43eab83376fcc5e01bc3f8d174640aaff` |
| 360 | `plans/review-work-p5-c16-orig-facts-s26.md` → `plans/archive/review-work-p5-c16-orig-facts-s26.md` | `review` | yes | — | 21 | `6d9a5ebb240a6508f3f29855259db7f676ce45083c9acbd3cfe44e3abe7beaaf` |
| 361 | `plans/review-work-p5-c16-orig-identity-s27.md` → `plans/archive/review-work-p5-c16-orig-identity-s27.md` | `review` | yes | — | 8 | `61bc3f30e05754a379316b89f2e3214cf2543ef9cd1bcd47d90e90940d6cca22` |
| 362 | `plans/review-work-p5-c16-preservation-check-fix-s25.md` → `plans/archive/review-work-p5-c16-preservation-check-fix-s25.md` | `review` | yes | — | 46 | `2adf4a3777ff959ec3607114212b1a7fb0722437cba84dfafe2ddc887cf1bef7` |
| 363 | `plans/review-work-p5-c16-preservation-check-s25.md` → `plans/archive/review-work-p5-c16-preservation-check-s25.md` | `review` | yes | — | 18 | `3b682a378178d7821951ef97e72f38310cb66200d7faa696d17db45dbeb3a10b` |
| 364 | `plans/review-work-p5-c16-snapshot-copies-t-s26.md` → `plans/archive/review-work-p5-c16-snapshot-copies-t-s26.md` | `review` | yes | — | 24 | `3ac52b8288f4e2b2ccfe7261e93128fe8dc7e3ea7a7dc6a2d1a83b0317422b32` |
| 365 | `plans/review-work-p5-c16-tail-exact-ay-s26.md` → `plans/archive/review-work-p5-c16-tail-exact-ay-s26.md` | `review` | yes | — | 18 | `4f822cff761045c97f149392ac3d7a78373f375b0a4628b3a8c6a72200f639d9` |
| 366 | `plans/review-work-p5-c16-tail-lines-am-s26.md` → `plans/archive/review-work-p5-c16-tail-lines-am-s26.md` | `review` | yes | — | 16 | `5c00240368a46bbf81de2ef708934274116c4ba27469b94984601a55e135bbfb` |
| 367 | `plans/review-work-p5-c16-truncation-context-s24.md` → `plans/archive/review-work-p5-c16-truncation-context-s24.md` | `review` | yes | — | 14 | `8a86b4b58690f699b4bd3875ab68893b0c6760b069e84b00264790bc53a31b69` |
| 368 | `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md` → `plans/archive/review-work-p5-c16-truncation-repair-plan-fix-s24.md` | `review` | yes | — | 15 | `8e152650e485dce82c2253985da7b51137a6edd1ad2f54709c515cc53a1e15a7` |
| 369 | `plans/review-work-p5-c16-truncation-status-note-s24.md` → `plans/archive/review-work-p5-c16-truncation-status-note-s24.md` | `review` | yes | — | 19 | `6402b13743d5153cb5a641629316449f92648eea00fc49823d0e99b3c79061d2` |
| 370 | `plans/review-work-p5-c16-unblock-options-s26.md` → `plans/archive/review-work-p5-c16-unblock-options-s26.md` | `review` | yes | — | 14 | `b208ef2583e3613ceaf13f6a1fb1932acbe7710fa4528e6577c093ec896b8deb` |
| 371 | `plans/review-work-p5-c16-user-brief-s24.md` → `plans/archive/review-work-p5-c16-user-brief-s24.md` | `review` | yes | — | 19 | `4b026fab60cf9b1f6677edc098ce8b4e452d65c80a395e3a70c8c06b9489bcd4` |
| 372 | `plans/review-work-p5-c16-user-brief-status-s25.md` → `plans/archive/review-work-p5-c16-user-brief-status-s25.md` | `review` | yes | — | 15 | `b2645c2c9f598a32bd28469b1d36fc13b2141e76e0b5b5bcf25eb19aa887c394` |
| 373 | `plans/review-work-p5-c16-user-brief-verify-s26.md` → `plans/archive/review-work-p5-c16-user-brief-verify-s26.md` | `review` | yes | — | 41 | `515ca71ca79dea97c4dfcc0d212344afd96140fca24dee5e0ee09bd81c12015e` |
| 374 | `plans/review-work-p5-c2-bytes-fix-s26.md` → `plans/archive/review-work-p5-c2-bytes-fix-s26.md` | `review` | yes | — | 18 | `a98bca4be3817c70fa8af52590b8c155cdc72c1b58b3f89df52850dc198f1687` |
| 375 | `plans/review-work-p5-c2-bytes-s26.md` → `plans/archive/review-work-p5-c2-bytes-s26.md` | `review` | yes | — | 12 | `eca33baf171a2d63b9b2ace2d52b2fc00d184bed3351b479e72f73917bc8c474` |
| 376 | `plans/review-work-p5-c2-c6-test-hashes-s26.md` → `plans/archive/review-work-p5-c2-c6-test-hashes-s26.md` | `review` | yes | — | 13 | `eedd0cd16bfd31039be29f2e596432549d166d72bee504b7b4e10f7e3cb04672` |
| 377 | `plans/review-work-p5-c2-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c2-criteria-exact-ad-s26.md` | `review` | yes | — | 15 | `ecbd36b7451b1cc158f8c12747ad5dc7eae824576bc44ba816b08ee158315808` |
| 378 | `plans/review-work-p5-c2-evidence-command-y-s26.md` → `plans/archive/review-work-p5-c2-evidence-command-y-s26.md` | `review` | yes | — | 36 | `d25be28b93cdb18b7b8af627b786d82310826180e81881bc878a920ed1d00957` |
| 379 | `plans/review-work-p5-c2-evidence-exit-lines-ao-s26.md` → `plans/archive/review-work-p5-c2-evidence-exit-lines-ao-s26.md` | `review` | yes | — | 20 | `47d75d42f45661dcfc20d78d9a19bef0c6ec3620f5793bb78e7893b16248cb80` |
| 380 | `plans/review-work-p5-c2-evidence-facts-ap-s26.md` → `plans/archive/review-work-p5-c2-evidence-facts-ap-s26.md` | `review` | yes | — | 11 | `b6f686e9581e151035519bb5cb36f0ce14b5b37e562dc3ecbc4cc143220ef847` |
| 381 | `plans/review-work-p5-c2-evidence-reverify-bh-s26.md` → `plans/archive/review-work-p5-c2-evidence-reverify-bh-s26.md` | `review` | yes | — | 13 | `7e0f1c25a633d947b5690cacfdce97fccc3b45f209526bc4a12dd03221a5145f` |
| 382 | `plans/review-work-p5-c2-evidence-verify-ax-s26.md` → `plans/archive/review-work-p5-c2-evidence-verify-ax-s26.md` | `review` | yes | — | 14 | `d93812ad1fc90cafe76a5a58c363749d3343dc870d42661b664e14c367411f43` |
| 383 | `plans/review-work-p5-c2-final-approval-s26.md` → `plans/archive/review-work-p5-c2-final-approval-s26.md` | `review` | yes | — | 19 | `c365d623aaa297e2ee15d023fd8f458c23a92bbc2c4ae2b7cf5ac1fa4f075cd0` |
| 384 | `plans/review-work-p5-c2-final-evidence-check-s26.md` → `plans/archive/review-work-p5-c2-final-evidence-check-s26.md` | `review` | yes | — | 18 | `19b9da6d801efa3c1a5544c0ce210801268045cb33ecb96f5d8ee2714b2554d0` |
| 385 | `plans/review-work-p5-c2-final-evidence-s26.md` → `plans/archive/review-work-p5-c2-final-evidence-s26.md` | `review` | yes | — | 14 | `dd68a0954b5729a6fe9c2731bb6e79292d411d35f230ecbdacad7eb1d3bfff26` |
| 386 | `plans/review-work-p5-c2-footer-j-s26.md` → `plans/archive/review-work-p5-c2-footer-j-s26.md` | `review` | yes | — | 27 | `2569450a38ad861ce6ac5b4663f332c16076d19ee49499e997197e6e4bcf4792` |
| 387 | `plans/review-work-p5-c2-hash-s26.md` → `plans/archive/review-work-p5-c2-hash-s26.md` | `review` | yes | — | 41 | `f66189acac330a7e74fac4f5d0667130f4ac436662c78acfc368605065498b49` |
| 388 | `plans/review-work-p5-c2-header-lines-q-s26.md` → `plans/archive/review-work-p5-c2-header-lines-q-s26.md` | `review` | yes | — | 19 | `d2bd1bfff3a740c4f5186028e9e384a0c20289d895082b0f1b9e26202f80edca` |
| 389 | `plans/review-work-p5-c2-inventory-s25.md` → `plans/archive/review-work-p5-c2-inventory-s25.md` | `review` | yes | — | 44 | `963bdbd151c05183fbe83eeb2e29c378bcf53569b0f6819ec022028fbe9e16f3` |
| 390 | `plans/review-work-p5-c2-inventory-verify-fix-s26.md` → `plans/archive/review-work-p5-c2-inventory-verify-fix-s26.md` | `review` | yes | — | 12 | `4703321d0cfd3cccf1a82607ae49fde84716d59146faa79e67a0be4668e7219e` |
| 391 | `plans/review-work-p5-c2-inventory-verify-s26.md` → `plans/archive/review-work-p5-c2-inventory-verify-s26.md` | `review` | yes | — | 13 | `60cb7c2825025ed65662a0dd76dc1c9106c53f90e20f448a2031ec4405703241` |
| 392 | `plans/review-work-p5-c2-l101-129-bf-s26.md` → `plans/archive/review-work-p5-c2-l101-129-bf-s26.md` | `review` | yes | — | 16 | `e7c3eb1007255a7198b2c47f0cc1829fd8a96f707fb9f3072c841f653c49e2ae` |
| 393 | `plans/review-work-p5-c2-l101-129-bn-s26.md` → `plans/archive/review-work-p5-c2-l101-129-bn-s26.md` | `review` | yes | — | 5 | `59a9093f1ad1ae4f97a1a05fc99c499ba3fdae2f75e3f5b760a6bad36f9c948d` |
| 394 | `plans/review-work-p5-c2-l101-148-bj-s26.md` → `plans/archive/review-work-p5-c2-l101-148-bj-s26.md` | `review` | yes | — | 31 | `9ea0e08f56ee14ccc54416c3425b3043b702f317ca0ba6f09d8f2419f55dbb46` |
| 395 | `plans/review-work-p5-c2-l21-60-bh-s26.md` → `plans/archive/review-work-p5-c2-l21-60-bh-s26.md` | `review` | yes | — | 14 | `84577f411202f67208c546f3b8e4dbb796fce7b9c3fc034be63ade75ae44d1b3` |
| 396 | `plans/review-work-p5-c2-l61-100-bd-s26.md` → `plans/archive/review-work-p5-c2-l61-100-bd-s26.md` | `review` | yes | — | 14 | `9952795a6d27e834c01e82a723308b9fffcddef8379eba71695c06b6619eca0c` |
| 397 | `plans/review-work-p5-c2-l61-100-bi-s26.md` → `plans/archive/review-work-p5-c2-l61-100-bi-s26.md` | `review` | yes | — | 5 | `767e98d0f3304fe7119e38b485fce2c2fb73b2702b04f5284dd451f8ee8653c8` |
| 398 | `plans/review-work-p5-c2-l61-100-bo-s26.md` → `plans/archive/review-work-p5-c2-l61-100-bo-s26.md` | `review` | yes | — | 32 | `16f1642e49897b8c665ebf02f0b74188392050ddc4f33cade72e2caa231547b2` |
| 399 | `plans/review-work-p5-c2-parity-facts-s26.md` → `plans/archive/review-work-p5-c2-parity-facts-s26.md` | `review` | yes | — | 62 | `fa65f9520e9e2a5dc00384338f05b60954f09dc11fd27a24aee3289c1b1a24df` |
| 400 | `plans/review-work-p5-c2-parity-test-count-c-s26.md` → `plans/archive/review-work-p5-c2-parity-test-count-c-s26.md` | `review` | yes | — | 33 | `d6f962b159d904eadebf56c870a3b8dc82ee934de80f2cb148ff913d3d5b0fe1` |
| 401 | `plans/review-work-p5-c2-review-status-fix-s26.md` → `plans/archive/review-work-p5-c2-review-status-fix-s26.md` | `review` | yes | — | 55 | `9e5e8e83b42d2f7231b471bb95b028e6df743e1825d465a2ad81f3ab02a8dd2f` |
| 402 | `plans/review-work-p5-c2-tail-exact-au-s26.md` → `plans/archive/review-work-p5-c2-tail-exact-au-s26.md` | `review` | yes | — | 16 | `8057963abecc87302164e8d9e0e7c2f06b6f9569b0475cccd5e628031808190d` |
| 403 | `plans/review-work-p5-c2-tail-lines-am-s26.md` → `plans/archive/review-work-p5-c2-tail-lines-am-s26.md` | `review` | yes | — | 15 | `882fa61dc84511864f8d9112fd72ee42c4cc714e293f618607b3686e55d41975` |
| 404 | `plans/review-work-p5-c2-test-sha-s26.md` → `plans/archive/review-work-p5-c2-test-sha-s26.md` | `review` | yes | — | 23 | `fda1f7da1579b51393525bb230700c9fc156bb6c2e7b9f0e3d988389e64d050e` |
| 405 | `plans/review-work-p5-c2-unpinned-s26.md` → `plans/archive/review-work-p5-c2-unpinned-s26.md` | `review` | yes | — | 50 | `cb160959d33aba48e4c4e228ce9de9434ace48eccc8b561da5e7428c6fe5cafc` |
| 406 | `plans/review-work-p5-c3-approval-status-check-s26.md` → `plans/archive/review-work-p5-c3-approval-status-check-s26.md` | `review` | yes | — | 46 | `704eb8a39ec9a57e85b695ccb446239a206e8fd21d5ec263ed9808042db857af` |
| 407 | `plans/review-work-p5-c3-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c3-criteria-exact-aa-s26.md` | `review` | yes | — | 15 | `1caa78895d0712b1b11f1bf7373217b2c6493e6cb97149ab86dd8547e78fb72c` |
| 408 | `plans/review-work-p5-c3-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c3-criteria-exact-ab-s26.md` | `review` | yes | — | 15 | `6b795e6bd1067358c7e231d1e21d32df28741fd258655ff56deb459066890a83` |
| 409 | `plans/review-work-p5-c3-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c3-criteria-exact-ad-s26.md` | `review` | yes | — | 30 | `5ec780c2a01de7639651b00dccf50d2d2abf55fe69cf306b4eced32567f1bb16` |
| 410 | `plans/review-work-p5-c3-criteria-exact-ae-s26.md` → `plans/archive/review-work-p5-c3-criteria-exact-ae-s26.md` | `review` | yes | — | 19 | `a7bd674afb2400db4655fc42c4417e23ef5a6fdb50a8653f498de990209108e3` |
| 411 | `plans/review-work-p5-c3-distinct-variants-v-s26.md` → `plans/archive/review-work-p5-c3-distinct-variants-v-s26.md` | `review` | yes | — | 12 | `e5cfdb3828f461427de1348391ed409934fa921f2465b9ab7632c2165ae0eaf5` |
| 412 | `plans/review-work-p5-c3-evidence-command-lines-av-s26.md` → `plans/archive/review-work-p5-c3-evidence-command-lines-av-s26.md` | `review` | yes | — | 37 | `33ff6457702131267e37de20f1629bc45c420a605a9a92e8da5af6e0cd81e907` |
| 413 | `plans/review-work-p5-c3-evidence-copies-u-s26.md` → `plans/archive/review-work-p5-c3-evidence-copies-u-s26.md` | `review` | yes | — | 31 | `301f883b30f5c21f7f8f994c93a0c8053c0884f9d9b25baab161bedc99a11a23` |
| 414 | `plans/review-work-p5-c3-evidence-facts-ar-s26.md` → `plans/archive/review-work-p5-c3-evidence-facts-ar-s26.md` | `review` | yes | — | 18 | `d617f104c1b27eb1c514d39c14e625abe639477f92aefbe464d204c313fd495f` |
| 415 | `plans/review-work-p5-c3-evidence-header-b-s26.md` → `plans/archive/review-work-p5-c3-evidence-header-b-s26.md` | `review` | yes | — | 44 | `406511585db5a6e0cdb82621a5101a434cfe1db5f2debeb857b27e31a47e1b84` |
| 416 | `plans/review-work-p5-c3-final-approval-s26.md` → `plans/archive/review-work-p5-c3-final-approval-s26.md` | `review` | yes | — | 46 | `36f39ad806619729d88a037dd1f692e3fc5c5239f9127f478f84003097da2150` |
| 417 | `plans/review-work-p5-c3-final-exit-lines-ax-s26.md` → `plans/archive/review-work-p5-c3-final-exit-lines-ax-s26.md` | `review` | yes | — | 22 | `d916a01b69d860ebf35c57c3358ee71369b7bb572a351b1d3d898672a586f9b6` |
| 418 | `plans/review-work-p5-c3-hash-fix-s26.md` → `plans/archive/review-work-p5-c3-hash-fix-s26.md` | `review` | yes | — | 23 | `efbf8d871dc3f271af3d33da0e7ff4ce2cf6cee52f9f0868daf56620d932bacb` |
| 419 | `plans/review-work-p5-c3-header-lines-q-s26.md` → `plans/archive/review-work-p5-c3-header-lines-q-s26.md` | `review` | yes | — | 15 | `2a6f77917aa9987bf4ef05005282f15bba470cf666c9616766a8e57d1bfc5b84` |
| 420 | `plans/review-work-p5-c3-l1-10-bh-s26.md` → `plans/archive/review-work-p5-c3-l1-10-bh-s26.md` | `review` | yes | — | 11 | `3c3e877a674913a4dc3039f278978a0047b097dcbf7c9ba20837beb0de39c39d` |
| 421 | `plans/review-work-p5-c3-l1-14-facts-ba-s26.md` → `plans/archive/review-work-p5-c3-l1-14-facts-ba-s26.md` | `review` | yes | — | 11 | `9fcc2ad25ab4e73c69ea86a614d16fec3071105722779bc2ab6cb62c338554be` |
| 422 | `plans/review-work-p5-c3-l1-20-bk-s26.md` → `plans/archive/review-work-p5-c3-l1-20-bk-s26.md` | `review` | yes | — | 18 | `55fc578ee779544667075d60508fdaa7f683fc3409c9fb7cdc08519fd8868d4d` |
| 423 | `plans/review-work-p5-c3-l21-29-bf-s26.md` → `plans/archive/review-work-p5-c3-l21-29-bf-s26.md` | `review` | yes | — | 16 | `b29eed655d779973fc77438e7e9ef870502d3d3a05eb45acb551fc578c4ee4fd` |
| 424 | `plans/review-work-p5-c3-l30-54-bb-s26.md` → `plans/archive/review-work-p5-c3-l30-54-bb-s26.md` | `review` | yes | — | 17 | `a5866bb5a65deac7d5958fb236435fef1aa7893ec52b81d19bc67d26aa5a6875` |
| 425 | `plans/review-work-p5-c3-l30-54-bi-s26.md` → `plans/archive/review-work-p5-c3-l30-54-bi-s26.md` | `review` | yes | — | 13 | `f9ff5f81470e1bb366c86bcf36681afc91f172c7ba8e0fd0ced413667c3083d0` |
| 426 | `plans/review-work-p5-c3-l30-54-bl-s26.md` → `plans/archive/review-work-p5-c3-l30-54-bl-s26.md` | `review` | yes | — | 13 | `35913d9e5faaa980243427849a76dfd5cf8f76d8e0d0b1d1e43e1a514da4dced` |
| 427 | `plans/review-work-p5-c3-mid-exit-az-s26.md` → `plans/archive/review-work-p5-c3-mid-exit-az-s26.md` | `review` | yes | — | 48 | `95c43b39dba6df2c6a0026cb7c6229e753dfe9998070590690a6bb2310466fdc` |
| 428 | `plans/review-work-p5-c3-native-facts-s26.md` → `plans/archive/review-work-p5-c3-native-facts-s26.md` | `review` | yes | — | 17 | `3b7602a6136911464e8c2c2e6651b139b3c085f174d742e08dc0437d379ebfbe` |
| 429 | `plans/review-work-p5-c3-native-shim-d-s26.md` → `plans/archive/review-work-p5-c3-native-shim-d-s26.md` | `review` | yes | — | 28 | `bfb04009d667d71f6a5e800df99cbae9b98cd4ec724768e7c53cdf02dae3aaa2` |
| 430 | `plans/review-work-p5-c3-native-tests-c-s26.md` → `plans/archive/review-work-p5-c3-native-tests-c-s26.md` | `review` | yes | — | 15 | `ac67f66a4804947f198c48ab783dc3339601ae60e4458931d68db097641e06ed` |
| 431 | `plans/review-work-p5-c3-parity-test-s26.md` → `plans/archive/review-work-p5-c3-parity-test-s26.md` | `review` | yes | — | 30 | `38eded95e6f99023d4ee8a661f40b7987168bb4d6da4f8340510bae763afa97d` |
| 432 | `plans/review-work-p5-c3-snapshot-copies-s-s26.md` → `plans/archive/review-work-p5-c3-snapshot-copies-s-s26.md` | `review` | yes | — | 12 | `7c3dbe89bc697e958718e4e67d2c99c3ec49b3a88dee267d595bf735981f1dfb` |
| 433 | `plans/review-work-p5-c3-snapshot-pairing-s26.md` → `plans/archive/review-work-p5-c3-snapshot-pairing-s26.md` | `review` | yes | — | 12 | `a60cea37fa45ff21b432ceb72ceaf335d13d4592731565275b2a7289f0eb3211` |
| 434 | `plans/review-work-p5-c3-tail-lines-ai-s26.md` → `plans/archive/review-work-p5-c3-tail-lines-ai-s26.md` | `review` | yes | — | 15 | `f76ea897f4874766f9df761ec1958d67a97c6e8d766799bddb8e8d89e460dda2` |
| 435 | `plans/review-work-p5-c3-test-count-fix-s26.md` → `plans/archive/review-work-p5-c3-test-count-fix-s26.md` | `review` | yes | — | 23 | `279bc73b0977a7a91659b2f675fe738453ba34f68f5ea4a13aa5285bcabda887` |
| 436 | `plans/review-work-p5-c3-test-lines-s26.md` → `plans/archive/review-work-p5-c3-test-lines-s26.md` | `review` | yes | — | 18 | `85725e1bf956eb5dd1f3a9ac169e0fb53399fed83033779639b37ef78604d83c` |
| 437 | `plans/review-work-p5-c4-audit-check-s26.md` → `plans/archive/review-work-p5-c4-audit-check-s26.md` | `review` | yes | — | 35 | `474648ba63dac173d5b25f1e9fbb01501ec84612776baeee9c2af32eaee49dd7` |
| 438 | `plans/review-work-p5-c4-evidence-command-lines-av-s26.md` → `plans/archive/review-work-p5-c4-evidence-command-lines-av-s26.md` | `review` | yes | — | 17 | `b1b067773200b28cfd0df1f6935e2bb4d690d801e115e31f5f0376ae9a7321a5` |
| 439 | `plans/review-work-p5-c4-evidence-facts-ar-s26.md` → `plans/archive/review-work-p5-c4-evidence-facts-ar-s26.md` | `review` | yes | — | 18 | `a3b0390b5295699bd02c1327a3afd2afedf6cf90d2e5a02706fe3d5f14b9ddfd` |
| 440 | `plans/review-work-p5-c4-evidence-facts-s26.md` → `plans/archive/review-work-p5-c4-evidence-facts-s26.md` | `review` | yes | — | 15 | `8db2de98e5970016a640aa4edc1c199d142ef52651f3482c613f97a5461be594` |
| 441 | `plans/review-work-p5-c4-evidence-header-s26.md` → `plans/archive/review-work-p5-c4-evidence-header-s26.md` | `review` | yes | — | 61 | `5fc0ce4e8db589917433ce967e644ade4861456557a15fd642c6b5b808e9bc50` |
| 442 | `plans/review-work-p5-c4-evidence-lines-f-s26.md` → `plans/archive/review-work-p5-c4-evidence-lines-f-s26.md` | `review` | yes | — | 15 | `8e018f85b960e032054b13001cf28c1d088923c4b194dc01613f8336e297f4d4` |
| 443 | `plans/review-work-p5-c4-evidence-mid-lines-ax-s26.md` → `plans/archive/review-work-p5-c4-evidence-mid-lines-ax-s26.md` | `review` | yes | — | 40 | `8734a529efcbdcaf6b7b506e74e1e052a6c5baae319f32f77ce860a9c3d3dbec` |
| 444 | `plans/review-work-p5-c4-evidence-tail-exact-ao-s26.md` → `plans/archive/review-work-p5-c4-evidence-tail-exact-ao-s26.md` | `review` | yes | — | 15 | `a765a04aad653211b69916cde36d1eddca6354fb8c92df6b85df8edca97ed33f` |
| 445 | `plans/review-work-p5-c4-footer-identity-w-s26.md` → `plans/archive/review-work-p5-c4-footer-identity-w-s26.md` | `review` | yes | — | 15 | `ae98d2cbb72bcf9c3c16bcee09a4440702078cc44bce4ab6571026de4d1aee96` |
| 446 | `plans/review-work-p5-c4-footer-j-s26.md` → `plans/archive/review-work-p5-c4-footer-j-s26.md` | `review` | yes | — | 12 | `8556b1c973d3d61ec7af0f04165f9ff8ea41833b8c3980bbeb4a2f2e790d0263` |
| 447 | `plans/review-work-p5-c4-header-compliance-s26.md` → `plans/archive/review-work-p5-c4-header-compliance-s26.md` | `review` | yes | — | 44 | `17481f6d4dcb4c11d92debf1bbb08ebaf071c3354b52d12fb777ded04f02bad6` |
| 448 | `plans/review-work-p5-c4-header-lines-fix-s26.md` → `plans/archive/review-work-p5-c4-header-lines-fix-s26.md` | `review` | yes | — | 21 | `4c0b3c938ba29e7f53470490e110666f7d5b230f9a59ccfa72f36290ffca5119` |
| 449 | `plans/review-work-p5-c4-header-lines-s26.md` → `plans/archive/review-work-p5-c4-header-lines-s26.md` | `review` | yes | — | 15 | `445886f77128381e423041d69447536e143a473b33bdf634d4c27c31a2d46883` |
| 450 | `plans/review-work-p5-c4-header-missing-s26.md` → `plans/archive/review-work-p5-c4-header-missing-s26.md` | `review` | yes | — | 12 | `89a7ee5fbe648041f03ea752dcea501158b8b3666f2d11ce1803e354b445139c` |
| 451 | `plans/review-work-p5-c4-header-verify-s26.md` → `plans/archive/review-work-p5-c4-header-verify-s26.md` | `review` | yes | — | 25 | `e20cf7ab5d3b3c28bd9586c24d0e5ea99b65622f97414522374d0a23616d1e31` |
| 452 | `plans/review-work-p5-c4-hex-e-s26.md` → `plans/archive/review-work-p5-c4-hex-e-s26.md` | `review` | yes | — | 20 | `1448c6a7859b601b7858d50b8f7444f30c1a6e458e45dbfffc3e07b77a67962d` |
| 453 | `plans/review-work-p5-c4-l1-10-bh-s26.md` → `plans/archive/review-work-p5-c4-l1-10-bh-s26.md` | `review` | yes | — | 16 | `ca8f2bc48a2f4d35ffb21b13512fde6fc3384305236d3f53c468a12aced08531` |
| 454 | `plans/review-work-p5-c4-l1-10-bl-s26.md` → `plans/archive/review-work-p5-c4-l1-10-bl-s26.md` | `review` | yes | — | 13 | `fa61bcb5216ab74a5bdbe0ae382deb0a0dd3155b2011941ab2306c6e55d2a78c` |
| 455 | `plans/review-work-p5-c4-l1-14-bc-s26.md` → `plans/archive/review-work-p5-c4-l1-14-bc-s26.md` | `review` | yes | — | 39 | `5da05e85878ce321a7db05b24087fa6c5eeeb0ef4040a939cf36fca784139c63` |
| 456 | `plans/review-work-p5-c4-l15-24-bi-s26.md` → `plans/archive/review-work-p5-c4-l15-24-bi-s26.md` | `review` | yes | — | 25 | `992518388d30eb29ae95098e9d634b0bcaf0fde8cf5ec1346c682621c53b0417` |
| 457 | `plans/review-work-p5-c4-l15-24-bm-s26.md` → `plans/archive/review-work-p5-c4-l15-24-bm-s26.md` | `review` | yes | — | 15 | `a1193fe25ebd5ee190be75e8ec3fbcabf77911aa879ebaf94369e48386da0d1c` |
| 458 | `plans/review-work-p5-c4-l15-24-bo-s26.md` → `plans/archive/review-work-p5-c4-l15-24-bo-s26.md` | `review` | yes | — | 15 | `66bb3bc76343011abb518d430ab05d8a543b792d6d90d43f243515a91d9ec447` |
| 459 | `plans/review-work-p5-c4-l25-34-bp-s26.md` → `plans/archive/review-work-p5-c4-l25-34-bp-s26.md` | `review` | yes | — | 13 | `f1cc3210604bc954a4084322d9eb7d1b996e1f89768a229633fa33a69acc824b` |
| 460 | `plans/review-work-p5-c4-l25-34-facts-az-s26.md` → `plans/archive/review-work-p5-c4-l25-34-facts-az-s26.md` | `review` | yes | — | 17 | `eba7b7dcb566bdf0d07ad1e624fdca2e7616429bd9ed162fd5ef429c1deb05d8` |
| 461 | `plans/review-work-p5-c4-manifest-diff-ad-s26.md` → `plans/archive/review-work-p5-c4-manifest-diff-ad-s26.md` | `review` | yes | — | 12 | `3d3ce666004befb5bcc8cf27380f76bea952422c36a048d3d46291948e111c77` |
| 462 | `plans/review-work-p5-c4-recheck-fix-s25.md` → `plans/archive/review-work-p5-c4-recheck-fix-s25.md` | `review` | yes | — | 16 | `1031e24f1f0f84feca6ce8569cf6174c494d32534e21211b26c1cde0d954f41c` |
| 463 | `plans/review-work-p5-c4-recheck-s25.md` → `plans/archive/review-work-p5-c4-recheck-s25.md` | `review` | yes | — | 14 | `d1b6d29c3f2f4d1755fe5f400d4802376d8a3da0bb08d578a6afc141781df1fe` |
| 464 | `plans/review-work-p5-c4-tail-5-be-s26.md` → `plans/archive/review-work-p5-c4-tail-5-be-s26.md` | `review` | yes | — | 17 | `56fd784888576c4ffebc05c54bcde91cab435649ef0f71e72fdc0256ca2fc8f1` |
| 465 | `plans/review-work-p5-c4-tail-lines-ai-s26.md` → `plans/archive/review-work-p5-c4-tail-lines-ai-s26.md` | `review` | yes | — | 11 | `0de2d9c809e665daab6aaffad0759a7e610a7757034f52a2e463b85763e81b78` |
| 466 | `plans/review-work-p5-c4-verify-fix-ah-s26.md` → `plans/archive/review-work-p5-c4-verify-fix-ah-s26.md` | `review` | yes | — | 18 | `f9d46202c08325209c20ff8d675232a6ad5e2233187a72e9a4d56aa2f6c49884` |
| 467 | `plans/review-work-p5-c4567-recheck-fix-s26.md` → `plans/archive/review-work-p5-c4567-recheck-fix-s26.md` | `review` | yes | — | 25 | `6b0bdf46b39420a3a1f22bbbb14b659a8d3992b72f6385743ca2fdc01651e3c3` |
| 468 | `plans/review-work-p5-c4567-recheck-s26.md` → `plans/archive/review-work-p5-c4567-recheck-s26.md` | `review` | yes | — | 14 | `8a8ce683f8a6fc37547c71b3b249a4c74864962c07996d9360f5ff68a79a8f1a` |
| 469 | `plans/review-work-p5-c5-approval-status-s26.md` → `plans/archive/review-work-p5-c5-approval-status-s26.md` | `review` | yes | — | 36 | `5f206ddf078cdc42b60186228bc28fafd36e2985c163f63984c1e6c7679e650c` |
| 470 | `plans/review-work-p5-c5-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c5-criteria-exact-aa-s26.md` | `review` | yes | — | 28 | `b1f69ff10452313d6084d15df9ee0255ee33ea587a0fe7b86506f6212a64f233` |
| 471 | `plans/review-work-p5-c5-criteria-exact-ac-s26.md` → `plans/archive/review-work-p5-c5-criteria-exact-ac-s26.md` | `review` | yes | — | 15 | `05c49e6902afc24b36e95eb73f610201552a3bf3bbf0f4f4d97feadeaa09671e` |
| 472 | `plans/review-work-p5-c5-criteria-exact-ae-s26.md` → `plans/archive/review-work-p5-c5-criteria-exact-ae-s26.md` | `review` | yes | — | 15 | `03518dc4a5757b663e7239ab969c27cc8f7208de241d01662e7643bdb6c5497b` |
| 473 | `plans/review-work-p5-c5-evidence-command-lines-aw-s26.md` → `plans/archive/review-work-p5-c5-evidence-command-lines-aw-s26.md` | `review` | yes | — | 15 | `ab2c67d5aebddf52ef8bb59941fd71481d5ca739805721b7a9be346759bdfee0` |
| 474 | `plans/review-work-p5-c5-evidence-facts-s26.md` → `plans/archive/review-work-p5-c5-evidence-facts-s26.md` | `review` | yes | — | 19 | `def4e7377a21bdbf5232a7e63fee4cbb7a5564f041685015fec93f09cde35f73` |
| 475 | `plans/review-work-p5-c5-evidence-lines-f-s26.md` → `plans/archive/review-work-p5-c5-evidence-lines-f-s26.md` | `review` | yes | — | 17 | `143f788c1f6e2116b1ef15669d5054dfb4586004205dc32b8e70123640e9ae21` |
| 476 | `plans/review-work-p5-c5-exit-check-fix-s26.md` → `plans/archive/review-work-p5-c5-exit-check-fix-s26.md` | `review` | yes | — | 17 | `c55d814b78b9b2cdb5f7d525f2bbc09c73b464182a8f12065de3a769d688c70e` |
| 477 | `plans/review-work-p5-c5-l1-19-facts-ba-s26.md` → `plans/archive/review-work-p5-c5-l1-19-facts-ba-s26.md` | `review` | yes | — | 17 | `ea251ac110509e763e81387f6450c7706850fa31172ed95acaa2b04796d48177` |
| 478 | `plans/review-work-p5-c5-l1-9-bb-s26.md` → `plans/archive/review-work-p5-c5-l1-9-bb-s26.md` | `review` | yes | — | 17 | `294cc5660efe3a1047c79a7cfb232fcce6d5dadb84025e2ed2abde0c19561714` |
| 479 | `plans/review-work-p5-c5-l1-9-bh-s26.md` → `plans/archive/review-work-p5-c5-l1-9-bh-s26.md` | `review` | yes | — | 21 | `1ec7d0a72e070ea8e448dce3dce2835ca2dee9cf8a00156db45d6e42e281cd77` |
| 480 | `plans/review-work-p5-c5-l1-9-bn-s26.md` → `plans/archive/review-work-p5-c5-l1-9-bn-s26.md` | `review` | yes | — | 16 | `33e1b66c25cd956738a69b895eac4f16e54f55eadf9e863b281ed84eef56d512` |
| 481 | `plans/review-work-p5-c5-l10-19-bg-s26.md` → `plans/archive/review-work-p5-c5-l10-19-bg-s26.md` | `review` | yes | — | 19 | `83e2835765011dc2d6a7f79108301950ee78905f1eed2919554625d562093c45` |
| 482 | `plans/review-work-p5-c5-l10-19-bl-s26.md` → `plans/archive/review-work-p5-c5-l10-19-bl-s26.md` | `review` | yes | — | 19 | `a47948b7affb9ecde0249a8114b062da9283fba7b89524b9ee54476908669859` |
| 483 | `plans/review-work-p5-c5-l10-19-bm-s26.md` → `plans/archive/review-work-p5-c5-l10-19-bm-s26.md` | `review` | yes | — | 24 | `42e2d2cb5602c74b92832f710f25573194a594e8a76300c7cda8eecb422ec884` |
| 484 | `plans/review-work-p5-c5-l19-bd-s26.md` → `plans/archive/review-work-p5-c5-l19-bd-s26.md` | `review` | yes | — | 16 | `f8ae87ba895183e1236c0993c88d5f412236665dd8a1d7fb04eeb03cbd02c662` |
| 485 | `plans/review-work-p5-c5-latest-facts-check-s26.md` → `plans/archive/review-work-p5-c5-latest-facts-check-s26.md` | `review` | yes | — | 17 | `150093c1d5787ad68bb77358cd9cd6ed7c486e08515badc81291e271fb5ca6c8` |
| 486 | `plans/review-work-p5-c5-latest-facts-s26.md` → `plans/archive/review-work-p5-c5-latest-facts-s26.md` | `review` | yes | — | 16 | `2ac71818258015279690911484d7f04b645491ce0322f7aa66311b96beb3e4ae` |
| 487 | `plans/review-work-p5-c5-tail-lines-ai-s26.md` → `plans/archive/review-work-p5-c5-tail-lines-ai-s26.md` | `review` | yes | — | 27 | `6b2f6bc8db05a7a491517bb9c91366c99a841d543947521bc0a256aa90eaf428` |
| 488 | `plans/review-work-p5-c5-test-count-s26.md` → `plans/archive/review-work-p5-c5-test-count-s26.md` | `review` | yes | — | 15 | `ff49877cf8c37accc28829a49284bf28f01dfdc80a5ae11f153db08dabbc5cbd` |
| 489 | `plans/review-work-p5-c6-approval-status-check-s26.md` → `plans/archive/review-work-p5-c6-approval-status-check-s26.md` | `review` | yes | — | 18 | `a58d03f0845d1fafef663669a9bbf5b91929ec73dcdab214cb52bd5a4e779dc1` |
| 490 | `plans/review-work-p5-c6-approval-status-fix-s26.md` → `plans/archive/review-work-p5-c6-approval-status-fix-s26.md` | `review` | yes | — | 21 | `d940c4d81fda7ecd319d616feafa7491b76b445ec3c89293b94cd7ecea2c2a3d` |
| 491 | `plans/review-work-p5-c6-approval-status-s26.md` → `plans/archive/review-work-p5-c6-approval-status-s26.md` | `review` | yes | — | 15 | `5b93110d7ab021edc17fbf3a95f78510f83d155881ad8b8d27b40c18d6540cb5` |
| 492 | `plans/review-work-p5-c6-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c6-criteria-exact-aa-s26.md` | `review` | yes | — | 29 | `c591306977d55b447e5cc8f09d2862898afd4c6e5892ba7f84eb4861fa910ef6` |
| 493 | `plans/review-work-p5-c6-criteria-exact-ad-s26.md` → `plans/archive/review-work-p5-c6-criteria-exact-ad-s26.md` | `review` | yes | — | 16 | `b74da891cd4ad096e8d77cdc184ebda1efd0dc3c77c744fdb1f16614d47f43b6` |
| 494 | `plans/review-work-p5-c6-evidence-exist-check-s26.md` → `plans/archive/review-work-p5-c6-evidence-exist-check-s26.md` | `review` | yes | — | 12 | `14441ef1b44ea797897ba9f38bcca1c5f2c22e2f4e07828af17220c64ee78483` |
| 495 | `plans/review-work-p5-c6-evidence-exist-s26.md` → `plans/archive/review-work-p5-c6-evidence-exist-s26.md` | `review` | yes | — | 35 | `976af103f07df929ef3c99e1345660c785cef889fe02e1a39a1e9f00e752f367` |
| 496 | `plans/review-work-p5-c6-evidence-exit-lines-ao-s26.md` → `plans/archive/review-work-p5-c6-evidence-exit-lines-ao-s26.md` | `review` | yes | — | 14 | `70ae5201430cc03afe65f7c8a91c5c2f335ea3a5347056b6918ff90941e2f751` |
| 497 | `plans/review-work-p5-c6-evidence-lines-f-s26.md` → `plans/archive/review-work-p5-c6-evidence-lines-f-s26.md` | `review` | yes | — | 19 | `ae29f222b8dbc4c3e692eb578df7f9374d5214c9d77787131c01dc9259ba2da8` |
| 498 | `plans/review-work-p5-c6-evidence-tail-r-s26.md` → `plans/archive/review-work-p5-c6-evidence-tail-r-s26.md` | `review` | yes | — | 15 | `a835e224f4dddf5ea51e58a0342ee51d0cc98dce4429439ace309ad8c7b8670e` |
| 499 | `plans/review-work-p5-c6-files-s26.md` → `plans/archive/review-work-p5-c6-files-s26.md` | `review` | yes | — | 20 | `841736f7cce8c4cbe21d3f165c42d7ae950467a039e5bdca93962eb8e630ab6f` |
| 500 | `plans/review-work-p5-c6-footer-j-s26.md` → `plans/archive/review-work-p5-c6-footer-j-s26.md` | `review` | yes | — | 19 | `bf32d4073f3ad3ff5a44619449867b1b810139a95b49d6cc6d15c2030feb1fce` |
| 501 | `plans/review-work-p5-c6-header-check-an-s26.md` → `plans/archive/review-work-p5-c6-header-check-an-s26.md` | `review` | yes | — | 11 | `7c2bafef11579d9683ca8c08934b0b76782a1532df90519569194eb025cb973c` |
| 502 | `plans/review-work-p5-c6-header-identity-w-s26.md` → `plans/archive/review-work-p5-c6-header-identity-w-s26.md` | `review` | yes | — | 25 | `95c552ea966fe6c97f0d5aeb3850c273132d03c194391dee575aa29311f060b8` |
| 503 | `plans/review-work-p5-c6-l1-24-bk-s26.md` → `plans/archive/review-work-p5-c6-l1-24-bk-s26.md` | `review` | yes | — | 25 | `c45d39f0c631403a87f5c3cf985ce8d32cefedd659d5486f4277c3a4b7497416` |
| 504 | `plans/review-work-p5-c6-l1-24-facts-ba-s26.md` → `plans/archive/review-work-p5-c6-l1-24-facts-ba-s26.md` | `review` | yes | — | 27 | `d1da809d6f5d36d5f216f83aba116d48d6841672142de7024403e1fc5d29e953` |
| 505 | `plans/review-work-p5-c6-l1-9-be-s26.md` → `plans/archive/review-work-p5-c6-l1-9-be-s26.md` | `review` | yes | — | 13 | `a9923cc08105171378c7a5c41ccc6ef083fdd8b9fb44ecb3b27e6d44fdb96cdb` |
| 506 | `plans/review-work-p5-c6-l1-9-bn-s26.md` → `plans/archive/review-work-p5-c6-l1-9-bn-s26.md` | `review` | yes | — | 19 | `8dcb318c36950d15c5f34e3fa4ad15a3be31aaaf4259cb703cd7ccccd58d497a` |
| 507 | `plans/review-work-p5-c6-l10-24-bi-s26.md` → `plans/archive/review-work-p5-c6-l10-24-bi-s26.md` | `review` | yes | — | 18 | `1d64ba3d1c5d2cf49c33c23ac62d2585c333ddb0714f9e1ae2375daaa359f3c9` |
| 508 | `plans/review-work-p5-c6-l10-24-bm-s26.md` → `plans/archive/review-work-p5-c6-l10-24-bm-s26.md` | `review` | yes | — | 19 | `98a0596d83f3960f918766913412f04a472dffbfcf03c9ad9d809a4a7d081bc9` |
| 509 | `plans/review-work-p5-c6-l14-24-bh-s26.md` → `plans/archive/review-work-p5-c6-l14-24-bh-s26.md` | `review` | yes | — | 49 | `c71ef815d75e3f3216e392d3208febb0b5d9790e5945f2c81c8bb66c06bc619c` |
| 510 | `plans/review-work-p5-c6-loader-content-s26.md` → `plans/archive/review-work-p5-c6-loader-content-s26.md` | `review` | yes | — | 17 | `2bba517ab82a13980febfbc961a51b39d32460599459694788cf44247f7094af` |
| 511 | `plans/review-work-p5-c6-loader-header-s26.md` → `plans/archive/review-work-p5-c6-loader-header-s26.md` | `review` | yes | — | 19 | `81991c740ba7809844ba110566493d646c46de6e11f84e0c52da86c686476f31` |
| 512 | `plans/review-work-p5-c6-loader-parity-s25.md` → `plans/archive/review-work-p5-c6-loader-parity-s25.md` | `review` | yes | — | 35 | `21d21391cbe96eab65bc346960b95394f9808104b337e4ae6d9e6eb603c6b2e5` |
| 513 | `plans/review-work-p5-c6-loader-tests-c-s26.md` → `plans/archive/review-work-p5-c6-loader-tests-c-s26.md` | `review` | yes | — | 15 | `1626a3799b12f44777debacf2207185b9672b56a0ebe119382268e444e2bb1b9` |
| 514 | `plans/review-work-p5-c6-manifest-diff-ab-s26.md` → `plans/archive/review-work-p5-c6-manifest-diff-ab-s26.md` | `review` | yes | — | 12 | `ad88c1642385be70d19569573f1988b545a0528070e3c063f001f5ca6005b4d1` |
| 515 | `plans/review-work-p5-c6-manifest-entries-u-s26.md` → `plans/archive/review-work-p5-c6-manifest-entries-u-s26.md` | `review` | yes | — | 17 | `897b11781c9200baa7974294d0f8e56801031c8b3bd053ec9b6186b366cf9bd2` |
| 516 | `plans/review-work-p5-c6-matrix-s26.md` → `plans/archive/review-work-p5-c6-matrix-s26.md` | `review` | yes | — | 16 | `ebf17adcd4e0168c57c18af798b64e7ed576fbb37b35b99af1719e2ae7b364c3` |
| 517 | `plans/review-work-p5-c6-mid-lines-ax-s26.md` → `plans/archive/review-work-p5-c6-mid-lines-ax-s26.md` | `review` | yes | — | 16 | `53f9341f9cc8bf68c58c55f3aa01fe7c294d346617a65b9dad893b587cf1e974` |
| 518 | `plans/review-work-p5-c6-tail-exact-ay-s26.md` → `plans/archive/review-work-p5-c6-tail-exact-ay-s26.md` | `review` | yes | — | 13 | `74590251c435631dd01e916659ce3a998bad93ca002d686339f9e5c365b1e030` |
| 519 | `plans/review-work-p5-c6-tail-lines-ai-s26.md` → `plans/archive/review-work-p5-c6-tail-lines-ai-s26.md` | `review` | yes | — | 15 | `bfd72afa5fb8a8b83b70aab9ab07927158f29c153f16d502e5dbd08a883c6c1f` |
| 520 | `plans/review-work-p5-c6-testcount-verify-s26.md` → `plans/archive/review-work-p5-c6-testcount-verify-s26.md` | `review` | yes | — | 13 | `c07c943a89f0f27f9d518a25be9c68b9e992c695295d604840b72987c4138aa2` |
| 521 | `plans/review-work-p5-c7-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c7-criteria-exact-ab-s26.md` | `review` | yes | — | 16 | `da87536c651bfed1b0cbd31133cae589e84ca2f0e4d0c05e4d03f8bece0de67a` |
| 522 | `plans/review-work-p5-c7-distinct-variants-v-s26.md` → `plans/archive/review-work-p5-c7-distinct-variants-v-s26.md` | `review` | yes | — | 18 | `5ef7a7b7c126da884003949fdac5a42063e3c53fde6b56b17e80ce9523976169` |
| 523 | `plans/review-work-p5-c7-evidence-command-lines-aw-s26.md` → `plans/archive/review-work-p5-c7-evidence-command-lines-aw-s26.md` | `review` | yes | — | 12 | `8a14ac7bf2f21ea69eeee111fba954d6701422e589bf76d4c256c2c8eb0ea9fe` |
| 524 | `plans/review-work-p5-c7-evidence-facts-aq-s26.md` → `plans/archive/review-work-p5-c7-evidence-facts-aq-s26.md` | `review` | yes | — | 30 | `0ee02a7a0d599804be6d674f72eb475e4daad60850b7f8f215cb559a43134295` |
| 525 | `plans/review-work-p5-c7-evidence-lines-f-s26.md` → `plans/archive/review-work-p5-c7-evidence-lines-f-s26.md` | `review` | yes | — | 34 | `881d3cd24994f9fe40c1d69f32a625588de4694509bcae3c02d014108da43b4c` |
| 526 | `plans/review-work-p5-c7-evidence-sha-check-s26.md` → `plans/archive/review-work-p5-c7-evidence-sha-check-s26.md` | `review` | yes | — | 15 | `d0cfedda36c7ef30a251072ad2dbb7b0a62c7700398a530c6b2005f217a455b9` |
| 527 | `plans/review-work-p5-c7-files-s26.md` → `plans/archive/review-work-p5-c7-files-s26.md` | `review` | yes | — | 20 | `4583be5cf5444ebc01c264324901c87127c313fcd59ae004ca54542ec74b106e` |
| 528 | `plans/review-work-p5-c7-l1-11-bc-s26.md` → `plans/archive/review-work-p5-c7-l1-11-bc-s26.md` | `review` | yes | — | 16 | `b86b649f2f1c897b1b2f669cbf75d991301980f3ee31f2764dfe52016b20c0b2` |
| 529 | `plans/review-work-p5-c7-manifest-diff-ab-s26.md` → `plans/archive/review-work-p5-c7-manifest-diff-ab-s26.md` | `review` | yes | — | 16 | `1c77fb3f1406770f5f42a8e13bdba16b3c87a0c49efb24fbd61e4db1f4b997e7` |
| 530 | `plans/review-work-p5-c7-opt-out-tests-c-s26.md` → `plans/archive/review-work-p5-c7-opt-out-tests-c-s26.md` | `review` | yes | — | 15 | `986164f978a7f98f88579158d5687ca316e1ade0fae2602f18055cffab071255` |
| 531 | `plans/review-work-p5-c7-optin-command-w-s26.md` → `plans/archive/review-work-p5-c7-optin-command-w-s26.md` | `review` | yes | — | 12 | `1336ed18b58cb58bdfda675f721e342f32d63971b139c7e3b712eb61d389b852` |
| 532 | `plans/review-work-p5-c7-optout-claims-check-s26.md` → `plans/archive/review-work-p5-c7-optout-claims-check-s26.md` | `review` | yes | — | 19 | `341efdc7694cfab736afb5f8287c42513f0bf1005ecee33bf2e0336f7bd5ba6f` |
| 533 | `plans/review-work-p5-c7-optout-claims-fix-s26.md` → `plans/archive/review-work-p5-c7-optout-claims-fix-s26.md` | `review` | yes | — | 31 | `da3985d7dfa24199593a61ce37f8f71eca68a43b864591b0806919a153f60321` |
| 534 | `plans/review-work-p5-c7-optout-claims-s26.md` → `plans/archive/review-work-p5-c7-optout-claims-s26.md` | `review` | yes | — | 31 | `a48cfb6cd3cb656d5e65c064faa351ff9ece32ba709dcb3806e3e31cf9db5285` |
| 535 | `plans/review-work-p5-c7-optout-exit-s26.md` → `plans/archive/review-work-p5-c7-optout-exit-s26.md` | `review` | yes | — | 13 | `b250e7a22bc900b73cf1e59c3d2db37efd67ed6a0828d02eff73da507a69a08d` |
| 536 | `plans/review-work-p5-c7-selfcheck-tests-c-s26.md` → `plans/archive/review-work-p5-c7-selfcheck-tests-c-s26.md` | `review` | yes | — | 19 | `f1ccfeb9d2e0c46637117e458ebb39770d128ecb2d6b59fd450f7b52eb3fabd9` |
| 537 | `plans/review-work-p5-c7-snapshot-copies-s-s26.md` → `plans/archive/review-work-p5-c7-snapshot-copies-s-s26.md` | `review` | yes | — | 15 | `2239eb6c40039f50ab7bfe3e98b76d6d97eb144ead297b253b7db2b855e554b3` |
| 538 | `plans/review-work-p5-c7-status-check-s26.md` → `plans/archive/review-work-p5-c7-status-check-s26.md` | `review` | yes | — | 46 | `594b063ab912d965ce2c813576c1348ca97668be9b9ce1e5945ba50721076d7e` |
| 539 | `plans/review-work-p5-c7-status-fix-s25.md` → `plans/archive/review-work-p5-c7-status-fix-s25.md` | `review` | yes | — | 13 | `528b81e93c3fbfc67d04f92de30bf8b34ee1ce62eaa422ffa9e309ebc9f21d06` |
| 540 | `plans/review-work-p5-c7-status-fix3-s25.md` → `plans/archive/review-work-p5-c7-status-fix3-s25.md` | `review` | yes | — | 35 | `c71c7bf6eeb033ec084c2d0a7a2172945672626820a41f5ddf4b3900282b9eb6` |
| 541 | `plans/review-work-p5-c7-status-live-s26.md` → `plans/archive/review-work-p5-c7-status-live-s26.md` | `review` | yes | — | 23 | `5811f6d08291843dcbbe8aac8dcaa032426f722483d300cb113b7ccdf31c6fe3` |
| 542 | `plans/review-work-p5-c7-status-s25.md` → `plans/archive/review-work-p5-c7-status-s25.md` | `review` | yes | — | 32 | `8956d3e250193a8c753e3bc74bdfd159a75c1366acc0074aecd6d62c266c1a1c` |
| 543 | `plans/review-work-p5-c7-tail-exact-ay-s26.md` → `plans/archive/review-work-p5-c7-tail-exact-ay-s26.md` | `review` | yes | — | 15 | `0b26f3dd69655084cbea80d94cbab493ab582a2134a975ae2ee71ed1837429fa` |
| 544 | `plans/review-work-p5-c7-tail-lines-ai-s26.md` → `plans/archive/review-work-p5-c7-tail-lines-ai-s26.md` | `review` | yes | — | 34 | `a41c2ec691bac6f440bac7dec122dfd776c7dbb83eb2620b3d384cf64093c406` |
| 545 | `plans/review-work-p5-c8-approval-status-s26.md` → `plans/archive/review-work-p5-c8-approval-status-s26.md` | `review` | yes | — | 21 | `2480229b69b027f75b23292b3947cb2d4f5db0585fa0108fbee0ae3d1546c3dd` |
| 546 | `plans/review-work-p5-c8-criteria-exact-aa-s26.md` → `plans/archive/review-work-p5-c8-criteria-exact-aa-s26.md` | `review` | yes | — | 19 | `e33095256c8117a49d7e963452f22f59f250b1e0520f6301f1ce776c2e8a3123` |
| 547 | `plans/review-work-p5-c8-evidence-exist-s26.md` → `plans/archive/review-work-p5-c8-evidence-exist-s26.md` | `review` | yes | — | 14 | `af03397d36a68e4968edd388260d740c8332e35bf9192487b0624626282dc24d` |
| 548 | `plans/review-work-p5-c8-evidence-facts-aq-s26.md` → `plans/archive/review-work-p5-c8-evidence-facts-aq-s26.md` | `review` | yes | — | 15 | `e7775b6f622905a0446b18bfa55b248742b83c6022e9e86ac33a36fa09e0d643` |
| 549 | `plans/review-work-p5-c8-evidence-header-b-s26.md` → `plans/archive/review-work-p5-c8-evidence-header-b-s26.md` | `review` | yes | — | 15 | `544e8866da3ac21c5cffa2e30ee5663441558b9ed8e55df818bf76cf3fbace3f` |
| 550 | `plans/review-work-p5-c8-evidence-heads-r-s26.md` → `plans/archive/review-work-p5-c8-evidence-heads-r-s26.md` | `review` | yes | — | 17 | `23524f2c9b73ebcb9c553e2d072ddbcabb6406138931fba0c46c7c1f130a6c35` |
| 551 | `plans/review-work-p5-c8-evidence-ls-fix-s26.md` → `plans/archive/review-work-p5-c8-evidence-ls-fix-s26.md` | `review` | yes | — | 16 | `d8dafb79505bd86cb5cdcbb8375ade004237e2cc2de4aa62d2f40343f4e017a7` |
| 552 | `plans/review-work-p5-c8-evidence-ls-s26.md` → `plans/archive/review-work-p5-c8-evidence-ls-s26.md` | `review` | yes | — | 58 | `4c6e4e9b86c8546455e9b0337a07dc0f9608a62ca267d27efa963a509bcfe47d` |
| 553 | `plans/review-work-p5-c8-evidence-names-s26.md` → `plans/archive/review-work-p5-c8-evidence-names-s26.md` | `review` | yes | — | 40 | `72b93eb9339251796682ca0d3c5c3d4e597ba98e4f01f42c56a37f677f6682c8` |
| 554 | `plans/review-work-p5-c8-evidence-sha-s26.md` → `plans/archive/review-work-p5-c8-evidence-sha-s26.md` | `review` | yes | — | 14 | `0775f5b2e59fd38b9c8ec96dba2238ff77bdd8713095868be00507ceff0c8efb` |
| 555 | `plans/review-work-p5-c8-files-s26.md` → `plans/archive/review-work-p5-c8-files-s26.md` | `review` | yes | — | 12 | `0dc20a754f6bfc64022062bb3484bb58b3dfcb170fa060a74adee87efe0d2d27` |
| 556 | `plans/review-work-p5-c8-footer-j-s26.md` → `plans/archive/review-work-p5-c8-footer-j-s26.md` | `review` | yes | — | 20 | `d20738ba03f25ef0b635c3aa8087f4935f473701245404229264b569bf0d26fd` |
| 557 | `plans/review-work-p5-c8-green-command-lines-av-s26.md` → `plans/archive/review-work-p5-c8-green-command-lines-av-s26.md` | `review` | yes | — | 17 | `a705168c94eda179856258b914ccace30db9f0c00a1755e284f553c172623922` |
| 558 | `plans/review-work-p5-c8-green-full-az-s26.md` → `plans/archive/review-work-p5-c8-green-full-az-s26.md` | `review` | yes | — | 32 | `39b880bc24da13f98dbc2b3f21facf34107d36e1aaedda35966b7c961efe3536` |
| 559 | `plans/review-work-p5-c8-green-header-e-s26.md` → `plans/archive/review-work-p5-c8-green-header-e-s26.md` | `review` | yes | — | 20 | `98d8e864f7d4e1cc878cdec31d4568d0a6651044f94a028fda012389522d2b6a` |
| 560 | `plans/review-work-p5-c8-green-l1-11-bg-s26.md` → `plans/archive/review-work-p5-c8-green-l1-11-bg-s26.md` | `review` | yes | — | 11 | `af8ca216c1438ae71acec0afa5262ee8f879c9683472cefe4b7d7ea9547ea4f3` |
| 561 | `plans/review-work-p5-c8-header-order-s26.md` → `plans/archive/review-work-p5-c8-header-order-s26.md` | `review` | yes | — | 19 | `b1b9885faffb224696a00a4728cbe60d8290cfb3b2b1288445dbfdf353509740` |
| 562 | `plans/review-work-p5-c8-manifest-entries-u-s26.md` → `plans/archive/review-work-p5-c8-manifest-entries-u-s26.md` | `review` | yes | — | 15 | `37ec3f20d23ff0ede893d1ab868fdce61be168e4c942c6da22984d1b6cf31fcc` |
| 563 | `plans/review-work-p5-c8-red-content-w-s26.md` → `plans/archive/review-work-p5-c8-red-content-w-s26.md` | `review` | yes | — | 28 | `3556ff2c857418275cd62f5a0c9d52ba8caaf6cc3934efe9cd3f6a968d946136` |
| 564 | `plans/review-work-p5-c8-red-l1-19-bh-s26.md` → `plans/archive/review-work-p5-c8-red-l1-19-bh-s26.md` | `review` | yes | — | 17 | `00eaf0a1559827a78eecb5ae0eb4aaa2ffeb8b13858ef31b154169a45dc88e5f` |
| 565 | `plans/review-work-p5-c8-red-l1-20-bk-s26.md` → `plans/archive/review-work-p5-c8-red-l1-20-bk-s26.md` | `review` | yes | — | 13 | `c621c8f8b260d77e38fb22290d5b3fdf3069cc188b42c9dce0e207ae0c266cbc` |
| 566 | `plans/review-work-p5-c8-red-l120-160-bn-s26.md` → `plans/archive/review-work-p5-c8-red-l120-160-bn-s26.md` | `review` | yes | — | 18 | `6835806cb1c31eb1897cf2f4bd2a36aca06d744dfe191a08194d8d0c7b64d9be` |
| 567 | `plans/review-work-p5-c8-red-l200-250-ba-s26.md` → `plans/archive/review-work-p5-c8-red-l200-250-ba-s26.md` | `review` | yes | — | 16 | `55a74e8ba682b9c17ccbf61dbf3118419469fa6edbac0fa8956e725f3c5eba70` |
| 568 | `plans/review-work-p5-c8-red-l40-80-be-s26.md` → `plans/archive/review-work-p5-c8-red-l40-80-be-s26.md` | `review` | yes | — | 17 | `3b2ea7ff39a0552fe573809c10ef78f147fc58ef933a77dc925598858804aa65` |
| 569 | `plans/review-work-p5-c8-red-l61-120-bj-s26.md` → `plans/archive/review-work-p5-c8-red-l61-120-bj-s26.md` | `review` | yes | — | 13 | `1db5aff7d80ef03c2aa2e12d559a7047670330a52c7e454774ae65f1bc8e7cd5` |
| 570 | `plans/review-work-p5-c8-red-l61-120-bo-s26.md` → `plans/archive/review-work-p5-c8-red-l61-120-bo-s26.md` | `review` | yes | — | 18 | `5e3264b2e113cf7cb617d08f12ee1b687b4cb324468b5e61e83f88f50fd38677` |
| 571 | `plans/review-work-p5-c8-red-l80-120-bf-s26.md` → `plans/archive/review-work-p5-c8-red-l80-120-bf-s26.md` | `review` | yes | — | 34 | `020fcdd145a14442325e24589c891598de540d29e0baa42185e073ef34e148cd` |
| 572 | `plans/review-work-p5-c8-red-tail-lines-aw-s26.md` → `plans/archive/review-work-p5-c8-red-tail-lines-aw-s26.md` | `review` | yes | — | 17 | `5f8e3e558dc63ea4e704c496c5bd50f6f0232489770886bdb2955701bf455074` |
| 573 | `plans/review-work-p5-c8-snapshot-diff-z-s26.md` → `plans/archive/review-work-p5-c8-snapshot-diff-z-s26.md` | `review` | yes | — | 40 | `621246bc87d0af88d7055b5839277d37d771d532d9ace85620b498afc051cd6c` |
| 574 | `plans/review-work-p5-c8-status-s25.md` → `plans/archive/review-work-p5-c8-status-s25.md` | `review` | yes | — | 24 | `3d853ceac518e6581e6d4fd81a5de1ecf83968045ad9ebbc676dae2aba2acf4a` |
| 575 | `plans/review-work-p5-c8-status-verify-ax-s26.md` → `plans/archive/review-work-p5-c8-status-verify-ax-s26.md` | `review` | yes | — | 19 | `d52b4893c7ecb9db3e8cfdc90b63fe7556c66b8f5418b51f13ad3bf12519da63` |
| 576 | `plans/review-work-p5-c8-tail-lines-am-s26.md` → `plans/archive/review-work-p5-c8-tail-lines-am-s26.md` | `review` | yes | — | 13 | `af9913f222c56ac2d5e2ea2b62d7a42c98f6d5cb11e0b1f0158d5a3f3615b96f` |
| 577 | `plans/review-work-p5-c9-approval-status-s26.md` → `plans/archive/review-work-p5-c9-approval-status-s26.md` | `review` | yes | — | 17 | `1c6d3fb8ae72e79eb719bae002c21c9b66b404adf4d79e9ea6bfaa8768aa6b22` |
| 578 | `plans/review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` → `plans/archive/review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | `review` | yes | — | 11 | `f12fff44b6af18ae864f80626bab52476850d37db115ea05eb481d28e9886858` |
| 579 | `plans/review-work-p5-c9-c10-c11-c15-recheck-s25.md` → `plans/archive/review-work-p5-c9-c10-c11-c15-recheck-s25.md` | `review` | yes | — | 13 | `c8d9753cb3309775efdb075437c50297dc4b12a2a62ebac8105edab5b2e9024b` |
| 580 | `plans/review-work-p5-c9-c10-c15-status-fix-s24.md` → `plans/archive/review-work-p5-c9-c10-c15-status-fix-s24.md` | `review` | yes | — | 12 | `8316120f958ce678fe7d4f36d1c94439fb4661d659f8f705773ac7844cdc69a5` |
| 581 | `plans/review-work-p5-c9-c10-c15-status-s24.md` → `plans/archive/review-work-p5-c9-c10-c15-status-s24.md` | `review` | yes | — | 13 | `473dda84285faa1370996deaac0baca1178e4de5eba56550dcff14a0a91d9863` |
| 582 | `plans/review-work-p5-c9-claims-check-fix-s26.md` → `plans/archive/review-work-p5-c9-claims-check-fix-s26.md` | `review` | yes | — | 39 | `9819391ca37339fa81f104f2d902408c0e0988e23bae9a55a3a4e7833178a862` |
| 583 | `plans/review-work-p5-c9-claims-check-s26.md` → `plans/archive/review-work-p5-c9-claims-check-s26.md` | `review` | yes | — | 41 | `67bab305361c1bfc64d17059a43514d1bfba086b7cd0499ea0912486ff3d85f1` |
| 584 | `plans/review-work-p5-c9-claims-s26.md` → `plans/archive/review-work-p5-c9-claims-s26.md` | `review` | yes | — | 15 | `d5b6bef7f956bd80ea03edd8ed1bcf21e986ef0b27b537d4cefbffe64b7a3dd7` |
| 585 | `plans/review-work-p5-c9-command-exit-verify-y-s26.md` → `plans/archive/review-work-p5-c9-command-exit-verify-y-s26.md` | `review` | yes | — | 16 | `875821f994ff2966a15ee7b29530baf02d1ab1ff2224cfe4aa9a3c424a45d513` |
| 586 | `plans/review-work-p5-c9-command-line-w-s26.md` → `plans/archive/review-work-p5-c9-command-line-w-s26.md` | `review` | yes | — | 12 | `cd11aae9bcfa3d30381c1e87d26e32bcd7b66ad2dddceb8cdc28b538579468be` |
| 587 | `plans/review-work-p5-c9-criteria-exact-ab-s26.md` → `plans/archive/review-work-p5-c9-criteria-exact-ab-s26.md` | `review` | yes | — | 33 | `8d49f1b43c926fb2836f5adbc66eac889de24c16c41de3ac80b6256285ae9342` |
| 588 | `plans/review-work-p5-c9-criteria-exact-ae-s26.md` → `plans/archive/review-work-p5-c9-criteria-exact-ae-s26.md` | `review` | yes | — | 18 | `bf39efceb93137e93b740724a729b87fc5a7706625dea5da9c4a615eca1bfd18` |
| 589 | `plans/review-work-p5-c9-evidence-lines-f-s26.md` → `plans/archive/review-work-p5-c9-evidence-lines-f-s26.md` | `review` | yes | — | 15 | `953ca840288b9e16cd36f697b468039a441d054befd9d51d11d805abdf25a41e` |
| 590 | `plans/review-work-p5-c9-evidence-sha-check-fix-s26.md` → `plans/archive/review-work-p5-c9-evidence-sha-check-fix-s26.md` | `review` | yes | — | 33 | `bcd49175eff415e73daca2503c5397b9c6e5b9c0cb6a7b6a553c1b425ed2bc31` |
| 591 | `plans/review-work-p5-c9-evidence-sha-check-s26.md` → `plans/archive/review-work-p5-c9-evidence-sha-check-s26.md` | `review` | yes | — | 24 | `d6aa955f7abe7c7b96149220d287fffc09e3337eaab869f1da2ae1d82708da0f` |
| 592 | `plans/review-work-p5-c9-final-approval-s26.md` → `plans/archive/review-work-p5-c9-final-approval-s26.md` | `review` | yes | — | 49 | `e0a015271738a3611c853babacf15045cc867b600b63c1f88e4b0672d6442290` |
| 593 | `plans/review-work-p5-c9-grep-facts-s26.md` → `plans/archive/review-work-p5-c9-grep-facts-s26.md` | `review` | yes | — | 24 | `ccd15b5c35c9c7a5bfeb4e256d12303895dfbe4e9f3cc4feb4b9e278bd5ca68f` |
| 594 | `plans/review-work-p5-c9-grep-rerun-q-s26.md` → `plans/archive/review-work-p5-c9-grep-rerun-q-s26.md` | `review` | yes | — | 12 | `5f1ca6929e98c55af2634b37526874ec51be33ee08312fec2cdb813c45b1e330` |
| 595 | `plans/review-work-p5-c9-header-lines-ah-s26.md` → `plans/archive/review-work-p5-c9-header-lines-ah-s26.md` | `review` | yes | — | 16 | `47e6554d830f4eb2ad7e836657c3e70da4d157084f99a9a0b0b21cd94dc40a5b` |
| 596 | `plans/review-work-p5-c9-l1-13-bm-s26.md` → `plans/archive/review-work-p5-c9-l1-13-bm-s26.md` | `review` | yes | — | 34 | `2b0e70b33960d725c9ab11913e326570235e16ab23d728fe4eac2799d8be7b8f` |
| 597 | `plans/review-work-p5-c9-l1-8-bl-s26.md` → `plans/archive/review-work-p5-c9-l1-8-bl-s26.md` | `review` | yes | — | 16 | `83f35a7802f414b7b5e6aee81142e37e074a470e3b26e4df2b792a9bf07adc89` |
| 598 | `plans/review-work-p5-c9-manifest-entries-ag-s26.md` → `plans/archive/review-work-p5-c9-manifest-entries-ag-s26.md` | `review` | yes | — | 15 | `46b6d46d98e6b3c1987cdefd65a12a0f4c65d327af481e7dd0c5d5c6bad5bc61` |
| 599 | `plans/review-work-p5-c9-snapshot-copies-t-s26.md` → `plans/archive/review-work-p5-c9-snapshot-copies-t-s26.md` | `review` | yes | — | 15 | `59a70925548a320067a9664cb9d78f61ab1ddf8c0b0eb1d679f2694985b07941` |
| 600 | `plans/review-work-p5-c9-tail-exact-ay-s26.md` → `plans/archive/review-work-p5-c9-tail-exact-ay-s26.md` | `review` | yes | — | 12 | `429da845c8f84cfd62c0df1a26b51625d9a30ee441cdca297379d42bcce120b5` |
| 601 | `plans/review-work-p5-ci-evidence-plan-check-x-s26.md` → `plans/archive/review-work-p5-ci-evidence-plan-check-x-s26.md` | `review` | yes | — | 24 | `88c0960d692ef72104eb94ffa8be550740f66deab883806d600036db2cb5ec06` |
| 602 | `plans/review-work-p5-citations-noncn-fix-s24.md` → `plans/archive/review-work-p5-citations-noncn-fix-s24.md` | `review` | yes | — | 14 | `758d24f621f5045e2f63e722197aa45f11151e6eb2bfb7f0c93b7f20c167d593` |
| 603 | `plans/review-work-p5-collect-fix-s26.md` → `plans/archive/review-work-p5-collect-fix-s26.md` | `review` | yes | — | 32 | `edc11a8172c3a3bd897e44f41a0f4a75d0acd6b9493116a3c257d16eb4990536` |
| 604 | `plans/review-work-p5-collect-s26.md` → `plans/archive/review-work-p5-collect-s26.md` | `review` | yes | — | 12 | `af011317ebe55c9fa315cdf755a0f9e5e7afae7a0eebba9a1225f207faaa05bf` |
| 605 | `plans/review-work-p5-core-test-count-b-s26.md` → `plans/archive/review-work-p5-core-test-count-b-s26.md` | `review` | yes | — | 32 | `544d648a7c8c5b19a7372a7c162794d72cd08a27f0d6026e5829d922bb9ad437` |
| 606 | `plans/review-work-p5-criteria-files-fix-s26.md` → `plans/archive/review-work-p5-criteria-files-fix-s26.md` | `review` | yes | — | 27 | `74af08a7655cc863d9be7a21546df98be2b14d33e0388372673a054130c1be70` |
| 607 | `plans/review-work-p5-criteria-files-s26.md` → `plans/archive/review-work-p5-criteria-files-s26.md` | `review` | yes | — | 25 | `cef4c2617124aaee4f1fbda157a7001935e25dbbeaecf9d5e6a6da7c4e7280a2` |
| 608 | `plans/review-work-p5-decisions-digest-s26.md` → `plans/archive/review-work-p5-decisions-digest-s26.md` | `review` | yes | — | 15 | `0c7847a751752a534dec0ba46c0b0389840a4541e2439c0b5989558249157d4d` |
| 609 | `plans/review-work-p5-decisions-register-fix-s27.md` → `plans/archive/review-work-p5-decisions-register-fix-s27.md` | `review` | yes | — | 35 | `13937f71add76142b651665f799eab69a75b060df3afb97b4f1ae45d1ea1df12` |
| 610 | `plans/review-work-p5-decisions-register-s27.md` → `plans/archive/review-work-p5-decisions-register-s27.md` | `review` | yes | — | 41 | `bfdf3c03307947e13affbb71dd8f2c81f90133e142879121f91dd3d0406d91a5` |
| 611 | `plans/review-work-p5-ev-c1-identity-s26.md` → `plans/archive/review-work-p5-ev-c1-identity-s26.md` | `review` | yes | — | 16 | `6a69f6280dd53779949361a23b20215600488e3e18827915c7b7333d12302cfa` |
| 612 | `plans/review-work-p5-ev-c10-identity-s26.md` → `plans/archive/review-work-p5-ev-c10-identity-s26.md` | `review` | yes | — | 12 | `68dc6d1f66c12930d5a52a3ec56af541d569b87b63e99dca114216bdc508e9f3` |
| 613 | `plans/review-work-p5-ev-c14-identity-s26.md` → `plans/archive/review-work-p5-ev-c14-identity-s26.md` | `review` | yes | — | 34 | `b3742f2c3af90558a988808c3326b6d4c59b46c618586c5f3db3df8bae853c98` |
| 614 | `plans/review-work-p5-ev-c15-identity-s26.md` → `plans/archive/review-work-p5-ev-c15-identity-s26.md` | `review` | yes | — | 25 | `456ca3b73db29c7fc468767438fe14538a344ae5f7260816bfde6f82781f711c` |
| 615 | `plans/review-work-p5-ev-c2-identity-s26.md` → `plans/archive/review-work-p5-ev-c2-identity-s26.md` | `review` | yes | — | 24 | `6fda588c2951270d3bf4f1c3ed40d5a07d88811852a559254804e06e70cc02a1` |
| 616 | `plans/review-work-p5-ev-c4-identity-s26.md` → `plans/archive/review-work-p5-ev-c4-identity-s26.md` | `review` | yes | — | 17 | `4e775636a293034c57ebb7c2982a87491935566b70bac8b01366d7c84a6d12fc` |
| 617 | `plans/review-work-p5-ev-c6-identity-s26.md` → `plans/archive/review-work-p5-ev-c6-identity-s26.md` | `review` | yes | — | 15 | `9d926ed38372a9ef85d82a34b02e42ac9075792aa54a575457bb754f4968e9c8` |
| 618 | `plans/review-work-p5-evidence-citation-spotcheck-prep-s24.md` → `plans/archive/review-work-p5-evidence-citation-spotcheck-prep-s24.md` | `review` | yes | — | 34 | `01e160c90c120a7c692bf3cd59ec92f7ef22e7a23ff15e3c21c066bdd1fed652` |
| 619 | `plans/review-work-p5-evidence-header-audit-final-fix-s24.md` → `plans/archive/review-work-p5-evidence-header-audit-final-fix-s24.md` | `review` | yes | — | 12 | `4dc6c65654a2a5d8c01031d59aeed4c35f9e2cebcb91127b4eed15c5632c978d` |
| 620 | `plans/review-work-p5-evidence-map-s26.md` → `plans/archive/review-work-p5-evidence-map-s26.md` | `review` | yes | — | 13 | `09ae190457c336b1329789bb8170ba90a2788e51a4f77e0337462715b66e98c8` |
| 621 | `plans/review-work-p5-evidence-tree-s25.md` → `plans/archive/review-work-p5-evidence-tree-s25.md` | `review` | yes | — | 118 | `715e7abdf4c0fe1338d152e847a7e1036ebdb6aeeec7adca31060d99619a8395` |
| 622 | `plans/review-work-p5-evidence-workflow-env-check-s24.md` → `plans/archive/review-work-p5-evidence-workflow-env-check-s24.md` | `review` | yes | — | 16 | `d0069a48378cfe77c530e1149ce503d3b09a611637aa0508929fd7613e260268` |
| 623 | `plans/review-work-p5-exit-citations-fix-s26.md` → `plans/archive/review-work-p5-exit-citations-fix-s26.md` | `review` | yes | — | 35 | `7dc88547ba791887fbaad73c7c45d70aa51f0b99352c6c7c0a595d44a87eb5b1` |
| 624 | `plans/review-work-p5-exit-citations-s26.md` → `plans/archive/review-work-p5-exit-citations-s26.md` | `review` | yes | — | 11 | `20c928018391ba62a25fb4bd5c9a101518778220fdf86d2ab4477026568d4a65` |
| 625 | `plans/review-work-p5-exit-criteria-lines-d-s26.md` → `plans/archive/review-work-p5-exit-criteria-lines-d-s26.md` | `review` | yes | — | 33 | `9e7ec45e2ac8c25f6de31feb6989ce56b3050ce135e9e066d3cc12201ee5919a` |
| 626 | `plans/review-work-p5-exit-live-check-s27.md` → `plans/archive/review-work-p5-exit-live-check-s27.md` | `review` | yes | — | 12 | `827e7304a5d6579aee8af2e36277057fb49cdc37fcff7d946cb4f2d19738984e` |
| 627 | `plans/review-work-p5-fix-triage-s26.md` → `plans/archive/review-work-p5-fix-triage-s26.md` | `review` | yes | — | 24 | `e95e433e8f5c1cb350d6f36a8a9bdca8d3c1a2c57db700977fb993ba1725788f` |
| 628 | `plans/review-work-p5-gate-decision-needs-s26.md` → `plans/archive/review-work-p5-gate-decision-needs-s26.md` | `review` | yes | — | 20 | `b4ab358a9116fc0fdad6ead9f8d9cd572ed5eba0d412bde99ee444f15944c663` |
| 629 | `plans/review-work-p5-greps-fix-s26.md` → `plans/archive/review-work-p5-greps-fix-s26.md` | `review` | yes | — | 7 | `af0acd2f69382b4d90830502cb6d1f4ac010e3483a3ce3bd0f4e8dd2e949d036` |
| 630 | `plans/review-work-p5-greps-s26.md` → `plans/archive/review-work-p5-greps-s26.md` | `review` | yes | — | 25 | `3644914c63e5c302716d2bfb045e91e08da278423104c32b6c672597170bbaa6` |
| 631 | `plans/review-work-p5-harness-verify-check-x-s26.md` → `plans/archive/review-work-p5-harness-verify-check-x-s26.md` | `review` | yes | — | 14 | `cc388a32c08db643394cd647c9423ade694acd3a42e4c57796847feb3ad3f73e` |
| 632 | `plans/review-work-p5-index-c1-row-s26.md` → `plans/archive/review-work-p5-index-c1-row-s26.md` | `review` | yes | — | 18 | `f8c43d8cd0206b1b7f585b8a2f115ffe32dcbdc5e4f83bef009b8b8501df0704` |
| 633 | `plans/review-work-p5-index-c10-row-s26.md` → `plans/archive/review-work-p5-index-c10-row-s26.md` | `review` | yes | — | 19 | `dfea11c5a09d4b6ccab3c380f42cbf89c11f9fcc0a3b6cdc689ae132d407e2eb` |
| 634 | `plans/review-work-p5-index-c12-row-s26.md` → `plans/archive/review-work-p5-index-c12-row-s26.md` | `review` | yes | — | 44 | `53b8cb6a14497148ac23ed76a7f6ae453976e248be4eb5362bf3e7d17d77997f` |
| 635 | `plans/review-work-p5-index-c13-c16-proposal-s27.md` → `plans/archive/review-work-p5-index-c13-c16-proposal-s27.md` | `review` | yes | — | 28 | `9153138bf58c29d7e6d0713ef7ef8b22a8b92db6228464783c6e58082d6676c0` |
| 636 | `plans/review-work-p5-index-c14-row-s26.md` → `plans/archive/review-work-p5-index-c14-row-s26.md` | `review` | yes | — | 17 | `9e9ec29a95aebebc22d7df300d2eda7a1f416480c4ab172364f5619cb0330141` |
| 637 | `plans/review-work-p5-index-c15-row-s26.md` → `plans/archive/review-work-p5-index-c15-row-s26.md` | `review` | yes | — | 43 | `436e22047f66d945d5883c227cc36b919b661e54a6479dc12dcb201ee0b289b3` |
| 638 | `plans/review-work-p5-index-c16-row-s26.md` → `plans/archive/review-work-p5-index-c16-row-s26.md` | `review` | yes | — | 17 | `1c3236551a6f05c3a5409950ee4dd060e6861da820bf4dfde8c3e589c85f74fb` |
| 639 | `plans/review-work-p5-index-c4-row-s26.md` → `plans/archive/review-work-p5-index-c4-row-s26.md` | `review` | yes | — | 18 | `1abe784b7f74eef0eb7e31416c93700512a3abf08509359ad38d553a0df90af9` |
| 640 | `plans/review-work-p5-index-c6-row-s26.md` → `plans/archive/review-work-p5-index-c6-row-s26.md` | `review` | yes | — | 16 | `9dbe4fe6bdae11a3c248ebfeb26661a8415a747acfc5702eb66d1e9e48d2f94b` |
| 641 | `plans/review-work-p5-index-c7-row-s26.md` → `plans/archive/review-work-p5-index-c7-row-s26.md` | `review` | yes | — | 18 | `d816edb5a2677aa88351552ac61e75eac2bd22b7b6ffa8644057225d17cbd248` |
| 642 | `plans/review-work-p5-index-refresh-fix-s25.md` → `plans/archive/review-work-p5-index-refresh-fix-s25.md` | `review` | yes | — | 24 | `aa614d3dfc5b54ddb985b774255246b71e6c614c96e48f91184d07ec0e070e79` |
| 643 | `plans/review-work-p5-index-refresh-s25.md` → `plans/archive/review-work-p5-index-refresh-s25.md` | `review` | yes | — | 24 | `c91578c9e51c8555faaf61ec9b425dcb365c8e72e52d4c90bd1ba86d97c0d24e` |
| 644 | `plans/review-work-p5-index-root-inventory-check-s24.md` → `plans/archive/review-work-p5-index-root-inventory-check-s24.md` | `review` | yes | — | 14 | `804a839f346a19afeef29750221bf2dfd4ee5bc6d530750915acf45cd33e02e1` |
| 645 | `plans/review-work-p5-low-backlog-lines-l-s26.md` → `plans/archive/review-work-p5-low-backlog-lines-l-s26.md` | `review` | yes | — | 22 | `056ba2785d42c430e8ac30da42c8a2b827d96e4930db9480f1c3cf76abf0a8a9` |
| 646 | `plans/review-work-p5-low-criteria-1-ac-s26.md` → `plans/archive/review-work-p5-low-criteria-1-ac-s26.md` | `review` | yes | — | 18 | `7d98e697064f9efaff53085221cc5d4baa4e010cc7157c53d55a29854fd32337` |
| 647 | `plans/review-work-p5-low-criteria-12-aa-s26.md` → `plans/archive/review-work-p5-low-criteria-12-aa-s26.md` | `review` | yes | — | 27 | `a8012fff45847798356de88c9afbd5c4d8410b84422b48f38ea5ed7f1eff2e4a` |
| 648 | `plans/review-work-p5-low-criteria-12-ad-s26.md` → `plans/archive/review-work-p5-low-criteria-12-ad-s26.md` | `review` | yes | — | 28 | `b723104b560bd526f2d30ab6209dd0e78e79c8e9a88be05c5f0fa0a667675200` |
| 649 | `plans/review-work-p5-low-criteria-13-au-s26.md` → `plans/archive/review-work-p5-low-criteria-13-au-s26.md` | `review` | yes | — | 16 | `a52942ddbca144dbe131e6060a387ba47e02a76d3c5a91a197aa86777f5e4389` |
| 650 | `plans/review-work-p5-low-criteria-14-ad-s26.md` → `plans/archive/review-work-p5-low-criteria-14-ad-s26.md` | `review` | yes | — | 32 | `cbd3dbcb9d0b2f51939fc57e7158688054fe9cbbf924db4019fa0881ef1adcf3` |
| 651 | `plans/review-work-p5-low-criteria-14-aq-s26.md` → `plans/archive/review-work-p5-low-criteria-14-aq-s26.md` | `review` | yes | — | 18 | `053c43f928f9ee0e33edb1d8becb7469541cd758fa08943219777ece77d45fae` |
| 652 | `plans/review-work-p5-low-criteria-14-bb-s26.md` → `plans/archive/review-work-p5-low-criteria-14-bb-s26.md` | `review` | yes | — | 16 | `75d0f0057b27550034e1754012fc950e09016a39cccf200bfd54b3fbe1100de9` |
| 653 | `plans/review-work-p5-low-criteria-15-ae-s26.md` → `plans/archive/review-work-p5-low-criteria-15-ae-s26.md` | `review` | yes | — | 11 | `fd384e1558e7e20825aa5c2bf2f2bf92164361eb1bcec9c0c02789e08401684f` |
| 654 | `plans/review-work-p5-low-criteria-15-bb-s26.md` → `plans/archive/review-work-p5-low-criteria-15-bb-s26.md` | `review` | yes | — | 16 | `dbe3b42e4cc1e732b9c492dfa9b0d0171649e44598032c557ddde9ac37b0e92d` |
| 655 | `plans/review-work-p5-low-criteria-15-bc-s26.md` → `plans/archive/review-work-p5-low-criteria-15-bc-s26.md` | `review` | yes | — | 16 | `38218a22a598f154cef5c395d6dee2c281f183d5faca63e818263e4cc1e6e7dd` |
| 656 | `plans/review-work-p5-low-criteria-16-bb-s26.md` → `plans/archive/review-work-p5-low-criteria-16-bb-s26.md` | `review` | yes | — | 16 | `3084d6ce8f314fbb30a5fb2bdd93f6920e7e80562bf044220491ef2650f11212` |
| 657 | `plans/review-work-p5-low-criteria-2-aq-s26.md` → `plans/archive/review-work-p5-low-criteria-2-aq-s26.md` | `review` | yes | — | 17 | `be40ff910fe0546081731c1d3118a3d51c0cc70c44b3e22961eef52f75619330` |
| 658 | `plans/review-work-p5-low-criteria-2-bb-s26.md` → `plans/archive/review-work-p5-low-criteria-2-bb-s26.md` | `review` | yes | — | 17 | `6e13491621bd6a41f2975d2fd39e980031a25961b570a2d3e0951d6a653e4eee` |
| 659 | `plans/review-work-p5-low-criteria-3-ac-s26.md` → `plans/archive/review-work-p5-low-criteria-3-ac-s26.md` | `review` | yes | — | 18 | `0d98a866d1c0d960cbbd5a7b7ca793b0aad5555ffb184f7906aa365d697d14e5` |
| 660 | `plans/review-work-p5-low-criteria-4-ax-s26.md` → `plans/archive/review-work-p5-low-criteria-4-ax-s26.md` | `review` | yes | — | 30 | `fb1bf85033c61d46e7b13fd6ae15482f43a11d4d0e4e8fa63e015d4246f24e57` |
| 661 | `plans/review-work-p5-low-criteria-5-au-s26.md` → `plans/archive/review-work-p5-low-criteria-5-au-s26.md` | `review` | yes | — | 11 | `afe6244ef94409462d0107211f21a84a2d9f7dfb7a2b98e4f490ed30a8d7f2dc` |
| 662 | `plans/review-work-p5-low-criteria-7-ab-s26.md` → `plans/archive/review-work-p5-low-criteria-7-ab-s26.md` | `review` | yes | — | 14 | `0ee3836913b60c64603cb11747a71ec2632e8a337777aa1103f94c237e9eb640` |
| 663 | `plans/review-work-p5-low-criteria-8-ab-s26.md` → `plans/archive/review-work-p5-low-criteria-8-ab-s26.md` | `review` | yes | — | 15 | `090ad4158f3b94173427229988bfe913768f85aee5d06ae8e57a80d24b158d0f` |
| 664 | `plans/review-work-p5-low-criteria-8-ax-s26.md` → `plans/archive/review-work-p5-low-criteria-8-ax-s26.md` | `review` | yes | — | 20 | `7fb50fa901a0ffcf3672db45720eafa9dd78854ae35635b11209465602d12501` |
| 665 | `plans/review-work-p5-low-index-rows-q-s26.md` → `plans/archive/review-work-p5-low-index-rows-q-s26.md` | `review` | yes | — | 15 | `f956fe83141cd679a43e4aba04736f494cd05b2d061c466a1524903e86655c16` |
| 666 | `plans/review-work-p5-low-phase-plan-r5-h-s26.md` → `plans/archive/review-work-p5-low-phase-plan-r5-h-s26.md` | `review` | yes | — | 12 | `ae240ba4da6e0e2f79742191bfe001f37f3d467281b3cac095910060fa86617c` |
| 667 | `plans/review-work-p5-low-readme-head-ae-s26.md` → `plans/archive/review-work-p5-low-readme-head-ae-s26.md` | `review` | yes | — | 13 | `b7ce7fa7c4bbf50ceb8aa3949d4e9d5d66a5f7cf49d377f35bf68d3535f3f6c6` |
| 668 | `plans/review-work-p5-low-status-tail-aa-s26.md` → `plans/archive/review-work-p5-low-status-tail-aa-s26.md` | `review` | yes | — | 15 | `f3db2f1f6b787ed5fe301f63a2241f8601cce42cb9e66fda0e6295d4ae2d27e8` |
| 669 | `plans/review-work-p5-native-test-count-b-s26.md` → `plans/archive/review-work-p5-native-test-count-b-s26.md` | `review` | yes | — | 18 | `2b5dab1ff77fd9cc4ef4d45a1fe1fc1454e9f0b0ec02dd5e27952c837e7bb93a` |
| 670 | `plans/review-work-p5-open-review-census-s25.md` → `plans/archive/review-work-p5-open-review-census-s25.md` | `review` | yes | — | 15 | `c0b570301f455230271676cde2c6f832c13172804dfe904b710dfcb6bfe8a111` |
| 671 | `plans/review-work-p5-open-reviews-fresh-census-s24.md` → `plans/archive/review-work-p5-open-reviews-fresh-census-s24.md` | `review` | yes | — | 13 | `e9f3a5e018b46f126b13c2afe0205cb52943a4bf8f546c850a383b128d2a27bb` |
| 672 | `plans/review-work-p5-parity-clauses-quote-s27.md` → `plans/archive/review-work-p5-parity-clauses-quote-s27.md` | `review` | yes | — | 33 | `41514c00e3c877587e384685747c20761c50fc372a0db39d8ad4fb947bc969ac` |
| 673 | `plans/review-work-p5-parity-locator-tests-e-s26.md` → `plans/archive/review-work-p5-parity-locator-tests-e-s26.md` | `review` | yes | — | 17 | `805ffaa82d727cf0fdb334899be4506eeca8992ec10a428f7b8ce863c19b6779` |
| 674 | `plans/review-work-p5-postfix-parity-run-s27.md` → `plans/archive/review-work-p5-postfix-parity-run-s27.md` | `review` | yes | — | 9 | `a3ad82aff859c8fdc95425152c2e4f2fd1706bec6e8f8a6b79f67a918e4e7e98` |
| 675 | `plans/review-work-p5-readme-size-s26.md` → `plans/archive/review-work-p5-readme-size-s26.md` | `review` | yes | — | 15 | `1faf790d1a6c52739e74e873bf88d9644081727f9bb85a296b3e4774cb4184c9` |
| 676 | `plans/review-work-p5-results-dir-count-b-s26.md` → `plans/archive/review-work-p5-results-dir-count-b-s26.md` | `review` | yes | — | 17 | `c62d534f2c71c6923a7f0ee5407822389f8fede655f7797378bd3a3313ee664b` |
| 677 | `plans/review-work-p5-snapshot-final-integrity-fix2-s24.md` → `plans/archive/review-work-p5-snapshot-final-integrity-fix2-s24.md` | `review` | yes | — | 14 | `92b6745044ab5c2ade8b6524f5094c71ccf4f693824e1af1f9d2ab3e3ae2064b` |
| 678 | `plans/review-work-p5-snapshot-final-recheck-s26.md` → `plans/archive/review-work-p5-snapshot-final-recheck-s26.md` | `review` | yes | — | 9 | `2e6e6a50cd5dba8266de69ce96a56771c8c8a4b59f2a9032ba9307b61efca177` |
| 679 | `plans/review-work-p5-snapshot-integrity-s26.md` → `plans/archive/review-work-p5-snapshot-integrity-s26.md` | `review` | yes | — | 23 | `ec6a263d2b3de3c5678355187e6248ee4b52e87a8179a398c7669e420951b98a` |
| 680 | `plans/review-work-p5-snapshot-integrity-verify-s26.md` → `plans/archive/review-work-p5-snapshot-integrity-verify-s26.md` | `review` | yes | — | 7 | `4c6d533256a197061c8aca64c973378d5b86bf77f998bc3d8d188f7fba494bcb` |
| 681 | `plans/review-work-p5-snapshot-missing-extra-s24.md` → `plans/archive/review-work-p5-snapshot-missing-extra-s24.md` | `review` | yes | — | 8 | `0f6bb2061dbd438d3f26bf558cb9c271dcbf948ef94ffced949fb079c549d1c7` |
| 682 | `plans/review-work-p5-tests-atto_benchmark-h-s26.md` → `plans/archive/review-work-p5-tests-atto_benchmark-h-s26.md` | `review` | yes | — | 12 | `2ff9f41f2801f3ede8d4bf56339e70bb42b80576c7d5bfed4b1dd496025969a1` |
| 683 | `plans/review-work-p5-tests-benchmark_base_dir_cleanup-h-s26.md` → `plans/archive/review-work-p5-tests-benchmark_base_dir_cleanup-h-s26.md` | `review` | yes | — | 15 | `a425cfcf0e8b39019177f9aaa44426f8137d47c4cfde3d6c7f751367e5a54f9c` |
| 684 | `plans/review-work-p5-tests-bridge-l-s26.md` → `plans/archive/review-work-p5-tests-bridge-l-s26.md` | `review` | yes | — | 15 | `c75896739ec0a4137831e31fea8c2888cd8b4c60b6888b270eed43e7dad5cc38` |
| 685 | `plans/review-work-p5-tests-ced-l-s26.md` → `plans/archive/review-work-p5-tests-ced-l-s26.md` | `review` | yes | — | 13 | `e94732b1d40f999763bb309c260ccf1b0716a0d79071d77e1404aba6c7a21389` |
| 686 | `plans/review-work-p5-tests-cli-h-s26.md` → `plans/archive/review-work-p5-tests-cli-h-s26.md` | `review` | yes | — | 26 | `5e8371fa3a35ff384aa2fa61eb169945ff39f91c2a10674851c9f6a90e8efc9c` |
| 687 | `plans/review-work-p5-tests-cli-m-s26.md` → `plans/archive/review-work-p5-tests-cli-m-s26.md` | `review` | yes | — | 12 | `2212ef60a467bea67061a0552dfb8addc43887471e1717535dab8270e0166f34` |
| 688 | `plans/review-work-p5-tests-encoder-n-s26.md` → `plans/archive/review-work-p5-tests-encoder-n-s26.md` | `review` | yes | — | 16 | `b8eff3a53c5e1abd772335617bc063232be0d7707735efa840c0ce67e3dcb1e5` |
| 689 | `plans/review-work-p5-tests-exhaustive_search-h-s26.md` → `plans/archive/review-work-p5-tests-exhaustive_search-h-s26.md` | `review` | yes | — | 12 | `d22ee8605c8ff2cf9e5815a311a49316b226f678e8fc2618dc77445756b339af` |
| 690 | `plans/review-work-p5-tests-facts-p-s26.md` → `plans/archive/review-work-p5-tests-facts-p-s26.md` | `review` | yes | — | 15 | `36fa00e0d6b3af072c35886d9ec6463ae959851f18fffac86c1803717a6bc1b2` |
| 691 | `plans/review-work-p5-tests-llm-h-s26.md` → `plans/archive/review-work-p5-tests-llm-h-s26.md` | `review` | yes | — | 15 | `07e2460839d3c73a5f0b078e32d0a0599457008703065bba28cccf4a54a9948e` |
| 692 | `plans/review-work-p5-tests-llm-l-s26.md` → `plans/archive/review-work-p5-tests-llm-l-s26.md` | `review` | yes | — | 15 | `ea30989cdafd11bb8f67efbf7504e0ffb55ae062707e6c73a8a11428a0c3e89c` |
| 693 | `plans/review-work-p5-tests-mcp-l-s26.md` → `plans/archive/review-work-p5-tests-mcp-l-s26.md` | `review` | yes | — | 15 | `e9c07615d49301fec6c6f96ae00dd56b23fc75115931bbbd3f1061c83add3d5a` |
| 694 | `plans/review-work-p5-tests-parity-locator-m-s26.md` → `plans/archive/review-work-p5-tests-parity-locator-m-s26.md` | `review` | yes | — | 15 | `ecc3cfd09ca85aa84c4f336f24cfaa62e360bfc3bc5b2a9a341b18a20d03fa4a` |
| 695 | `plans/review-work-p5-tests-pref-comp-q-s26.md` → `plans/archive/review-work-p5-tests-pref-comp-q-s26.md` | `review` | yes | — | 16 | `cb15baadd0b05a11c77155d093fb3e5aab00ab1433c1b471ffe716aa18283338` |
| 696 | `plans/review-work-p5-tests-pref_comparison-h-s26.md` → `plans/archive/review-work-p5-tests-pref_comparison-h-s26.md` | `review` | yes | — | 15 | `8d5fd63b086fc725aafd4bb6afafe98f15002e08d6e808475c032900b9d1ecb4` |
| 697 | `plans/review-work-p5-tests-recall-l-s26.md` → `plans/archive/review-work-p5-tests-recall-l-s26.md` | `review` | yes | — | 28 | `1771117279c9a4cc2707c5aaf17d9b5111569661dca43cd398ddcf550e33fdd7` |
| 698 | `plans/review-work-p5-tests-retrieval_v4-r-s26.md` → `plans/archive/review-work-p5-tests-retrieval_v4-r-s26.md` | `review` | yes | — | 31 | `2db8f4b54ee0cfe581de476fdca0ecfd3e94efdcacc8667f4ba8bda2a1547b93` |
| 699 | `plans/review-work-p5-tests-runfilter-i-s26.md` → `plans/archive/review-work-p5-tests-runfilter-i-s26.md` | `review` | yes | — | 15 | `d29489ff585a45fd80b47a4983fc67e7487e2fbce08b3249bd7f3ae77ba3495c` |
| 700 | `plans/review-work-p5-tests-storage-i-s26.md` → `plans/archive/review-work-p5-tests-storage-i-s26.md` | `review` | yes | — | 15 | `7bcd67bc7a3f331f47cb3e89bdf462dedf6c1713d3ae248aabf28c94f30cfe50` |
| 701 | `plans/review-work-p5-tests-storage-r-s26.md` → `plans/archive/review-work-p5-tests-storage-r-s26.md` | `review` | yes | — | 17 | `ec3a62614921ca63ea7b948d568beb0867b5b1f9057e65beab47d764d03ae918` |
| 702 | `plans/review-work-p5-wording-s26.md` → `plans/archive/review-work-p5-wording-s26.md` | `review` | yes | — | 20 | `fa968d30bf8cc411177c54260c80df80dc12eeeef47f088c1f20848a2070002c` |
| 703 | `plans/review-work-p6-archive-prep-candidates-au-s26.md` → `plans/archive/review-work-p6-archive-prep-candidates-au-s26.md` | `review` | yes | — | 37 | `7510b65f3178ff1f6a40c20effb33e13fcbc663cfd5db050563fdf54e5ccf81b` |
| 704 | `plans/review-work-p6-archive-prep-candidates-fix-s27.md` → `plans/archive/review-work-p6-archive-prep-candidates-fix-s27.md` | `review` | yes | — | 30 | `82f8ae2317a301f03f5238f300bed3d0536d915f5ef8260b53672018aeb14a20` |
| 705 | `plans/review-work-p6-archive-prep-lines-ar-s26.md` → `plans/archive/review-work-p6-archive-prep-lines-ar-s26.md` | `review` | yes | — | 17 | `e1ff7ce32f12f508620b5460a5011cc7506c44378c0140fe21cc2a7246fcb4e7` |
| 706 | `plans/review-work-p6-archive-summary-prep-s23-lines-au-s26.md` → `plans/archive/review-work-p6-archive-summary-prep-s23-lines-au-s26.md` | `review` | yes | — | 11 | `cbbc1a114905b6a5c3e1306aaabf9c1c7559e2db688ff9f085478981d89f524b` |
| 707 | `plans/review-work-p6-c1-baseline-counts-s26.md` → `plans/archive/review-work-p6-c1-baseline-counts-s26.md` | `review` | yes | — | 12 | `29f2c2a19007789434482946268a80029c56aa9ccb0b97fb3ca684331c2e4268` |
| 708 | `plans/review-work-p6-c1-baseline-s26.md` → `plans/archive/review-work-p6-c1-baseline-s26.md` | `review` | yes | — | 15 | `dafb762a05c565ac11010de6e4a1881c1ae49ca3553ce75ac7dc054c3640259d` |
| 709 | `plans/review-work-p6-c1-census-check-s26.md` → `plans/archive/review-work-p6-c1-census-check-s26.md` | `review` | yes | — | 12 | `e8e3000149ad2bd8d37ea3b464a75d86d9ea8e8f34bcf4ca5a3dba232a59c710` |
| 710 | `plans/review-work-p6-c1-checklist-check-b-s26.md` → `plans/archive/review-work-p6-c1-checklist-check-b-s26.md` | `review` | yes | — | 27 | `d6dfd66b0b3aaf3ceef0f3ea6dd0fc45ae9578765bf0571460cbbfcc2ac6777e` |
| 711 | `plans/review-work-p6-c1-exec-draft-lines-ar-s26.md` → `plans/archive/review-work-p6-c1-exec-draft-lines-ar-s26.md` | `review` | yes | — | 15 | `0480e1cd220d8fbd0c80e612510e2d28b3f29c5730adcaa77bfcd3db656fc224` |
| 712 | `plans/review-work-p6-c1-exec-draft-s24-lines-as-s26.md` → `plans/archive/review-work-p6-c1-exec-draft-s24-lines-as-s26.md` | `review` | yes | — | 13 | `945241224ec68719c609cbe7361761b94493a7b91fb604bf3e29566ee4bb8a18` |
| 713 | `plans/review-work-p6-c1-exec-plan-draft-verify-s24.md` → `plans/archive/review-work-p6-c1-exec-plan-draft-verify-s24.md` | `review` | yes | — | 17 | `bdc539f6f7cc2b41fc771471a1b9284b79f533aaa4d5fa5c016713a359436068` |
| 714 | `plans/review-work-p6-c1-exec-plan-link-audit-s24.md` → `plans/archive/review-work-p6-c1-exec-plan-link-audit-s24.md` | `review` | yes | — | 9 | `fa1c52fb648b140a830d1b71b4b348933582220b33b68ed566e3c1062932cd51` |
| 715 | `plans/review-work-p6-c1-exec-plan-link-audit-s25.md` → `plans/archive/review-work-p6-c1-exec-plan-link-audit-s25.md` | `review` | yes | — | 24 | `9cfb7779cb0d92f240984ab39c193e6e8c916845d3746f12f8796ee517b2ce01` |
| 716 | `plans/review-work-p6-c1-fail-breakdown-s26.md` → `plans/archive/review-work-p6-c1-fail-breakdown-s26.md` | `review` | yes | — | 41 | `215bf43140f146c49e4c5633b52b74c8bc15c813d5b828202cecb0b8443c03c0` |
| 717 | `plans/review-work-p6-c1-link-fail-list-s26.md` → `plans/archive/review-work-p6-c1-link-fail-list-s26.md` | `review` | yes | — | 25 | `35babfc61588ce9e4c82fd75947635a28ec1dba8c86f4b10f2e51a81040ec8bd` |
| 718 | `plans/review-work-p6-c1-path-check-s26.md` → `plans/archive/review-work-p6-c1-path-check-s26.md` | `review` | yes | — | 20 | `3331e3fc9bf3a4ddfa2a30f43d68d9772d53d1ed6651048705e9fb98b5f56199` |
| 719 | `plans/review-work-p6-c1-readme-zero-link-proof-s24.md` → `plans/archive/review-work-p6-c1-readme-zero-link-proof-s24.md` | `review` | yes | — | 9 | `711c01d1b9ea7202b8908c657c1f6023c62f5163b6cafee3ec62a238c5fadc7c` |
| 720 | `plans/review-work-p6-c2-approval-status-s26.md` → `plans/archive/review-work-p6-c2-approval-status-s26.md` | `review` | yes | — | 47 | `78b14c1bfc194a5141af277862efd069a239b6cfc798c8f5ea240a2d92176ad2` |
| 721 | `plans/review-work-p6-c2-gemini-audit-check-r-s26.md` → `plans/archive/review-work-p6-c2-gemini-audit-check-r-s26.md` | `review` | yes | — | 16 | `a3970cfe937b1f9e58ac360912fa71ee68b71edd8847124fde65eee5f560d1a9` |
| 722 | `plans/review-work-p6-c2-latest-check-fix-s26.md` → `plans/archive/review-work-p6-c2-latest-check-fix-s26.md` | `review` | yes | — | 36 | `fdd30ffe352caf018f1b0e9cae18760c06b14b1d60b42f3cb79927f3d67a04ab` |
| 723 | `plans/review-work-p6-c2-latest-check-s26.md` → `plans/archive/review-work-p6-c2-latest-check-s26.md` | `review` | yes | — | 45 | `c5f7508ee901c237c197d48bf3c62dc879f47a1dbd49c23b1184c26661075023` |
| 724 | `plans/review-work-p6-c2-latest-facts-fix-s26.md` → `plans/archive/review-work-p6-c2-latest-facts-fix-s26.md` | `review` | yes | — | 17 | `5f0de3d2c711be115765b748dbd2108443d3442b147652779e8b153e1bb1ae9e` |
| 725 | `plans/review-work-p6-c2-latest-facts-s26.md` → `plans/archive/review-work-p6-c2-latest-facts-s26.md` | `review` | yes | — | 25 | `838155989659c7b64f937c2048e942884c06ebaeb9f9ffd785c19f21bc60cfa7` |
| 726 | `plans/review-work-p6-c2-live-verify-s25.md` → `plans/archive/review-work-p6-c2-live-verify-s25.md` | `review` | yes | — | 85 | `81d0b69fcf50eda54e61bab7198cfea1077b142e406d84b8cf7e040cae5839e1` |
| 727 | `plans/review-work-p6-c2-q2-check-s26.md` → `plans/archive/review-work-p6-c2-q2-check-s26.md` | `review` | yes | — | 22 | `232216033b2f37c3b63eed8912241e36e7b9f79887607301028319fc14b492cc` |
| 728 | `plans/review-work-p6-c2-q2-facts-fix-s26.md` → `plans/archive/review-work-p6-c2-q2-facts-fix-s26.md` | `review` | yes | — | 49 | `eae963709220ec67ee98d49ce926c7ecb89cbc398a7186efcf19756d527d459a` |
| 729 | `plans/review-work-p6-c2-q2-facts-s26.md` → `plans/archive/review-work-p6-c2-q2-facts-s26.md` | `review` | yes | — | 31 | `ffe6683e87e9cdafe1db897a39c471724eafa027fb1c8f960abf4bd3be9ac270` |
| 730 | `plans/review-work-p6-c2-q2-files-fix-s26.md` → `plans/archive/review-work-p6-c2-q2-files-fix-s26.md` | `review` | yes | — | 12 | `8498ea61cd1ff55410b792209f7282aa0ac3f49442272faa1feb17054f2a34c5` |
| 731 | `plans/review-work-p6-c2-q2-fix3-live-verify-s24.md` → `plans/archive/review-work-p6-c2-q2-fix3-live-verify-s24.md` | `review` | yes | — | 21 | `5e59604ee0c92fe9ba6bb06e670782d986515d68c9035b0e91f018acbda7342a` |
| 732 | `plans/review-work-p6-c2-q2-fix3-prep-s24.md` → `plans/archive/review-work-p6-c2-q2-fix3-prep-s24.md` | `review` | yes | — | 12 | `a654b1b4f9196bbc49687370479b2424378f4c24b6d1f275f18c258d44797b60` |
| 733 | `plans/review-work-p6-c2-q2-path-count-s26.md` → `plans/archive/review-work-p6-c2-q2-path-count-s26.md` | `review` | yes | — | 13 | `6733e7fc2c3d827c072fb008dee395ee35a894bc3fdf3bb3f49f7671087a8578` |
| 734 | `plans/review-work-p6-c2-q5-facts-verify-s26.md` → `plans/archive/review-work-p6-c2-q5-facts-verify-s26.md` | `review` | yes | — | 24 | `9cd84bb096817ea4d8c29f7afa8f82791cf31ea6ea981e9f2ac7aa34180056f1` |
| 735 | `plans/review-work-p6-c2-q5-line-count-s26.md` → `plans/archive/review-work-p6-c2-q5-line-count-s26.md` | `review` | yes | — | 13 | `a7cb9df1d46e7d26a80512a59b500ac28fd0a51ba929476c7b1bc6e828b1358c` |
| 736 | `plans/review-work-p6-c2-q5-readme-state-s26.md` → `plans/archive/review-work-p6-c2-q5-readme-state-s26.md` | `review` | yes | — | 7 | `b2f8593cf809e325f40ec10da49cbadedcd1f2b231357804ea5ea1b73063d552` |
| 737 | `plans/review-work-p6-c2-q5-state-s26.md` → `plans/archive/review-work-p6-c2-q5-state-s26.md` | `review` | yes | — | 20 | `3aa0956b244d781ba40eeb2ea7691c9ccac8d33dad0da6135fd3a6ca1925c0ae` |
| 738 | `plans/review-work-p6-c2-vote-detail-check-j-s26.md` → `plans/archive/review-work-p6-c2-vote-detail-check-j-s26.md` | `review` | yes | — | 15 | `58ef63b6caba4671bc4a12474664d38760f2d99402d822d4515003f34bc94ef7` |
| 739 | `plans/review-work-p6-c3-archive-pairing-audit-s24.md` → `plans/archive/review-work-p6-c3-archive-pairing-audit-s24.md` | `review` | yes | — | 19 | `6e2ebdc32be6c0f33a5d3021c4770c439e1486818caf3503fbf0ba1ecd9373c0` |
| 740 | `plans/review-work-p6-c3-archive-pairing-fix-s25.md` → `plans/archive/review-work-p6-c3-archive-pairing-fix-s25.md` | `review` | yes | — | 11 | `1624f1badd5f3a8dc6624fc7c56bbee0411848cf98301c2f8a34930134a296f7` |
| 741 | `plans/review-work-p6-c3-archive-pairing-fix2-s25.md` → `plans/archive/review-work-p6-c3-archive-pairing-fix2-s25.md` | `review` | yes | — | 11 | `27c774617a68f9abd9302a9153e87521d32d59b70d9c9642013e99eda4a528c9` |
| 742 | `plans/review-work-p6-c3-census-script-s24.md` → `plans/archive/review-work-p6-c3-census-script-s24.md` | `review` | yes | — | 13 | `1e60cd3807c245f307db645c475abb3ea6ade613d2ed0ac9b31533f006e5032e` |
| 743 | `plans/review-work-p6-c3-census-verify-s26.md` → `plans/archive/review-work-p6-c3-census-verify-s26.md` | `review` | yes | — | 17 | `e17b029453986ed39de1097aa39cf93281eeaf18c0cc59ad8f3e28693f0290cc` |
| 744 | `plans/review-work-p6-c3-checklist-check-b-s26.md` → `plans/archive/review-work-p6-c3-checklist-check-b-s26.md` | `review` | yes | — | 23 | `1541c4e02ec9a499fe8854a35d810f407af79b12f4e27c69275694a4b8e5e4e0` |
| 745 | `plans/review-work-p6-c3-control-files-fix-s25.md` → `plans/archive/review-work-p6-c3-control-files-fix-s25.md` | `review` | yes | — | 20 | `862e14ecfb3e3de96d3660969f42dde28f1cdc20f255b97d170328f3c3b5e153` |
| 746 | `plans/review-work-p6-c3-control-files-s25.md` → `plans/archive/review-work-p6-c3-control-files-s25.md` | `review` | yes | — | 20 | `75b09b4c9d407653fdfa575530338c4fd2fcfed4850bf30145ae43359f2e5a54` |
| 747 | `plans/review-work-p6-c3-control-verify-fix-s26.md` → `plans/archive/review-work-p6-c3-control-verify-fix-s26.md` | `review` | yes | — | 21 | `47b47e30070acd1a1570cceea7d4b9a73a6f223c66ff1b82688b19322f75014c` |
| 748 | `plans/review-work-p6-c3-control-verify-s26.md` → `plans/archive/review-work-p6-c3-control-verify-s26.md` | `review` | yes | — | 23 | `c3d5f2a08f5b38cd4b4dc10c595ab4c321a137037c43c7d4f0ad52463f4a259a` |
| 749 | `plans/review-work-p6-c3-exec-draft-lines-ar-s26.md` → `plans/archive/review-work-p6-c3-exec-draft-lines-ar-s26.md` | `review` | yes | — | 19 | `58c2f95bc0dfa576f9c945c4885be6a772ae687941e01b1de45822e8e75287b7` |
| 750 | `plans/review-work-p6-c3-exec-draft-s24-headings-as-s26.md` → `plans/archive/review-work-p6-c3-exec-draft-s24-headings-as-s26.md` | `review` | yes | — | 16 | `027ee8d07d4f701cb1bfaea7a63b37c953b9dddc6a17cf33b20d73b28b0a15b4` |
| 751 | `plans/review-work-p6-c3-move-checklist-s25.md` → `plans/archive/review-work-p6-c3-move-checklist-s25.md` | `review` | yes | — | 16 | `f0296a569736ea3dc2567667c26243df5a511823c805c1be34156376e28ae142` |
| 752 | `plans/review-work-p6-c3-move-set-s26.md` → `plans/archive/review-work-p6-c3-move-set-s26.md` | `review` | yes | — | 9 | `e8a3b5d07a1afff8024f7f1e13c8196578e4927b3eee8e9c043f823682befb6c` |
| 753 | `plans/review-work-p6-c3-movecheck-facts-s26.md` → `plans/archive/review-work-p6-c3-movecheck-facts-s26.md` | `review` | yes | — | 41 | `8c47978f1e3091e0cf16fca9408d8857cab1c5cf518e493c7e44960850e9f8c1` |
| 754 | `plans/review-work-p6-c3-moves-check-fix-s26.md` → `plans/archive/review-work-p6-c3-moves-check-fix-s26.md` | `review` | yes | — | 17 | `b5bf7619d938f7f7fffaf53a1f50dd0a5f2b1ef49e381ce8960da506c330dd7c` |
| 755 | `plans/review-work-p6-c3-moves-check-s26.md` → `plans/archive/review-work-p6-c3-moves-check-s26.md` | `review` | yes | — | 17 | `bea923f6ff4cf3239dc3d4dc37af8ae624488ad975a200775f2da25aff1f8061` |
| 756 | `plans/review-work-p6-c3-moveset-verify-s26.md` → `plans/archive/review-work-p6-c3-moveset-verify-s26.md` | `review` | yes | — | 35 | `0311e14c6a9bcfea14e2ff0aff410c12da4f66e03f6d2843e59b24c3d03cf49f` |
| 757 | `plans/review-work-p6-c4-addendum-hash-s26.md` → `plans/archive/review-work-p6-c4-addendum-hash-s26.md` | `review` | yes | — | 11 | `6b6b6ed36181a0e95316b66852f502071affcd2563880f284d98575c43190797` |
| 758 | `plans/review-work-p6-c4-addendum-target-fix-s25.md` → `plans/archive/review-work-p6-c4-addendum-target-fix-s25.md` | `review` | yes | — | 50 | `5564d57daeb7d5c3bfc423b99eb059695fd33c43bce095e65295c309ee50dec3` |
| 759 | `plans/review-work-p6-c4-addendum-target-s25.md` → `plans/archive/review-work-p6-c4-addendum-target-s25.md` | `review` | yes | — | 22 | `8012b3e1839bd133aeec4003993c5f87b289956048e7558a324f21472258a838` |
| 760 | `plans/review-work-p6-c4-addendum-targets-fix-s26.md` → `plans/archive/review-work-p6-c4-addendum-targets-fix-s26.md` | `review` | yes | — | 12 | `7931d3add64c41c5e410a351c9bfcb690cd4c3dd2a21489033bf9b8b47c03fc2` |
| 761 | `plans/review-work-p6-c4-addendum-verify-fix-s24.md` → `plans/archive/review-work-p6-c4-addendum-verify-fix-s24.md` | `review` | yes | — | 12 | `6e410b8b671da6183173af840f974d95f3c77834ce59c0563feb9b1c1340f025` |
| 762 | `plans/review-work-p6-c4-addendum-verify-s24.md` → `plans/archive/review-work-p6-c4-addendum-verify-s24.md` | `review` | yes | — | 13 | `1b6072ac343f9fd5bda350aec529eb3d314cacc13e1feb6d790445efb3ba0dff` |
| 763 | `plans/review-work-p6-c4-approved-checklist-diff-s24.md` → `plans/archive/review-work-p6-c4-approved-checklist-diff-s24.md` | `review` | yes | — | 21 | `8cc70469bb9e525fe539cc6371d8129489115399535867a32b43435edf51c5e7` |
| 764 | `plans/review-work-p6-c4-c5-residual-s27.md` → `plans/archive/review-work-p6-c4-c5-residual-s27.md` | `review` | yes | — | 34 | `e54efbdb5866c2ea63dbd152b39db2f1ace724578e7c93c1c0d87ffc3660b78c` |
| 765 | `plans/review-work-p6-c4-checklist-check-b-s26.md` → `plans/archive/review-work-p6-c4-checklist-check-b-s26.md` | `review` | yes | — | 39 | `d6d6e83f0f699c3f71913b19d7baaf30f2085197de3a2c26cd6206af639a5be1` |
| 766 | `plans/review-work-p6-c4-checklist-status-fix-s24.md` → `plans/archive/review-work-p6-c4-checklist-status-fix-s24.md` | `review` | yes | — | 16 | `690918d862eac099282e86413917b5bf27e081964f1d6847f3602b2260fca3e7` |
| 767 | `plans/review-work-p6-c4-checklist-status-s24.md` → `plans/archive/review-work-p6-c4-checklist-status-s24.md` | `review` | yes | — | 13 | `cc46ac83495a179c5153058451c5b06f49a178edb6f51a99aee47e874567b9a1` |
| 768 | `plans/review-work-p6-c4-d5-auth-s26.md` → `plans/archive/review-work-p6-c4-d5-auth-s26.md` | `review` | yes | — | 22 | `b84747dd8286f7fa827da529f207cade945933d669e1ab0a1154882048ee43ab` |
| 769 | `plans/review-work-p6-c4-d5-block-s26.md` → `plans/archive/review-work-p6-c4-d5-block-s26.md` | `review` | yes | — | 13 | `8f2899222f27704228f8fafb2fa2dc698ec81268243859c941d8289b39a31637` |
| 770 | `plans/review-work-p6-c4-d5-map-check-f-s26.md` → `plans/archive/review-work-p6-c4-d5-map-check-f-s26.md` | `review` | yes | — | 15 | `08dae74ba99e5e71ad24373d0dae43b5f63824a98b9b9a797c6bad18cade3ebb` |
| 771 | `plans/review-work-p6-c4-rewrite-fix2-check-k-s26.md` → `plans/archive/review-work-p6-c4-rewrite-fix2-check-k-s26.md` | `review` | yes | — | 12 | `3050b4e469d7df172968e642874f52ba01807ca929338ef9d2e366dd222d4e91` |
| 772 | `plans/review-work-p6-c4-rewrite-fix3-prep-note-s24.md` → `plans/archive/review-work-p6-c4-rewrite-fix3-prep-note-s24.md` | `review` | yes | — | 11 | `86f82d8d34d740983700dc5e0e40c4490073a2be7578909bf426a4fbbccade4b` |
| 773 | `plans/review-work-p6-c4-route-check-s26.md` → `plans/archive/review-work-p6-c4-route-check-s26.md` | `review` | yes | — | 67 | `2de8caa639e8d0645704c58511f912df4225001ce0f6f9d18f4ff293af520018` |
| 774 | `plans/review-work-p6-c4-route-verify-fix-s26.md` → `plans/archive/review-work-p6-c4-route-verify-fix-s26.md` | `review` | yes | — | 7 | `bf6ce4c6f8bb919e8db75c7063294fc51f3a12b2654298ffcff7a6a6358c97b7` |
| 775 | `plans/review-work-p6-c4-route-verify-s26.md` → `plans/archive/review-work-p6-c4-route-verify-s26.md` | `review` | yes | — | 13 | `c0cef41aac04f12aa57f15deba4410b7471c9721087fa77fc507dd99fc0ab787` |
| 776 | `plans/review-work-p6-c4-strict-link-gate-audit-s24.md` → `plans/archive/review-work-p6-c4-strict-link-gate-audit-s24.md` | `review` | yes | — | 15 | `dd719a212b8f8dad304a27890919450721932ae6476f8525b168ab14e7a9dcf1` |
| 777 | `plans/review-work-p6-c4-targets-s26.md` → `plans/archive/review-work-p6-c4-targets-s26.md` | `review` | yes | — | 12 | `20578c841c84e614259b934131aecde680d829713593642c25e77e4ec8ee1216` |
| 778 | `plans/review-work-p6-c4-validator-route-draft-verify-s24.md` → `plans/archive/review-work-p6-c4-validator-route-draft-verify-s24.md` | `review` | yes | — | 20 | `f19337b7569c16540481309713787269f62d8a7e3d81ea0faf5353ad68a34b27` |
| 779 | `plans/review-work-p6-c5-audit-trail-prep-s24.md` → `plans/archive/review-work-p6-c5-audit-trail-prep-s24.md` | `review` | yes | — | 15 | `3f49893b560f8f6ec10e2e685a82e48f30c89507c90d0b02f00353cbeeabedff` |
| 780 | `plans/review-work-p6-c5-exec-draft-lines-ar-s26.md` → `plans/archive/review-work-p6-c5-exec-draft-lines-ar-s26.md` | `review` | yes | — | 19 | `5b0f4bd537c5720858c9202f90178d3561dd0968045783c01542a25808551820` |
| 781 | `plans/review-work-p6-c5-final-s26.md` → `plans/archive/review-work-p6-c5-final-s26.md` | `review` | yes | — | 22 | `b95d104db63e9095965a70af5d7cb3c6d00fa3369cc0c320b3aaa5d4f4055e1c` |
| 782 | `plans/review-work-p6-c6-c7-final-s26.md` → `plans/archive/review-work-p6-c6-c7-final-s26.md` | `review` | yes | — | 13 | `35c0951077c18670d9e3f8b1eafcce4a9b64b1374fd10728c5960eff3bc20d86` |
| 783 | `plans/review-work-p6-c6-exec-checklist-s24-lines-at-s26.md` → `plans/archive/review-work-p6-c6-exec-checklist-s24-lines-at-s26.md` | `review` | yes | — | 13 | `1f54cdff4401535a2f3241495d48bca36794354aaf3393666ac93e7661ed68d7` |
| 784 | `plans/review-work-p6-c6-status-s25.md` → `plans/archive/review-work-p6-c6-status-s25.md` | `review` | yes | — | 25 | `3dd98ec10e241270be59b7096c1f8b83b07bdbf001fa005f9992f5deeca62551` |
| 785 | `plans/review-work-p6-c7-approval-status-s26.md` → `plans/archive/review-work-p6-c7-approval-status-s26.md` | `review` | yes | — | 17 | `bf904720ae8db0f53034cbade543415f6032e674c70f4794596dc8ddfa06ffe1` |
| 786 | `plans/review-work-p6-c7-fix2-check-r-s26.md` → `plans/archive/review-work-p6-c7-fix2-check-r-s26.md` | `review` | yes | — | 48 | `5aed0e7c27d592bd629448d2d20263c2678d486a0f5c5f463ca83ba6a8a70549` |
| 787 | `plans/review-work-p6-c7-fix3-check-h-s26.md` → `plans/archive/review-work-p6-c7-fix3-check-h-s26.md` | `review` | yes | — | 47 | `bf7064d352d9e3192c1d24f5f9d57f4786839f88114221f885fce494a816ca14` |
| 788 | `plans/review-work-p6-c7-fix4-prep-note-fix-s24.md` → `plans/archive/review-work-p6-c7-fix4-prep-note-fix-s24.md` | `review` | yes | — | 14 | `bde47658209df7501e6f37815f58bceb0331d4f11ebc956489d311dd0b6b3bd8` |
| 789 | `plans/review-work-p6-c7-fix4-prep-note-s24.md` → `plans/archive/review-work-p6-c7-fix4-prep-note-s24.md` | `review` | yes | — | 12 | `8656477cdde40ee0ea0e8f7058d7b7725937fb390b3c72a2befd6877c2955a59` |
| 790 | `plans/review-work-p6-c7-gaps-s26.md` → `plans/archive/review-work-p6-c7-gaps-s26.md` | `review` | yes | — | 20 | `3907ee694461f9c2fed429031d7cf5942ea4856ac748040005f05ff9de45a48e` |
| 791 | `plans/review-work-p6-exec-plan-headings-ap-s26.md` → `plans/archive/review-work-p6-exec-plan-headings-ap-s26.md` | `review` | yes | — | 15 | `09ac7893e506e1163832cae134e490c851bff1a560c9a2b143589340abf2d3ab` |
| 792 | `plans/review-work-p6-exec-plan-refs-check-q-s26.md` → `plans/archive/review-work-p6-exec-plan-refs-check-q-s26.md` | `review` | yes | — | 12 | `b610328b65ebe00a2b3a7af51f40542a0a46a72341951e68e21c59cf240a2953` |
| 793 | `plans/review-work-p6-link-check-live-s25.md` → `plans/archive/review-work-p6-link-check-live-s25.md` | `review` | yes | — | 14 | `17c6c359820098bfad38aa67f4226dc79621dc3e4c45f6f10ad1165b158c0e70` |
| 794 | `plans/review-work-p6-readme-link-count-s25.md` → `plans/archive/review-work-p6-readme-link-count-s25.md` | `review` | yes | — | 24 | `c342e7d3893967b9a893b41f1d7f3093a09d2e06cfb617540e38e550d4165f9d` |
| 795 | `plans/review-work-p6-rulings-check-fix-s26.md` → `plans/archive/review-work-p6-rulings-check-fix-s26.md` | `review` | yes | — | 16 | `7cd3c5ff34337539deb1b4fd1972ec20ba9e800e5d4e6655f6146711a23575a9` |
| 796 | `plans/review-work-p6-rulings-check-s26.md` → `plans/archive/review-work-p6-rulings-check-s26.md` | `review` | yes | — | 12 | `36966f9f4b95b70199861521f48b8c5af44058599bd8f280a7916fefbb41de99` |
| 797 | `plans/work-db-lock-fix-finish-s33.md` → `plans/archive/work-db-lock-fix-finish-s33.md` | `work` | yes | — | 14 | `9d56546f53389bc9e0e8689ff0cd6fa2458ceacbb68c4d6f94df8f95ade09a8c` |
| 798 | `plans/work-db-lock-fix-report-corrections-s33.md` → `plans/archive/work-db-lock-fix-report-corrections-s33.md` | `work` | yes | — | 16 | `aeb3a40c37643b837a0a3c22052fb32d732ed8ac5ff00b04c736bf3bb3400b5d` |
| 799 | `plans/work-db-lock-fix-rereview-s33.md` → `plans/archive/work-db-lock-fix-rereview-s33.md` | `work` | yes | — | 12 | `aac105a7e5c55c4659a287baa8578a93ffa2f03238c5022a32b7ed3966e65428` |
| 800 | `plans/work-p5-approvals-ledger-fix-s26.md` → `plans/archive/work-p5-approvals-ledger-fix-s26.md` | `work` | yes | — | 75 | `6698d1b310f182ed3bfb8d64a5ab7ff24ff0d0dea1a8f1aeb1563d9a1fbefbbb` |
| 801 | `plans/work-p5-approvals-ledger-s26.md` → `plans/archive/work-p5-approvals-ledger-s26.md` | `work` | yes | — | 194 | `fd657a96645e5ca74e3258c8ef277b6fc6ba140dec3b603e5c6546b14678692a` |
| 802 | `plans/work-p5-auth-tests-g-s26.md` → `plans/archive/work-p5-auth-tests-g-s26.md` | `work` | yes | — | 50 | `f17c3c90020d28dd8295f1726209ebd495e89709fb5a07810719056f21f7e2d3` |
| 803 | `plans/work-p5-c1-approval-facts-bp-s26.md` → `plans/archive/work-p5-c1-approval-facts-bp-s26.md` | `work` | yes | — | 56 | `9c87c1d944d4f5d13e4268ea007ee5519950934cc28eaf107e419e557c7bf308` |
| 804 | `plans/work-p5-c1-approval-status-check-s26.md` → `plans/archive/work-p5-c1-approval-status-check-s26.md` | `work` | yes | — | 38 | `925457ada1e6c39e9e4d46d9c7834508bfbf6206f85bfe6f596e8f1d5e8590f3` |
| 805 | `plans/work-p5-c1-check-exit-s26.md` → `plans/archive/work-p5-c1-check-exit-s26.md` | `work` | yes | — | 52 | `ff2e0061945c4b50926c39118dc51f2e61781daadf410bc88d710abf1be10a82` |
| 806 | `plans/work-p5-c1-check-snapshot-check-s26.md` → `plans/archive/work-p5-c1-check-snapshot-check-s26.md` | `work` | yes | — | 49 | `0e599b3e9889056e27b7769659bb5809284eae6c8776e273b15419300d7bae88` |
| 807 | `plans/work-p5-c1-check-snapshot-s26.md` → `plans/archive/work-p5-c1-check-snapshot-s26.md` | `work` | yes | — | 81 | `425a4694379138954ee0cbf1d26e460062441a0372d221e8bd56c97bf0635fcc` |
| 808 | `plans/work-p5-c1-criteria-lines-aw-s26.md` → `plans/archive/work-p5-c1-criteria-lines-aw-s26.md` | `work` | yes | — | 74 | `e4fc8532d3122a6330ba059ae4c5d39f96f0ccb5e87c019fb3987f1f2df188c6` |
| 809 | `plans/work-p5-c1-criteria-quote-r-s26.md` → `plans/archive/work-p5-c1-criteria-quote-r-s26.md` | `work` | yes | — | 85 | `0171f099a915d088b999a6eedddec9d807c6128e937876ea696724fd9207456f` |
| 810 | `plans/work-p5-c1-evidence-check-az-fix-s26.md` → `plans/archive/work-p5-c1-evidence-check-az-fix-s26.md` | `work` | yes | — | 26 | `e39dbd9aa138da96de3cdc1c8241d63c0d2e79273ca1ca10c76059a0f6d86f89` |
| 811 | `plans/work-p5-c1-evidence-check-az-s26.md` → `plans/archive/work-p5-c1-evidence-check-az-s26.md` | `work` | yes | — | 74 | `9331d69d31c7a38e48025253177d81edd97c72eea23a92b63d480abe67dc499b` |
| 812 | `plans/work-p5-c1-evidence-facts-ar-s26.md` → `plans/archive/work-p5-c1-evidence-facts-ar-s26.md` | `work` | yes | — | 151 | `72890ce2ec02133e09e393abef3bdf321ec0f7721f58a433c5b82e8401f05705` |
| 813 | `plans/work-p5-c1-evidence-facts-co-s26.md` → `plans/archive/work-p5-c1-evidence-facts-co-s26.md` | `work` | yes | — | 41 | `b737d37f57b3b91aa36adb8855c4eedc6266d78ad13fb0481e50d62512e651bd` |
| 814 | `plans/work-p5-c1-evidence-facts-cx-s26.md` → `plans/archive/work-p5-c1-evidence-facts-cx-s26.md` | `work` | yes | — | 34 | `7734b3f33ba49665fb81c7af3eef4de48913145ea039265c810b046948732d56` |
| 815 | `plans/work-p5-c1-evidence-facts-dd-s26.md` → `plans/archive/work-p5-c1-evidence-facts-dd-s26.md` | `work` | yes | — | 33 | `ec68f207f35a550e7e8da6958817fe3095ab97bd6855eae118a3d084764111f1` |
| 816 | `plans/work-p5-c1-evidence-facts-eb-s26.md` → `plans/archive/work-p5-c1-evidence-facts-eb-s26.md` | `work` | yes | — | 37 | `2efa8a9e3e874072302ce1560016880272fd124935c1905c226b74a4af8995ec` |
| 817 | `plans/work-p5-c1-evidence-facts-ef-s26.md` → `plans/archive/work-p5-c1-evidence-facts-ef-s26.md` | `work` | yes | — | 34 | `84c1ac23836bc99933ba3a445eada0e9883a3d67366575430bba6aa2fa0db89f` |
| 818 | `plans/work-p5-c1-evidence-facts-ev-s26.md` → `plans/archive/work-p5-c1-evidence-facts-ev-s26.md` | `work` | yes | — | 36 | `85ae2424f14c3e516fb2895d24ceebc86c33242c298fe4669a1b277df47b352c` |
| 819 | `plans/work-p5-c1-evidence-facts-fn-s26.md` → `plans/archive/work-p5-c1-evidence-facts-fn-s26.md` | `work` | yes | — | 38 | `d6f1030a924f878c613c86fde37d4483fb1c028fbc9a7862c00f47a0a56551f1` |
| 820 | `plans/work-p5-c1-evidence-facts-id-s26.md` → `plans/archive/work-p5-c1-evidence-facts-id-s26.md` | `work` | yes | — | 38 | `b84875cf2a42fa0f052855a97ee809b0397f5bc3fd808b74668089c5a018c160` |
| 821 | `plans/work-p5-c1-evidence-facts-il-s26.md` → `plans/archive/work-p5-c1-evidence-facts-il-s26.md` | `work` | yes | — | 38 | `64ebdde425cbb420de4fb4ed105bd619f98424ed999abab0556315cd2f8877db` |
| 822 | `plans/work-p5-c1-evidence-facts-it-s26.md` → `plans/archive/work-p5-c1-evidence-facts-it-s26.md` | `work` | yes | — | 38 | `83bcd5a4d1a07990079d25a78d3dda09a129e452a0b8c0b13df40972daf2c633` |
| 823 | `plans/work-p5-c1-evidence-facts-jb-s26.md` → `plans/archive/work-p5-c1-evidence-facts-jb-s26.md` | `work` | yes | — | 39 | `6e8f342c98af459f215923c05393d609d61f453ca9a1ba9d9f2211ca415fbf9e` |
| 824 | `plans/work-p5-c1-evidence-facts-kc-s26.md` → `plans/archive/work-p5-c1-evidence-facts-kc-s26.md` | `work` | yes | — | 41 | `80a60b24b6bbc0787ff452dab2bbc3c0c4f8cdfdc2f27df0ecaa3d2e058c3f17` |
| 825 | `plans/work-p5-c1-evidence-facts-ko-s26.md` → `plans/archive/work-p5-c1-evidence-facts-ko-s26.md` | `work` | yes | — | 41 | `7879d2ccd56fadc46058fc403b91bfd496366ad8d50110f10602f914ab5ae253` |
| 826 | `plans/work-p5-c1-evidence-facts-ld-s26.md` → `plans/archive/work-p5-c1-evidence-facts-ld-s26.md` | `work` | yes | — | 39 | `33974c9cd99a88dcfc2e5acebf51964ce8c669dfd732ea12a60a3e84182897ca` |
| 827 | `plans/work-p5-c1-evidence-facts-lu-s26.md` → `plans/archive/work-p5-c1-evidence-facts-lu-s26.md` | `work` | yes | — | 43 | `5ad708d59adff0c2c1f29b35088e623912cdede4cd9dda822f1424886124b61b` |
| 828 | `plans/work-p5-c1-evidence-facts-mg-s26.md` → `plans/archive/work-p5-c1-evidence-facts-mg-s26.md` | `work` | yes | — | 42 | `eaada75a54fb5841b3864dd17ca1391a631ab10bfa75da0d0e936705bbb44514` |
| 829 | `plans/work-p5-c1-evidence-facts-mm-s26.md` → `plans/archive/work-p5-c1-evidence-facts-mm-s26.md` | `work` | yes | — | 48 | `dc499cec1fe452c262b01b4b4d99a0000a49aa81af2655a435d6bfbd27bd498d` |
| 830 | `plans/work-p5-c1-evidence-facts-nn-s26.md` → `plans/archive/work-p5-c1-evidence-facts-nn-s26.md` | `work` | yes | — | 46 | `4105ba67a14e700e8b06e6096af5133494f41009ce505f0ba8b92951741456b4` |
| 831 | `plans/work-p5-c1-evidence-facts-nt-s26.md` → `plans/archive/work-p5-c1-evidence-facts-nt-s26.md` | `work` | yes | — | 46 | `0794792d60bf0b8863bd12b6bdb33293e2012df46e629f92234616166a6e2feb` |
| 832 | `plans/work-p5-c1-evidence-facts-qd-s26.md` → `plans/archive/work-p5-c1-evidence-facts-qd-s26.md` | `work` | yes | — | 52 | `5beff2cbaef7adc0d5f729bba1bc400b38371409e97d55d986a92bbd65b29783` |
| 833 | `plans/work-p5-c1-evidence-facts-qv-s26.md` → `plans/archive/work-p5-c1-evidence-facts-qv-s26.md` | `work` | yes | — | 90 | `d8f038c9ed6497c1bcbe83f3c26bd77d5200c4e1011084ea596911577c58cc20` |
| 834 | `plans/work-p5-c1-evidence-facts-ra-s26.md` → `plans/archive/work-p5-c1-evidence-facts-ra-s26.md` | `work` | yes | — | 91 | `5e13a2ffe4f12e841b6fffc3baf7c54b1c6b3c77f6bb458ee69f7ec63501bc50` |
| 835 | `plans/work-p5-c1-evidence-facts-re-s26.md` → `plans/archive/work-p5-c1-evidence-facts-re-s26.md` | `work` | yes | — | 43 | `ba19b675b80200d51f6c12e2ab747a1fb0046996e879f1f8aaed99a66747e177` |
| 836 | `plans/work-p5-c1-evidence-facts-ri-s26.md` → `plans/archive/work-p5-c1-evidence-facts-ri-s26.md` | `work` | yes | — | 89 | `cd747b8d46ec68157f5b3e0910ca4363e2dd35b0474ddd51f9cff4c65b8149d7` |
| 837 | `plans/work-p5-c1-evidence-facts-rp-s26.md` → `plans/archive/work-p5-c1-evidence-facts-rp-s26.md` | `work` | yes | — | 99 | `ba7d31ee70f337fb4af81f946a838ad573cb6bbe4a44ff24b6e6f27ea30c267e` |
| 838 | `plans/work-p5-c1-evidence-facts-rr-s26.md` → `plans/archive/work-p5-c1-evidence-facts-rr-s26.md` | `work` | yes | — | 106 | `f98a03514713289174e5a6f9937a48ba7e3cf143530f3447d72f32da5c8485df` |
| 839 | `plans/work-p5-c1-evidence-facts-rs-s26.md` → `plans/archive/work-p5-c1-evidence-facts-rs-s26.md` | `work` | yes | — | 111 | `bbddcfa1bdefa72aa77fc6cc873004f119c07095378b49d919c51447d93e8c1e` |
| 840 | `plans/work-p5-c1-evidence-facts-rx-s26.md` → `plans/archive/work-p5-c1-evidence-facts-rx-s26.md` | `work` | yes | — | 107 | `3b4f21aa118a2e702c770a4141fefa5cee760893e19c41923063d0b02ef26152` |
| 841 | `plans/work-p5-c1-evidence-facts-sa-s26.md` → `plans/archive/work-p5-c1-evidence-facts-sa-s26.md` | `work` | yes | — | 22 | `8fc5fbb240cd788b401bb1849857a9092f5117015c1f432f91e9b3ab3625c2f9` |
| 842 | `plans/work-p5-c1-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c1-evidence-facts-sh-s26.md` | `work` | yes | — | 48 | `69fb1e4720fcb89e04566cd3f152937c9b0b4be291d7cd6304b217b68f557a2c` |
| 843 | `plans/work-p5-c1-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c1-evidence-facts-sk-s26.md` | `work` | yes | — | 49 | `a287bb58c356cef249b939aad12d446b944ffb7fb0c63134d1dae488527973f5` |
| 844 | `plans/work-p5-c1-evidence-facts-sm-s26.md` → `plans/archive/work-p5-c1-evidence-facts-sm-s26.md` | `work` | yes | — | 22 | `c401d65e8f23ab0b078ec5aabb9a2430fbd70b48b6f1ced2a61553134b190132` |
| 845 | `plans/work-p5-c1-evidence-facts-sn-s26.md` → `plans/archive/work-p5-c1-evidence-facts-sn-s26.md` | `work` | yes | — | 46 | `83a830700b17fe1066e52a49ab6a626159f74316ba698abfd82470a4cb846f02` |
| 846 | `plans/work-p5-c1-evidence-facts-sp-s26.md` → `plans/archive/work-p5-c1-evidence-facts-sp-s26.md` | `work` | yes | — | 22 | `7dfb0b6730794671590ebc5e0ab2f894ecc4f5d6878484b914ead66403572f27` |
| 847 | `plans/work-p5-c1-evidence-facts-sv-s26.md` → `plans/archive/work-p5-c1-evidence-facts-sv-s26.md` | `work` | yes | — | 22 | `6c3363f8337f36bf3101bc2711410ce3e6db636add9cdab059b9a3daaf61dc8a` |
| 848 | `plans/work-p5-c1-evidence-header-s-fix-s26.md` → `plans/archive/work-p5-c1-evidence-header-s-fix-s26.md` | `work` | yes | — | 33 | `c911e18e425804161ae961184fbfdb95ab577219440954b1374ab947d5bf30bd` |
| 849 | `plans/work-p5-c1-evidence-header-s-s26.md` → `plans/archive/work-p5-c1-evidence-header-s-s26.md` | `work` | yes | — | 32 | `95b182672c3d7d225e00b18a3459aed90c6a910391c595364d8d8af7bc3e6259` |
| 850 | `plans/work-p5-c1-evidence-verify-cb-s26.md` → `plans/archive/work-p5-c1-evidence-verify-cb-s26.md` | `work` | yes | — | 52 | `5af396006931e463a6cfc00c07a706467bccf0ffc4226310ad1a33f97193e081` |
| 851 | `plans/work-p5-c1-golden-check-fix-s25.md` → `plans/archive/work-p5-c1-golden-check-fix-s25.md` | `work` | yes | — | 77 | `71a7268484cbcb777e6873039bd4d6845b777c2a4a281380c061e7d05ff0edb6` |
| 852 | `plans/work-p5-c1-golden-dir-count-e-s26.md` → `plans/archive/work-p5-c1-golden-dir-count-e-s26.md` | `work` | yes | — | 19 | `4595981912feeaea5125a56be0f93acd3c610d2718565412e2e67bf34bb22163` |
| 853 | `plans/work-p5-c1-goldens-lines-q-s26.md` → `plans/archive/work-p5-c1-goldens-lines-q-s26.md` | `work` | yes | — | 73 | `ecd7bb71d64f4d4f1facbe34665373aaed77d176e12be6c0bbd7a94299fdf218` |
| 854 | `plans/work-p5-c1-header-lines-ah-s26.md` → `plans/archive/work-p5-c1-header-lines-ah-s26.md` | `work` | yes | — | 77 | `b631ac3ab348b2926b193a7a6ce7f2e268f6664d5c9aca7b3733df54ddde1dff` |
| 855 | `plans/work-p5-c1-inputs-facts-s26.md` → `plans/archive/work-p5-c1-inputs-facts-s26.md` | `work` | yes | — | 109 | `c75fd7cf3a5474767f505e311407a09b3cc0df1d145e175e1f399814fa640562` |
| 856 | `plans/work-p5-c1-inputs-fix-s25.md` → `plans/archive/work-p5-c1-inputs-fix-s25.md` | `work` | yes | — | 187 | `e6b20f423d081e47169260e0974e2de08d4a3822104bd8cb3da8bd9d7cc654e4` |
| 857 | `plans/work-p5-c1-inputs-verify-s26.md` → `plans/archive/work-p5-c1-inputs-verify-s26.md` | `work` | yes | — | 24 | `f8d3efb56c46987faee339b6db8b9439cb81c5a4c8a1070d1b7f706d34353586` |
| 858 | `plans/work-p5-c1-l1-10-bh-s26.md` → `plans/archive/work-p5-c1-l1-10-bh-s26.md` | `work` | yes | — | 40 | `32c45aef330b96da35971fc88b115107466e7264717703c6a527fda447ecf508` |
| 859 | `plans/work-p5-c1-l1-10-bo-s26.md` → `plans/archive/work-p5-c1-l1-10-bo-s26.md` | `work` | yes | — | 23 | `b416b023043de0b247ae1c7332d60d76c6caa1561a6f2b97a024f04610cb26f2` |
| 860 | `plans/work-p5-c1-l1-10-bx-s26.md` → `plans/archive/work-p5-c1-l1-10-bx-s26.md` | `work` | yes | — | 23 | `32b9415d6603bfba63a69265b6eb0e2b76140002dcfb9dcc443714d6a1bac758` |
| 861 | `plans/work-p5-c1-l1-10-cd-s26.md` → `plans/archive/work-p5-c1-l1-10-cd-s26.md` | `work` | yes | — | 110 | `4f2fdb9d08f34455463553000121eda6d0dcdff5f9f3c72fa50de646bbf7ccef` |
| 862 | `plans/work-p5-c1-l1-19-bk-s26.md` → `plans/archive/work-p5-c1-l1-19-bk-s26.md` | `work` | yes | — | 32 | `6a9cb916ecf88282dd9522699a0ff7216cc610fa1948b0454132ca9426a4d389` |
| 863 | `plans/work-p5-c1-l1-19-cb-s26.md` → `plans/archive/work-p5-c1-l1-19-cb-s26.md` | `work` | yes | — | 274 | `50b5ef3d1949c68c892298526b9e62a18c719f8a75fa25b48e7854f1b650e680` |
| 864 | `plans/work-p5-c1-l1-26-cp-s26.md` → `plans/archive/work-p5-c1-l1-26-cp-s26.md` | `work` | yes | — | 158 | `d543b470e92529e9acde19f1060becaebf4c105f024489c3ce0a75cfc98c0bca` |
| 865 | `plans/work-p5-c1-l1-26-ct-s26.md` → `plans/archive/work-p5-c1-l1-26-ct-s26.md` | `work` | yes | — | 39 | `2e9c185803f8084c082816f13104f3aac7cdd20437d331053a19c25bbdc75422` |
| 866 | `plans/work-p5-c1-l1-26-cv-s26.md` → `plans/archive/work-p5-c1-l1-26-cv-s26.md` | `work` | yes | — | 223 | `2d48f55a65474fef58f90a726e3057476a43bcb66bd188f79ca38669bca2d76a` |
| 867 | `plans/work-p5-c1-l1-26-di-s26.md` → `plans/archive/work-p5-c1-l1-26-di-s26.md` | `work` | yes | — | 224 | `98e26e52c6746e006d926b861156e1616e2de6589471c9ed00843a8cf76a3e88` |
| 868 | `plans/work-p5-c1-l1-26-dk-s26.md` → `plans/archive/work-p5-c1-l1-26-dk-s26.md` | `work` | yes | — | 225 | `44cc64542a11fa8ca157284aa2ecf6086dce0474bef4c0e16a4f2a4c2884c8c0` |
| 869 | `plans/work-p5-c1-l1-26-dm-s26.md` → `plans/archive/work-p5-c1-l1-26-dm-s26.md` | `work` | yes | — | 39 | `6839e942bb0fa7d9d1f4520640c4d45a361152bff23a244e4a5515df53ce0aef` |
| 870 | `plans/work-p5-c1-l1-26-ds-s26.md` → `plans/archive/work-p5-c1-l1-26-ds-s26.md` | `work` | yes | — | 228 | `49f71980c5e6327de90cc68ecde1d127b64b69ffcaa422a2bcd6cbea43e3c6a8` |
| 871 | `plans/work-p5-c1-l1-26-eu-s26.md` → `plans/archive/work-p5-c1-l1-26-eu-s26.md` | `work` | yes | — | 56 | `9a2d67638e448962ea45c3571bb4ef15ba8b9438122f53a699b905541fa6eae6` |
| 872 | `plans/work-p5-c1-l1-26-gf-s26.md` → `plans/archive/work-p5-c1-l1-26-gf-s26.md` | `work` | yes | — | 165 | `3ff19d94ea2427680fe7aec22e9e18e4fa5d5ad8730d542da015376c8f72f32b` |
| 873 | `plans/work-p5-c1-l20-33-bl-s26.md` → `plans/archive/work-p5-c1-l20-33-bl-s26.md` | `work` | yes | — | 44 | `349ae5c84072552d52c25fb24fedb80afe448ec099240a18a0e5c47d194318e7` |
| 874 | `plans/work-p5-c1-l20-33-bu-s26.md` → `plans/archive/work-p5-c1-l20-33-bu-s26.md` | `work` | yes | — | 104 | `656112e6b05371ef73c9139dbf7e991447b7d09851aa063de0bc64cbc0d87e0c` |
| 875 | `plans/work-p5-c1-l20-33-ce-s26.md` → `plans/archive/work-p5-c1-l20-33-ce-s26.md` | `work` | yes | — | 44 | `382859df398cbb7c4e182de87b8b13b5f0d19039816fd79f3747eb03f6585f8d` |
| 876 | `plans/work-p5-c1-l26-51-co-s26.md` → `plans/archive/work-p5-c1-l26-51-co-s26.md` | `work` | yes | — | 157 | `a007d261c0199267eeca44f5e3fba6d768df6ee5e1289b59f93814ff54caaf45` |
| 877 | `plans/work-p5-c1-l26-51-cp-s26.md` → `plans/archive/work-p5-c1-l26-51-cp-s26.md` | `work` | yes | — | 121 | `2db7f5ba16c5351407b057504b1863e3851a62cec8ef85422f8781b4ba580af4` |
| 878 | `plans/work-p5-c1-l26-51-ct-s26.md` → `plans/archive/work-p5-c1-l26-51-ct-s26.md` | `work` | yes | — | 157 | `6cd419272e7741ec32982820d9430119ce9e6cbbe5495771e0e892b77800455a` |
| 879 | `plans/work-p5-c1-l26-51-cw-s26.md` → `plans/archive/work-p5-c1-l26-51-cw-s26.md` | `work` | yes | — | 200 | `ce5b0ef02cfb84c48d93929d7502a3df2195327759ff169da56c2e537c27bdee` |
| 880 | `plans/work-p5-c1-l26-51-dh-s26.md` → `plans/archive/work-p5-c1-l26-51-dh-s26.md` | `work` | yes | — | 56 | `9abefd3235849b85868541ff5fab1d50a63216b46ab036ef17ef86e51a477e95` |
| 881 | `plans/work-p5-c1-l26-51-dm-s26.md` → `plans/archive/work-p5-c1-l26-51-dm-s26.md` | `work` | yes | — | 102 | `fac827523dc57d6c82f922b64fd6c743ed0880c6cc2a88b33bba814910d5fedd` |
| 882 | `plans/work-p5-c1-l26-51-dp-s26.md` → `plans/archive/work-p5-c1-l26-51-dp-s26.md` | `work` | yes | — | 39 | `10d1f6d0a7774d1be6ce0de697778afb4d7f22c7efb370c71fffa2268ab7bc96` |
| 883 | `plans/work-p5-c1-l26-51-dt-s26.md` → `plans/archive/work-p5-c1-l26-51-dt-s26.md` | `work` | yes | — | 135 | `a8d8b0dcecdb1caabf09c1f1cb7f4f56345dd4bb8f30e679f2ca77253b6fd27a` |
| 884 | `plans/work-p5-c1-l26-51-eq-s26.md` → `plans/archive/work-p5-c1-l26-51-eq-s26.md` | `work` | yes | — | 39 | `bf641ab778571f05919a8f362b8bc5e24edb15d0854d0af0e172e80283289d7d` |
| 885 | `plans/work-p5-c1-l26-51-gf-s26.md` → `plans/archive/work-p5-c1-l26-51-gf-s26.md` | `work` | yes | — | 56 | `05068f2f2707b26adabf22448f7b43a759222fec9ab073b5957f7ad04e7eb93e` |
| 886 | `plans/work-p5-c1-l34-51-bd-s26.md` → `plans/archive/work-p5-c1-l34-51-bd-s26.md` | `work` | yes | — | 105 | `6a9c85ef936fc52fe7eaf6df4e0124801bed0874b149ef2b18c434cb41614a79` |
| 887 | `plans/work-p5-c1-l34-51-bz-s26.md` → `plans/archive/work-p5-c1-l34-51-bz-s26.md` | `work` | yes | — | 31 | `bf72f69b2d7aee7e346a04e0417ed5ee69b4769e68c3494a333181bd980b8350` |
| 888 | `plans/work-p5-c1-l34-51-cd-s26.md` → `plans/archive/work-p5-c1-l34-51-cd-s26.md` | `work` | yes | — | 127 | `93c5bfa268172f1e7cb111dc1227b10e5fd7f8c5a863df820e5c7b48b0c33dae` |
| 889 | `plans/work-p5-c1-latest-facts-check-s26.md` → `plans/archive/work-p5-c1-latest-facts-check-s26.md` | `work` | yes | — | 34 | `4a4d2738e5ace1687bed74ab8de185ccf36ece179685bb4d12cdec862a5dc035` |
| 890 | `plans/work-p5-c1-manifest-diff-ab-s26.md` → `plans/archive/work-p5-c1-manifest-diff-ab-s26.md` | `work` | yes | — | 71 | `ffaa642f66a30a2b1b0aca1ab6c746c8a908300c7bdfbe1aec24a3ec56201dfd` |
| 891 | `plans/work-p5-c1-manifest-entries-u-s26.md` → `plans/archive/work-p5-c1-manifest-entries-u-s26.md` | `work` | yes | — | 66 | `b860406413aa6280cb1793c16c94558e75538ca39dc35aab030d804298412c2a` |
| 892 | `plans/work-p5-c1-mid-lines-bb-s26.md` → `plans/archive/work-p5-c1-mid-lines-bb-s26.md` | `work` | yes | — | 102 | `8d575ba35e115cbbc281d2aac0ef400373f56cce361503a3b15326d2353a0f15` |
| 893 | `plans/work-p5-c10-approval-status-check-s26.md` → `plans/archive/work-p5-c10-approval-status-check-s26.md` | `work` | yes | — | 164 | `a7e5ebae6ad1bd8187ff270119ff55253b8ed84ab3c4efe90adc4050d614e2b6` |
| 894 | `plans/work-p5-c10-approval-status-s26.md` → `plans/archive/work-p5-c10-approval-status-s26.md` | `work` | yes | — | 227 | `550f921c523f68f4b306c2f5806e4cf87f847ab6b58b89e937b4059434db05ab` |
| 895 | `plans/work-p5-c10-c11-status-recheck-s24.md` → `plans/archive/work-p5-c10-c11-status-recheck-s24.md` | `work` | yes | — | 206 | `68a9e39022ece5082590a5cc78c135b1b856c7b29feee097fafb26ef7e264c3f` |
| 896 | `plans/work-p5-c10-c15-status-s25.md` → `plans/archive/work-p5-c10-c15-status-s25.md` | `work` | yes | — | 98 | `dc4a5dbe4d3204c50c22079b4de9fb4ec38eba170aeb7973e5f7c0d783a5d1e4` |
| 897 | `plans/work-p5-c10-c15-verify-s26.md` → `plans/archive/work-p5-c10-c15-verify-s26.md` | `work` | yes | — | 58 | `b5e0b417813253b28c96697b3b4ef168fea05084edbb5ec3cc5a7edb1ea916c5` |
| 898 | `plans/work-p5-c10-claims-check-s26.md` → `plans/archive/work-p5-c10-claims-check-s26.md` | `work` | yes | — | 162 | `d7ece3f6043fa9af3026ef46634779118247cc52c27d0bbbfdabefba7db6e598` |
| 899 | `plans/work-p5-c10-claims-s26.md` → `plans/archive/work-p5-c10-claims-s26.md` | `work` | yes | — | 82 | `84dde5861cb2387c38cb1ef6d7bba14939569d20bc23692121d742d6ac1af3a6` |
| 900 | `plans/work-p5-c10-command-line-w-s26.md` → `plans/archive/work-p5-c10-command-line-w-s26.md` | `work` | yes | — | 38 | `d13e3493ce92f117823e0137c19c20494206cd2b96d08bbde1d406cbe1a84e92` |
| 901 | `plans/work-p5-c10-criteria-exact-ab-s26.md` → `plans/archive/work-p5-c10-criteria-exact-ab-s26.md` | `work` | yes | — | 12 | `52a166bb9a884fd64317e67663766a5985203ba20f2064d0119b6b65ed5032f3` |
| 902 | `plans/work-p5-c10-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c10-criteria-exact-ad-s26.md` | `work` | yes | — | 74 | `fc0e166cac25962922f6403cbb73ea1ac660d5daf68fc12a7625347de3614884` |
| 903 | `plans/work-p5-c10-evidence-all-r-s26.md` → `plans/archive/work-p5-c10-evidence-all-r-s26.md` | `work` | yes | — | 39 | `4723d87e57389c7f0833d76d7a6fa12a3b22b9c364b912052ecf878da09936e5` |
| 904 | `plans/work-p5-c10-evidence-facts-ck-s26.md` → `plans/archive/work-p5-c10-evidence-facts-ck-s26.md` | `work` | yes | — | 35 | `5d1314b024672e6ff216ec556e6c5d228a50736c3be1d97f3e16137fa75327f4` |
| 905 | `plans/work-p5-c10-evidence-facts-cr-s26.md` → `plans/archive/work-p5-c10-evidence-facts-cr-s26.md` | `work` | yes | — | 36 | `d86404eec71fa7080e3a362b860e4aa25282e20f06ee5efb1d6cabfad14aca32` |
| 906 | `plans/work-p5-c10-evidence-facts-rb-s26.md` → `plans/archive/work-p5-c10-evidence-facts-rb-s26.md` | `work` | yes | — | 77 | `b35ea273d3d18fd3e95f68d80e512a5cf585551460b8624609161fa144d0cec1` |
| 907 | `plans/work-p5-c10-evidence-facts-rf-s26.md` → `plans/archive/work-p5-c10-evidence-facts-rf-s26.md` | `work` | yes | — | 26 | `a3cbdfbfc0e00e11990614b661c7e83631e025f31ae90cb6ceffcc9bef239e96` |
| 908 | `plans/work-p5-c10-evidence-facts-rk-s26.md` → `plans/archive/work-p5-c10-evidence-facts-rk-s26.md` | `work` | yes | — | 83 | `7d8ac7fde4a79ca5bda729aff34f90c1aaa7f6c179dfacfac97fd213f23bea25` |
| 909 | `plans/work-p5-c10-evidence-facts-rm-s26.md` → `plans/archive/work-p5-c10-evidence-facts-rm-s26.md` | `work` | yes | — | 48 | `9d6f8b1f97d4fcb54c7c4f6d4cfa4611787ffb81f8f2a512dc208d642cf9296b` |
| 910 | `plans/work-p5-c10-evidence-facts-sa-s26.md` → `plans/archive/work-p5-c10-evidence-facts-sa-s26.md` | `work` | yes | — | 26 | `0d388f9dc36a1f4c405b8005201a9a085bb78006ce5d4fb3777521f9a6985e61` |
| 911 | `plans/work-p5-c10-evidence-facts-sd-s26.md` → `plans/archive/work-p5-c10-evidence-facts-sd-s26.md` | `work` | yes | — | 26 | `3eba1a7489445446b9597198466e175b439e31931a1ca2e56de9732b16a51386` |
| 912 | `plans/work-p5-c10-evidence-facts-sf-s26.md` → `plans/archive/work-p5-c10-evidence-facts-sf-s26.md` | `work` | yes | — | 64 | `4ed5cf52ed12a101c9544e173a0a1a95d87d597d69e3067dd2bfa126ab370d19` |
| 913 | `plans/work-p5-c10-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c10-evidence-facts-sh-s26.md` | `work` | yes | — | 52 | `36af6f5c140d8116c6ef69e2847cc7e4aa465a94c7e3d0eea29a5835600969ec` |
| 914 | `plans/work-p5-c10-evidence-facts-sj-s26.md` → `plans/archive/work-p5-c10-evidence-facts-sj-s26.md` | `work` | yes | — | 26 | `5156f5e9a2bd9b97f23294bd1a67df5e3153506bae9d70749d85ac7459ef41b5` |
| 915 | `plans/work-p5-c10-evidence-facts-su-s26.md` → `plans/archive/work-p5-c10-evidence-facts-su-s26.md` | `work` | yes | — | 26 | `671bce5ef995fa06ffbe56b6160ec57cc45fff362d9e08b949c5041472b7bc23` |
| 916 | `plans/work-p5-c10-evidence-facts-sx-s26.md` → `plans/archive/work-p5-c10-evidence-facts-sx-s26.md` | `work` | yes | — | 62 | `dd5ca659b6eb1e11d9ab02b2e00301737c9dba5cd78c047453a51b69c54bc19d` |
| 917 | `plans/work-p5-c10-evidence-facts-td-s26.md` → `plans/archive/work-p5-c10-evidence-facts-td-s26.md` | `work` | yes | — | 112 | `8a972096faac20b7eb45467aa652398d913e41f8ec354cc3d90e8374c0bdd229` |
| 918 | `plans/work-p5-c10-evidence-size-s26.md` → `plans/archive/work-p5-c10-evidence-size-s26.md` | `work` | yes | — | 244 | `7e1c73624e8cc07b2e1973c8aea235c0b0815733524d413ef49ce63a96fd5a44` |
| 919 | `plans/work-p5-c10-evidence-verify-cd-s26.md` → `plans/archive/work-p5-c10-evidence-verify-cd-s26.md` | `work` | yes | — | 51 | `58d8a773a9505f9b6139df081266619b74e46b07083baea6671aaa4a522d87c0` |
| 920 | `plans/work-p5-c10-exit-facts-fix-s26.md` → `plans/archive/work-p5-c10-exit-facts-fix-s26.md` | `work` | yes | — | 78 | `807c741105be3bfdb776031a97d7917f473a1b7c1176c96aae38c6b73d3fc4d0` |
| 921 | `plans/work-p5-c10-files-s26.md` → `plans/archive/work-p5-c10-files-s26.md` | `work` | yes | — | 145 | `72c2c9376232ec75c10c9b4a791b1c4cd23f01e2ff828a841e77a1c5fed4b864` |
| 922 | `plans/work-p5-c10-footer-j-s26.md` → `plans/archive/work-p5-c10-footer-j-s26.md` | `work` | yes | — | 44 | `2239c14ef964c23b7b6c725d9c7b7736f24f62197c23c5b9402275657fd5d7ab` |
| 923 | `plans/work-p5-c10-header-facts-s26.md` → `plans/archive/work-p5-c10-header-facts-s26.md` | `work` | yes | — | 34 | `4acd7b0d646efc0f2494da2900a3278a7274525fe2dbca158fada0e185f90558` |
| 924 | `plans/work-p5-c10-header-lines-s26.md` → `plans/archive/work-p5-c10-header-lines-s26.md` | `work` | yes | — | 57 | `7a40862db3b6854f9b6f449a870938030d5c74080a636a58b01f4ee939e05de5` |
| 925 | `plans/work-p5-c10-header-verify-s26.md` → `plans/archive/work-p5-c10-header-verify-s26.md` | `work` | yes | — | 89 | `c13e9cc30b117cb6833ad6e72c2f4004de4a93dbc5fcd99d938d6a79c3cba318` |
| 926 | `plans/work-p5-c10-l1-5-bv-s26.md` → `plans/archive/work-p5-c10-l1-5-bv-s26.md` | `work` | yes | — | 35 | `3878fdf2d833b9e4ed28a9eb5b030b40158c08f4d1da188e319d1401141185ed` |
| 927 | `plans/work-p5-c10-l1-9-bc-s26.md` → `plans/archive/work-p5-c10-l1-9-bc-s26.md` | `work` | yes | — | 39 | `81abb6348b4aa885f494d0a9a27d8315d99ab568ba54e77759329f102079c26e` |
| 928 | `plans/work-p5-c10-l1-9-bd-s26.md` → `plans/archive/work-p5-c10-l1-9-bd-s26.md` | `work` | yes | — | 95 | `7f37ea9d883302e66775b3a565527f11d465e385be306a6265a358bc0021daf7` |
| 929 | `plans/work-p5-c10-l1-9-bl-s26.md` → `plans/archive/work-p5-c10-l1-9-bl-s26.md` | `work` | yes | — | 22 | `48c0069398757e32290db303d5520774f41fdad68b5d0b9537304b5db7731b8c` |
| 930 | `plans/work-p5-c10-l1-9-bo-s26.md` → `plans/archive/work-p5-c10-l1-9-bo-s26.md` | `work` | yes | — | 22 | `a52dfece36a435aa6644fcb5212681193576d9a4e1072101687e1706876dbd99` |
| 931 | `plans/work-p5-c10-l1-9-cf-s26.md` → `plans/archive/work-p5-c10-l1-9-cf-s26.md` | `work` | yes | — | 153 | `8ad5ed88dd1c6a32478e346c5523402b10775e18f15db5133f5bec162de7fa89` |
| 932 | `plans/work-p5-c10-l1-9-de-s26.md` → `plans/archive/work-p5-c10-l1-9-de-s26.md` | `work` | yes | — | 101 | `74d5e128f5b60396791511192994dd8e9a3a0e919e616d202d095d3e320fa247` |
| 933 | `plans/work-p5-c10-l1-9-dt-s26.md` → `plans/archive/work-p5-c10-l1-9-dt-s26.md` | `work` | yes | — | 105 | `f31c8cd47521174cd95469f5cd72b05eb7588c5864561997983a19bed07648cb` |
| 934 | `plans/work-p5-c10-l1-9-ee-s26.md` → `plans/archive/work-p5-c10-l1-9-ee-s26.md` | `work` | yes | — | 22 | `3af1c6fe22c6752042d1ea83b186a88da48d60427d82f1872906f161a667a4c8` |
| 935 | `plans/work-p5-c10-l1-9-fa-s26.md` → `plans/archive/work-p5-c10-l1-9-fa-s26.md` | `work` | yes | — | 39 | `73b074dedf98e1ff2cd459d21a00f908fb78174bef2191a94bbca33a9562a3f7` |
| 936 | `plans/work-p5-c10-l1-9-qu-s26.md` → `plans/archive/work-p5-c10-l1-9-qu-s26.md` | `work` | yes | — | 26 | `26bb9cba2cbea0977ace390bdc12ddd71ca1271bc48208d039f13cca3742a57e` |
| 937 | `plans/work-p5-c10-l1-9-qv-s26.md` → `plans/archive/work-p5-c10-l1-9-qv-s26.md` | `work` | yes | — | 22 | `8715c8af50ee04648b870bd6ec1b0576960fb3dc93c90c0ba98eac2b8fde3113` |
| 938 | `plans/work-p5-c10-l1-9-re-s26.md` → `plans/archive/work-p5-c10-l1-9-re-s26.md` | `work` | yes | — | 27 | `4925114e8d9f5d55f1db29a1f063a00515ab71f500e3e7e0cbed1b28f42096d5` |
| 939 | `plans/work-p5-c10-l1-9-ri-s26.md` → `plans/archive/work-p5-c10-l1-9-ri-s26.md` | `work` | yes | — | 84 | `7b4685888002abbace066cd25bb467d8b62f6f432d67b48c825db2aeb2cd520f` |
| 940 | `plans/work-p5-c10-l1-9-rj-s26.md` → `plans/archive/work-p5-c10-l1-9-rj-s26.md` | `work` | yes | — | 33 | `6a53bd133045c9bc5750ad630b1eda2eacbcfe8e185228243c55aca9178bbbe9` |
| 941 | `plans/work-p5-c10-l1-9-rm-s26.md` → `plans/archive/work-p5-c10-l1-9-rm-s26.md` | `work` | yes | — | 34 | `b5e3a35e3923dd6d0a51b5fbeba77dfa8c26bf189693041ed2b42b41e492d78d` |
| 942 | `plans/work-p5-c10-l1-9-rn-s26.md` → `plans/archive/work-p5-c10-l1-9-rn-s26.md` | `work` | yes | — | 33 | `ea421a2fa1a6b9c9094e125071f87eb45e62789eb0bdbf738c5ee0b2414c120c` |
| 943 | `plans/work-p5-c10-l1-9-rr-s26.md` → `plans/archive/work-p5-c10-l1-9-rr-s26.md` | `work` | yes | — | 34 | `b5e3a35e3923dd6d0a51b5fbeba77dfa8c26bf189693041ed2b42b41e492d78d` |
| 944 | `plans/work-p5-c10-l1-9-rt-s26.md` → `plans/archive/work-p5-c10-l1-9-rt-s26.md` | `work` | yes | — | 172 | `750610fb63e785e49ab75506a56eaa28262a33fe190ffeead10d226bbfa9e04d` |
| 945 | `plans/work-p5-c10-l1-9-sb-s26.md` → `plans/archive/work-p5-c10-l1-9-sb-s26.md` | `work` | yes | — | 22 | `c1498ad8a5843b15ae5357b4b896af24220398950179ab8359bfd2ce44c2415c` |
| 946 | `plans/work-p5-c10-l1-9-sd-s26.md` → `plans/archive/work-p5-c10-l1-9-sd-s26.md` | `work` | yes | — | 22 | `b4d3ff4e948cbdb41b0f0f48ab0346dd09bab5533b5a12dfca7ff4a6c8cdfa5f` |
| 947 | `plans/work-p5-c10-l1-9-se-s26.md` → `plans/archive/work-p5-c10-l1-9-se-s26.md` | `work` | yes | — | 22 | `ceeb6a59b30c91897da04b0d39865a2362944b949c1ab3861d2141bfc5ab7d92` |
| 948 | `plans/work-p5-c10-l1-9-sg-s26.md` → `plans/archive/work-p5-c10-l1-9-sg-s26.md` | `work` | yes | — | 189 | `870fcfc77644ccb4b731033ca5431a015cdbd55a901885eb474d803e86bd26f8` |
| 949 | `plans/work-p5-c10-l1-9-sh-s26.md` → `plans/archive/work-p5-c10-l1-9-sh-s26.md` | `work` | yes | — | 54 | `3ee6952d16d1f40845318cb7481170bdb2c6ad16b2a4a507247a3a1ec92b5989` |
| 950 | `plans/work-p5-c10-l1-9-sj-s26.md` → `plans/archive/work-p5-c10-l1-9-sj-s26.md` | `work` | yes | — | 33 | `4f41c37a67b674792fa2d40493bfeaa9581346ae3a393887326905967d0442b0` |
| 951 | `plans/work-p5-c10-l1-9-sk-s26.md` → `plans/archive/work-p5-c10-l1-9-sk-s26.md` | `work` | yes | — | 27 | `a051ce9d76a817334904c027416a8febb5a2122596cf822f5258c2cb7779ad58` |
| 952 | `plans/work-p5-c10-l1-9-ss-s26.md` → `plans/archive/work-p5-c10-l1-9-ss-s26.md` | `work` | yes | — | 73 | `2f422dfbba5999b5f5db1e8e75163a3315bfe6d658bc45f98aef715bdba0a56e` |
| 953 | `plans/work-p5-c10-lastline-s26.md` → `plans/archive/work-p5-c10-lastline-s26.md` | `work` | yes | — | 284 | `c80a20c7fdd8b70f0a64fdebb854a21b1653fe20a072e4510acc3b6a3f1780b1` |
| 954 | `plans/work-p5-c10-lastline-verify-fix-s26.md` → `plans/archive/work-p5-c10-lastline-verify-fix-s26.md` | `work` | yes | — | 177 | `7772f45ef6f8891f0b666924679c6d945f894c7819dcb738b122ed2695d773c5` |
| 955 | `plans/work-p5-c10-lastline-verify-s26.md` → `plans/archive/work-p5-c10-lastline-verify-s26.md` | `work` | yes | — | 162 | `a182eec1a01e831b3eed87ba56b97f7f0d5317abb89e5e83ccc9db6b8816224e` |
| 956 | `plans/work-p5-c10-manifest-entries-u-s26.md` → `plans/archive/work-p5-c10-manifest-entries-u-s26.md` | `work` | yes | — | 26 | `f013505feee304b01e46d3fddc9dbe58dce77ab1d8864b8b3730309d6042a78c` |
| 957 | `plans/work-p5-c10-proof-check-s26.md` → `plans/archive/work-p5-c10-proof-check-s26.md` | `work` | yes | — | 93 | `555197c7560219de3a05fdf29f1f6e24a6cbf0993aa1dbf516c05f71381b4f8f` |
| 958 | `plans/work-p5-c10-proof-fix-s26.md` → `plans/archive/work-p5-c10-proof-fix-s26.md` | `work` | yes | — | 311 | `a35fe3aed1561fecb38337b45b32a4bb85930b987c6992fd08c416a9f32ddc6c` |
| 959 | `plans/work-p5-c10-tail-lines-ai-s26.md` → `plans/archive/work-p5-c10-tail-lines-ai-s26.md` | `work` | yes | — | 80 | `ec0724b67005fd0e0650f6a51a0b23ca4770077f3583816a79ddb96eb8c6fc20` |
| 960 | `plans/work-p5-c11-approval-status-check-s26.md` → `plans/archive/work-p5-c11-approval-status-check-s26.md` | `work` | yes | — | 56 | `cdda803e35c08da4e0f5e7ed8ef18d84c613834fb173fd2f161c5a0699ad9347` |
| 961 | `plans/work-p5-c11-criteria-bytes-ad-s26.md` → `plans/archive/work-p5-c11-criteria-bytes-ad-s26.md` | `work` | yes | — | 86 | `0e0ae99d38a7fd9533da84ba33958dd67079c7237ebff22bfe25a70402d7456d` |
| 962 | `plans/work-p5-c11-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c11-criteria-exact-aa-s26.md` | `work` | yes | — | 68 | `0aab1f260ac6874573ec3bb6b4a8bfafa7b5f058a2ec2fb25233ad85464f743c` |
| 963 | `plans/work-p5-c11-evidence-count-s26.md` → `plans/archive/work-p5-c11-evidence-count-s26.md` | `work` | yes | — | 139 | `153badd29d2cfab2cc6dbe93e15e44b402134f2b5db47a899d98c8e2bc7bf3db` |
| 964 | `plans/work-p5-c11-evidence-facts-bx-s26.md` → `plans/archive/work-p5-c11-evidence-facts-bx-s26.md` | `work` | yes | — | 52 | `289eca651a48579896b386ce47d001bb5c173991ad9ad03723beb338ffeb41f2` |
| 965 | `plans/work-p5-c11-evidence-facts-cr-s26.md` → `plans/archive/work-p5-c11-evidence-facts-cr-s26.md` | `work` | yes | — | 35 | `8ccad3cd81cc6cd62d7e64007bfa7fc41edc0fa91b00e91037f0f0e7d8670e4d` |
| 966 | `plans/work-p5-c11-evidence-facts-rh-s26.md` → `plans/archive/work-p5-c11-evidence-facts-rh-s26.md` | `work` | yes | — | 60 | `89f4c506b2ad183275cb62077013c521d2a4e962ffbdcd579d72404383c92f0f` |
| 967 | `plans/work-p5-c11-evidence-facts-rk-s26.md` → `plans/archive/work-p5-c11-evidence-facts-rk-s26.md` | `work` | yes | — | 26 | `1a6ff55754f1b0782c0cd350b5aae9911841be19935f478af41f16d967bd512d` |
| 968 | `plans/work-p5-c11-evidence-facts-sd-s26.md` → `plans/archive/work-p5-c11-evidence-facts-sd-s26.md` | `work` | yes | — | 63 | `2cb2792f25b307959e0d8a448b0eef3691e98d4fd3ce02101c1acab3ff45b34a` |
| 969 | `plans/work-p5-c11-evidence-facts-sf-s26.md` → `plans/archive/work-p5-c11-evidence-facts-sf-s26.md` | `work` | yes | — | 109 | `a13b1a2bd052dcd1cc9e4f78755a3a79255081a4212625391275a64bf8947d88` |
| 970 | `plans/work-p5-c11-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c11-evidence-facts-sh-s26.md` | `work` | yes | — | 26 | `4a3746a0d3ae5198caae9eb7597f685948656fa6308e8c96d554f15e736d1afb` |
| 971 | `plans/work-p5-c11-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c11-evidence-facts-sk-s26.md` | `work` | yes | — | 26 | `64e0a256798efe8b3daec37fd70edbe090bc7bc3a7e700d2b2b0d2b150becbc8` |
| 972 | `plans/work-p5-c11-evidence-facts-su-s26.md` → `plans/archive/work-p5-c11-evidence-facts-su-s26.md` | `work` | yes | — | 61 | `ff4c6fdee0b06bd95b6b470457d4d42d5e11c4755bf0cbd0ec5086cfefd06366` |
| 973 | `plans/work-p5-c11-evidence-facts-sy-s26.md` → `plans/archive/work-p5-c11-evidence-facts-sy-s26.md` | `work` | yes | — | 116 | `0b561ad535ea2a7ee3fdf8d5b90c67f7319dba3acbd714095166b06f3b338bf6` |
| 974 | `plans/work-p5-c11-evidence-sha-s26.md` → `plans/archive/work-p5-c11-evidence-sha-s26.md` | `work` | yes | — | 124 | `a7464332726b06f51635b1131dae9ee25658fffa84b7a2c122f0599eb7498546` |
| 975 | `plans/work-p5-c11-evidence-size-s26.md` → `plans/archive/work-p5-c11-evidence-size-s26.md` | `work` | yes | — | 49 | `8bf6782dc669db845779fd48d97f9b1ea02acbf6200fc4cf7d02a188e50b6069` |
| 976 | `plans/work-p5-c11-evidence-verify-cd-s26.md` → `plans/archive/work-p5-c11-evidence-verify-cd-s26.md` | `work` | yes | — | 50 | `e8671509581b1a0782f908d6d87ee6d098488e4c976c537c4c3aaf442e29a427` |
| 977 | `plans/work-p5-c11-exit-line-s26.md` → `plans/archive/work-p5-c11-exit-line-s26.md` | `work` | yes | — | 261 | `da18047380d24e691a3468fa94bdfb0c87cbad09f0ba44c042a0f7aad5757cc2` |
| 978 | `plans/work-p5-c11-final-approval-s26.md` → `plans/archive/work-p5-c11-final-approval-s26.md` | `work` | yes | — | 267 | `b03548ec9721a1c264478fa3e39e600dacf6c2feed862bcb1804647ed4b82315` |
| 979 | `plans/work-p5-c11-header-facts-s26.md` → `plans/archive/work-p5-c11-header-facts-s26.md` | `work` | yes | — | 48 | `3eb8dbb55968338cc5781b385020855000d341ecaf0752c5a424032cc8277f61` |
| 980 | `plans/work-p5-c11-header-s26.md` → `plans/archive/work-p5-c11-header-s26.md` | `work` | yes | — | 90 | `0a557ae1a794689f3da28f66cb85c7b55bf37bbf7e1337a2aea18708a6ade795` |
| 981 | `plans/work-p5-c11-header-verify-fix-s26.md` → `plans/archive/work-p5-c11-header-verify-fix-s26.md` | `work` | yes | — | 31 | `d92887d526888cf7674f02e4f2a3bfab781e7d26ed31c5db8a855bd3c5ac4c08` |
| 982 | `plans/work-p5-c11-header-verify-s26.md` → `plans/archive/work-p5-c11-header-verify-s26.md` | `work` | yes | — | 25 | `b304a4710b329539cef61f5c13fb13e4de2243fff434cb6090bea6d0d6ab4689` |
| 983 | `plans/work-p5-c11-interpretation-crosscheck-s24.md` → `plans/archive/work-p5-c11-interpretation-crosscheck-s24.md` | `work` | yes | — | 69 | `5b4ba388a862d3801353ee019ba65aa727e738e72b292a357e42ef1456db9165` |
| 984 | `plans/work-p5-c11-l1-9-bc-s26.md` → `plans/archive/work-p5-c11-l1-9-bc-s26.md` | `work` | yes | — | 134 | `6fb41683fe522d26156a151ca3abf5cbf692ba4809895a66560096f5e52d04d4` |
| 985 | `plans/work-p5-c11-l1-9-bp-s26.md` → `plans/archive/work-p5-c11-l1-9-bp-s26.md` | `work` | yes | — | 102 | `1770a4d16abda70e66dc8ab755a741f4534b5560451ce68b8196e372639fad2a` |
| 986 | `plans/work-p5-c11-l1-9-bu-s26.md` → `plans/archive/work-p5-c11-l1-9-bu-s26.md` | `work` | yes | — | 22 | `1d3396c8fd9d7c5cdb21c4ee141ff7cdff5451c7bc000c78fb9eb3243792f1ea` |
| 987 | `plans/work-p5-c11-l1-9-bw-s26.md` → `plans/archive/work-p5-c11-l1-9-bw-s26.md` | `work` | yes | — | 144 | `791c0441d5de9863b935963d87b001ec12a2c1f6040f6ce8adbb3b148d670038` |
| 988 | `plans/work-p5-c11-l1-9-cc-s26.md` → `plans/archive/work-p5-c11-l1-9-cc-s26.md` | `work` | yes | — | 178 | `f22407933c1f47bcd800dd0ef7ef54eff9c527af1ded010dd44681f0fb6651c9` |
| 989 | `plans/work-p5-c11-l1-9-cf-s26.md` → `plans/archive/work-p5-c11-l1-9-cf-s26.md` | `work` | yes | — | 39 | `49fa8e544d97988cea91d5cc276e18d082ca29718d41980de163c66f2680aaf7` |
| 990 | `plans/work-p5-c11-l1-9-cz-s26.md` → `plans/archive/work-p5-c11-l1-9-cz-s26.md` | `work` | yes | — | 39 | `bd6de56dabb48fc7412619ec13dd87b35320a79ad8be245ca27e71028f573d34` |
| 991 | `plans/work-p5-c11-l1-9-dt-s26.md` → `plans/archive/work-p5-c11-l1-9-dt-s26.md` | `work` | yes | — | 22 | `9e37348c56fdb8522ed3cc79fa9ceb9f684bdc9250fc8c250b704ff98cc426bd` |
| 992 | `plans/work-p5-c11-l1-9-ee-s26.md` → `plans/archive/work-p5-c11-l1-9-ee-s26.md` | `work` | yes | — | 39 | `fb9aa030dad1b0fdd852898d4b0ec819e7905e566c5bbcb821800aece03320ac` |
| 993 | `plans/work-p5-c11-l1-9-fa-s26.md` → `plans/archive/work-p5-c11-l1-9-fa-s26.md` | `work` | yes | — | 22 | `28edba0722bb3e9cc0a98d2467a402a4576e4e9feba56ccdab12962792a25590` |
| 994 | `plans/work-p5-c11-l1-9-sa-s26.md` → `plans/archive/work-p5-c11-l1-9-sa-s26.md` | `work` | yes | — | 85 | `98ae47cee687e0181a541b6c7d09846027535a68f013161952dbe61095c56dc0` |
| 995 | `plans/work-p5-c11-l1-9-sc-s26.md` → `plans/archive/work-p5-c11-l1-9-sc-s26.md` | `work` | yes | — | 85 | `705602713068ad1bfb0f008235696fabe94c1e42c88c98fd690ea13d85a4976b` |
| 996 | `plans/work-p5-c11-l1-9-se-s26.md` → `plans/archive/work-p5-c11-l1-9-se-s26.md` | `work` | yes | — | 182 | `22329c934f5531773d91cfff6bf491984c6a3c432f3044e7e51fb7e56a721924` |
| 997 | `plans/work-p5-c11-snapshot-copies-s-s26.md` → `plans/archive/work-p5-c11-snapshot-copies-s-s26.md` | `work` | yes | — | 17 | `834054357bebb5d05ece19a6d81b7fd73f0bd9293a50d42f06b8611b8ed131c6` |
| 998 | `plans/work-p5-c11-snapshot-copies-t-s26.md` → `plans/archive/work-p5-c11-snapshot-copies-t-s26.md` | `work` | yes | — | 139 | `054f78da8ca277fd34b51ae06996ac4facc9fa2b5a60a3b569076563322dd7f0` |
| 999 | `plans/work-p5-c12-approval-claims-check-s24.md` → `plans/archive/work-p5-c12-approval-claims-check-s24.md` | `work` | yes | — | 92 | `7e26cd05f4f3ea1110f19432fb0d630e9d2760da93f6ccc5dc1aec198a18044c` |
| 1000 | `plans/work-p5-c12-approval-facts-bq-s26.md` → `plans/archive/work-p5-c12-approval-facts-bq-s26.md` | `work` | yes | — | 46 | `8591848710d30148ccff2125057415878600fba193019cdf95d757f8516bf842` |
| 1001 | `plans/work-p5-c12-approval-status-s26.md` → `plans/archive/work-p5-c12-approval-status-s26.md` | `work` | yes | — | 148 | `579e741d97d22718b810852abac55d08892762ba8e7ba1866ec95c6a0e4d7830` |
| 1002 | `plans/work-p5-c12-canonical-loop-s26.md` → `plans/archive/work-p5-c12-canonical-loop-s26.md` | `work` | yes | — | 29 | `0e3bcfd6cc94af40169e31b932a392b8f4d3e9e2e54471fa5fe47ba056e272c9` |
| 1003 | `plans/work-p5-c12-canonical-repro-au-fix-s26.md` → `plans/archive/work-p5-c12-canonical-repro-au-fix-s26.md` | `work` | yes | — | 104 | `fd0ece845fa397f0092b72980de7c44fb4d146b44d9e6186087e7f2aa29d9437` |
| 1004 | `plans/work-p5-c12-canonical-repro-au-s26.md` → `plans/archive/work-p5-c12-canonical-repro-au-s26.md` | `work` | yes | — | 73 | `d62e865a3aa182a5d706bba61178d6da6fb40290695d79834f61a633743ffb05` |
| 1005 | `plans/work-p5-c12-claims-check-s26.md` → `plans/archive/work-p5-c12-claims-check-s26.md` | `work` | yes | — | 30 | `9bacf440e59a9c029411591ccf6ee64588241bf1ec013d5d59f2f32050791cd3` |
| 1006 | `plans/work-p5-c12-closure-s26.md` → `plans/archive/work-p5-c12-closure-s26.md` | `work` | yes | — | 81 | `5ac4bde60718a8701a96e4428231ef08c74a7aac68a863044dcd0d9e48495b7e` |
| 1007 | `plans/work-p5-c12-command-line-w-s26.md` → `plans/archive/work-p5-c12-command-line-w-s26.md` | `work` | yes | — | 75 | `c443d31f97ad56e6a9641564f69b06b451589c74f8187e2d086dcb3beff59600` |
| 1008 | `plans/work-p5-c12-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c12-criteria-exact-aa-s26.md` | `work` | yes | — | 71 | `7502d9988728dc810e97f19c442347b8f0505debe5fc54d539fb11a179de0075` |
| 1009 | `plans/work-p5-c12-criteria-exact-ae-fix-s26.md` → `plans/archive/work-p5-c12-criteria-exact-ae-fix-s26.md` | `work` | yes | — | 74 | `bf4abf41d32926d5d284bd06ce2f52dd725d2d85a87994f835d3d9d66fea6d9f` |
| 1010 | `plans/work-p5-c12-current-state-ax-s26.md` → `plans/archive/work-p5-c12-current-state-ax-s26.md` | `work` | yes | — | 65 | `7243f0b00dbd82f74bc5cd4363816558b86197cc6739331b671d7f5db22e3b69` |
| 1011 | `plans/work-p5-c12-doc-link-check-fix-s24.md` → `plans/archive/work-p5-c12-doc-link-check-fix-s24.md` | `work` | yes | — | 227 | `a3e01845406128ac9f2c70ee7ca0d355f9ae2edcd04e46f081a8b73dbe4a4433` |
| 1012 | `plans/work-p5-c12-doc-link-check-s24.md` → `plans/archive/work-p5-c12-doc-link-check-s24.md` | `work` | yes | — | 57 | `7d5bbf823efeb6e2908b68d135482d191639ec7fdef9da518d5e6b3c66f2e1f9` |
| 1013 | `plans/work-p5-c12-evidence-command-lines-av-s26.md` → `plans/archive/work-p5-c12-evidence-command-lines-av-s26.md` | `work` | yes | — | 39 | `48fdabe967fb0d44cba63c6107e5f68b252e611bf3502683c781410f46dfb30a` |
| 1014 | `plans/work-p5-c12-evidence-exist-s26.md` → `plans/archive/work-p5-c12-evidence-exist-s26.md` | `work` | yes | — | 38 | `f5deb1ce19576d351b84e26e28e5b790b76ece88718f44a6863f00c9642421fc` |
| 1015 | `plans/work-p5-c12-evidence-facts-co-s26.md` → `plans/archive/work-p5-c12-evidence-facts-co-s26.md` | `work` | yes | — | 37 | `9d0981de415a161642d6d2db62e5e4e4ce2829ecaf3cde40462679385d0b8460` |
| 1016 | `plans/work-p5-c12-evidence-facts-dd-s26.md` → `plans/archive/work-p5-c12-evidence-facts-dd-s26.md` | `work` | yes | — | 39 | `c3d1086ad71c58a43747f0fa31807b61899d968a86d1deec6233244de7d5518a` |
| 1017 | `plans/work-p5-c12-evidence-facts-dg-s26.md` → `plans/archive/work-p5-c12-evidence-facts-dg-s26.md` | `work` | yes | — | 36 | `106f25001a12d9563795feff54ca0747f5d55f82e4a25a1dba6ae829447abe25` |
| 1018 | `plans/work-p5-c12-evidence-facts-du-s26.md` → `plans/archive/work-p5-c12-evidence-facts-du-s26.md` | `work` | yes | — | 32 | `8e56c340d5894ce4fe251379c88d238303c56c760ef3bd6fdf52c43f083ac862` |
| 1019 | `plans/work-p5-c12-evidence-facts-ep-s26.md` → `plans/archive/work-p5-c12-evidence-facts-ep-s26.md` | `work` | yes | — | 37 | `20dcd9dfc99faa2d4146e0bf73d6ca4f6a866281ba29d571ab182439dd8301b4` |
| 1020 | `plans/work-p5-c12-evidence-facts-rm-s26.md` → `plans/archive/work-p5-c12-evidence-facts-rm-s26.md` | `work` | yes | — | 26 | `ab4b413ccea7c00960112a0ca7a5c5b37ae5f9c558b84eba16e6eedf4dc0fe08` |
| 1021 | `plans/work-p5-c12-evidence-facts-sc-s26.md` → `plans/archive/work-p5-c12-evidence-facts-sc-s26.md` | `work` | yes | — | 112 | `0771d15498808898ddb36c1733b4fc830d26507edf850fc9d16c962c29a5bd51` |
| 1022 | `plans/work-p5-c12-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c12-evidence-facts-sh-s26.md` | `work` | yes | — | 88 | `2af4aff8b5a06ac8818636fbe0c23c0a819a031088903ba36053bb66298b806f` |
| 1023 | `plans/work-p5-c12-evidence-facts-sj-s26.md` → `plans/archive/work-p5-c12-evidence-facts-sj-s26.md` | `work` | yes | — | 117 | `3bf151457f6f34cd2479e9608e3c8b430890015c7b59f082b2ef87ff0153d73a` |
| 1024 | `plans/work-p5-c12-evidence-facts-sl-s26.md` → `plans/archive/work-p5-c12-evidence-facts-sl-s26.md` | `work` | yes | — | 86 | `92d4fabb084884a2a6b604d6ea994880728be9ecba0a72c02f6a27d11cc20589` |
| 1025 | `plans/work-p5-c12-evidence-facts-su-s26.md` → `plans/archive/work-p5-c12-evidence-facts-su-s26.md` | `work` | yes | — | 125 | `3b45e93794db7efeaa012d63891a9d008f34ba3a7d49357e415bee2e6588be84` |
| 1026 | `plans/work-p5-c12-evidence-facts-sy-s26.md` → `plans/archive/work-p5-c12-evidence-facts-sy-s26.md` | `work` | yes | — | 54 | `ec201ef89a2a8b55a8e529b733770b25c1cf8d31a4edd0d58364981788125d71` |
| 1027 | `plans/work-p5-c12-evidence-header-check-s24.md` → `plans/archive/work-p5-c12-evidence-header-check-s24.md` | `work` | yes | — | 8 | `79ecd074b3626f8b19c446299a4d60d89990226dd80613e5bad24a8ee05ef4df` |
| 1028 | `plans/work-p5-c12-evidence-lines-f-s26.md` → `plans/archive/work-p5-c12-evidence-lines-f-s26.md` | `work` | yes | — | 23 | `6860965624bda92528ffc0e6bed9c991163b2d2d6af57b4241aabf8a87970c1c` |
| 1029 | `plans/work-p5-c12-evidence-paths-s26.md` → `plans/archive/work-p5-c12-evidence-paths-s26.md` | `work` | yes | — | 168 | `a14e0db0b6a39a3bb44b029544f8f51fe9afe2754b359cf4223358dc0be4592f` |
| 1030 | `plans/work-p5-c12-evidence-recheck-bc-s26.md` → `plans/archive/work-p5-c12-evidence-recheck-bc-s26.md` | `work` | yes | — | 58 | `3682fe1799152a210e7d9d5f1146f0c4e168664149960b5fccc2c0baaf830ccf` |
| 1031 | `plans/work-p5-c12-evidence-sha-check-s26.md` → `plans/archive/work-p5-c12-evidence-sha-check-s26.md` | `work` | yes | — | 137 | `33e5ab415d4139176efc78d2548c1722eedc298b22323de84dadb1dc00ade0f3` |
| 1032 | `plans/work-p5-c12-evidence-sha-fix-s26.md` → `plans/archive/work-p5-c12-evidence-sha-fix-s26.md` | `work` | yes | — | 118 | `ec3439cdd7b2b1440dbedf2a1037bd6334259879aae676e5e894e15de865a7f3` |
| 1033 | `plans/work-p5-c12-evidence-sha-s26.md` → `plans/archive/work-p5-c12-evidence-sha-s26.md` | `work` | yes | — | 42 | `e932f946d1e11ce0c04a90143f96bcf0b276de1d21802072667ae430d000c7f2` |
| 1034 | `plans/work-p5-c12-evidence-tail-bm-s26.md` → `plans/archive/work-p5-c12-evidence-tail-bm-s26.md` | `work` | yes | — | 58 | `acd060016fadcbe55c1598a2bce654dd25a28a9417b12242b4c2915a21c4e2ac` |
| 1035 | `plans/work-p5-c12-evidence-tail-r-s26.md` → `plans/archive/work-p5-c12-evidence-tail-r-s26.md` | `work` | yes | — | 57 | `bbebbdd31fe945355ae9145a52d3d8e21690e2eb72d5e0eec2a09382454c47a3` |
| 1036 | `plans/work-p5-c12-files-s26.md` → `plans/archive/work-p5-c12-files-s26.md` | `work` | yes | — | 58 | `c9e1916fdca7a5d6de5519643151be5ee0b37614814b3606c980086bde339deb` |
| 1037 | `plans/work-p5-c12-files-verify-s26.md` → `plans/archive/work-p5-c12-files-verify-s26.md` | `work` | yes | — | 81 | `adfb24ff0b1e5203e900ab16a8bd727ddc7d58deacffa91b769a230f72e9c362` |
| 1038 | `plans/work-p5-c12-final-check-s24.md` → `plans/archive/work-p5-c12-final-check-s24.md` | `work` | yes | — | 117 | `c5fae0bb8b7b059dd27290e6e19dbc6254738ca33ec9f65eaea09f58f02e3116` |
| 1039 | `plans/work-p5-c12-final-review-prep-s24.md` → `plans/archive/work-p5-c12-final-review-prep-s24.md` | `work` | yes | — | 248 | `51781af2d32880a462a6f75163fdbf040b1e33f0ffeb4a2c2abbd3634783a683` |
| 1040 | `plans/work-p5-c12-fix2-review-check-fix-s26.md` → `plans/archive/work-p5-c12-fix2-review-check-fix-s26.md` | `work` | yes | — | 182 | `db4bccf19d9294ea7212ba7f2f65a439bcf0607a8c14ca1de8647fee7b02c54c` |
| 1041 | `plans/work-p5-c12-header-exact-au-s26.md` → `plans/archive/work-p5-c12-header-exact-au-s26.md` | `work` | yes | — | 44 | `c02314b09633c4807a028067d486c5d2e212ba4d4e4cee8e27e83ab558021708` |
| 1042 | `plans/work-p5-c12-l1-107-dh-s26.md` → `plans/archive/work-p5-c12-l1-107-dh-s26.md` | `work` | yes | — | 221 | `0975e17a32957b1b9c19a9f518a405da37417a10a0ebc14b43540dbc15f95446` |
| 1043 | `plans/work-p5-c12-l1-107-dt-s26.md` → `plans/archive/work-p5-c12-l1-107-dt-s26.md` | `work` | yes | — | 137 | `6353fde2451077abc293d53d7525b01610af4eaabe4eceb6a82464078b827da2` |
| 1044 | `plans/work-p5-c12-l1-107-ea-s26.md` → `plans/archive/work-p5-c12-l1-107-ea-s26.md` | `work` | yes | — | 392 | `7659bd229f2d3d499426eff536e6ec9c02699f80574a2b278e8034aedfeb7969` |
| 1045 | `plans/work-p5-c12-l1-107-fd-s26.md` → `plans/archive/work-p5-c12-l1-107-fd-s26.md` | `work` | yes | — | 218 | `b8aefac00805382704e716a3188ca91f8a55e816eed45fbe649b6f56c31fde0d` |
| 1046 | `plans/work-p5-c12-l1-107-fw-s26.md` → `plans/archive/work-p5-c12-l1-107-fw-s26.md` | `work` | yes | — | 411 | `70c682cd71019d28a57088ee60a4d9c32e14e1f5de2f10222481cb156cfe6a76` |
| 1047 | `plans/work-p5-c12-l1-107-gj-s26.md` → `plans/archive/work-p5-c12-l1-107-gj-s26.md` | `work` | yes | — | 259 | `1e1531cc69ee4155c6e9ef12c90e935f2581cb5d7b0bd66c7dca7b089db3a4f3` |
| 1048 | `plans/work-p5-c12-l1-107-gn-s26.md` → `plans/archive/work-p5-c12-l1-107-gn-s26.md` | `work` | yes | — | 412 | `84821cd65a8d5a5a40e4d0364d1f4ee37f87f240eb4fb9603899ebf5e9961202` |
| 1049 | `plans/work-p5-c12-l1-107-gt-s26.md` → `plans/archive/work-p5-c12-l1-107-gt-s26.md` | `work` | yes | — | 137 | `c83926775aa1d526725c7a13442b2f1af32e9eea1860045c5105d1f2bbf78b75` |
| 1050 | `plans/work-p5-c12-l1-107-hg-s26.md` → `plans/archive/work-p5-c12-l1-107-hg-s26.md` | `work` | yes | — | 270 | `223a79f6a9179b418878be725fc50b27d5e7d754dd4dd0b8fcbbad75b0dade67` |
| 1051 | `plans/work-p5-c12-l1-107-hv-s26.md` → `plans/archive/work-p5-c12-l1-107-hv-s26.md` | `work` | yes | — | 270 | `8625241f1e92f8392133e8ad92c3c1a355f7cff77046f854a78a33158bd08693` |
| 1052 | `plans/work-p5-c12-l1-107-ia-s26.md` → `plans/archive/work-p5-c12-l1-107-ia-s26.md` | `work` | yes | — | 267 | `790fb9671ca6c92f13bd185ec3f49561536eea383a6a8c32c99b18ba8b43a195` |
| 1053 | `plans/work-p5-c12-l1-107-ie-s26.md` → `plans/archive/work-p5-c12-l1-107-ie-s26.md` | `work` | yes | — | 137 | `1a0dbc1f3aceb4756a71579422e1a3bfbab5dadfc07cc07d191423ce396efdfe` |
| 1054 | `plans/work-p5-c12-l1-107-iv-s26.md` → `plans/archive/work-p5-c12-l1-107-iv-s26.md` | `work` | yes | — | 120 | `5fb5a9a8357596b71832dc29386374de6ea59a31828c31b0a7a9e89d20721b8e` |
| 1055 | `plans/work-p5-c12-l1-107-ja-s26.md` → `plans/archive/work-p5-c12-l1-107-ja-s26.md` | `work` | yes | — | 120 | `5ffa02730df007f23cea90303717ae29c55034dce50ba7601598f09239aa7872` |
| 1056 | `plans/work-p5-c12-l1-107-jk-s26.md` → `plans/archive/work-p5-c12-l1-107-jk-s26.md` | `work` | yes | — | 137 | `2fd5071dcad80ff6f07a96a850301f979d8e4f460345f537124b356a59841cec` |
| 1057 | `plans/work-p5-c12-l1-107-jm-s26.md` → `plans/archive/work-p5-c12-l1-107-jm-s26.md` | `work` | yes | — | 120 | `5acd9a737a243d16a12638d0d0da4a306f5ff7d61db14a8f1e2e1556f6a8249f` |
| 1058 | `plans/work-p5-c12-l1-107-jq-s26.md` → `plans/archive/work-p5-c12-l1-107-jq-s26.md` | `work` | yes | — | 137 | `1e343acf652335b9acd214496ae1e31a78c1939c4688514e18000529a0304958` |
| 1059 | `plans/work-p5-c12-l1-107-js-s26.md` → `plans/archive/work-p5-c12-l1-107-js-s26.md` | `work` | yes | — | 270 | `c9ede6c3f03aa0f5633fc20d9ce82ef90acc73bc47800d2082b18372a35a4a4c` |
| 1060 | `plans/work-p5-c12-l1-107-ka-s26.md` → `plans/archive/work-p5-c12-l1-107-ka-s26.md` | `work` | yes | — | 137 | `1fc6e83a5ad85bde8be02a393fe6abd619afb0f72e9afd02f3d762ce326f7597` |
| 1061 | `plans/work-p5-c12-l1-107-kg-s26.md` → `plans/archive/work-p5-c12-l1-107-kg-s26.md` | `work` | yes | — | 433 | `b8ff1f8dc8a071a2dcb483cf8f216b122deb9270ef5da8c314e2e8c8840538bf` |
| 1062 | `plans/work-p5-c12-l1-107-kh-s26.md` → `plans/archive/work-p5-c12-l1-107-kh-s26.md` | `work` | yes | — | 270 | `5b78623d8194a8e14ddd32cf8342272c6944b09c7402991114fb76b06ffc883a` |
| 1063 | `plans/work-p5-c12-l1-107-kq-s26.md` → `plans/archive/work-p5-c12-l1-107-kq-s26.md` | `work` | yes | — | 436 | `5e016d78f0343310ab43b3a251804a98026b70979ba5909bfb6b72dd59a14a84` |
| 1064 | `plans/work-p5-c12-l1-107-lg-s26.md` → `plans/archive/work-p5-c12-l1-107-lg-s26.md` | `work` | yes | — | 438 | `e1ec3c02df47cf5aa97696bd2ca4f58b37fe292716f5894cb6c36b71efd5df81` |
| 1065 | `plans/work-p5-c12-l1-107-lj-s26.md` → `plans/archive/work-p5-c12-l1-107-lj-s26.md` | `work` | yes | — | 270 | `a708921fe4a78bbe908dfb730bc4e586c44dd891e4ed5c79a0f7b62d3680aca8` |
| 1066 | `plans/work-p5-c12-l1-107-lm-s26.md` → `plans/archive/work-p5-c12-l1-107-lm-s26.md` | `work` | yes | — | 398 | `14fb5656707da208336b5957e16e485cd4b8f14ef8b7df61c68a708096074038` |
| 1067 | `plans/work-p5-c12-l1-107-lq-s26.md` → `plans/archive/work-p5-c12-l1-107-lq-s26.md` | `work` | yes | — | 120 | `1a979f93c84a71f052cf2b7ccb0f361b3fb0616ff85d8982a2420848d7721019` |
| 1068 | `plans/work-p5-c12-l1-107-lr-s26.md` → `plans/archive/work-p5-c12-l1-107-lr-s26.md` | `work` | yes | — | 137 | `521f7f233fd9681355bd4504ed600f8c600cf923f2e432a3973d3ce483210009` |
| 1069 | `plans/work-p5-c12-l1-107-ls-s26.md` → `plans/archive/work-p5-c12-l1-107-ls-s26.md` | `work` | yes | — | 137 | `2f09c3f73fcd068ac5c51983f4edbf83405f85ac2b202a110d6c8445ff92e8bb` |
| 1070 | `plans/work-p5-c12-l1-107-lu-s26.md` → `plans/archive/work-p5-c12-l1-107-lu-s26.md` | `work` | yes | — | 137 | `ee72dfbdf17b1816dfe961faeaf9cfdeb356af28057347cb024d21a2bda5d9a0` |
| 1071 | `plans/work-p5-c12-l1-107-lx-s26.md` → `plans/archive/work-p5-c12-l1-107-lx-s26.md` | `work` | yes | — | 120 | `3a08df7ec78a4db2838e892296e995e0df9c216ef354b5e1a18fd948eab0ffa8` |
| 1072 | `plans/work-p5-c12-l1-107-mb-s26.md` → `plans/archive/work-p5-c12-l1-107-mb-s26.md` | `work` | yes | — | 120 | `2853efd3404f304d69ec1b039b8706f3b1cca36d2fe35f961e6416a72350bb86` |
| 1073 | `plans/work-p5-c12-l1-107-md-s26.md` → `plans/archive/work-p5-c12-l1-107-md-s26.md` | `work` | yes | — | 402 | `56325e229a9d20da69121457dd7b6432a7a1d528926e0df45bf4b58c166c6cfe` |
| 1074 | `plans/work-p5-c12-l1-107-mi-s26.md` → `plans/archive/work-p5-c12-l1-107-mi-s26.md` | `work` | yes | — | 137 | `2f019c58ca6dbce2aaa49442ce10c91e11f939cfead49208305bcbe26e45850e` |
| 1075 | `plans/work-p5-c12-l1-107-mk-s26.md` → `plans/archive/work-p5-c12-l1-107-mk-s26.md` | `work` | yes | — | 401 | `6a59d54561754c69d2d9040f7f1274a5a79479661e35c41c75dc9b2a3ab788e3` |
| 1076 | `plans/work-p5-c12-l1-107-mq-s26.md` → `plans/archive/work-p5-c12-l1-107-mq-s26.md` | `work` | yes | — | 137 | `c1b6efd74431a2d5ef422ddb14be090cbe01da6774f0c53e5d6c78c54f52626e` |
| 1077 | `plans/work-p5-c12-l1-107-ms-s26.md` → `plans/archive/work-p5-c12-l1-107-ms-s26.md` | `work` | yes | — | 137 | `334aa189e7006e1de6f3d1e2591a947a8a6bc2198dfd2e56e90fe7b73687d0bd` |
| 1078 | `plans/work-p5-c12-l1-107-mt-s26.md` → `plans/archive/work-p5-c12-l1-107-mt-s26.md` | `work` | yes | — | 120 | `545519faeacbeaf4f816cb0558a0fb6bb29a76e7f220cbe9e974cf978cca7d35` |
| 1079 | `plans/work-p5-c12-l1-107-mv-s26.md` → `plans/archive/work-p5-c12-l1-107-mv-s26.md` | `work` | yes | — | 137 | `3ad10611f87df07af9b66ad1c9e6833b7ff5ae60aa7b524385f9583a344a71d8` |
| 1080 | `plans/work-p5-c12-l1-107-mz-s26.md` → `plans/archive/work-p5-c12-l1-107-mz-s26.md` | `work` | yes | — | 270 | `5fa9b5de067ddd233d7dde074300aa003635feeaa9a22d77cbfd9f758927b775` |
| 1081 | `plans/work-p5-c12-l1-107-ne-s26.md` → `plans/archive/work-p5-c12-l1-107-ne-s26.md` | `work` | yes | — | 137 | `ddc50ba47e343d940e3d08bcff1200c1b1b25c0412b7573980e24b6ffc51279a` |
| 1082 | `plans/work-p5-c12-l1-107-nf-s26.md` → `plans/archive/work-p5-c12-l1-107-nf-s26.md` | `work` | yes | — | 137 | `6b00f8ed16b25911a7b3ab6742827ce3d473e8a15e042c6f912e26f5c6ace62b` |
| 1083 | `plans/work-p5-c12-l1-107-nm-s26.md` → `plans/archive/work-p5-c12-l1-107-nm-s26.md` | `work` | yes | — | 137 | `1178fbaee3b91f328ac97615234d4366712beb2054efe5cbf797c828b7455b4f` |
| 1084 | `plans/work-p5-c12-l1-107-ns-s26.md` → `plans/archive/work-p5-c12-l1-107-ns-s26.md` | `work` | yes | — | 49 | `ce296127329777a66684668e2de2abbc8c394c0a085636bd69c876bead90f74f` |
| 1085 | `plans/work-p5-c12-l1-107-nt-s26.md` → `plans/archive/work-p5-c12-l1-107-nt-s26.md` | `work` | yes | — | 474 | `4a42122fed75355573b35b7edd95e0b308360ef7d8218b3593de059e1f98c907` |
| 1086 | `plans/work-p5-c12-l1-107-nu-s26.md` → `plans/archive/work-p5-c12-l1-107-nu-s26.md` | `work` | yes | — | 284 | `5486aa64fec5dddf9ad0377720edefa47037b5661517ad0fe48bb03430ae1585` |
| 1087 | `plans/work-p5-c12-l1-107-nv-s26.md` → `plans/archive/work-p5-c12-l1-107-nv-s26.md` | `work` | yes | — | 137 | `262e9f645a2f1c11568093c6d421c10f94f52068bd86026c0d0f75e263857b30` |
| 1088 | `plans/work-p5-c12-l1-107-nw-s26.md` → `plans/archive/work-p5-c12-l1-107-nw-s26.md` | `work` | yes | — | 137 | `2fdf96f9d9b1a9fc906118d94b720878c7197eac85118c4daf76bc948ab8cb67` |
| 1089 | `plans/work-p5-c12-l1-107-pb-s26.md` → `plans/archive/work-p5-c12-l1-107-pb-s26.md` | `work` | yes | — | 137 | `821bf0d10d19bf309e7ee1e4e132b8f3ae66f3d17da507c013a57d139c09e2d4` |
| 1090 | `plans/work-p5-c12-l1-107-pc-s26.md` → `plans/archive/work-p5-c12-l1-107-pc-s26.md` | `work` | yes | — | 495 | `99b0003cef093780d311d54e5ef69948adf89b9f749f2a4609f44e4eb6ab3d5e` |
| 1091 | `plans/work-p5-c12-l1-107-pd-s26.md` → `plans/archive/work-p5-c12-l1-107-pd-s26.md` | `work` | yes | — | 137 | `3040a98645d75a59422d5d9e8cb692ac8aaef952188b206a4785bbcb8767afd4` |
| 1092 | `plans/work-p5-c12-l1-107-pg-s26.md` → `plans/archive/work-p5-c12-l1-107-pg-s26.md` | `work` | yes | — | 270 | `bb9dd12d54952f3957384e8cf942accc1e71640ca22b1522b69f1f31c56d6b7d` |
| 1093 | `plans/work-p5-c12-l1-107-pk-s26.md` → `plans/archive/work-p5-c12-l1-107-pk-s26.md` | `work` | yes | — | 488 | `8c5d0c5167973317425d97fca1f6875a4bb20636fa96d83057007fc749387720` |
| 1094 | `plans/work-p5-c12-l1-107-pl-s26.md` → `plans/archive/work-p5-c12-l1-107-pl-s26.md` | `work` | yes | — | 120 | `789d075e01b716b95e208d881f5022764a46dce19906f656de6ea156e9860af4` |
| 1095 | `plans/work-p5-c12-l1-107-pm-s26.md` → `plans/archive/work-p5-c12-l1-107-pm-s26.md` | `work` | yes | — | 489 | `9b349fe61bb20a95983c4aaf07ef1d92023b560b43c85730f787306936a9fe1b` |
| 1096 | `plans/work-p5-c12-l1-107-po-s26.md` → `plans/archive/work-p5-c12-l1-107-po-s26.md` | `work` | yes | — | 284 | `c811796a1953053bfef00b5e80d9ce682cab0ad1ff6f1e5e67cd18e5b1f888fa` |
| 1097 | `plans/work-p5-c12-l1-107-pr-s26.md` → `plans/archive/work-p5-c12-l1-107-pr-s26.md` | `work` | yes | — | 137 | `b259b14238bd6de092ab9a2f96a2ae536f463fdc64e9a52a9461dae98f8161b5` |
| 1098 | `plans/work-p5-c12-l1-107-pu-s26.md` → `plans/archive/work-p5-c12-l1-107-pu-s26.md` | `work` | yes | — | 507 | `ee7e5403c57431b22b4bb0c9a113d718d3079f06e51639917134fba4ecd0e488` |
| 1099 | `plans/work-p5-c12-l1-107-px-s26.md` → `plans/archive/work-p5-c12-l1-107-px-s26.md` | `work` | yes | — | 120 | `39b710d98a2ebaa42a2f6739a252b46b697acb875cc4d4a1f98ff1f34a933a1f` |
| 1100 | `plans/work-p5-c12-l1-107-qb-s26.md` → `plans/archive/work-p5-c12-l1-107-qb-s26.md` | `work` | yes | — | 270 | `1d63f070c3ccb44b61690dc5e59c66ba3b894b00966e27fd40f811a88af51c30` |
| 1101 | `plans/work-p5-c12-l1-107-qv-s26.md` → `plans/archive/work-p5-c12-l1-107-qv-s26.md` | `work` | yes | — | 125 | `2577775c59271be2576935e30a5684f4ce4bd833a52fcecc39f323d6b4aee45c` |
| 1102 | `plans/work-p5-c12-l1-107-re-s26.md` → `plans/archive/work-p5-c12-l1-107-re-s26.md` | `work` | yes | — | 120 | `9145cb38e7e3d3b2a71f8f784759ae8f47d322522a816bc10521885c3cb31779` |
| 1103 | `plans/work-p5-c12-l1-107-rg-s26.md` → `plans/archive/work-p5-c12-l1-107-rg-s26.md` | `work` | yes | — | 280 | `6df48bdcaac937b4732f8273b4bab0b4125e9aa64df070e3556196f74d326330` |
| 1104 | `plans/work-p5-c12-l1-107-ri-s26.md` → `plans/archive/work-p5-c12-l1-107-ri-s26.md` | `work` | yes | — | 125 | `1e6a87b745f05442b43170b4cb309a87facf89460d337278419ed26a114267af` |
| 1105 | `plans/work-p5-c12-l1-107-rj-s26.md` → `plans/archive/work-p5-c12-l1-107-rj-s26.md` | `work` | yes | — | 125 | `ffd0e593cf6ab9483a9bed37d2e40a27bc9a5ba319060472514aa2a3fcab4ca8` |
| 1106 | `plans/work-p5-c12-l1-107-rl-s26.md` → `plans/archive/work-p5-c12-l1-107-rl-s26.md` | `work` | yes | — | 125 | `8bf3f2d87bcdc0fef888703c2aa85eb3d1f02434bed59f8b16e85e0082506915` |
| 1107 | `plans/work-p5-c12-l1-107-rp-s26.md` → `plans/archive/work-p5-c12-l1-107-rp-s26.md` | `work` | yes | — | 125 | `d790e0d02e04fef6312e2d9e58dd45facaef778626485a3f2cde56ca402a5f1f` |
| 1108 | `plans/work-p5-c12-l1-107-rr-s26.md` → `plans/archive/work-p5-c12-l1-107-rr-s26.md` | `work` | yes | — | 280 | `dd10ecaa83cae4b6a1d3eb6c505080a99450276f94a0d6355bee7b1a7b45b0b6` |
| 1109 | `plans/work-p5-c12-l1-107-sa-s26.md` → `plans/archive/work-p5-c12-l1-107-sa-s26.md` | `work` | yes | — | 384 | `859ae657207724de1db460a09aa131f337cb0980678233e41a45c4b783a0a7f1` |
| 1110 | `plans/work-p5-c12-l1-107-sb-s26.md` → `plans/archive/work-p5-c12-l1-107-sb-s26.md` | `work` | yes | — | 125 | `d56804160cd1b19445c0fa42e8c2b55d8a16de08d34708c11e64534cf48eea8e` |
| 1111 | `plans/work-p5-c12-l1-107-sc-s26.md` → `plans/archive/work-p5-c12-l1-107-sc-s26.md` | `work` | yes | — | 280 | `aeabd82fd7131ec43ddb1a211878cbf0b3845804e021eea08d55d03d0ec6a92a` |
| 1112 | `plans/work-p5-c12-l1-107-sd-s26.md` → `plans/archive/work-p5-c12-l1-107-sd-s26.md` | `work` | yes | — | 125 | `6449d9a2a5153bd992b0d838bbb1204e7389af7c16c6aaa54903dd349f5cfaa1` |
| 1113 | `plans/work-p5-c12-l1-107-se-s26.md` → `plans/archive/work-p5-c12-l1-107-se-s26.md` | `work` | yes | — | 125 | `1fa0bce8dffaa29520464b16b68fcc8fd75c5f9deb961b341d358115f08ca08f` |
| 1114 | `plans/work-p5-c12-l1-107-sf-s26.md` → `plans/archive/work-p5-c12-l1-107-sf-s26.md` | `work` | yes | — | 280 | `3615a596b247c29e6316ba1d14c12577eb9128b479b7e0f1f493e3ad2c29fdab` |
| 1115 | `plans/work-p5-c12-l1-107-sh-s26.md` → `plans/archive/work-p5-c12-l1-107-sh-s26.md` | `work` | yes | — | 385 | `bac89ed5b467862e5421b86f150fa3581f75cd9e8313be85ddb2132624852bda` |
| 1116 | `plans/work-p5-c12-l1-107-si-s26.md` → `plans/archive/work-p5-c12-l1-107-si-s26.md` | `work` | yes | — | 280 | `d46318e3619faccc8abc11a61739ae50e7b7cf12a23a24a52287c9fcf5782d07` |
| 1117 | `plans/work-p5-c12-l1-107-sj-s26.md` → `plans/archive/work-p5-c12-l1-107-sj-s26.md` | `work` | yes | — | 280 | `570456e32d377da3e10d1655027784519abd6972ef0a81898fc5f1c376224476` |
| 1118 | `plans/work-p5-c12-l1-107-sk-s26.md` → `plans/archive/work-p5-c12-l1-107-sk-s26.md` | `work` | yes | — | 386 | `447b108c4a0bb64b717e64a91a7dd56d12edc71fbbd23788f70c99dbbc22a771` |
| 1119 | `plans/work-p5-c12-l1-107-sm-s26.md` → `plans/archive/work-p5-c12-l1-107-sm-s26.md` | `work` | yes | — | 386 | `1a8795f8f269b016c57b936ee711a5ed36b2cf05f93ad9c7068747979b239548` |
| 1120 | `plans/work-p5-c12-l1-20-by-s26.md` → `plans/archive/work-p5-c12-l1-20-by-s26.md` | `work` | yes | — | 217 | `c5fe278ef4c6c50173a6d3bc5f79bf07280273fffb542f495077735f4cc384fd` |
| 1121 | `plans/work-p5-c12-l1-20-cd-s26.md` → `plans/archive/work-p5-c12-l1-20-cd-s26.md` | `work` | yes | — | 50 | `458c5516b36529627f8fb8b800008fabf51d5ac2a5929e0191aac167cfb871e1` |
| 1122 | `plans/work-p5-c12-l1-35-ci-s26.md` → `plans/archive/work-p5-c12-l1-35-ci-s26.md` | `work` | yes | — | 48 | `e2ccaffd3ed5149311a51c3e18eb78a7dfd61da2fbde8c5b9f50648833e28019` |
| 1123 | `plans/work-p5-c12-l1-44-bf-fix-s26.md` → `plans/archive/work-p5-c12-l1-44-bf-fix-s26.md` | `work` | yes | — | 60 | `dd1d032539cb738eff32d11cf1a9f7a071e70cea3eba2c7bee5f29199ffbe13e` |
| 1124 | `plans/work-p5-c12-l1-50-ct-s26.md` → `plans/archive/work-p5-c12-l1-50-ct-s26.md` | `work` | yes | — | 216 | `361fe86eb57128f19211d9e5dd30dcb646dab2c8d13ec4b7dc5190eded939cb5` |
| 1125 | `plans/work-p5-c12-l21-44-bn-s26.md` → `plans/archive/work-p5-c12-l21-44-bn-s26.md` | `work` | yes | — | 115 | `356352646520caedf59e590af77d18cf8876a4c6a314d4d30bcaa683e20a7df9` |
| 1126 | `plans/work-p5-c12-l21-44-bu-s26.md` → `plans/archive/work-p5-c12-l21-44-bu-s26.md` | `work` | yes | — | 170 | `e960e1e7985c0fadf3a1f904be1444905ff30718c6eba691e06d5debdbb4ea3c` |
| 1127 | `plans/work-p5-c12-l21-44-bx-s26.md` → `plans/archive/work-p5-c12-l21-44-bx-s26.md` | `work` | yes | — | 116 | `46062ead8927b83cbf54489e81f74808675a5520b67fd20f8140bac87dd78750` |
| 1128 | `plans/work-p5-c12-l21-70-bi-s26.md` → `plans/archive/work-p5-c12-l21-70-bi-s26.md` | `work` | yes | — | 80 | `258a7d9c4387961d467f5d4061e61e6f830f1c3e370839affe2f77f7478f9181` |
| 1129 | `plans/work-p5-c12-l45-70-bt-s26.md` → `plans/archive/work-p5-c12-l45-70-bt-s26.md` | `work` | yes | — | 142 | `2d9e77ad974df1221f198220b27077f783167d81a9f464c852a82be65cd70539` |
| 1130 | `plans/work-p5-c12-l45-90-bb-fix-s26.md` → `plans/archive/work-p5-c12-l45-90-bb-fix-s26.md` | `work` | yes | — | 151 | `bf812612fcfc55c2fa29ba4222320ddd9dd62cd6a1b5c4fe8a6e62551d2f39dd` |
| 1131 | `plans/work-p5-c12-l45-90-bb-s26.md` → `plans/archive/work-p5-c12-l45-90-bb-s26.md` | `work` | yes | — | 146 | `04064c2a63969b43ef6679f955b4d8009ccadfe47873204a88e1347983fcec67` |
| 1132 | `plans/work-p5-c12-l45-90-bw-s26.md` → `plans/archive/work-p5-c12-l45-90-bw-s26.md` | `work` | yes | — | 76 | `09a987c2d08a94b30172d8d7bb0b27c810bc54825dd75830caba5057d16e82af` |
| 1133 | `plans/work-p5-c12-l45-90-bz-s26.md` → `plans/archive/work-p5-c12-l45-90-bz-s26.md` | `work` | yes | — | 76 | `0cbd35fbd63afa635b1f660e958b4d72080a7491090d0e5ba67c7474a3a6474e` |
| 1134 | `plans/work-p5-c12-l45-90-cf-s26.md` → `plans/archive/work-p5-c12-l45-90-cf-s26.md` | `work` | yes | — | 59 | `9f074082bf9b2b664232796668abd1e8ccd956af38093edd3f21490dceef5d56` |
| 1135 | `plans/work-p5-c12-l51-107-cp-s26.md` → `plans/archive/work-p5-c12-l51-107-cp-s26.md` | `work` | yes | — | 173 | `c5b4281a5f85ba06ac0e80f31a5523ae43f9c0b16f3957e9b7300fe3f49a67fd` |
| 1136 | `plans/work-p5-c12-l51-107-ct-s26.md` → `plans/archive/work-p5-c12-l51-107-ct-s26.md` | `work` | yes | — | 401 | `9810b78e9d9ccb39f1b0661bf166b430c030eb8cfee766aedae4ea4286831b99` |
| 1137 | `plans/work-p5-c12-l71-107-br-s26.md` → `plans/archive/work-p5-c12-l71-107-br-s26.md` | `work` | yes | — | 285 | `078023f68f7c1858e79a837e4b4c06203b0dc4923820eaa42cd1559325f22371` |
| 1138 | `plans/work-p5-c12-l71-90-bm-fix-s26.md` → `plans/archive/work-p5-c12-l71-90-bm-fix-s26.md` | `work` | yes | — | 49 | `be4fb6a5ba2d21fced768d2aaaf50c47d3bcd27252b30146121a43a89b1c75d9` |
| 1139 | `plans/work-p5-c12-l71-90-bm-s26.md` → `plans/archive/work-p5-c12-l71-90-bm-s26.md` | `work` | yes | — | 33 | `05c6605c5321bca5f23f211f593f270fee84ab4263358127d30b6d23c0372adb` |
| 1140 | `plans/work-p5-c12-l91-107-bo-fix-s27.md` → `plans/archive/work-p5-c12-l91-107-bo-fix-s27.md` | `work` | yes | — | 47 | `a22bddf6f81dfbd701bbec7d460bd070b067302daf4f3c24f01415cebf8ab5e9` |
| 1141 | `plans/work-p5-c12-l91-107-bo-s26.md` → `plans/archive/work-p5-c12-l91-107-bo-s26.md` | `work` | yes | — | 51 | `b410d8df300fb8033e0a670eb540fed8602a472bc56e9dbd0aa51b284645e531` |
| 1142 | `plans/work-p5-c12-lock-toolchain-crosscheck-s24.md` → `plans/archive/work-p5-c12-lock-toolchain-crosscheck-s24.md` | `work` | yes | — | 169 | `14460ff2fb808c1611a1f89519259e1e88bfaccc9acf77be2599cb57cc68e035` |
| 1143 | `plans/work-p5-c12-loop-check-s26.md` → `plans/archive/work-p5-c12-loop-check-s26.md` | `work` | yes | — | 147 | `9563ad0e42c4bdd930e02c95096856ff23650dfe8b039a1de3598e1ffac6f79a` |
| 1144 | `plans/work-p5-c12-raw-counts-w-s26.md` → `plans/archive/work-p5-c12-raw-counts-w-s26.md` | `work` | yes | — | 101 | `03b50342d124c451b111fd56a16a3bc7c558fb0fed7ec5b23e88fa5b4e2fa7f1` |
| 1145 | `plans/work-p5-c12-raw-list-i-s26.md` → `plans/archive/work-p5-c12-raw-list-i-s26.md` | `work` | yes | — | 26 | `77ec7de0db412290989678b5b6f2b3e6958e0a80209932c4aae1c3e46bc10b57` |
| 1146 | `plans/work-p5-c12-raw-log-audit-fix-s25.md` → `plans/archive/work-p5-c12-raw-log-audit-fix-s25.md` | `work` | yes | — | 226 | `8208f59e70744cc2b99b03f26d5fbcee6f0f15f0fd5ebdc9a2a4acbb22d427eb` |
| 1147 | `plans/work-p5-c12-raw-repro-ag-s26.md` → `plans/archive/work-p5-c12-raw-repro-ag-s26.md` | `work` | yes | — | 80 | `01f95bf85c9bfd1f3b3eb06685395e14af55981571c1264c95138a3196de94f3` |
| 1148 | `plans/work-p5-c12-rawlog-facts-fix-s26.md` → `plans/archive/work-p5-c12-rawlog-facts-fix-s26.md` | `work` | yes | — | 70 | `a28891de3daae39e347d41e72d97a39260f71f9b254fb850258f3821279d3769` |
| 1149 | `plans/work-p5-c12-rawlogs-s26.md` → `plans/archive/work-p5-c12-rawlogs-s26.md` | `work` | yes | — | 181 | `3d8aa37b07a3389668283746e58efb2fcaafd00c159137a89e1d5bfdc4b085e7` |
| 1150 | `plans/work-p5-c12-record-lines-s26.md` → `plans/archive/work-p5-c12-record-lines-s26.md` | `work` | yes | — | 35 | `1d8d16e9cd41176b6cad0a5131af9bdbacf1cca98277031c8b150a43938e5391` |
| 1151 | `plans/work-p5-c12-replayability-check-fix-s24.md` → `plans/archive/work-p5-c12-replayability-check-fix-s24.md` | `work` | yes | — | 56 | `71ec4de49c05dc25fecdcdbe2945a7b50b666e0166ec405074e05c774df058a7` |
| 1152 | `plans/work-p5-c12-replayability-recheck-fix-s24.md` → `plans/archive/work-p5-c12-replayability-recheck-fix-s24.md` | `work` | yes | — | 157 | `f6d06aa62713e73f8f9a5dfec65b0a370407e3835acc31a72cc7befd3338797b` |
| 1153 | `plans/work-p5-c12-replayability-recheck-s24.md` → `plans/archive/work-p5-c12-replayability-recheck-s24.md` | `work` | yes | — | 89 | `f60573267fd60dd70a3f14bd5222b56ca699dbb02f4c3b8eb7a8c0ef4207cc00` |
| 1154 | `plans/work-p5-c12-results-tsv-k-s26.md` → `plans/archive/work-p5-c12-results-tsv-k-s26.md` | `work` | yes | — | 94 | `7389f4e2658a583b5eeff18fd31af58fde5b363cfa3600a6f76c1d16beb8c8c7` |
| 1155 | `plans/work-p5-c12-run-citations-s24.md` → `plans/archive/work-p5-c12-run-citations-s24.md` | `work` | yes | — | 301 | `1b9dd3e07e09a5549c0c2d40f4e364656270b310286cb7b1d81f227916fc9ac5` |
| 1156 | `plans/work-p5-c12-rust-loop-facts-check-bw-s26.md` → `plans/archive/work-p5-c12-rust-loop-facts-check-bw-s26.md` | `work` | yes | — | 39 | `cfdd027b8f4c85834138b9f9075b6250f8fb3a05f331960f6f835d1760f4515c` |
| 1157 | `plans/work-p5-c12-snapshot-copies-t-s26.md` → `plans/archive/work-p5-c12-snapshot-copies-t-s26.md` | `work` | yes | — | 50 | `d76fa80edbbc41920d278bd1aa316e0a804fbbbc2e2c364287f4e1fb849c4bf7` |
| 1158 | `plans/work-p5-c12-status-lines-s26.md` → `plans/archive/work-p5-c12-status-lines-s26.md` | `work` | yes | — | 143 | `a0c282dc2d8a0db0b501c6cf6e2c494b295ac5903ff692ebe961ae0c0301aa09` |
| 1159 | `plans/work-p5-c12-versions-fix-s25.md` → `plans/archive/work-p5-c12-versions-fix-s25.md` | `work` | yes | — | 93 | `8449f81dccf254e40d934ea5b64793c75d5e8f48b80ec0a84311f6fcb61c5e80` |
| 1160 | `plans/work-p5-c12-versions-fix3-s25.md` → `plans/archive/work-p5-c12-versions-fix3-s25.md` | `work` | yes | — | 134 | `b7a75edb6d6c9f64130adb74c9abb15e70fd03b3e985a3225d6a76ea1efe960d` |
| 1161 | `plans/work-p5-c12-versions-verify-s26.md` → `plans/archive/work-p5-c12-versions-verify-s26.md` | `work` | yes | — | 205 | `8ab31d94b6e431ca0e01ba38707f0a0f9c919aaea3cd6918aeae2dd8943db1cd` |
| 1162 | `plans/work-p5-c123-recheck-s26.md` → `plans/archive/work-p5-c123-recheck-s26.md` | `work` | yes | — | 258 | `7344ea536735da45c07aa77a83e6ba74b1ec201dff1e8d243823e0203e6a3d0b` |
| 1163 | `plans/work-p5-c13-absence-summary-be-fix-s26.md` → `plans/archive/work-p5-c13-absence-summary-be-fix-s26.md` | `work` | yes | — | 88 | `6cdcd9c7d03c83f34a43ae325024cad2bfe75e989c31e61868fa8633e4832573` |
| 1164 | `plans/work-p5-c13-absent-evidence-qc-s26.md` → `plans/archive/work-p5-c13-absent-evidence-qc-s26.md` | `work` | yes | — | 93 | `10b5af0dad3fef2e549cd57e8a76ea936c81f5fc4a7c3dc4084caaaebc8be365` |
| 1165 | `plans/work-p5-c13-absent-evidence-rm-s26.md` → `plans/archive/work-p5-c13-absent-evidence-rm-s26.md` | `work` | yes | — | 81 | `882dcbda7a271ea004a81a62d5801b175185f16999da742c73f279c9decd4b7a` |
| 1166 | `plans/work-p5-c13-absent-evidence-sc-s26-x.md` → `plans/archive/work-p5-c13-absent-evidence-sc-s26-x.md` | `work` | yes | — | 30 | `2bc218dda42d5246691c53d772ebc2a5852aeb9e8622f35fdea27ddbc20a7861` |
| 1167 | `plans/work-p5-c13-absent-evidence-sc-s26.md` → `plans/archive/work-p5-c13-absent-evidence-sc-s26.md` | `work` | yes | — | 30 | `e67f183a47f4f894cb760452f71a8a6ece1355bead1e5571216e32c33cba16c4` |
| 1168 | `plans/work-p5-c13-absent-evidence-sh-s26.md` → `plans/archive/work-p5-c13-absent-evidence-sh-s26.md` | `work` | yes | — | 109 | `6003cf7f25edfffaca23be2bb0bbd810e8c6450136fc0a39c69c54d12fa75d82` |
| 1169 | `plans/work-p5-c13-absent-evidence-si-s26.md` → `plans/archive/work-p5-c13-absent-evidence-si-s26.md` | `work` | yes | — | 30 | `273288c94c515a9572dea74d86545eae3542970876628f0fa30b06708c9364da` |
| 1170 | `plans/work-p5-c13-absent-evidence-sl-s26.md` → `plans/archive/work-p5-c13-absent-evidence-sl-s26.md` | `work` | yes | — | 48 | `1983a0d2181fc6869c11b0005608cc2d943280d6aeb3e4f2f70292f8b36af36c` |
| 1171 | `plans/work-p5-c13-absent-evidence-su-s26.md` → `plans/archive/work-p5-c13-absent-evidence-su-s26.md` | `work` | yes | — | 44 | `8ca63fcf022e6e835a38f335842017319a85f1ca84e7edd312a26df3af11374e` |
| 1172 | `plans/work-p5-c13-absent-evidence-sy-s26.md` → `plans/archive/work-p5-c13-absent-evidence-sy-s26.md` | `work` | yes | — | 25 | `62e6c382529ed6bbe22a622cd480793c4dae7d3d0b88be7ea1166d5f750575e6` |
| 1173 | `plans/work-p5-c13-acceptance-fix2-verify-s24.md` → `plans/archive/work-p5-c13-acceptance-fix2-verify-s24.md` | `work` | yes | — | 110 | `c802c2a3a664e65a28fbd5b3a413e3d9d61015448aded101a6d6f42661b76f56` |
| 1174 | `plans/work-p5-c13-artifact-names-fix-s25.md` → `plans/archive/work-p5-c13-artifact-names-fix-s25.md` | `work` | yes | — | 79 | `b3d9b7de6a93d2de6344d9d3b03a35862a9d2521a6a5e04efe845cbe5085040a` |
| 1175 | `plans/work-p5-c13-blocker-facts-s26.md` → `plans/archive/work-p5-c13-blocker-facts-s26.md` | `work` | yes | — | 76 | `2a3aa57b87e92cf9033c61b517654d9e9f9e04bea3f311b608c2c13e1322fedb` |
| 1176 | `plans/work-p5-c13-blockers-s26.md` → `plans/archive/work-p5-c13-blockers-s26.md` | `work` | yes | — | 85 | `bec2501aca4b8eb99a8822ebe492654baeac2f7678f3e1aa4977ca9e3daef889` |
| 1177 | `plans/work-p5-c13-capture-acceptance-fix-s24.md` → `plans/archive/work-p5-c13-capture-acceptance-fix-s24.md` | `work` | yes | — | 378 | `1824ab37540d3a7540cf9da68d002e59e230def4a9f797c6584cd03ce7bb6135` |
| 1178 | `plans/work-p5-c13-capture-acceptance-prep-s24.md` → `plans/archive/work-p5-c13-capture-acceptance-prep-s24.md` | `work` | yes | — | 113 | `0ea675cfa97c1414d9d02c03c3260cd4380ddda7b59e64c23d374ca05721fdcc` |
| 1179 | `plans/work-p5-c13-capture-blocked-run50458577521-s24.md` → `plans/archive/work-p5-c13-capture-blocked-run50458577521-s24.md` | `work` | yes | — | 48 | `fd5569edb0a472614438652d7cfac93b4dcc6fa3b850b3d0b7f6b5e309de428c` |
| 1180 | `plans/work-p5-c13-capture-recipe-files-w-s26.md` → `plans/archive/work-p5-c13-capture-recipe-files-w-s26.md` | `work` | yes | — | 47 | `cc94669204db8d65df135fdca1104153b17c3b6dc0c146dd5e1926e07a139325` |
| 1181 | `plans/work-p5-c13-capture-script-check-s24.md` → `plans/archive/work-p5-c13-capture-script-check-s24.md` | `work` | yes | — | 536 | `a7ffa8f729e4038ec39ccebad95e9cef559f61840e3cca22fb41c7bdd281deea` |
| 1182 | `plans/work-p5-c13-ci-capture-runbook-verify-s24.md` → `plans/archive/work-p5-c13-ci-capture-runbook-verify-s24.md` | `work` | yes | — | 67 | `03f254a7c55d245e6aa64bea685f37544a85a9e3da9a5cb07a05f59dd2a642ea` |
| 1183 | `plans/work-p5-c13-ci-run-json-repro-ao-s26.md` → `plans/archive/work-p5-c13-ci-run-json-repro-ao-s26.md` | `work` | yes | — | 111 | `77bbdcd48d6f40532260c1683af0910f7879718678c2857b058600fda376e5be` |
| 1184 | `plans/work-p5-c13-ci-runs-s26.md` → `plans/archive/work-p5-c13-ci-runs-s26.md` | `work` | yes | — | 92 | `1ece6fb21c3fee16d5b747a7c18bdce948b4d076122a27a49eb743f8d661b35b` |
| 1185 | `plans/work-p5-c13-ci-status-s25.md` → `plans/archive/work-p5-c13-ci-status-s25.md` | `work` | yes | — | 120 | `22623a0ebf859ef8a65384e80535457ec4938b44db436f49a05d768b13720777` |
| 1186 | `plans/work-p5-c13-claims-s26.md` → `plans/archive/work-p5-c13-claims-s26.md` | `work` | yes | — | 56 | `d17f47b608a7ed792d7c464bb43c507aad198bb770cbffc067cd5d09adbe24f5` |
| 1187 | `plans/work-p5-c13-criteria-exact-aa-fix-s26.md` → `plans/archive/work-p5-c13-criteria-exact-aa-fix-s26.md` | `work` | yes | — | 70 | `397dccec1f69f8efad1245fd1fca38e5ec2292bc6babd05ecf6367b89a08facf` |
| 1188 | `plans/work-p5-c13-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c13-criteria-exact-aa-s26.md` | `work` | yes | — | 70 | `397dccec1f69f8efad1245fd1fca38e5ec2292bc6babd05ecf6367b89a08facf` |
| 1189 | `plans/work-p5-c13-criteria-exact-ac-s26.md` → `plans/archive/work-p5-c13-criteria-exact-ac-s26.md` | `work` | yes | — | 16 | `a9225d5eabe55f0a785a5b5a9f0bfa3fd13af4cdc51cb553846a2f72638fe315` |
| 1190 | `plans/work-p5-c13-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c13-criteria-exact-ad-s26.md` | `work` | yes | — | 180 | `dc05a796188466645b844a19c081817490df0b44a6236a6a0cce30f9c9bb114f` |
| 1191 | `plans/work-p5-c13-criteria-exact-ls-s26.md` → `plans/archive/work-p5-c13-criteria-exact-ls-s26.md` | `work` | yes | — | 87 | `75875cf366a75f1d33268e574036464d8468c8b9ddb9f78bb73c8c86b5b549e2` |
| 1192 | `plans/work-p5-c13-evidence-absence-z-fix-s26.md` → `plans/archive/work-p5-c13-evidence-absence-z-fix-s26.md` | `work` | yes | — | 70 | `388ce9f97b11f3fdc2c16e59205825e059dfcbe072e0aaba395b3cec1d3fa51b` |
| 1193 | `plans/work-p5-c13-evidence-absent-s26.md` → `plans/archive/work-p5-c13-evidence-absent-s26.md` | `work` | yes | — | 149 | `47a8e11aeda74493e2d5faf2270a008d8227ec8f7dba88b8199f48358bba0183` |
| 1194 | `plans/work-p5-c13-evidence-acquisition-s26.md` → `plans/archive/work-p5-c13-evidence-acquisition-s26.md` | `work` | yes | — | 174 | `73780a51e8533ef01664c3467afe8ce6170a988ae68dbde3b2a30bc88462002d` |
| 1195 | `plans/work-p5-c13-exit-crit-13-np-s26.md` → `plans/archive/work-p5-c13-exit-crit-13-np-s26.md` | `work` | yes | — | 110 | `3c239902043747582167387b2ead92a66e2e6bd5f997512a164988950cc43d15` |
| 1196 | `plans/work-p5-c13-expected-k-s26.md` → `plans/archive/work-p5-c13-expected-k-s26.md` | `work` | yes | — | 91 | `688f9a984dea8e753e5e7572a14716a74728a8b717d6a059f57029ac866b2b7a` |
| 1197 | `plans/work-p5-c13-expected-names-s26.md` → `plans/archive/work-p5-c13-expected-names-s26.md` | `work` | yes | — | 120 | `29f85b23dfdcd61a7bf971e6bb35b646abe4ad91d931b0c5a36323b8c57ca8f0` |
| 1198 | `plans/work-p5-c13-final-approval-s26.md` → `plans/archive/work-p5-c13-final-approval-s26.md` | `work` | yes | — | 155 | `08fc1e97201d8a75435b47029d829fd5b58acf277c7e8bcdaa3c31cd074050f6` |
| 1199 | `plans/work-p5-c13-final-verify-run50462900723-s33.md` → `plans/archive/work-p5-c13-final-verify-run50462900723-s33.md` | `work` | yes | — | 21 | `54a41a9c51c86dc4841ebb6a6f8559f4364f382dc6639943e6154475a96eb313` |
| 1200 | `plans/work-p5-c13-index-row-bg-s26.md` → `plans/archive/work-p5-c13-index-row-bg-s26.md` | `work` | yes | — | 12 | `15911f1408688cd73062ba76e32e385450b26633e4ee4004a214bebc07a070a4` |
| 1201 | `plans/work-p5-c13-job-matrix-audit-s24.md` → `plans/archive/work-p5-c13-job-matrix-audit-s24.md` | `work` | yes | — | 9 | `5e8361ea361e80f040e87ffa6697fee6126aa214e4773a3cc4ba881f6bb60846` |
| 1202 | `plans/work-p5-c13-jobid-raw-facts-s24.md` → `plans/archive/work-p5-c13-jobid-raw-facts-s24.md` | `work` | yes | — | 218 | `4c7a2b4354d7bd23d08a1b3cb179e096212f3c6d8966356784ce93acd1c8c778` |
| 1203 | `plans/work-p5-c13-latest-check-s26.md` → `plans/archive/work-p5-c13-latest-check-s26.md` | `work` | yes | — | 43 | `d6993fccf88abc5a0f8e35c5b4b5eb9a69d8f315aedf402df1edf191f335467e` |
| 1204 | `plans/work-p5-c13-latest-run-track-s24.md` → `plans/archive/work-p5-c13-latest-run-track-s24.md` | `work` | yes | — | 106 | `3a68bd165ddcbdcb56196b1fb136fb274f4e8d867d6b73ba9cdc99c50a7a43db` |
| 1205 | `plans/work-p5-c13-latest-state-s26.md` → `plans/archive/work-p5-c13-latest-state-s26.md` | `work` | yes | — | 291 | `de2bd94fd9975fc8ae04e363208e902628b72efbf2e1ca1ba5a7329a9691141f` |
| 1206 | `plans/work-p5-c13-matrix-audit-s27.md` → `plans/archive/work-p5-c13-matrix-audit-s27.md` | `work` | yes | — | 65 | `41f3634160d8927227aceecaaa7146818299782c34b7ff123a06847e6bcfcd00` |
| 1207 | `plans/work-p5-c13-matrix-jobs-absent-aa-s26.md` → `plans/archive/work-p5-c13-matrix-jobs-absent-aa-s26.md` | `work` | yes | — | 66 | `4334d2ffd918ca537c893dba6dcb5517c33a6de19ce4cc2596ab4659d2555c49` |
| 1208 | `plans/work-p5-c13-poll-s27.md` → `plans/archive/work-p5-c13-poll-s27.md` | `work` | yes | — | 49 | `4e5eac5ba971be48858050e6006538e2027bc59af9c5214378196b6edf4a0d50` |
| 1209 | `plans/work-p5-c13-publish-run50462900723-s33-done.md` → `plans/archive/work-p5-c13-publish-run50462900723-s33-done.md` | `work` | yes | — | 62 | `fd2b1612917fef0785aa59cf90e1b59994e3288c97f91656c8c40354df47f86f` |
| 1210 | `plans/work-p5-c13-publish-run50462900723-s33-note.md` → `plans/archive/work-p5-c13-publish-run50462900723-s33-note.md` | `work` | yes | — | 27 | `8091e42274c3be56178bb5f01f0fa428b5b4280debd6167393bb16e62f17289a` |
| 1211 | `plans/work-p5-c13-run-check-s26.md` → `plans/archive/work-p5-c13-run-check-s26.md` | `work` | yes | — | 61 | `af7dee6f86d60de5a4c728c401ba2c354fdfef6b2dfd8a02e9d239d394dcf971` |
| 1212 | `plans/work-p5-c13-run-verify-s26.md` → `plans/archive/work-p5-c13-run-verify-s26.md` | `work` | yes | — | 36 | `a8b7ce673f994eab013370e560fe929bcdb7a766ab3e40273a8854cdfed1c64f` |
| 1213 | `plans/work-p5-c13-stageB-blocked-s33.md` → `plans/archive/work-p5-c13-stageB-blocked-s33.md` | `work` | yes | — | 31 | `0a1429aa4cdf150355022ff7e6672d8bdd33f3e1d999756e083e6f5708a7debc` |
| 1214 | `plans/work-p5-c13-stageB-task-run50462900723-s33.md` → `plans/archive/work-p5-c13-stageB-task-run50462900723-s33.md` | `work` | yes | — | 46 | `5ca7ed7f10350621eda3e7a6b8bfaa068f706937fd2b9717797d6fda833d6fd2` |
| 1215 | `plans/work-p5-c13-stageB-task-s33.md` → `plans/archive/work-p5-c13-stageB-task-s33.md` | `work` | yes | — | 27 | `1854449311d53d69347ad73d7385f9f0c3b249988bd3af3a2e18d68d7a25ef16` |
| 1216 | `plans/work-p5-c13-stageB-verify-run50462900723-s33.md` → `plans/archive/work-p5-c13-stageB-verify-run50462900723-s33.md` | `work` | yes | — | 20 | `cfd9f0da6120cd4a6bd55e6541cfc941c884de94564f62d4c89c333c348aa1be` |
| 1217 | `plans/work-p5-c13-tail-lines-ai-s26.md` → `plans/archive/work-p5-c13-tail-lines-ai-s26.md` | `work` | yes | — | 51 | `e4711db18b6130745173852a92d6c926d0396392d3f97c69e5ab1d9490173668` |
| 1218 | `plans/work-p5-c13-triggers-prep-s24.md` → `plans/archive/work-p5-c13-triggers-prep-s24.md` | `work` | yes | — | 54 | `f58ed6459d9c1e308d36758faad257620be9ef99bd8a6b12fa9cad9f6810c44e` |
| 1219 | `plans/work-p5-c13-user-request-verify-s27.md` → `plans/archive/work-p5-c13-user-request-verify-s27.md` | `work` | yes | — | 39 | `2428c7589ee8b5b124b48fc647680ff388a36de1f657d30d7ef47649b1240062` |
| 1220 | `plans/work-p5-c13-workflow-audit-s25.md` → `plans/archive/work-p5-c13-workflow-audit-s25.md` | `work` | yes | — | 40 | `ec166753ebd6b98f2e5f8d588c0ed049bcb48be566e42cc220d83080f3e74373` |
| 1221 | `plans/work-p5-c13-workflow-jobs-p-s26.md` → `plans/archive/work-p5-c13-workflow-jobs-p-s26.md` | `work` | yes | — | 69 | `6560c2ebea2f00039e233f51d5c51db2c2d0c3cfde5eeb62b24c242fa40a1faa` |
| 1222 | `plans/work-p5-c14-aggregate-count-s26.md` → `plans/archive/work-p5-c14-aggregate-count-s26.md` | `work` | yes | — | 21 | `8bd0a13601d3f2c000875e9626c2fe32ca44a2d3908bbba05de06f8a29136972` |
| 1223 | `plans/work-p5-c14-aggregate-count-w-s26.md` → `plans/archive/work-p5-c14-aggregate-count-w-s26.md` | `work` | yes | — | 127 | `583db2c9e295f7667450fb08461926e0b58fb97d338b865125d2f69977d3921b` |
| 1224 | `plans/work-p5-c14-assertion-evidence-audit-s24.md` → `plans/archive/work-p5-c14-assertion-evidence-audit-s24.md` | `work` | yes | — | 55 | `b81609d2528efdd29da5942812817a25fd766d97141a130f0ab2c8931a0b1735` |
| 1225 | `plans/work-p5-c14-c16-crossref-s24.md` → `plans/archive/work-p5-c14-c16-crossref-s24.md` | `work` | yes | — | 7 | `be77f5a02ee711feb1915337b08171d9a9eeceff29042b65af8f4b8328f2377c` |
| 1226 | `plans/work-p5-c14-consistency-s26.md` → `plans/archive/work-p5-c14-consistency-s26.md` | `work` | yes | — | 41 | `569e6c0de28f5e71e61d2f5df25280165fdd2c72b795a3ba498606a4d3852fe8` |
| 1227 | `plans/work-p5-c14-count-s26.md` → `plans/archive/work-p5-c14-count-s26.md` | `work` | yes | — | 77 | `fec474a00c65be18483897f7eabfb51510eac152350556443af62791c6976ded` |
| 1228 | `plans/work-p5-c14-evidence-facts-rm-s26.md` → `plans/archive/work-p5-c14-evidence-facts-rm-s26.md` | `work` | yes | — | 87 | `d11afbe9f85a2147a2739f02c9e10976ef9b127c0f568a7dba223aed101f729c` |
| 1229 | `plans/work-p5-c14-files-s26.md` → `plans/archive/work-p5-c14-files-s26.md` | `work` | yes | — | 191 | `c81154843cc7571ed51f8a072020478e97b4f692f2fc354e7ae512cbc4f25915` |
| 1230 | `plans/work-p5-c14-fixture-head-lines-aw-fix-s26.md` → `plans/archive/work-p5-c14-fixture-head-lines-aw-fix-s26.md` | `work` | yes | — | 172 | `1ee43c3ee865dce2b7661b8874806d7c2ac19048998d76efbbb3d048b0e32322` |
| 1231 | `plans/work-p5-c14-fixture-head-lines-aw-s26.md` → `plans/archive/work-p5-c14-fixture-head-lines-aw-s26.md` | `work` | yes | — | 166 | `0c3f4715138e3fd296a64a944a72096a12044a1d5ad48d66a80b81bffc2fd31f` |
| 1232 | `plans/work-p5-c14-fixture-identity-s-s26.md` → `plans/archive/work-p5-c14-fixture-identity-s-s26.md` | `work` | yes | — | 46 | `550599dc4d66f91d701d82e18eb03eaa61bdb47a9da55b760c634915bb02e748` |
| 1233 | `plans/work-p5-c14-fixture-paths-y-s26.md` → `plans/archive/work-p5-c14-fixture-paths-y-s26.md` | `work` | yes | — | 46 | `8d4fb8fbe68cac04d075397b64534d9bafde657eab22d77d0bad0ab7c8759962` |
| 1234 | `plans/work-p5-c14-hash-crosscheck-fix-s24.md` → `plans/archive/work-p5-c14-hash-crosscheck-fix-s24.md` | `work` | yes | — | 220 | `5a89331549fb4a9e5d45ddedcb0fcda84da3fc49e28132a843a62fbc086fc1b3` |
| 1235 | `plans/work-p5-c14-hash-sweep2-s24.md` → `plans/archive/work-p5-c14-hash-sweep2-s24.md` | `work` | yes | — | 133 | `2890c4f93ec73666770f1f81383991f13a6bd510f25d30787722efacde8e3c00` |
| 1236 | `plans/work-p5-c14-hash-sweep2-verify-s24.md` → `plans/archive/work-p5-c14-hash-sweep2-verify-s24.md` | `work` | yes | — | 43 | `5ab10503087a9e30fc4424845bcb0c4921de6960ba0ce8ac1c2f41370f8e1115` |
| 1237 | `plans/work-p5-c14-l1-20-bj-s26.md` → `plans/archive/work-p5-c14-l1-20-bj-s26.md` | `work` | yes | — | 109 | `8a6ac5de8cba0829b9d51ee2186a25bdd622669857d21a17020d55b80dd7871f` |
| 1238 | `plans/work-p5-c14-l1-45-cs-s26.md` → `plans/archive/work-p5-c14-l1-45-cs-s26.md` | `work` | yes | — | 140 | `fc15dd94a8da6021cf540114cc9d97e04e5da550fea9780d98b0ef5859050535` |
| 1239 | `plans/work-p5-c14-l1-45-de-s26.md` → `plans/archive/work-p5-c14-l1-45-de-s26.md` | `work` | yes | — | 181 | `15aabfd5204df3f9897effd377d4ec2f3d583d6a3df0135d3899a9ae7d58fcc8` |
| 1240 | `plans/work-p5-c14-l1-45-ec-s26.md` → `plans/archive/work-p5-c14-l1-45-ec-s26.md` | `work` | yes | — | 181 | `b1672a6cffebccfa4190f9b3c8bd5e65f30b963f698854cb5930639f9e6ad667` |
| 1241 | `plans/work-p5-c14-l1-45-ei-s26.md` → `plans/archive/work-p5-c14-l1-45-ei-s26.md` | `work` | yes | — | 58 | `2a162f5bc34cd3d8f2bf435f48523f7bc2754a13777e35218853adacdc4af1d1` |
| 1242 | `plans/work-p5-c14-l1-45-eo-s26.md` → `plans/archive/work-p5-c14-l1-45-eo-s26.md` | `work` | yes | — | 194 | `5f50d3c60fa4376cd8c54c64dbc3580585319ab7be5ce5f383806e9ec8122cbf` |
| 1243 | `plans/work-p5-c14-l1-45-et-s26.md` → `plans/archive/work-p5-c14-l1-45-et-s26.md` | `work` | yes | — | 181 | `665559aa1c78d1ae371ae028a88bff1d007f1fc3bcae5e093758358d0d8fa1ad` |
| 1244 | `plans/work-p5-c14-l1-45-fo-s26.md` → `plans/archive/work-p5-c14-l1-45-fo-s26.md` | `work` | yes | — | 75 | `2bb9f7936bbe18f8c4a38564631dabdf19082643b638c2f60c119136f6e84c9b` |
| 1245 | `plans/work-p5-c14-l1-45-ga-s26.md` → `plans/archive/work-p5-c14-l1-45-ga-s26.md` | `work` | yes | — | 58 | `50b62bae1eb80f1effd28b1eff528e8a4126e7ffb67644e63ea4daf40f761ef5` |
| 1246 | `plans/work-p5-c14-l1-45-gh-s26.md` → `plans/archive/work-p5-c14-l1-45-gh-s26.md` | `work` | yes | — | 181 | `fffdcc80c4a28473967a6693e23b66cc1026db3eae220de3417484e003dc5d54` |
| 1247 | `plans/work-p5-c14-l1-45-gl-s26.md` → `plans/archive/work-p5-c14-l1-45-gl-s26.md` | `work` | yes | — | 75 | `d188705589f504ebcdaf5fc20b321893d4039e527800d0ee5be9aacf0b613ace` |
| 1248 | `plans/work-p5-c14-l1-45-gy-s26.md` → `plans/archive/work-p5-c14-l1-45-gy-s26.md` | `work` | yes | — | 58 | `93b5bb4f1d9f18fbcc74d5945ee7423adf2e9638809313edc7c7405d9059891d` |
| 1249 | `plans/work-p5-c14-l1-45-he-s26.md` → `plans/archive/work-p5-c14-l1-45-he-s26.md` | `work` | yes | — | 233 | `87f325cbe25d04fa9b73ac2dcfcd1b175dcd3a4b72ce00568a732105511c7574` |
| 1250 | `plans/work-p5-c14-l1-45-hj-s26.md` → `plans/archive/work-p5-c14-l1-45-hj-s26.md` | `work` | yes | — | 58 | `5b0ddbadedf88e885c3fe4c12fd1d3418b93f03f5c286281f8bf2a9b2fb81684` |
| 1251 | `plans/work-p5-c14-l1-45-hn-s26.md` → `plans/archive/work-p5-c14-l1-45-hn-s26.md` | `work` | yes | — | 58 | `919a4de8b88c0d0e48d3f56a06cb39fc68c02c202e24a0f7d5a6b87eff49e084` |
| 1252 | `plans/work-p5-c14-l1-45-hr-s26.md` → `plans/archive/work-p5-c14-l1-45-hr-s26.md` | `work` | yes | — | 58 | `bd205f1ebdbaac5792fe890843f313f2753ed3a4c98fb7634728696d7d2d9bf3` |
| 1253 | `plans/work-p5-c14-l1-45-hz-s26.md` → `plans/archive/work-p5-c14-l1-45-hz-s26.md` | `work` | yes | — | 293 | `b243ea9dfe20c90da9e26b81c0060bd57176d97494a293f746fca8ea68866c6a` |
| 1254 | `plans/work-p5-c14-l1-45-ib-s26.md` → `plans/archive/work-p5-c14-l1-45-ib-s26.md` | `work` | yes | — | 136 | `b6d7e8e6822ed0cd5ac6be6c31f17839615bdcb27d19a6eb9ad018111ff4a910` |
| 1255 | `plans/work-p5-c14-l1-45-id-s26.md` → `plans/archive/work-p5-c14-l1-45-id-s26.md` | `work` | yes | — | 58 | `88140ccb315ba0bd27d70089a54301fc3299c3ba7a95c36984b792eeb4c3d824` |
| 1256 | `plans/work-p5-c14-l1-45-ij-s26.md` → `plans/archive/work-p5-c14-l1-45-ij-s26.md` | `work` | yes | — | 75 | `bd7f59ed288bc265bbeb8fc9908089ccad20668b696456d980bfd6e2aea1339d` |
| 1257 | `plans/work-p5-c14-l1-45-im-s26.md` → `plans/archive/work-p5-c14-l1-45-im-s26.md` | `work` | yes | — | 241 | `bad348272a4191e55f10ce9c5ead6ceb17dcf1cff7a288a4f24995c9650604e0` |
| 1258 | `plans/work-p5-c14-l1-45-in-s26.md` → `plans/archive/work-p5-c14-l1-45-in-s26.md` | `work` | yes | — | 143 | `d7ee73f5d4e75f8e0d6e8f24e8225d70c3594e2647dfa9879b20919267428a38` |
| 1259 | `plans/work-p5-c14-l1-45-iq-s26.md` → `plans/archive/work-p5-c14-l1-45-iq-s26.md` | `work` | yes | — | 75 | `57a428928e2d16d9d9b817176c6c7d370c96d42b059fb31bff04b88d629c3389` |
| 1260 | `plans/work-p5-c14-l1-45-it-s26.md` → `plans/archive/work-p5-c14-l1-45-it-s26.md` | `work` | yes | — | 136 | `81d1642794dbfb696d1e990aab3065e3fcf708a2a973f4af4b113ca19c587361` |
| 1261 | `plans/work-p5-c14-l1-45-ja-s26.md` → `plans/archive/work-p5-c14-l1-45-ja-s26.md` | `work` | yes | — | 143 | `3d3908101fc18708beca62952765f70cbe5750900255ef55bf92f713b6b95d6e` |
| 1262 | `plans/work-p5-c14-l1-45-je-s26.md` → `plans/archive/work-p5-c14-l1-45-je-s26.md` | `work` | yes | — | 75 | `2c0a7a6a45dd45513b35a1042e2abfcd1323098e7c36e4ee887dedabec7ceb9e` |
| 1263 | `plans/work-p5-c14-l1-45-jk-s26.md` → `plans/archive/work-p5-c14-l1-45-jk-s26.md` | `work` | yes | — | 143 | `808f35e9faec02b7aae6e3cd76aeaf0ed5c4bfb446c1ab87f7d199760b9a3c1d` |
| 1264 | `plans/work-p5-c14-l1-45-jt-s26.md` → `plans/archive/work-p5-c14-l1-45-jt-s26.md` | `work` | yes | — | 58 | `7d098aef2658ad59bead70d7518722f340d4e9a57ce1791e7123e73bc9c49a59` |
| 1265 | `plans/work-p5-c14-l1-45-ka-s26.md` → `plans/archive/work-p5-c14-l1-45-ka-s26.md` | `work` | yes | — | 308 | `3dcdb0f6ad659be7b09c886c3dabaefb526b9119001dc3b70beb7c62f6d5d318` |
| 1266 | `plans/work-p5-c14-l1-45-kd-s26.md` → `plans/archive/work-p5-c14-l1-45-kd-s26.md` | `work` | yes | — | 75 | `c9fe0316a0549448bf3c0d16e2349f3325f06c3c5418602044a31ed37e754b11` |
| 1267 | `plans/work-p5-c14-l1-45-kf-s26.md` → `plans/archive/work-p5-c14-l1-45-kf-s26.md` | `work` | yes | — | 310 | `a5953f7307ec487d5bd31463832bf938b93543247f95b237f0c2768e377e6f9e` |
| 1268 | `plans/work-p5-c14-l1-45-kl-s26.md` → `plans/archive/work-p5-c14-l1-45-kl-s26.md` | `work` | yes | — | 75 | `184fb8fa181ea9f73e708685a0ce69b2aedc8e7ae8616ada12052dae15fe24e9` |
| 1269 | `plans/work-p5-c14-l1-45-kn-s26.md` → `plans/archive/work-p5-c14-l1-45-kn-s26.md` | `work` | yes | — | 315 | `58b7ea1a02695d2f54728a28f4616abc4f0e8c95b7e74797825c3f75183b7e16` |
| 1270 | `plans/work-p5-c14-l1-45-ko-s26.md` → `plans/archive/work-p5-c14-l1-45-ko-s26.md` | `work` | yes | — | 75 | `c6183306dfd9f816195472592b62e3bafb174b1b3c82e8574cb7e60f0bcc9a85` |
| 1271 | `plans/work-p5-c14-l1-45-kr-s26.md` → `plans/archive/work-p5-c14-l1-45-kr-s26.md` | `work` | yes | — | 143 | `b466c6c325940ae547d4c8d81682a2f85278d19a77bb37f3f38b2b6e0804ead4` |
| 1272 | `plans/work-p5-c14-l1-45-lg-s26.md` → `plans/archive/work-p5-c14-l1-45-lg-s26.md` | `work` | yes | — | 143 | `fe2bd7deedbdfc9bf34602a06349112bc4c78229cec8c0c95e5112b5a17e720b` |
| 1273 | `plans/work-p5-c14-l1-45-lh-s26.md` → `plans/archive/work-p5-c14-l1-45-lh-s26.md` | `work` | yes | — | 271 | `3033a2958d3c96d76e177ad437338983b273e962104452afbdcadb500eefc4a1` |
| 1274 | `plans/work-p5-c14-l1-45-li-s26.md` → `plans/archive/work-p5-c14-l1-45-li-s26.md` | `work` | yes | — | 75 | `aac159ed80e4db15e4524761195636b112d5bf816a3dc6119ab6b6bc047ec1b5` |
| 1275 | `plans/work-p5-c14-l1-45-lk-s26.md` → `plans/archive/work-p5-c14-l1-45-lk-s26.md` | `work` | yes | — | 75 | `d2f2bb6f23ac1ef86a1ca824184d98777f0bb068463d44e567522cc64d65d054` |
| 1276 | `plans/work-p5-c14-l1-45-ll-s26.md` → `plans/archive/work-p5-c14-l1-45-ll-s26.md` | `work` | yes | — | 280 | `ef2b96e2919197782fd207c73646301e05acbe7934bb5ba29a5e1f0583e5654c` |
| 1277 | `plans/work-p5-c14-l1-45-lr-s26.md` → `plans/archive/work-p5-c14-l1-45-lr-s26.md` | `work` | yes | — | 143 | `dd94e1da4200313ca715a11bc090fa0d8ee57431192f29558477f10e01cc946d` |
| 1278 | `plans/work-p5-c14-l1-45-lt-s26.md` → `plans/archive/work-p5-c14-l1-45-lt-s26.md` | `work` | yes | — | 58 | `8a968444fb8b744a6e8f253d02fde3d7172983ceda210985a0a9851384dae038` |
| 1279 | `plans/work-p5-c14-l1-45-lu-s26.md` → `plans/archive/work-p5-c14-l1-45-lu-s26.md` | `work` | yes | — | 58 | `b2092d7b4ccbadf6c16059bb8c9a53fee56588059f40d9ce1538686ecda73027` |
| 1280 | `plans/work-p5-c14-l1-45-lv-s26.md` → `plans/archive/work-p5-c14-l1-45-lv-s26.md` | `work` | yes | — | 331 | `7066166dbcee5ab8eef1fe3b349250e10e61609b0ada0532df638ab5894eae35` |
| 1281 | `plans/work-p5-c14-l1-45-lw-s26.md` → `plans/archive/work-p5-c14-l1-45-lw-s26.md` | `work` | yes | — | 75 | `7577c762337f36eec67463dd9f44f0cd5ee5a8b6112e6f0a7562eba92f8f86d6` |
| 1282 | `plans/work-p5-c14-l1-45-ly-s26.md` → `plans/archive/work-p5-c14-l1-45-ly-s26.md` | `work` | yes | — | 143 | `47efd38ac6b5368721dcfe5435fa0b56270c035c282f4416ab5132ff794e3182` |
| 1283 | `plans/work-p5-c14-l1-45-mg-s26.md` → `plans/archive/work-p5-c14-l1-45-mg-s26.md` | `work` | yes | — | 75 | `d93f0615882c1a8e808db1463acb7ee625d66293ba13713be75e6c82a2950889` |
| 1284 | `plans/work-p5-c14-l1-45-mn-s26.md` → `plans/archive/work-p5-c14-l1-45-mn-s26.md` | `work` | yes | — | 281 | `d04aea356205c7bd4b353e26aba50291db86b954ca331151492bf3177ce5f2ea` |
| 1285 | `plans/work-p5-c14-l1-45-mq-s26.md` → `plans/archive/work-p5-c14-l1-45-mq-s26.md` | `work` | yes | — | 75 | `07037b08b2c3864e0eb9bfce71be6e945e4123ad2c706b8d58977050c671eaf8` |
| 1286 | `plans/work-p5-c14-l1-45-ms-s26.md` → `plans/archive/work-p5-c14-l1-45-ms-s26.md` | `work` | yes | — | 58 | `97a738c964cca34f3aa10e7eae40ed8e64043d11f4d787819c913be84e3e5264` |
| 1287 | `plans/work-p5-c14-l1-45-mt-s26.md` → `plans/archive/work-p5-c14-l1-45-mt-s26.md` | `work` | yes | — | 289 | `44a5dce5392d7ad41221cf0750765ee6f034f39718d750b42af33113f47207dd` |
| 1288 | `plans/work-p5-c14-l1-45-mu-s26.md` → `plans/archive/work-p5-c14-l1-45-mu-s26.md` | `work` | yes | — | 341 | `7e70d80610c07ab4ec79d1a39269126c997a95d50152117220118e06707d3c8d` |
| 1289 | `plans/work-p5-c14-l1-45-mx-s26.md` → `plans/archive/work-p5-c14-l1-45-mx-s26.md` | `work` | yes | — | 292 | `9ebd2eee4feb65f2bf324254be06c00a1c33b7c60aa9b8b99c625329f02057ea` |
| 1290 | `plans/work-p5-c14-l1-45-nb-s26.md` → `plans/archive/work-p5-c14-l1-45-nb-s26.md` | `work` | yes | — | 58 | `a0a9ecd5cebbfaa38f58be5ea8ebbabc70fc5e0df1ce8514bc66b5c9a6a43ae0` |
| 1291 | `plans/work-p5-c14-l1-45-nd-s26.md` → `plans/archive/work-p5-c14-l1-45-nd-s26.md` | `work` | yes | — | 58 | `02b6a725a5f53ce81f72e501df5e959376fe57728c3e1c2a172a6c6cdca7a8c1` |
| 1292 | `plans/work-p5-c14-l1-45-ne-s26.md` → `plans/archive/work-p5-c14-l1-45-ne-s26.md` | `work` | yes | — | 58 | `2e1ca1939febf539e7fe88874005f7ced89c62d1a4866ca3a3d74f5a13a31c2a` |
| 1293 | `plans/work-p5-c14-l1-45-ni-s26.md` → `plans/archive/work-p5-c14-l1-45-ni-s26.md` | `work` | yes | — | 58 | `e68baf8278b337d1c7e887f24d41b2d46fb224c58e26c77b0309e54754f8af6e` |
| 1294 | `plans/work-p5-c14-l1-45-nk-s26.md` → `plans/archive/work-p5-c14-l1-45-nk-s26.md` | `work` | yes | — | 304 | `5e8236458b64da7aff6d3d437986567757d5f1ecc47ce808ea1ec114a38dc494` |
| 1295 | `plans/work-p5-c14-l1-45-nq-s26.md` → `plans/archive/work-p5-c14-l1-45-nq-s26.md` | `work` | yes | — | 58 | `1d23d6e70ea826832b24102c5dccab4b3bf36e40b44e4c7c5cbc0435ab313cca` |
| 1296 | `plans/work-p5-c14-l1-45-nr-s26.md` → `plans/archive/work-p5-c14-l1-45-nr-s26.md` | `work` | yes | — | 157 | `fc19df29e9eb3d524fbaa71268248afd4303c787348e6bd7444117fa22fd9329` |
| 1297 | `plans/work-p5-c14-l1-45-ns2-s26.md` → `plans/archive/work-p5-c14-l1-45-ns2-s26.md` | `work` | yes | — | 75 | `93ae8bf1b96470fb81b593a36cd53649358374cdf5f0e757acc4edbfe116e147` |
| 1298 | `plans/work-p5-c14-l1-45-nt-s26.md` → `plans/archive/work-p5-c14-l1-45-nt-s26.md` | `work` | yes | — | 309 | `ebd75a6e27e128f938e869ec1dffff65fbd590409b660b759c1d6053d6566035` |
| 1299 | `plans/work-p5-c14-l1-45-nu-s26.md` → `plans/archive/work-p5-c14-l1-45-nu-s26.md` | `work` | yes | — | 143 | `78842a4950eb23f98a1d141bc7a2c58c7ed1249b07014f4296a52ede8df17725` |
| 1300 | `plans/work-p5-c14-l1-45-nv-s26.md` → `plans/archive/work-p5-c14-l1-45-nv-s26.md` | `work` | yes | — | 75 | `0e757a10607d9368d94328179904c06de4f88d4d61afe4e04eee53a517f203dc` |
| 1301 | `plans/work-p5-c14-l1-45-nw-s26.md` → `plans/archive/work-p5-c14-l1-45-nw-s26.md` | `work` | yes | — | 58 | `319562147fa74d7a5795408c9c01e121fcd14dc906c737f34f29ffad126f0841` |
| 1302 | `plans/work-p5-c14-l1-45-nx-s26.md` → `plans/archive/work-p5-c14-l1-45-nx-s26.md` | `work` | yes | — | 358 | `d3c0a4d092f26f52c0118ab1df2ac99c01fdf459dfba4529dd09daeffebedefe` |
| 1303 | `plans/work-p5-c14-l1-45-ny-s26.md` → `plans/archive/work-p5-c14-l1-45-ny-s26.md` | `work` | yes | — | 58 | `cb8e3b81a12d5dfeb479b8912550309beea402829da36ed61045dd1624cf6984` |
| 1304 | `plans/work-p5-c14-l1-45-nz-s26.md` → `plans/archive/work-p5-c14-l1-45-nz-s26.md` | `work` | yes | — | 143 | `9a7657603b5fa58da579f8291194765b962a7b7695fd89f756ca9c99423d7c67` |
| 1305 | `plans/work-p5-c14-l1-45-o-s26.md` → `plans/archive/work-p5-c14-l1-45-o-s26.md` | `work` | yes | — | 58 | `7033afab7527e97b743704d957b070732876f44407f88f6d03636b383f5b7701` |
| 1306 | `plans/work-p5-c14-l1-45-os-s26.md` → `plans/archive/work-p5-c14-l1-45-os-s26.md` | `work` | yes | — | 58 | `8879af46697d294b8c93f1a38e2ddc202d69749685c9ee7716f67dd200ddacc1` |
| 1307 | `plans/work-p5-c14-l1-45-ot-s26.md` → `plans/archive/work-p5-c14-l1-45-ot-s26.md` | `work` | yes | — | 58 | `a5a7fa4879be686c9ae5d99b9b90fe96e9c1008f79ca309417abbdc56caaeb32` |
| 1308 | `plans/work-p5-c14-l1-45-ow-s26.md` → `plans/archive/work-p5-c14-l1-45-ow-s26.md` | `work` | yes | — | 320 | `fd1473f5196ca1317b79cfb76315f7db340363be78a8598d177f475ee81633e8` |
| 1309 | `plans/work-p5-c14-l1-45-oy-s26.md` → `plans/archive/work-p5-c14-l1-45-oy-s26.md` | `work` | yes | — | 75 | `7f6915fa912c0302a71b628ad006e7c7d5649fda97216e01ad499f3670da9c05` |
| 1310 | `plans/work-p5-c14-l1-45-pi-s26.md` → `plans/archive/work-p5-c14-l1-45-pi-s26.md` | `work` | yes | — | 143 | `2ef6f29b7839d3b0f579e772f0eadf5c92bb6f0e20f22a92a0d12953d7a8df32` |
| 1311 | `plans/work-p5-c14-l1-45-pl-s26.md` → `plans/archive/work-p5-c14-l1-45-pl-s26.md` | `work` | yes | — | 331 | `23cf9406677e714f1f6d487d76d2f6e675dc6f9c965bd0bebc09d9513e7f460f` |
| 1312 | `plans/work-p5-c14-l1-45-pm-s26.md` → `plans/archive/work-p5-c14-l1-45-pm-s26.md` | `work` | yes | — | 332 | `0692d44f63468382a1528b83c6f10c7fb64d454d1927454d096fc29f26b36cda` |
| 1313 | `plans/work-p5-c14-l1-45-po-s26.md` → `plans/archive/work-p5-c14-l1-45-po-s26.md` | `work` | yes | — | 143 | `2998e8c0c9b0d20774589aef99f79bf3f5e5ad121316b2ef8f3d5e8b61d512e5` |
| 1314 | `plans/work-p5-c14-l1-45-pr-s26.md` → `plans/archive/work-p5-c14-l1-45-pr-s26.md` | `work` | yes | — | 58 | `e0011fdcf7f41c6eb70331a52960a53468bf6fabf1dbdf9309523ed4c13ac8a5` |
| 1315 | `plans/work-p5-c14-l1-45-pu-s26.md` → `plans/archive/work-p5-c14-l1-45-pu-s26.md` | `work` | yes | — | 377 | `031cbc08a66dce1258802c42a75bb7fd9b4fd3f46670f660a02f6b3104061c0d` |
| 1316 | `plans/work-p5-c14-l1-45-py-s26.md` → `plans/archive/work-p5-c14-l1-45-py-s26.md` | `work` | yes | — | 143 | `34771443fc256d5cbb46855633eeff149fa9f783b224db7f6cbe9bac8462f4d9` |
| 1317 | `plans/work-p5-c14-l1-45-qb-s26.md` → `plans/archive/work-p5-c14-l1-45-qb-s26.md` | `work` | yes | — | 75 | `edf4e2561063421ce168c6e03fa92ae5d7e37aaa1e75281ccc39c995bcc85133` |
| 1318 | `plans/work-p5-c14-l1-45-qc-s26.md` → `plans/archive/work-p5-c14-l1-45-qc-s26.md` | `work` | yes | — | 58 | `c6ef201ba02ee71a3d037eda4b8b86dfd81a0f409aaf33154b671a562633b0ae` |
| 1319 | `plans/work-p5-c14-l1-45-qd-s26.md` → `plans/archive/work-p5-c14-l1-45-qd-s26.md` | `work` | yes | — | 58 | `328c6bbfc23f464f863cbbd2a3c04eb2ec3780b8a911e3ce2ac56edfb58d65b0` |
| 1320 | `plans/work-p5-c14-l1-45-qf-s26.md` → `plans/archive/work-p5-c14-l1-45-qf-s26.md` | `work` | yes | — | 58 | `a507f2740f98f3e6a9d10537ce507140b9de6db92173de4ad82b0af3867a5d1e` |
| 1321 | `plans/work-p5-c14-l1-45-qg-s26.md` → `plans/archive/work-p5-c14-l1-45-qg-s26.md` | `work` | yes | — | 346 | `ce8d6e63a3478d83c659198d14ca65dcbd21f17d3f82bceef58eea5f46b034fd` |
| 1322 | `plans/work-p5-c14-l1-45-qi-s26.md` → `plans/archive/work-p5-c14-l1-45-qi-s26.md` | `work` | yes | — | 58 | `b8af24e22272cb6c4aa3f8863dc4bb12fe2ae724b2885636cd3ee9c159588541` |
| 1323 | `plans/work-p5-c14-l1-45-qj-s26.md` → `plans/archive/work-p5-c14-l1-45-qj-s26.md` | `work` | yes | — | 143 | `492a113b8157cec00e902ba5d0d66aaf15dfa428d8ca235c1218456f8762b8f3` |
| 1324 | `plans/work-p5-c14-l1-45-qk-s26.md` → `plans/archive/work-p5-c14-l1-45-qk-s26.md` | `work` | yes | — | 387 | `39d88c98fa3ae8022b38e85af336a852e4bb9900a846efa92f4e02e9fddb26f9` |
| 1325 | `plans/work-p5-c14-l1-45-ql-s26.md` → `plans/archive/work-p5-c14-l1-45-ql-s26.md` | `work` | yes | — | 75 | `6a4b607731b247b978b0ae892bd36b504610b82bd4485b8f00d3d8f919044955` |
| 1326 | `plans/work-p5-c14-l1-45-qm-s26.md` → `plans/archive/work-p5-c14-l1-45-qm-s26.md` | `work` | yes | — | 389 | `47f3851c79ffed3d7a6f53cac34f7d74d43dd4475c90b8013a59055fe692d9f9` |
| 1327 | `plans/work-p5-c14-l1-45-qn-s26.md` → `plans/archive/work-p5-c14-l1-45-qn-s26.md` | `work` | yes | — | 58 | `f4c0dd6dbf9a68c3c026d92ac335e5c8c17263c040d1b53ab6f3cc9112c0c7fd` |
| 1328 | `plans/work-p5-c14-l1-45-qo-s26.md` → `plans/archive/work-p5-c14-l1-45-qo-s26.md` | `work` | yes | — | 143 | `ca0a3181f700172e1f0aa74cbb39771e856155891e8bc4202180f57f90f6a9a5` |
| 1329 | `plans/work-p5-c14-l1-45-qp-s26.md` → `plans/archive/work-p5-c14-l1-45-qp-s26.md` | `work` | yes | — | 143 | `b714d27e4f2760ea0f26be59e65780afd5b8d3ecc95ce7e6d3cfb03b00700dca` |
| 1330 | `plans/work-p5-c14-l1-45-qs-s26.md` → `plans/archive/work-p5-c14-l1-45-qs-s26.md` | `work` | yes | — | 143 | `f016a5cbe4350ab84d9e47eb105ecf2987b5cc3f03d8697ebc3d3120e2e66f6e` |
| 1331 | `plans/work-p5-c14-l1-45-qt-s26.md` → `plans/archive/work-p5-c14-l1-45-qt-s26.md` | `work` | yes | — | 63 | `b6e95bbdff8ad18132018036ece739915ff194e1e235a43311d0887eea079426` |
| 1332 | `plans/work-p5-c14-l1-45-qu-s26.md` → `plans/archive/work-p5-c14-l1-45-qu-s26.md` | `work` | yes | — | 63 | `1512d3b99eea36644eb7c3a240525b3b5832880786c2f5149e2d66feb1d5cae0` |
| 1333 | `plans/work-p5-c14-l1-45-qv-s26.md` → `plans/archive/work-p5-c14-l1-45-qv-s26.md` | `work` | yes | — | 58 | `f204afe265a08dcb7ebf5ad4b60c63b3d1b73b4b5fc09394ed153f712d875a03` |
| 1334 | `plans/work-p5-c14-l1-45-qw-s26.md` → `plans/archive/work-p5-c14-l1-45-qw-s26.md` | `work` | yes | — | 157 | `fcfd2b7eec2f07e34dce1301aff5c5b007a3059918a5e25eb47ad1d2725f1b6f` |
| 1335 | `plans/work-p5-c14-l1-45-qz-s26.md` → `plans/archive/work-p5-c14-l1-45-qz-s26.md` | `work` | yes | — | 58 | `23a3dca847edf9e5fb7aee9c2bc3f3ba470412b1ce47518f8763af654d086dd6` |
| 1336 | `plans/work-p5-c14-l1-45-ra-s26.md` → `plans/archive/work-p5-c14-l1-45-ra-s26.md` | `work` | yes | — | 143 | `d68f986738c05d593704d7a85cb466935946f2eb3fe8eb7b6c476cfbe97d3379` |
| 1337 | `plans/work-p5-c14-l1-45-rb-s26.md` → `plans/archive/work-p5-c14-l1-45-rb-s26.md` | `work` | yes | — | 143 | `f06ca4e3f0c58da1aee9ccbdef7156b814710c85edf96b63a63c0e3c33ebd766` |
| 1338 | `plans/work-p5-c14-l1-45-rf-s26.md` → `plans/archive/work-p5-c14-l1-45-rf-s26.md` | `work` | yes | — | 69 | `31b88e0b9988960319998c531434553425b9ac2b37caaaf8916da884bbe00427` |
| 1339 | `plans/work-p5-c14-l1-45-rg-s26.md` → `plans/archive/work-p5-c14-l1-45-rg-s26.md` | `work` | yes | — | 157 | `e73ccbc40ee4b8d611de920dd47acba99eeeff66b987df6880d1ff0f41f24daa` |
| 1340 | `plans/work-p5-c14-l1-45-ri-s26.md` → `plans/archive/work-p5-c14-l1-45-ri-s26.md` | `work` | yes | — | 69 | `d2739a6eed86bb46f682c2dc578d23d28461baa3110321287baf500f5099e082` |
| 1341 | `plans/work-p5-c14-l1-45-rj-s26.md` → `plans/archive/work-p5-c14-l1-45-rj-s26.md` | `work` | yes | — | 69 | `7c79f221ec576dd0226df3c81ea91163b57b73723e74a5cb2c4dcc234c72fd3a` |
| 1342 | `plans/work-p5-c14-l1-45-rk-s26.md` → `plans/archive/work-p5-c14-l1-45-rk-s26.md` | `work` | yes | — | 58 | `144f959163666e608c968997bd17384acd3895bcafd90287a095b1140ba2f5be` |
| 1343 | `plans/work-p5-c14-l1-45-rl-s26.md` → `plans/archive/work-p5-c14-l1-45-rl-s26.md` | `work` | yes | — | 229 | `03d00eff3552c3f26c6d46fe5bd88f2a59ef512523163ff8d15d3818536fb04d` |
| 1344 | `plans/work-p5-c14-l1-45-rm-s26.md` → `plans/archive/work-p5-c14-l1-45-rm-s26.md` | `work` | yes | — | 58 | `1a93cd012e52cdeb3f37ea3fac2828222e4bdb4b9c450d1b7ed2e7c3a3c54a6c` |
| 1345 | `plans/work-p5-c14-l1-45-rn-s26.md` → `plans/archive/work-p5-c14-l1-45-rn-s26.md` | `work` | yes | — | 58 | `7e2c926ab0b15f05e704d1ac61dbe9a9ef0730c0d88d196e91d848891248e3a6` |
| 1346 | `plans/work-p5-c14-l1-45-rq-s26.md` → `plans/archive/work-p5-c14-l1-45-rq-s26.md` | `work` | yes | — | 58 | `3ae2e55cf1f93faea566a1982c9a2fabf805518347b72fa32587b3fa2d395ab8` |
| 1347 | `plans/work-p5-c14-l1-45-rt-s26.md` → `plans/archive/work-p5-c14-l1-45-rt-s26.md` | `work` | yes | — | 63 | `3209916c0005e3fe28ad37ea3b669592777480e35467074f9fca900f2870ef2a` |
| 1348 | `plans/work-p5-c14-l1-45-rv-s26.md` → `plans/archive/work-p5-c14-l1-45-rv-s26.md` | `work` | yes | — | 232 | `eeabe1f0e8e72e38cda9a49ce11276cbabcd2084d094afcf478825e6e6a88bb4` |
| 1349 | `plans/work-p5-c14-l1-45-ry-s26.md` → `plans/archive/work-p5-c14-l1-45-ry-s26.md` | `work` | yes | — | 157 | `0c615361d7b0a7e76efaa48971bbfced49f9000d0478328e521091a5e4088019` |
| 1350 | `plans/work-p5-c14-l1-45-rz-s26.md` → `plans/archive/work-p5-c14-l1-45-rz-s26.md` | `work` | yes | — | 69 | `8c527cd93384ee6a9c2c7f3b32a5eb7ddccfbee09e67ab7ba7de21ffcc0a1c9e` |
| 1351 | `plans/work-p5-c14-l1-45-sa-s26.md` → `plans/archive/work-p5-c14-l1-45-sa-s26.md` | `work` | yes | — | 232 | `b3f3e29a08a1c5d2b5899df8ed15bc67c053acee3b432a05750e55ecf81aa6a8` |
| 1352 | `plans/work-p5-c14-l1-45-sb-s26.md` → `plans/archive/work-p5-c14-l1-45-sb-s26.md` | `work` | yes | — | 143 | `4bebd72868efb78eee588f652c62f99368e00cda7e8e4b063d153a294da6b87b` |
| 1353 | `plans/work-p5-c14-l1-45-sc-s26.md` → `plans/archive/work-p5-c14-l1-45-sc-s26.md` | `work` | yes | — | 69 | `cf839cb70c7130c4cc879a00c420ba8b6357f463a87168a7de1008a63a48d843` |
| 1354 | `plans/work-p5-c14-l1-45-sd-s26.md` → `plans/archive/work-p5-c14-l1-45-sd-s26.md` | `work` | yes | — | 143 | `4a95c25bf193915f6f105f08339618fc534997b159ae909014ad3a0d09dd170b` |
| 1355 | `plans/work-p5-c14-l1-45-se-s26.md` → `plans/archive/work-p5-c14-l1-45-se-s26.md` | `work` | yes | — | 143 | `a15e613899bc9240b3471cba71e86650d85cddd562975ec60028e31896fa5d17` |
| 1356 | `plans/work-p5-c14-l1-45-sf-s26.md` → `plans/archive/work-p5-c14-l1-45-sf-s26.md` | `work` | yes | — | 69 | `071743226a7242c92ee9b31b2ed31772e2359863170de764af5eb504eb3a663a` |
| 1357 | `plans/work-p5-c14-l1-45-sg-s26.md` → `plans/archive/work-p5-c14-l1-45-sg-s26.md` | `work` | yes | — | 63 | `357bde93feebc9ffe747cb3c70416a07ee677fadeb44cb7ea0e5dcb458cda96a` |
| 1358 | `plans/work-p5-c14-l1-45-si-s26.md` → `plans/archive/work-p5-c14-l1-45-si-s26.md` | `work` | yes | — | 63 | `b6bb2456ee784ba2696e41f445e612165a0323b0e19ef68cfbe8eda805903125` |
| 1359 | `plans/work-p5-c14-l1-45-sk-s26.md` → `plans/archive/work-p5-c14-l1-45-sk-s26.md` | `work` | yes | — | 58 | `ed98aa115e2143b49dd949796324579abcdcf4e22016936f4ccca29bbc067655` |
| 1360 | `plans/work-p5-c14-l1-45-sl-s26.md` → `plans/archive/work-p5-c14-l1-45-sl-s26.md` | `work` | yes | — | 58 | `3971a05d6780be47071bff04d85ce421deeffadd7e6a567bd6d98cf2132af560` |
| 1361 | `plans/work-p5-c14-l1-45-sm-s26.md` → `plans/archive/work-p5-c14-l1-45-sm-s26.md` | `work` | yes | — | 69 | `d842fbfccc05445065c24bca80269114e1873a11920d346cc0367dd50a048cd8` |
| 1362 | `plans/work-p5-c14-l1-45-sn-s26.md` → `plans/archive/work-p5-c14-l1-45-sn-s26.md` | `work` | yes | — | 69 | `19e940c95292804187be80d94995e658e045141afb3ca57b2bb05002e4a29db5` |
| 1363 | `plans/work-p5-c14-l1-45-so-s26.md` → `plans/archive/work-p5-c14-l1-45-so-s26.md` | `work` | yes | — | 69 | `533a3ad73b8f918774f59dcbbcb1e4eb6321d3b0b456b28b07397b8495b8abb8` |
| 1364 | `plans/work-p5-c14-l1-45-sp-s26.md` → `plans/archive/work-p5-c14-l1-45-sp-s26.md` | `work` | yes | — | 63 | `4bd8f272c223a46cda20a8e7acadcb778ee9153366be3536398a39e3ab489029` |
| 1365 | `plans/work-p5-c14-l1-45-sq-s26.md` → `plans/archive/work-p5-c14-l1-45-sq-s26.md` | `work` | yes | — | 143 | `4dbc22a1ea093d07aa23353390406f73fc053bd9acd90bc9396e856ff7d38565` |
| 1366 | `plans/work-p5-c14-l1-45-ss-s26.md` → `plans/archive/work-p5-c14-l1-45-ss-s26.md` | `work` | yes | — | 63 | `85013034340185ce9e1eb6b3785affb83cea486c8e3aa9266fb79b87e1e94bfa` |
| 1367 | `plans/work-p5-c14-l1-45-st-s26.md` → `plans/archive/work-p5-c14-l1-45-st-s26.md` | `work` | yes | — | 63 | `0767a597d543d51b2ab96dc8a33191a827e7778d30d5949df615fb1d43175dc3` |
| 1368 | `plans/work-p5-c14-l1-45-su-s26.md` → `plans/archive/work-p5-c14-l1-45-su-s26.md` | `work` | yes | — | 63 | `03f50e691581eea0608b4e475d369034e2253b1250f31f02635a7a881ff369d3` |
| 1369 | `plans/work-p5-c14-l1-45-sv-s26.md` → `plans/archive/work-p5-c14-l1-45-sv-s26.md` | `work` | yes | — | 58 | `0092f4cf8f1368cf8095ac9980b1bed97a4197a69bf76dc1c0d2f14116051ce6` |
| 1370 | `plans/work-p5-c14-l1-45-sx-s26.md` → `plans/archive/work-p5-c14-l1-45-sx-s26.md` | `work` | yes | — | 157 | `9172950be7b8afc954141af27fe5c4f05553ffd4bb4d661e565f3ab2b2926074` |
| 1371 | `plans/work-p5-c14-l101-160-bt-s26.md` → `plans/archive/work-p5-c14-l101-160-bt-s26.md` | `work` | yes | — | 73 | `6c8864dd5f1441f5bf3490d17c709c5c99bc741f8c20673ec702e228df453b75` |
| 1372 | `plans/work-p5-c14-l136-180-co-s26.md` → `plans/archive/work-p5-c14-l136-180-co-s26.md` | `work` | yes | — | 76 | `42f12fb44cba9f2033e3d673d36b3a3f7d501395044ebbd04df2d98e840c0a11` |
| 1373 | `plans/work-p5-c14-l161-220-br-s26.md` → `plans/archive/work-p5-c14-l161-220-br-s26.md` | `work` | yes | — | 221 | `6482865d4a44d76074527d8d56cfca4ea8bd5c6a49d9b0d3ccb344a806cbac94` |
| 1374 | `plans/work-p5-c14-l161-220-cd-s26.md` → `plans/archive/work-p5-c14-l161-220-cd-s26.md` | `work` | yes | — | 338 | `77aa75da58e3f23aaaa07f8e93df3411e936cfb7f4a6efc3ed8f8516e35063fc` |
| 1375 | `plans/work-p5-c14-l221-275-bv-s26.md` → `plans/archive/work-p5-c14-l221-275-bv-s26.md` | `work` | yes | — | 218 | `e9e61092ebf1872a0db38c48561a942287961e75fecf3df88033917919455699` |
| 1376 | `plans/work-p5-c14-l25-60-bc-s26.md` → `plans/archive/work-p5-c14-l25-60-bc-s26.md` | `work` | yes | — | 68 | `dc0eb51f6ed89c33801f9d2fc3fe58dd717bd7132b66e111e51d2e01b2dcb3f6` |
| 1377 | `plans/work-p5-c14-l25-60-bo-s26.md` → `plans/archive/work-p5-c14-l25-60-bo-s26.md` | `work` | yes | — | 163 | `dbc28d58aa4f19e8775ae9ae701be29102eaac807643bf18606c27c388d34187` |
| 1378 | `plans/work-p5-c14-l25-60-by-s26.md` → `plans/archive/work-p5-c14-l25-60-by-s26.md` | `work` | yes | — | 134 | `e0bcb4d26168e0cd8a5b4ebded844621aba0d982f3ad476fdb49b54329e8bafa` |
| 1379 | `plans/work-p5-c14-l260-275-az-s26.md` → `plans/archive/work-p5-c14-l260-275-az-s26.md` | `work` | yes | — | 155 | `cbb5b223d58009320ac55cefbbdfd2b2b0764650154180a84ada40b4a0e4fbe0` |
| 1380 | `plans/work-p5-c14-l260-275-qv-s26.md` → `plans/archive/work-p5-c14-l260-275-qv-s26.md` | `work` | yes | — | 84 | `dce153c366d31ff7a235ad0b4da2bfcea819bffc1efeb17f0e6236c15918a4ae` |
| 1381 | `plans/work-p5-c14-l260-275-re-s26.md` → `plans/archive/work-p5-c14-l260-275-re-s26.md` | `work` | yes | — | 40 | `abd452ecce8ed69deb95635d095d0928014e013e3518db5db0884154d881e59c` |
| 1382 | `plans/work-p5-c14-l260-275-rj-s26.md` → `plans/archive/work-p5-c14-l260-275-rj-s26.md` | `work` | yes | — | 155 | `00cd4492bf228ce78a783bbf2f31f7d10373ddf4772882c148a57cf6f2c7519c` |
| 1383 | `plans/work-p5-c14-l260-275-rl-s26.md` → `plans/archive/work-p5-c14-l260-275-rl-s26.md` | `work` | yes | — | 84 | `2fa7d5a98e925915f34c8d8896b8d6f9cdd9e53d3d09ccfc4bd913e8c773b1d8` |
| 1384 | `plans/work-p5-c14-l260-275-rn-s26.md` → `plans/archive/work-p5-c14-l260-275-rn-s26.md` | `work` | yes | — | 29 | `a035ba8d73d9c0d73a2da4f5f1deeae708102b11dfe856d96e0d63cfa9164ad1` |
| 1385 | `plans/work-p5-c14-l260-275-sa-s26.md` → `plans/archive/work-p5-c14-l260-275-sa-s26.md` | `work` | yes | — | 29 | `b9d28ab77cdb511a8cf145091c64ae5d141a00ccd662b64306da2b002e30de5f` |
| 1386 | `plans/work-p5-c14-l260-275-sb-s26.md` → `plans/archive/work-p5-c14-l260-275-sb-s26.md` | `work` | yes | — | 154 | `5fbf9476076589330626e0f07c4e4f0918e481bc6fbd88110dd326d671366eff` |
| 1387 | `plans/work-p5-c14-l260-275-sc-s26.md` → `plans/archive/work-p5-c14-l260-275-sc-s26.md` | `work` | yes | — | 29 | `8d768cb2691dd76517932d7114345df61ac26241cb86718193b014d988609bbc` |
| 1388 | `plans/work-p5-c14-l260-275-sd-s26.md` → `plans/archive/work-p5-c14-l260-275-sd-s26.md` | `work` | yes | — | 84 | `cd45cc2206082b85ce40f1682da50477d7ac07f75b5223ab725060279d7e2571` |
| 1389 | `plans/work-p5-c14-l260-275-se-s26.md` → `plans/archive/work-p5-c14-l260-275-se-s26.md` | `work` | yes | — | 157 | `61e650137715a9688b7369d602d6824a33485109984d036f2a7b8a499eb7047a` |
| 1390 | `plans/work-p5-c14-l260-275-sf-s26.md` → `plans/archive/work-p5-c14-l260-275-sf-s26.md` | `work` | yes | — | 29 | `d3c46117b9b2d1db89800cb236a193609cd26c92391451b1be85f0d62ab2044c` |
| 1391 | `plans/work-p5-c14-l260-275-sj-s26.md` → `plans/archive/work-p5-c14-l260-275-sj-s26.md` | `work` | yes | — | 29 | `4c5ce70c11c075ab11147c02f638a270a9ac2640469c3bc5275cf9a1c95ea0cf` |
| 1392 | `plans/work-p5-c14-l260-275-sk-s26.md` → `plans/archive/work-p5-c14-l260-275-sk-s26.md` | `work` | yes | — | 29 | `ab19a4734a56cf107379bd86ec898e6d66f25c7851dba026ed56b1f880ee9b25` |
| 1393 | `plans/work-p5-c14-l260-275-sn-s26.md` → `plans/archive/work-p5-c14-l260-275-sn-s26.md` | `work` | yes | — | 155 | `8430fce492ede7afe5a688f8d975b6157b0da50c152806e7b2545dc736a1b4c5` |
| 1394 | `plans/work-p5-c14-l260-275-sp-s26.md` → `plans/archive/work-p5-c14-l260-275-sp-s26.md` | `work` | yes | — | 40 | `c3f86af8dc50b9a57f52ae88d88a312160a2ec798081b874e2d34637a7bf3e90` |
| 1395 | `plans/work-p5-c14-l260-275-ss-s26.md` → `plans/archive/work-p5-c14-l260-275-ss-s26.md` | `work` | yes | — | 40 | `e5fca7fa4f8537cc7cd2c8313c181d9c2f12eaa8c08eacb1305f2d772c9cb73a` |
| 1396 | `plans/work-p5-c14-l61-100-bd-s26.md` → `plans/archive/work-p5-c14-l61-100-bd-s26.md` | `work` | yes | — | 105 | `b3611b0467e97f6a8c6554c983b05c19b9ee5c9450a4419bc9332f03f55a335d` |
| 1397 | `plans/work-p5-c14-l61-100-bz-s26.md` → `plans/archive/work-p5-c14-l61-100-bz-s26.md` | `work` | yes | — | 53 | `b02120710a61a2216ceadd7ff330ee5a0d2312e145056716fd2812f288a8d943` |
| 1398 | `plans/work-p5-c14-manifest-entries-ag-fix-s26.md` → `plans/archive/work-p5-c14-manifest-entries-ag-fix-s26.md` | `work` | yes | — | 141 | `fc3e525cd77435af94135409528ce24a97ec9b0ca02cd45297a808b0889787b8` |
| 1399 | `plans/work-p5-c14-measures-facts-s26.md` → `plans/archive/work-p5-c14-measures-facts-s26.md` | `work` | yes | — | 26 | `7f1a2d7c818edb40bbbe32a35df8f154047d45519439df44745967121bfe135e` |
| 1400 | `plans/work-p5-c14-measures-fix-s26.md` → `plans/archive/work-p5-c14-measures-fix-s26.md` | `work` | yes | — | 55 | `52ba886d4f10d366bc82da68efc51e5c158dbd958c5ff4b5f5428b80f39c65e7` |
| 1401 | `plans/work-p5-c14-measures-s26.md` → `plans/archive/work-p5-c14-measures-s26.md` | `work` | yes | — | 78 | `a73b18f98d57d1cb4b2b20e371519f0a2d83de1c2628edaae62d0b4b3273d9b1` |
| 1402 | `plans/work-p5-c14-median-recheck-s26.md` → `plans/archive/work-p5-c14-median-recheck-s26.md` | `work` | yes | — | 25 | `c05dc73fec6231bed887399880214358982233fdcfdaf994b749fca1db74df0b` |
| 1403 | `plans/work-p5-c14-repro-recheck-fix-s24.md` → `plans/archive/work-p5-c14-repro-recheck-fix-s24.md` | `work` | yes | — | 256 | `ba0f75bd1630e50c53bfafe00069a21da4446762ab41bb94fd0b450abcd920c7` |
| 1404 | `plans/work-p5-c14-repro-recheck-s24.md` → `plans/archive/work-p5-c14-repro-recheck-s24.md` | `work` | yes | — | 237 | `1275c503f546b32611abcdb834c71f172281bbf1e27dc6ab6cbc52eb843340f5` |
| 1405 | `plans/work-p5-c14-round-names-s26.md` → `plans/archive/work-p5-c14-round-names-s26.md` | `work` | yes | — | 55 | `254bbf2e6f94b13d133a77eef8e0c338d9735e7ce63c7706b5a0d0be465dedb1` |
| 1406 | `plans/work-p5-c14-rounddocs-k-s26.md` → `plans/archive/work-p5-c14-rounddocs-k-s26.md` | `work` | yes | — | 59 | `1236ad16acde1885ef9908d205bdd5931044abf9f19cf7268b507f087d2130f3` |
| 1407 | `plans/work-p5-c14-rounds-verify-s26.md` → `plans/archive/work-p5-c14-rounds-verify-s26.md` | `work` | yes | — | 68 | `85d8639fb58aef471e683be6ce3752feb6c7b65bde510b6e974819ce3363d17f` |
| 1408 | `plans/work-p5-c14-tail-exact-ay-s26.md` → `plans/archive/work-p5-c14-tail-exact-ay-s26.md` | `work` | yes | — | 135 | `fcf255b391e5c890e35bdf116923f80c891c28d812e1b5fe2111527cb3ead938` |
| 1409 | `plans/work-p5-c15-approval-status-s26.md` → `plans/archive/work-p5-c15-approval-status-s26.md` | `work` | yes | — | 179 | `86bed131cdf3ded27d99858c35c96cfe610bcc0372b8afbd4634436ec1f7dad5` |
| 1410 | `plans/work-p5-c15-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c15-criteria-exact-aa-s26.md` | `work` | yes | — | 150 | `95d0b972d7906427c5642128bad47b2d53131683cb1c87d8e54f49a6651a1261` |
| 1411 | `plans/work-p5-c15-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c15-criteria-exact-ad-s26.md` | `work` | yes | — | 16 | `9ac95d4255dea16cfd1be31c6e73a874062ef19d48abdfa4777953a56494e084` |
| 1412 | `plans/work-p5-c15-evidence-command-lines-av-s26.md` → `plans/archive/work-p5-c15-evidence-command-lines-av-s26.md` | `work` | yes | — | 54 | `a47e065eb4c71a28df3893092a10bb927a60b798e94f365c22015493029f85e0` |
| 1413 | `plans/work-p5-c15-evidence-facts-ap-fix-s26.md` → `plans/archive/work-p5-c15-evidence-facts-ap-fix-s26.md` | `work` | yes | — | 119 | `0d6eff2984c815ab7065b1a841c95973b6ed748fdb57b55681c51c5f580232c9` |
| 1414 | `plans/work-p5-c15-evidence-facts-ap-s26.md` → `plans/archive/work-p5-c15-evidence-facts-ap-s26.md` | `work` | yes | — | 87 | `5aa5297380aec0e09e442587acbbe90c4d3935f593f545f892d899e8f6e01168` |
| 1415 | `plans/work-p5-c15-evidence-facts-ck-s26.md` → `plans/archive/work-p5-c15-evidence-facts-ck-s26.md` | `work` | yes | — | 35 | `83d1ab18e62f74920c8f04c4d5d92e1e0b850d9d7a54153edbc6c43b5a2be194` |
| 1416 | `plans/work-p5-c15-evidence-facts-cx-s26.md` → `plans/archive/work-p5-c15-evidence-facts-cx-s26.md` | `work` | yes | — | 33 | `96bf891efbddf1e6c06c542134fa0145f29f1c2a815190bbcbb2fa190b6d80cc` |
| 1417 | `plans/work-p5-c15-evidence-facts-dg-s26.md` → `plans/archive/work-p5-c15-evidence-facts-dg-s26.md` | `work` | yes | — | 34 | `1292deec7d06013e8c64cb7d1872d6daa792c38537532bf4c85acb4830c40759` |
| 1418 | `plans/work-p5-c15-evidence-facts-du-s26.md` → `plans/archive/work-p5-c15-evidence-facts-du-s26.md` | `work` | yes | — | 32 | `41ee39b5dff916e6e1d0efed57e4341648a0eb5b194922563f3263f2fd55db8d` |
| 1419 | `plans/work-p5-c15-evidence-facts-es-s26.md` → `plans/archive/work-p5-c15-evidence-facts-es-s26.md` | `work` | yes | — | 34 | `5bbce829ec9a0a4193a1f5251a2b874dcbde44ba107d0750eb06806ab3dc2371` |
| 1420 | `plans/work-p5-c15-evidence-facts-rm-s26.md` → `plans/archive/work-p5-c15-evidence-facts-rm-s26.md` | `work` | yes | — | 83 | `298133dfd0c2b36f9e3503846b030e51e5a7252c7a5ecfe006c1a434e63d57c2` |
| 1421 | `plans/work-p5-c15-evidence-facts-ro-s26.md` → `plans/archive/work-p5-c15-evidence-facts-ro-s26.md` | `work` | yes | — | 81 | `c267791e69c18a8e7de89bbf23011216b99ceeed21a15e57b5c6ce40bc33806c` |
| 1422 | `plans/work-p5-c15-evidence-facts-sd-s26.md` → `plans/archive/work-p5-c15-evidence-facts-sd-s26.md` | `work` | yes | — | 112 | `d386204798c6290a4e5cad5beaeb3d2f78c2b3a361de72248c6824fff5326b4d` |
| 1423 | `plans/work-p5-c15-evidence-facts-sg-s26.md` → `plans/archive/work-p5-c15-evidence-facts-sg-s26.md` | `work` | yes | — | 116 | `f83deb36e33860744c4d8e1199a4c395f3f22577a244589513090177af4a8fec` |
| 1424 | `plans/work-p5-c15-evidence-facts-si-s26.md` → `plans/archive/work-p5-c15-evidence-facts-si-s26.md` | `work` | yes | — | 51 | `928e512f0f9d2844ea13a96aea4c1bdb233e5d659bf1e3df1861c8034494317b` |
| 1425 | `plans/work-p5-c15-evidence-lines-f-s26.md` → `plans/archive/work-p5-c15-evidence-lines-f-s26.md` | `work` | yes | — | 21 | `5244abdd9f808facd732f55b626be1528474dde634e59da5e9a610db21b43a5d` |
| 1426 | `plans/work-p5-c15-file-ls-s26.md` → `plans/archive/work-p5-c15-file-ls-s26.md` | `work` | yes | — | 43 | `e696d4c36cc689861f07f2911c45d2c88bf1d6b050d1c44e28182f1deb7dfa48` |
| 1427 | `plans/work-p5-c15-files-s26.md` → `plans/archive/work-p5-c15-files-s26.md` | `work` | yes | — | 199 | `41e38b204985312011bfc0dba26cd13f211aee20c1778413195f0d13b79464cb` |
| 1428 | `plans/work-p5-c15-final-approval-s26.md` → `plans/archive/work-p5-c15-final-approval-s26.md` | `work` | yes | — | 78 | `90ca015b91298d8900174ae5c64b07fd769a90bb5c95620bf100be5bafb2d357` |
| 1429 | `plans/work-p5-c15-l1-20-cb-s26.md` → `plans/archive/work-p5-c15-l1-20-cb-s26.md` | `work` | yes | — | 33 | `ba2776ded1a1ebad3d1c8a20717bf3f5e69e0fee066a86cb2c6f00999162ee04` |
| 1430 | `plans/work-p5-c15-l1-41-ex-s26.md` → `plans/archive/work-p5-c15-l1-41-ex-s26.md` | `work` | yes | — | 71 | `bf755ce92be6f40b2103968ab092d9b65ad38ceefdfec20504d80956289579fe` |
| 1431 | `plans/work-p5-c15-l1-41-fl-s26.md` → `plans/archive/work-p5-c15-l1-41-fl-s26.md` | `work` | yes | — | 54 | `ce9f739eb69d076edcda37fb083efb4fa0d933cdb07ff8060f49c97b6faa5b95` |
| 1432 | `plans/work-p5-c15-l1-41-fw-s26.md` → `plans/archive/work-p5-c15-l1-41-fw-s26.md` | `work` | yes | — | 71 | `80ef6d25715f013e5e52921202401d7d73a2456b5b189f56615e5759ee95ad4e` |
| 1433 | `plans/work-p5-c15-l1-41-gj-s26.md` → `plans/archive/work-p5-c15-l1-41-gj-s26.md` | `work` | yes | — | 54 | `d1b07c6abff180fda987147875b5bfffac26f6d136491c51239ac0d973b9caf2` |
| 1434 | `plans/work-p5-c15-l1-41-gr-s26.md` → `plans/archive/work-p5-c15-l1-41-gr-s26.md` | `work` | yes | — | 54 | `845820690b493eff6d8441c4f4e6cddbe2f92fccf7e5da3c15783abe0c2bdac8` |
| 1435 | `plans/work-p5-c15-l1-41-gt-s26.md` → `plans/archive/work-p5-c15-l1-41-gt-s26.md` | `work` | yes | — | 212 | `f3ce9a358b3b70fe0f5a41b93159bf3d01fde86a212c463a0c8341bb7aabb524` |
| 1436 | `plans/work-p5-c15-l1-41-gz-s26.md` → `plans/archive/work-p5-c15-l1-41-gz-s26.md` | `work` | yes | — | 71 | `acba4b0ed1f11069fae47a15a3de7878a497fe578e5409345f488b65f4d4dc68` |
| 1437 | `plans/work-p5-c15-l1-41-hg-s26.md` → `plans/archive/work-p5-c15-l1-41-hg-s26.md` | `work` | yes | — | 262 | `3928f25fa38ed757ee9072740818ead57096f9c7833619b4af815e1de98864cb` |
| 1438 | `plans/work-p5-c15-l1-41-hm-s26.md` → `plans/archive/work-p5-c15-l1-41-hm-s26.md` | `work` | yes | — | 138 | `70d3d3a4331cdd5457d6ce9c8f4b1b52ab650ae4bd4019c3fa4e30e374b9478a` |
| 1439 | `plans/work-p5-c15-l1-41-ho-s26.md` → `plans/archive/work-p5-c15-l1-41-ho-s26.md` | `work` | yes | — | 71 | `207e2d9f291bc519c492f8c17bd6bd02abd8516d5e3cc9918945c8e678c6d3f7` |
| 1440 | `plans/work-p5-c15-l1-41-hv-s26.md` → `plans/archive/work-p5-c15-l1-41-hv-s26.md` | `work` | yes | — | 71 | `31f07ae9a5685b5ed035dcc01155f9b1f806b5850adeee75e9b5e0b6d53326e9` |
| 1441 | `plans/work-p5-c15-l1-41-id-s26.md` → `plans/archive/work-p5-c15-l1-41-id-s26.md` | `work` | yes | — | 138 | `7944b29b5cfb374b1060613d438d5c7b4915cd0aa658bb34d984f57380f2d3cf` |
| 1442 | `plans/work-p5-c15-l1-41-if-s26.md` → `plans/archive/work-p5-c15-l1-41-if-s26.md` | `work` | yes | — | 71 | `fc65151c197c743d803d047b990c30ef0df0dd83bebebe12bcb96542278f7ee1` |
| 1443 | `plans/work-p5-c15-l1-41-iq-s26.md` → `plans/archive/work-p5-c15-l1-41-iq-s26.md` | `work` | yes | — | 71 | `2427ff72b978bca169f3b509fcd0bf50e5920cda18bdad8fc7d6e622e5537d8e` |
| 1444 | `plans/work-p5-c15-l1-41-it-s26.md` → `plans/archive/work-p5-c15-l1-41-it-s26.md` | `work` | yes | — | 202 | `99a63a83ee8683179482bde6cf4e43cdc597498fe7c563657bb372cc7722c68f` |
| 1445 | `plans/work-p5-c15-l1-41-iv-s26.md` → `plans/archive/work-p5-c15-l1-41-iv-s26.md` | `work` | yes | — | 138 | `aeac7fc4176279a39699acc51f9c4398ba7a616f16f655e4f1b3e06e9e831b72` |
| 1446 | `plans/work-p5-c15-l1-41-je-s26.md` → `plans/archive/work-p5-c15-l1-41-je-s26.md` | `work` | yes | — | 54 | `d753ca3dff6173e4e545cd96ab3de269a5240d174edab0ec3e274b5f4ef3fd5c` |
| 1447 | `plans/work-p5-c15-l1-41-ji-s26.md` → `plans/archive/work-p5-c15-l1-41-ji-s26.md` | `work` | yes | — | 71 | `d1aa666c0e51c3d0885c70426e510265b500d3f4923663cb1d4599e69e66e7d8` |
| 1448 | `plans/work-p5-c15-l1-41-jk-s26.md` → `plans/archive/work-p5-c15-l1-41-jk-s26.md` | `work` | yes | — | 118 | `b8ddb515650292f71fe14b4c99825c011474ddbbf51d4203f8486f5418f6b36d` |
| 1449 | `plans/work-p5-c15-l1-41-kd-s26.md` → `plans/archive/work-p5-c15-l1-41-kd-s26.md` | `work` | yes | — | 54 | `d33c3c96dcf9b520194dbfb1ea06c664d8e94a8154641e7f87a55271fb6bbb62` |
| 1450 | `plans/work-p5-c15-l1-41-kh-s26.md` → `plans/archive/work-p5-c15-l1-41-kh-s26.md` | `work` | yes | — | 71 | `80c5c233e113b5f1eac6815f55b6597006d38d592cb97651a82c9511a62275bd` |
| 1451 | `plans/work-p5-c15-l1-41-kj-s26.md` → `plans/archive/work-p5-c15-l1-41-kj-s26.md` | `work` | yes | — | 54 | `e66baeb425fbb7b8a2f67256e8a0e71f846b073fd044ecce550fa9bc8e265915` |
| 1452 | `plans/work-p5-c15-l1-41-ks-s26.md` → `plans/archive/work-p5-c15-l1-41-ks-s26.md` | `work` | yes | — | 71 | `495a80c60bf4edeb5a0ed4a2e1d2881c2858b7f12747f2b5db78f326387f69fe` |
| 1453 | `plans/work-p5-c15-l1-41-lf-s26.md` → `plans/archive/work-p5-c15-l1-41-lf-s26.md` | `work` | yes | — | 71 | `13c5d17c25f859bf69b7617cbc73f6fe0739ec19a708955f45ad473cda5e286b` |
| 1454 | `plans/work-p5-c15-l1-41-li-s26.md` → `plans/archive/work-p5-c15-l1-41-li-s26.md` | `work` | yes | — | 118 | `0dca0bbf8ddbec8fee466812083e59055300c9784c2c43eea3bc5f3ff92bf3f9` |
| 1455 | `plans/work-p5-c15-l1-41-lj-s26.md` → `plans/archive/work-p5-c15-l1-41-lj-s26.md` | `work` | yes | — | 71 | `1d6cb1656a858a23dccd21276936c724430f353dedb5de469ee78374ec25f04e` |
| 1456 | `plans/work-p5-c15-l1-41-lk-s26.md` → `plans/archive/work-p5-c15-l1-41-lk-s26.md` | `work` | yes | — | 54 | `099f78ae39c8c24e8c1289c9886de0845326b60a682666c09218847abdac7267` |
| 1457 | `plans/work-p5-c15-l1-41-ll-s26.md` → `plans/archive/work-p5-c15-l1-41-ll-s26.md` | `work` | yes | — | 71 | `f3b4bce6615aadac94d6cdad66360689a27ca045560238b2fb8e45531765ac6f` |
| 1458 | `plans/work-p5-c15-l1-41-lo-s26.md` → `plans/archive/work-p5-c15-l1-41-lo-s26.md` | `work` | yes | — | 54 | `02a54ec154c57b724fe227995987392b9f1ba0ec8fb7bd38a701b9826255e013` |
| 1459 | `plans/work-p5-c15-l1-41-lr-s26.md` → `plans/archive/work-p5-c15-l1-41-lr-s26.md` | `work` | yes | — | 118 | `119d13e04fe829c7b81e46e3a496b363dd53e13c083f4781d93ec916b6e8e2a4` |
| 1460 | `plans/work-p5-c15-l1-41-ls-s26.md` → `plans/archive/work-p5-c15-l1-41-ls-s26.md` | `work` | yes | — | 54 | `1d96b6347be68bd80bf03116bf6e267ee81b4c1196180e56ade1fccadb6a7105` |
| 1461 | `plans/work-p5-c15-l1-41-lt-s26.md` → `plans/archive/work-p5-c15-l1-41-lt-s26.md` | `work` | yes | — | 54 | `1b8cc133471a5b6e1050bb88ff126d76d5f8ec0b29b933b22fb6c393e0c486ff` |
| 1462 | `plans/work-p5-c15-l1-41-lv-s26.md` → `plans/archive/work-p5-c15-l1-41-lv-s26.md` | `work` | yes | — | 71 | `efd41e80d7f445e4c6b9caeaad79e7a93cde89368ed84665d80808c263657591` |
| 1463 | `plans/work-p5-c15-l1-41-ly-s26.md` → `plans/archive/work-p5-c15-l1-41-ly-s26.md` | `work` | yes | — | 118 | `bd2de20f7fa06b3ea810b39da18de9ea859be81b83d4aeddf55c7afb6e9bad9a` |
| 1464 | `plans/work-p5-c15-l1-41-ma-s26.md` → `plans/archive/work-p5-c15-l1-41-ma-s26.md` | `work` | yes | — | 305 | `51d8c6687b97418d88afcc7bc156da8f364e3d785ba76ef63985c0069680d17a` |
| 1465 | `plans/work-p5-c15-l1-41-mc-s26.md` → `plans/archive/work-p5-c15-l1-41-mc-s26.md` | `work` | yes | — | 118 | `3e85e8b07c2f2d284532bbf88cf5b43cc5c7f158dd022e4f2aedb991f22468cb` |
| 1466 | `plans/work-p5-c15-l1-41-md-s26.md` → `plans/archive/work-p5-c15-l1-41-md-s26.md` | `work` | yes | — | 71 | `642d9df2bb5e70b97f5ed6c8f88e635e530bed002388a45651ff9230b6141d3c` |
| 1467 | `plans/work-p5-c15-l1-41-mi-s26.md` → `plans/archive/work-p5-c15-l1-41-mi-s26.md` | `work` | yes | — | 292 | `271932f6772f818307376193d7b749b9278b92ac79ad15a150c3ec3f1a47795b` |
| 1468 | `plans/work-p5-c15-l1-41-mm-s26.md` → `plans/archive/work-p5-c15-l1-41-mm-s26.md` | `work` | yes | — | 146 | `013213dfc3b347f9c9ed5e789646f2d7fef4d7ac4f2f4f8df0c52391b99aa4a0` |
| 1469 | `plans/work-p5-c15-l1-41-ms-s26.md` → `plans/archive/work-p5-c15-l1-41-ms-s26.md` | `work` | yes | — | 160 | `dd290d7133b33046f0adbdf97154577511420aee879124faec860ff50e7ac760` |
| 1470 | `plans/work-p5-c15-l1-41-mu-s26.md` → `plans/archive/work-p5-c15-l1-41-mu-s26.md` | `work` | yes | — | 71 | `5b9466d50f196c8779af4b03c8e204378633c1634e5c10823c787368b337f797` |
| 1471 | `plans/work-p5-c15-l1-41-mv-s26.md` → `plans/archive/work-p5-c15-l1-41-mv-s26.md` | `work` | yes | — | 314 | `4fb765abd1c756b56384d1c50e9fc68318067cf23442c57b7d532eb46d5804ac` |
| 1472 | `plans/work-p5-c15-l1-41-mx-s26.md` → `plans/archive/work-p5-c15-l1-41-mx-s26.md` | `work` | yes | — | 146 | `40eef2b45cc8f3ee9f346440043059655663549cca19686ff783eac134347f90` |
| 1473 | `plans/work-p5-c15-l1-41-my-s26.md` → `plans/archive/work-p5-c15-l1-41-my-s26.md` | `work` | yes | — | 54 | `ef99d796d634fbc3d715c8010aa9f9bbe0588d761303138b5e70104eaef4a898` |
| 1474 | `plans/work-p5-c15-l1-41-mz-s26.md` → `plans/archive/work-p5-c15-l1-41-mz-s26.md` | `work` | yes | — | 316 | `e4eb2fb004b48161edbcec90404030ca73016340e3c2bcecf59f75526612ec71` |
| 1475 | `plans/work-p5-c15-l1-41-nb-s26.md` → `plans/archive/work-p5-c15-l1-41-nb-s26.md` | `work` | yes | — | 303 | `ff63abd0041e19948792d05fea1cdfc7278075f23d7652539999c722281673b5` |
| 1476 | `plans/work-p5-c15-l1-41-nd-s26.md` → `plans/archive/work-p5-c15-l1-41-nd-s26.md` | `work` | yes | — | 160 | `3c2cea1e0d14ff0ee770015bc524475c3f8e40c135ff543323a9de0a80edccbe` |
| 1477 | `plans/work-p5-c15-l1-41-nf-s26.md` → `plans/archive/work-p5-c15-l1-41-nf-s26.md` | `work` | yes | — | 305 | `91149463c5175af2dbc4a0ab09959730743bf5125c4553d839ed012d50da12bc` |
| 1478 | `plans/work-p5-c15-l1-41-nh-s26.md` → `plans/archive/work-p5-c15-l1-41-nh-s26.md` | `work` | yes | — | 71 | `ea321933c25011741a8df21096f9c1d0646e316f9820590d9b975f4be934e3cb` |
| 1479 | `plans/work-p5-c15-l1-41-ni-s26.md` → `plans/archive/work-p5-c15-l1-41-ni-s26.md` | `work` | yes | — | 71 | `7f5c2c0ff5d213c472674bb65b84c50c2417e092f2d5679990c8f007147efc2a` |
| 1480 | `plans/work-p5-c15-l1-41-nn-s26.md` → `plans/archive/work-p5-c15-l1-41-nn-s26.md` | `work` | yes | — | 71 | `0e3c3ed965db329b7290cedb31c617a07b266a38f99213ce16186f921e1a1151` |
| 1481 | `plans/work-p5-c15-l1-41-no-s26.md` → `plans/archive/work-p5-c15-l1-41-no-s26.md` | `work` | yes | — | 71 | `e1dc649a90da90de3fc6020632e687f3c85459a6ef39cb40d37c726e632f1e98` |
| 1482 | `plans/work-p5-c15-l1-41-nr-s26.md` → `plans/archive/work-p5-c15-l1-41-nr-s26.md` | `work` | yes | — | 146 | `a9417b18521e54e1ec054b8143c5882fc9526463e5cb7584e093439a450d98c3` |
| 1483 | `plans/work-p5-c15-l1-41-ns-s26.md` → `plans/archive/work-p5-c15-l1-41-ns-s26.md` | `work` | yes | — | 146 | `d4566dec3e3c3dde1edc8ba10ff30c18f84d4965063ad8ed6bcc66652b1967a7` |
| 1484 | `plans/work-p5-c15-l1-41-nt-s26.md` → `plans/archive/work-p5-c15-l1-41-nt-s26.md` | `work` | yes | — | 71 | `1e380cbb2166678d707763fb6cc9c2af4239038a6bd0ddc5a5a93843d859b3fc` |
| 1485 | `plans/work-p5-c15-l1-41-nu-s26.md` → `plans/archive/work-p5-c15-l1-41-nu-s26.md` | `work` | yes | — | 317 | `a8fa3597656399e51db3f936c07cd07b022b51e93e634115dc0379521b102699` |
| 1486 | `plans/work-p5-c15-l1-41-nw-s26.md` → `plans/archive/work-p5-c15-l1-41-nw-s26.md` | `work` | yes | — | 160 | `9545f17a479bddbf5f4da31f43bf2a14583330b6a9ca862ba01a27c075d38592` |
| 1487 | `plans/work-p5-c15-l1-41-ny-s26.md` → `plans/archive/work-p5-c15-l1-41-ny-s26.md` | `work` | yes | — | 71 | `96001b10ffc6428a8060438343fa300a80ab0f818240a4d36fda8a493d0a3991` |
| 1488 | `plans/work-p5-c15-l1-41-os-s26.md` → `plans/archive/work-p5-c15-l1-41-os-s26.md` | `work` | yes | — | 71 | `97e58227309e13c5b2248a688db9cc351e2b6c39f690f579c4f26d492cb9ece6` |
| 1489 | `plans/work-p5-c15-l1-41-ou-s26.md` → `plans/archive/work-p5-c15-l1-41-ou-s26.md` | `work` | yes | — | 71 | `431b14ba462a679560d917d25598821cd8199a8a12f7c4e59376f3179fe23499` |
| 1490 | `plans/work-p5-c15-l1-41-ow-s26.md` → `plans/archive/work-p5-c15-l1-41-ow-s26.md` | `work` | yes | — | 146 | `d0faf76c5a932b38bfca675fe83ffdf2313656b537719ad8b82a658df10c1b92` |
| 1491 | `plans/work-p5-c15-l1-41-oz-s26.md` → `plans/archive/work-p5-c15-l1-41-oz-s26.md` | `work` | yes | — | 146 | `82876bb6f11986894b711256bec4f51925b7b6a969839ff3aa907d3c4a3e4e2f` |
| 1492 | `plans/work-p5-c15-l1-41-pd-s26.md` → `plans/archive/work-p5-c15-l1-41-pd-s26.md` | `work` | yes | — | 160 | `efa96c617fab41b50e46b1d8f16cfb0cd03d669f4c5ed4f3e64d6b9f5a029d41` |
| 1493 | `plans/work-p5-c15-l1-41-pf-s26.md` → `plans/archive/work-p5-c15-l1-41-pf-s26.md` | `work` | yes | — | 71 | `96af80e619fc359e6266a3b3dbd9189058cb9006325c842f4d65a8500c1f9a1c` |
| 1494 | `plans/work-p5-c15-l1-41-ph-s26.md` → `plans/archive/work-p5-c15-l1-41-ph-s26.md` | `work` | yes | — | 71 | `5907a577d8cd8587088f7788d550157bf52dc2c76a27515fba980d64c8cad301` |
| 1495 | `plans/work-p5-c15-l1-41-pi-s26.md` → `plans/archive/work-p5-c15-l1-41-pi-s26.md` | `work` | yes | — | 332 | `cb3ff4118a1d7470b6de3a7750c5d59fba5c6b5b2b6e854d0bc9786abdeed7df` |
| 1496 | `plans/work-p5-c15-l1-41-pj-s26.md` → `plans/archive/work-p5-c15-l1-41-pj-s26.md` | `work` | yes | — | 54 | `c7bc4ffb5713dbebcaf6511ba2c0d34d09b5ff7c4a8d1d93a3cbdcc1799b9c1a` |
| 1497 | `plans/work-p5-c15-l1-41-pl-s26.md` → `plans/archive/work-p5-c15-l1-41-pl-s26.md` | `work` | yes | — | 146 | `2a2f74c483a4eebcd95b53eb0e9d9090d89bd4dfc07f79c82cab4269da0e5e06` |
| 1498 | `plans/work-p5-c15-l1-41-pm-s26.md` → `plans/archive/work-p5-c15-l1-41-pm-s26.md` | `work` | yes | — | 71 | `198308b734ac40454fa152bac18b1a98bfb43d50cf03afc79634f4638991d1bc` |
| 1499 | `plans/work-p5-c15-l1-41-po-s26.md` → `plans/archive/work-p5-c15-l1-41-po-s26.md` | `work` | yes | — | 337 | `6fe647cff8dee0637b41f95134ba5af1b9ffc92a57b83295415b331484258458` |
| 1500 | `plans/work-p5-c15-l1-41-pq-s26.md` → `plans/archive/work-p5-c15-l1-41-pq-s26.md` | `work` | yes | — | 350 | `fd96be44fbcdb8877e3b7d60806e37434cb7cdd220e4c06296623625a1e31a1b` |
| 1501 | `plans/work-p5-c15-l1-41-qc-s26.md` → `plans/archive/work-p5-c15-l1-41-qc-s26.md` | `work` | yes | — | 160 | `1349d2dc3d6650f1fa126e6abc619ce7a728abce0a87cac6a2cfb86a08a9bcc8` |
| 1502 | `plans/work-p5-c15-l1-41-qd-s26.md` → `plans/archive/work-p5-c15-l1-41-qd-s26.md` | `work` | yes | — | 160 | `360bd4d96ae5cbcae34a32627d309cd92af226c23e89bc640bfddeaa9cb45ae1` |
| 1503 | `plans/work-p5-c15-l1-41-qf-s26.md` → `plans/archive/work-p5-c15-l1-41-qf-s26.md` | `work` | yes | — | 71 | `a5e760739bf9f5421c476b2c2dfe66e3057223d073845a9a7ec527fb82e98c84` |
| 1504 | `plans/work-p5-c15-l1-41-qg-s26.md` → `plans/archive/work-p5-c15-l1-41-qg-s26.md` | `work` | yes | — | 71 | `a9cbf386091ed9dbedbe0054d87f4b29264caec6797045259015910919873aff` |
| 1505 | `plans/work-p5-c15-l1-41-qh-s26.md` → `plans/archive/work-p5-c15-l1-41-qh-s26.md` | `work` | yes | — | 71 | `dce78996b5bd165312bd411a868e91eda2d103af853640a1f081d068ae6c74f8` |
| 1506 | `plans/work-p5-c15-l1-41-qi-s26.md` → `plans/archive/work-p5-c15-l1-41-qi-s26.md` | `work` | yes | — | 71 | `82b4c8719ec92325ebf8a8dbefdc8896e7283cdd7242c06ec399c8519667bbef` |
| 1507 | `plans/work-p5-c15-l1-41-qj-s26.md` → `plans/archive/work-p5-c15-l1-41-qj-s26.md` | `work` | yes | — | 71 | `64d87840ec4f658532644a8f26a9f08d91fcfdbe2cd9706936851a2dc1dffc7a` |
| 1508 | `plans/work-p5-c15-l1-41-qk-s26.md` → `plans/archive/work-p5-c15-l1-41-qk-s26.md` | `work` | yes | — | 54 | `ce759f1c274a6d2e84316370ab573520552a766090932e0183691b8ad1bd966d` |
| 1509 | `plans/work-p5-c15-l1-41-ql-s26.md` → `plans/archive/work-p5-c15-l1-41-ql-s26.md` | `work` | yes | — | 54 | `42baeb675dcfc2e2f14270c466fed5cd448a7fda936f84524ccc4557b0c86c31` |
| 1510 | `plans/work-p5-c15-l1-41-qn-s26.md` → `plans/archive/work-p5-c15-l1-41-qn-s26.md` | `work` | yes | — | 71 | `8558921eef959b1e2a68afffb7bb36da7faaf5cb9d20eea21c1e2deb00c9c696` |
| 1511 | `plans/work-p5-c15-l1-41-qr-s26.md` → `plans/archive/work-p5-c15-l1-41-qr-s26.md` | `work` | yes | — | 71 | `0968cd3543c2270f032a380257f315802082dc2801fc5138a61b07bfaff813ec` |
| 1512 | `plans/work-p5-c15-l1-41-qs-s26.md` → `plans/archive/work-p5-c15-l1-41-qs-s26.md` | `work` | yes | — | 71 | `bccc7ed81c68597336847d627d285a4ec42bf55cc67f780f502d29c8884adc07` |
| 1513 | `plans/work-p5-c15-l1-41-qt-s26.md` → `plans/archive/work-p5-c15-l1-41-qt-s26.md` | `work` | yes | — | 146 | `5ec63dedb57c98a32ebb638694bd845078875f92e182c8cc6e39bd67688e9987` |
| 1514 | `plans/work-p5-c15-l1-41-qu-s26.md` → `plans/archive/work-p5-c15-l1-41-qu-s26.md` | `work` | yes | — | 146 | `d14eae0a11852fe6adddf4a03567cf6bad36d0fd37f799cd8103458b8aa8111d` |
| 1515 | `plans/work-p5-c15-l1-41-qv-s26.md` → `plans/archive/work-p5-c15-l1-41-qv-s26.md` | `work` | yes | — | 71 | `15f104dd43f9ad10901a7ca497f3c0f6a3e984d63601278e307f906fe181e92f` |
| 1516 | `plans/work-p5-c15-l1-41-qw-s26.md` → `plans/archive/work-p5-c15-l1-41-qw-s26.md` | `work` | yes | — | 59 | `c668a4a61e774e7be619adbac1f5105682489f23eb3bff5cc68e22b4bd354a8d` |
| 1517 | `plans/work-p5-c15-l1-41-rb-s26.md` → `plans/archive/work-p5-c15-l1-41-rb-s26.md` | `work` | yes | — | 59 | `3b20b2cf8b7b886d7e333ec7b77e09b610fdcd7695e8e761534b3cc5d669870a` |
| 1518 | `plans/work-p5-c15-l1-41-rc-s26.md` → `plans/archive/work-p5-c15-l1-41-rc-s26.md` | `work` | yes | — | 59 | `d0f8e2e478f810d5a2c328be24a4e9d28102b86e88a17315cb0ff45492189d31` |
| 1519 | `plans/work-p5-c15-l1-41-rd-s26.md` → `plans/archive/work-p5-c15-l1-41-rd-s26.md` | `work` | yes | — | 59 | `9f4c0dcffda98d15e1f967cfb8f8553d6301174d363e844f83767119f18ceece` |
| 1520 | `plans/work-p5-c15-l1-41-re-s26.md` → `plans/archive/work-p5-c15-l1-41-re-s26.md` | `work` | yes | — | 59 | `d15c7db38e5a3298c53f0bce72acfd26323303a1b95ce16b1fd91480d2042fbf` |
| 1521 | `plans/work-p5-c15-l1-41-rk-s26.md` → `plans/archive/work-p5-c15-l1-41-rk-s26.md` | `work` | yes | — | 65 | `e6f4a2abb98a97177fc76685230abab1e8fe15484f1e54b731642b00ebb76261` |
| 1522 | `plans/work-p5-c15-l1-41-rn-s26.md` → `plans/archive/work-p5-c15-l1-41-rn-s26.md` | `work` | yes | — | 65 | `1a71bd0e0d16598b82fca8f01b74d0dfb3ee2efdd5c603d80fe2dba8406138db` |
| 1523 | `plans/work-p5-c15-l1-41-rp-s26.md` → `plans/archive/work-p5-c15-l1-41-rp-s26.md` | `work` | yes | — | 54 | `d5a2847e3051a41879b2a6d341d1c97c58d22aa193107f37b7c45b17f72d8cef` |
| 1524 | `plans/work-p5-c15-l1-41-rr-s26.md` → `plans/archive/work-p5-c15-l1-41-rr-s26.md` | `work` | yes | — | 59 | `e8405cf88c784971df2fd0c5d0d8a19eeafc6cbaa97154dae9eca401907c6706` |
| 1525 | `plans/work-p5-c15-l1-41-rs-s26.md` → `plans/archive/work-p5-c15-l1-41-rs-s26.md` | `work` | yes | — | 59 | `936ad0fbf3cc78eca8934b3547540e1ecc14fb5583c49f07c6575db1b361cb3e` |
| 1526 | `plans/work-p5-c15-l1-41-rt-s26.md` → `plans/archive/work-p5-c15-l1-41-rt-s26.md` | `work` | yes | — | 146 | `c4c3b32bb0b111f1cf7f4f7c8bbab42e4bf67f5a5b70db7761cfba19d02a529c` |
| 1527 | `plans/work-p5-c15-l1-41-rx-s26.md` → `plans/archive/work-p5-c15-l1-41-rx-s26.md` | `work` | yes | — | 59 | `848393209bc36afd10ad29b6ec3fc944af61ebf181ee8e6e224d95b3a3113c5d` |
| 1528 | `plans/work-p5-c15-l1-41-rz-s26.md` → `plans/archive/work-p5-c15-l1-41-rz-s26.md` | `work` | yes | — | 146 | `81206dcc3446893f48881c2ebca676681f6821707588902d1c706e5130ca279e` |
| 1529 | `plans/work-p5-c15-l1-41-sa-s26.md` → `plans/archive/work-p5-c15-l1-41-sa-s26.md` | `work` | yes | — | 54 | `36d99676b63f2313af9f751a708cb1d9d48ddd13a75f25f11874601c5db1e739` |
| 1530 | `plans/work-p5-c15-l1-41-sb-s26.md` → `plans/archive/work-p5-c15-l1-41-sb-s26.md` | `work` | yes | — | 54 | `885bd43893cddb2b6cef27e0cc0ee9c735de22a93a38a1df00ccb9d67370b905` |
| 1531 | `plans/work-p5-c15-l1-41-sd-s26.md` → `plans/archive/work-p5-c15-l1-41-sd-s26.md` | `work` | yes | — | 222 | `fd71decc13c11a75df415804bf5f1bc06b51b9f77a674032186056292c125317` |
| 1532 | `plans/work-p5-c15-l1-41-se-s26.md` → `plans/archive/work-p5-c15-l1-41-se-s26.md` | `work` | yes | — | 59 | `fbccfe1e7136aa4ebd80acec5240cfd35810f83f0a6eb23d26db0266346611c0` |
| 1533 | `plans/work-p5-c15-l1-41-sf-s26.md` → `plans/archive/work-p5-c15-l1-41-sf-s26.md` | `work` | yes | — | 146 | `34842b120d2ccecf68dd3735b132a2d3523f117060d2503062f26b0f74fcd46d` |
| 1534 | `plans/work-p5-c15-l1-41-sg-s26.md` → `plans/archive/work-p5-c15-l1-41-sg-s26.md` | `work` | yes | — | 54 | `81dca90078a49477bdec072ef1e63af5343215206a2b7acedc53e14f7adb25e5` |
| 1535 | `plans/work-p5-c15-l1-41-sh-s26.md` → `plans/archive/work-p5-c15-l1-41-sh-s26.md` | `work` | yes | — | 65 | `7eba5bb60405c6b761c92ce9ac0fc6bca57d363de63ed9811fde296eccebfe3f` |
| 1536 | `plans/work-p5-c15-l1-41-si-s26.md` → `plans/archive/work-p5-c15-l1-41-si-s26.md` | `work` | yes | — | 65 | `d58685560aeef1da4ed7f998ead04c9aab9ea6bffe6f4c4d7259036b849e42cc` |
| 1537 | `plans/work-p5-c15-l1-41-sk-s26.md` → `plans/archive/work-p5-c15-l1-41-sk-s26.md` | `work` | yes | — | 160 | `8eb131effe2180c17a93a4e418914b83be1cdbf7d8f0a6f7f1a74c46c871d893` |
| 1538 | `plans/work-p5-c15-l1-41-sl-s26.md` → `plans/archive/work-p5-c15-l1-41-sl-s26.md` | `work` | yes | — | 160 | `e7143d3618b23d2003e66e0c11fd32788381af5ed6ebc13c73c7145175ecb1ca` |
| 1539 | `plans/work-p5-c15-l1-41-sm-s26.md` → `plans/archive/work-p5-c15-l1-41-sm-s26.md` | `work` | yes | — | 146 | `ead3c41e137752dd6f16fb170092edbfd025f6ba64ffed559a9ce0555e9fbbf0` |
| 1540 | `plans/work-p5-c15-l1-41-sn-s26.md` → `plans/archive/work-p5-c15-l1-41-sn-s26.md` | `work` | yes | — | 146 | `a531599f70398fd1658113f85943bcd8e2f80e0e3a061e37e8bf86bb89586fd4` |
| 1541 | `plans/work-p5-c15-l1-41-so-s26.md` → `plans/archive/work-p5-c15-l1-41-so-s26.md` | `work` | yes | — | 146 | `acfade982e63625915dea2d432985e957e1b6db56c30c6620735c2af6d4390c8` |
| 1542 | `plans/work-p5-c15-l1-41-sp-s26.md` → `plans/archive/work-p5-c15-l1-41-sp-s26.md` | `work` | yes | — | 54 | `bbc2595063f08bbb3f4d38ee9dbb0eb7450ae698a224c5e5b73434dc5a27c46d` |
| 1543 | `plans/work-p5-c15-l1-41-sr-s26.md` → `plans/archive/work-p5-c15-l1-41-sr-s26.md` | `work` | yes | — | 146 | `d3c72c287440d99f90a9d8b5afd1ef58e5f4d2f9ff3e1bc8c77e4ddcb055a879` |
| 1544 | `plans/work-p5-c15-l1-41-su-s26.md` → `plans/archive/work-p5-c15-l1-41-su-s26.md` | `work` | yes | — | 54 | `69d804d3be233bbdc1707cdca44e810c44f617deceb694e0c61c041a34584112` |
| 1545 | `plans/work-p5-c15-l1-41-sv-s26.md` → `plans/archive/work-p5-c15-l1-41-sv-s26.md` | `work` | yes | — | 59 | `12185bbe8db20429cf37e8bc450093436faf1dc47cef38eb17089f4ed0fc5443` |
| 1546 | `plans/work-p5-c15-l1-41-sw-s26.md` → `plans/archive/work-p5-c15-l1-41-sw-s26.md` | `work` | yes | — | 54 | `5a54cc61cd5aabccc576e41aafa9cd2dfa4b665129a0cf9366f21c4c79f979f0` |
| 1547 | `plans/work-p5-c15-l1-41-sx-s26.md` → `plans/archive/work-p5-c15-l1-41-sx-s26.md` | `work` | yes | — | 59 | `17c4540737d1d2eb3b27e183234a247e6ebe88657ee539576f51c11e25359422` |
| 1548 | `plans/work-p5-c15-l1-41-ta-s26.md` → `plans/archive/work-p5-c15-l1-41-ta-s26.md` | `work` | yes | — | 65 | `69b2a7bcb6394d23f2cecd9ee59e959e4f28270106ad6241eb58ab8c8f0f173e` |
| 1549 | `plans/work-p5-c15-l1-41-td-s26.md` → `plans/archive/work-p5-c15-l1-41-td-s26.md` | `work` | yes | — | 65 | `76d2d73c27ca7270fed8f4a59768129b95665a741bd3210f862dc943726f0638` |
| 1550 | `plans/work-p5-c15-l25-41-bb-s26.md` → `plans/archive/work-p5-c15-l25-41-bb-s26.md` | `work` | yes | — | 47 | `b9637bc118dc31fc3e24af37021ee417607b5a909f18b0038978ea3c29fe7757` |
| 1551 | `plans/work-p5-c15-lastline-s26.md` → `plans/archive/work-p5-c15-lastline-s26.md` | `work` | yes | — | 84 | `7a4c8a9055d72957299fffceb22ecd757b7ea745328405e31ded6cb7a7595cac` |
| 1552 | `plans/work-p5-c15-lines-s26.md` → `plans/archive/work-p5-c15-lines-s26.md` | `work` | yes | — | 25 | `6944243c92bc048dc11e4582fcded06617b35327a9e8bc3c3afe4c3fa31c0772` |
| 1553 | `plans/work-p5-c15-manifest-entries-u-s26.md` → `plans/archive/work-p5-c15-manifest-entries-u-s26.md` | `work` | yes | — | 53 | `342e0d2fe94f7a84ee41208a644658200d090caffd9c00a30fdefaa8b5efe22b` |
| 1554 | `plans/work-p5-c15-mid-lines-ax-s26.md` → `plans/archive/work-p5-c15-mid-lines-ax-s26.md` | `work` | yes | — | 47 | `b37ddd08bfda54a2ddda64048df4a9b2ffc61012919d3f73560a02b8da287613` |
| 1555 | `plans/work-p5-c15-set-check-s26.md` → `plans/archive/work-p5-c15-set-check-s26.md` | `work` | yes | — | 106 | `cf21eabec2b428422577ae50dc6b901eaf2d7fa4e1e63e3d6ad34da4a2303445` |
| 1556 | `plans/work-p5-c15-set-facts-s26.md` → `plans/archive/work-p5-c15-set-facts-s26.md` | `work` | yes | — | 52 | `a9182ce3b97c8f0a7efeefd81ccfab8a5f0d5831258343ffa9a0eea2b7299461` |
| 1557 | `plans/work-p5-c15-snapshot-copies-t-s26.md` → `plans/archive/work-p5-c15-snapshot-copies-t-s26.md` | `work` | yes | — | 18 | `674666c461735302c033a0a28ab039540ffb93eb4cdbc6399c2348ec84ad7b34` |
| 1558 | `plans/work-p5-c16-approved-ah-extract-s24.md` → `plans/archive/work-p5-c16-approved-ah-extract-s24.md` | `work` | yes | — | 51 | `ef784a30a64fe1a7158c05ca273a0f688e279b0a25edddd5394483e340f0083f` |
| 1559 | `plans/work-p5-c16-brief-facts-s26.md` → `plans/archive/work-p5-c16-brief-facts-s26.md` | `work` | yes | — | 194 | `84cb5be358c524bab3a64d2282f1bee6092bcc7a107e2e9696183b279fc8d557` |
| 1560 | `plans/work-p5-c16-brief-fix-s26.md` → `plans/archive/work-p5-c16-brief-fix-s26.md` | `work` | yes | — | 147 | `53af3ac48109c45d9702399b995a59a96bbd15c1709d939e1aa28fdebbc70b7c` |
| 1561 | `plans/work-p5-c16-brief-repro-aq-s26.md` → `plans/archive/work-p5-c16-brief-repro-aq-s26.md` | `work` | yes | — | 68 | `454c5953d20486c8809f9a369a284a61d4d5860c1f7214ccd7cb8bf3cb46c397` |
| 1562 | `plans/work-p5-c16-companion-check-s26.md` → `plans/archive/work-p5-c16-companion-check-s26.md` | `work` | yes | — | 66 | `d310baf499709b1a3240c1069ae6862974f2bcd1ac52a3eaff304902eb531a5b` |
| 1563 | `plans/work-p5-c16-companion-count-s26.md` → `plans/archive/work-p5-c16-companion-count-s26.md` | `work` | yes | — | 181 | `2e82f862811c2f8b53d981a96a9d45b8fcd0864b0c1606964e464299b837a3ee` |
| 1564 | `plans/work-p5-c16-companion-shas-s26.md` → `plans/archive/work-p5-c16-companion-shas-s26.md` | `work` | yes | — | 181 | `0bf4e0082ca7dfda1a2873d3bcb7217df8d94af8ce9b318d5e3599470cf2a6c9` |
| 1565 | `plans/work-p5-c16-completion-sections-fix-s25.md` → `plans/archive/work-p5-c16-completion-sections-fix-s25.md` | `work` | yes | — | 290 | `59edd6919d341d0dba555a1e4c53226aec58e6827bbedf4876c505e5e8994d50` |
| 1566 | `plans/work-p5-c16-completion-sections-s25.md` → `plans/archive/work-p5-c16-completion-sections-s25.md` | `work` | yes | — | 64 | `2cebc1270676c5be07bc52e50ebe5ac79dedd9130d7bdcfc36766485b2536397` |
| 1567 | `plans/work-p5-c16-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c16-criteria-exact-aa-s26.md` | `work` | yes | — | 57 | `d3989e8dd5c71e909b7aa1b173471676f19a546774c67ea95aea61c273e76171` |
| 1568 | `plans/work-p5-c16-criteria-exact-ab-fix-s26.md` → `plans/archive/work-p5-c16-criteria-exact-ab-fix-s26.md` | `work` | yes | — | 14 | `00829e3f1a69a7e8229bb4908f8752f2a39e2c7b872d754018bded24fe988f76` |
| 1569 | `plans/work-p5-c16-criteria-exact-ab-s26.md` → `plans/archive/work-p5-c16-criteria-exact-ab-s26.md` | `work` | yes | — | 12 | `a72ad4a0eb8889069e1773b9f36a7d039bfb9ba6a6d430e689ea184401095e28` |
| 1570 | `plans/work-p5-c16-criteria-exact-ad-fix-s26.md` → `plans/archive/work-p5-c16-criteria-exact-ad-fix-s26.md` | `work` | yes | — | 70 | `64319890ef90d973f708fca443b89ba8dd9cf45b1b994214fe5107e2f28d24b7` |
| 1571 | `plans/work-p5-c16-crosscheck-audit-s24.md` → `plans/archive/work-p5-c16-crosscheck-audit-s24.md` | `work` | yes | — | 57 | `00a431d1415618e12edd50d3a4bd9d203c367312a78a0c750cb8ed7980032ae9` |
| 1572 | `plans/work-p5-c16-crosscheck-fix-s24.md` → `plans/archive/work-p5-c16-crosscheck-fix-s24.md` | `work` | yes | — | 97 | `786b9d91e06942920f0df67439ddbe78aca3f6b0ff225a57aa19d9f532be59fc` |
| 1573 | `plans/work-p5-c16-crosscheck-s24.md` → `plans/archive/work-p5-c16-crosscheck-s24.md` | `work` | yes | — | 392 | `20b6a4b3d62776ae5f8ac609842f1d92a4e926ffd4e14619fa54b4ef72e342f5` |
| 1574 | `plans/work-p5-c16-d1d1-retraction-audit-s27.md` → `plans/archive/work-p5-c16-d1d1-retraction-audit-s27.md` | `work` | yes | — | 124 | `170fd3535208de5bed738c175fdab00d6cfc2fb69a179d724ceb0043d021e4ad` |
| 1575 | `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md` → `plans/archive/work-p5-c16-d3ecc-decision-scope-fix-s24.md` | `work` | yes | — | 351 | `67eb4d786aeb05e6d79ddf32f3e785f808a8f84e4ad6f72cc124af5cef694abe` |
| 1576 | `plans/work-p5-c16-d4-final-check-s27.md` → `plans/archive/work-p5-c16-d4-final-check-s27.md` | `work` | yes | — | 48 | `32769ef2720cb2714ab6d04ec1b7d26b3eb78e10b36d0f87cf6676ca435bd812` |
| 1577 | `plans/work-p5-c16-d5-decision-draft-s27.md` → `plans/archive/work-p5-c16-d5-decision-draft-s27.md` | `work` | yes | — | 16 | `09de5bbde5a3a5c11598e47c9b27d593831375b060a087673bf390b96872c435` |
| 1578 | `plans/work-p5-c16-d5-export-scope-final-verify-s27.md` → `plans/archive/work-p5-c16-d5-export-scope-final-verify-s27.md` | `work` | yes | — | 83 | `3af6a276f838ae1746525d01888295cb907109f32f1f3ee8a7e8861eab8be83f` |
| 1579 | `plans/work-p5-c16-decision-needs-s26.md` → `plans/archive/work-p5-c16-decision-needs-s26.md` | `work` | yes | — | 94 | `d2f34c83a03992522799e2a611a87fbff272e303727c9e4d46ca1f8329c0e07f` |
| 1580 | `plans/work-p5-c16-ecc-consistency-s27.md` → `plans/archive/work-p5-c16-ecc-consistency-s27.md` | `work` | yes | — | 113 | `f279b512b2193aef420835f02346d21f0783432d5c3ed7328771b58308ca4218` |
| 1581 | `plans/work-p5-c16-ecc-probe-fix-s25.md` → `plans/archive/work-p5-c16-ecc-probe-fix-s25.md` | `work` | yes | — | 101 | `10f64bc35037aabf9d99641e801a6d90a6877c22adfeb044831059eeb9792bb9` |
| 1582 | `plans/work-p5-c16-ecc-static-check-s24.md` → `plans/archive/work-p5-c16-ecc-static-check-s24.md` | `work` | yes | — | 123 | `06c6ebe10b411bec0ae8bb6a5fd5489888bc2a91a286e9d9529410c74f054fc4` |
| 1583 | `plans/work-p5-c16-ecc-test-coverage-fix-s27.md` → `plans/archive/work-p5-c16-ecc-test-coverage-fix-s27.md` | `work` | yes | — | 88 | `bf5db937c7dd99d15dcdb6aeaf7e4f78e8ff1e3c00a9379c63928e7096b935df` |
| 1584 | `plans/work-p5-c16-ecc-test-matrix-s24.md` → `plans/archive/work-p5-c16-ecc-test-matrix-s24.md` | `work` | yes | — | 164 | `a41be02e97497c3d82571055c046f4871d986cf3ebf57dc3058cd425839a8b52` |
| 1585 | `plans/work-p5-c16-ecc-tests-verify-s27.md` → `plans/archive/work-p5-c16-ecc-tests-verify-s27.md` | `work` | yes | — | 64 | `0010871ceb33b0dd235b70cd05562a1745b120d9b86e7b0dc85e1caa81c5a409` |
| 1586 | `plans/work-p5-c16-evidence-facts-ce-s26.md` → `plans/archive/work-p5-c16-evidence-facts-ce-s26.md` | `work` | yes | — | 47 | `8215a9be94fa4756ea01a9ab16e6e85218632d1909ad4883812525a76ff23b98` |
| 1587 | `plans/work-p5-c16-evidence-facts-pi-s26.md` → `plans/archive/work-p5-c16-evidence-facts-pi-s26.md` | `work` | yes | — | 52 | `704a4410fe9b5cad0a86b28887ed515d6b9b760a6d2b664f1b996599c624d2d4` |
| 1588 | `plans/work-p5-c16-evidence-lines-f-s26.md` → `plans/archive/work-p5-c16-evidence-lines-f-s26.md` | `work` | yes | — | 105 | `2d1c65794249a9a21550557028ccb4f0c8102d7652af9f8a19fe8d585707d6fe` |
| 1589 | `plans/work-p5-c16-evidence-lines-s-s26.md` → `plans/archive/work-p5-c16-evidence-lines-s-s26.md` | `work` | yes | — | 82 | `b4ddf421549d42405d9546f576a496c0ec4d5d5710397d2e396667325c573dde` |
| 1590 | `plans/work-p5-c16-evidence-roster-s24.md` → `plans/archive/work-p5-c16-evidence-roster-s24.md` | `work` | yes | — | 238 | `9d81d1825ddecd42f53898a2f5f3debd2f53649a44d17030fd0d5edaea7cfc62` |
| 1591 | `plans/work-p5-c16-evidence-sha-high-s26.md` → `plans/archive/work-p5-c16-evidence-sha-high-s26.md` | `work` | yes | — | 44 | `de5141d44576527e46f465f464c585798ea1fb0052f529fcaef09b5cd9878dc5` |
| 1592 | `plans/work-p5-c16-final-approval-s26.md` → `plans/archive/work-p5-c16-final-approval-s26.md` | `work` | yes | — | 172 | `f16dae54817aae819ed96e0fdcc1234f779e44a0dd52939c8484b565bfc875b9` |
| 1593 | `plans/work-p5-c16-final-gate-checklist-verify-s27.md` → `plans/archive/work-p5-c16-final-gate-checklist-verify-s27.md` | `work` | yes | — | 21 | `2af03a05666a64b13fe4cb0f30ee53ba688e180e3a6c2fc625df31b084ee85d7` |
| 1594 | `plans/work-p5-c16-header-lines-ah-s26.md` → `plans/archive/work-p5-c16-header-lines-ah-s26.md` | `work` | yes | — | 84 | `5b5984560580012e46081766010c338c814d53d1a804d26ca56818e35ce45647` |
| 1595 | `plans/work-p5-c16-l1-20-bh-s26.md` → `plans/archive/work-p5-c16-l1-20-bh-s26.md` | `work` | yes | — | 185 | `1558afd055fb9d5f3e575eb398a8c91c2f4cead51de989064a4e08ff43709b1a` |
| 1596 | `plans/work-p5-c16-l1-20-bk-s26.md` → `plans/archive/work-p5-c16-l1-20-bk-s26.md` | `work` | yes | — | 33 | `fb6a57df2d92d0c85723e3cb7aeb261edc2f230335020a4ea3c1d04f28d021bd` |
| 1597 | `plans/work-p5-c16-l1-20-bq-s26.md` → `plans/archive/work-p5-c16-l1-20-bq-s26.md` | `work` | yes | — | 130 | `bae9bdea736ce823e04402a30a51d2192e580d62aa4daa9e66da9439808644c1` |
| 1598 | `plans/work-p5-c16-l1-40-dt-s26.md` → `plans/archive/work-p5-c16-l1-40-dt-s26.md` | `work` | yes | — | 188 | `8bd3ea6574711e6276430d3fc0614c76709bccbda876240e97f1f2cd5bf70065` |
| 1599 | `plans/work-p5-c16-l1-40-ec-s26.md` → `plans/archive/work-p5-c16-l1-40-ec-s26.md` | `work` | yes | — | 53 | `b172396642d54d42e3368ea78ba5319864455ec56c72a12278162af748fef488` |
| 1600 | `plans/work-p5-c16-l1-40-et-s26.md` → `plans/archive/work-p5-c16-l1-40-et-s26.md` | `work` | yes | — | 53 | `00aeec8af1ac0f5cb24a95f937dbd45fb0e7dc9c7fb491381636e5ee45573d11` |
| 1601 | `plans/work-p5-c16-l1-40-fl-s26.md` → `plans/archive/work-p5-c16-l1-40-fl-s26.md` | `work` | yes | — | 188 | `92d1559517aaaf09b197c68efa385450b18e337a3e427fbac03029576ad5693f` |
| 1602 | `plans/work-p5-c16-l1-40-fo-s26.md` → `plans/archive/work-p5-c16-l1-40-fo-s26.md` | `work` | yes | — | 53 | `56d6c11b0082a7dd4ef0cda5b72612deb5bcb2f27b4fabf46350d44cd05abff1` |
| 1603 | `plans/work-p5-c16-l1-40-fu-s26.md` → `plans/archive/work-p5-c16-l1-40-fu-s26.md` | `work` | yes | — | 198 | `b56231e8293f4631a67e184976740ded4e3795416039549a735de04505f9dd6b` |
| 1604 | `plans/work-p5-c16-l1-40-gl-s26.md` → `plans/archive/work-p5-c16-l1-40-gl-s26.md` | `work` | yes | — | 279 | `9c1be65468451a80ae070cca05c4ad77642e304fb9eafeb396b723093d56c473` |
| 1605 | `plans/work-p5-c16-l1-40-gp-s26.md` → `plans/archive/work-p5-c16-l1-40-gp-s26.md` | `work` | yes | — | 154 | `e658162f7fc5aa787b6efc8420cac7ded8de06a69400a18917ff2dd3718474d4` |
| 1606 | `plans/work-p5-c16-l1-40-gr-s26.md` → `plans/archive/work-p5-c16-l1-40-gr-s26.md` | `work` | yes | — | 70 | `da466db178ef2de3ee2e7e9fc70daec2531332ad2330db4a8d97cafb83d4267e` |
| 1607 | `plans/work-p5-c16-l1-40-hn-s26.md` → `plans/archive/work-p5-c16-l1-40-hn-s26.md` | `work` | yes | — | 227 | `c7e7811a33dad10b6996e934532948dc3fca3f00be260111b52559c7576103c2` |
| 1608 | `plans/work-p5-c16-l1-40-hr-s26.md` → `plans/archive/work-p5-c16-l1-40-hr-s26.md` | `work` | yes | — | 70 | `30efb295303606757c41fc59de6796bdc716038c908a7b9d88088d1eb6e6d9ce` |
| 1609 | `plans/work-p5-c16-l1-40-hx-s26.md` → `plans/archive/work-p5-c16-l1-40-hx-s26.md` | `work` | yes | — | 70 | `e8d22d5b0995d2c3ea3acd86ebe13a8556dbf9e3831a86a4fefaa7d66d4dd848` |
| 1610 | `plans/work-p5-c16-l1-40-hz-s26.md` → `plans/archive/work-p5-c16-l1-40-hz-s26.md` | `work` | yes | — | 53 | `e21012888c2e33a7d0250d5b5d9fcd79488187836c14475747928ba502ede393` |
| 1611 | `plans/work-p5-c16-l1-40-ie-s26.md` → `plans/archive/work-p5-c16-l1-40-ie-s26.md` | `work` | yes | — | 188 | `aa4a48f3ea35e1196582d8e9de83c5a5ec5504ed5f8d155efe2be00a9927ea18` |
| 1612 | `plans/work-p5-c16-l1-40-ij-s26.md` → `plans/archive/work-p5-c16-l1-40-ij-s26.md` | `work` | yes | — | 292 | `7dcadeea2bf35ae46fc213267b9c8d835fe1a4f1c15fcf412a3b10dfdc6c1e1d` |
| 1613 | `plans/work-p5-c16-l1-40-im-s26.md` → `plans/archive/work-p5-c16-l1-40-im-s26.md` | `work` | yes | — | 154 | `4e098894aa037a32a8d1c81e023a1ac7808455c9e3e383f0073705cd2e044672` |
| 1614 | `plans/work-p5-c16-l1-40-in-s26.md` → `plans/archive/work-p5-c16-l1-40-in-s26.md` | `work` | yes | — | 53 | `fb8965bab6cd3e4b85ca22b953e6543421b2e797de4ee81630a21807bbc8ee81` |
| 1615 | `plans/work-p5-c16-l1-40-it-s26.md` → `plans/archive/work-p5-c16-l1-40-it-s26.md` | `work` | yes | — | 70 | `8765c36f524f9bd7d88f78766e62a5aa54949985a8f53162a070b4822cc0b759` |
| 1616 | `plans/work-p5-c16-l1-40-iv-s26.md` → `plans/archive/work-p5-c16-l1-40-iv-s26.md` | `work` | yes | — | 70 | `8c59fb62be3ac5537916c0e398d0876e85b447e07023551849d6d5f57c13e9eb` |
| 1617 | `plans/work-p5-c16-l1-40-ja-s26.md` → `plans/archive/work-p5-c16-l1-40-ja-s26.md` | `work` | yes | — | 154 | `188adf8af8b03f065ce56bd4653dc85819acad770f1019f3384367aaa8b7e372` |
| 1618 | `plans/work-p5-c16-l1-40-jf-s26.md` → `plans/archive/work-p5-c16-l1-40-jf-s26.md` | `work` | yes | — | 154 | `406ef3eb5a139b8ce5d365e349b91002a13fb569f6f706cb9c7bfcde4b1b6bfa` |
| 1619 | `plans/work-p5-c16-l1-40-jk-s26.md` → `plans/archive/work-p5-c16-l1-40-jk-s26.md` | `work` | yes | — | 53 | `357dfcad956030366a6c2a2e741724911a7a487a45709bc5cb97fa8d043d5851` |
| 1620 | `plans/work-p5-c16-l1-40-jq-s26.md` → `plans/archive/work-p5-c16-l1-40-jq-s26.md` | `work` | yes | — | 53 | `53ccd11afa526dba461de2428518a4c95c4ffbc1133e23d1c7246a9de8e74a96` |
| 1621 | `plans/work-p5-c16-l1-40-ka-s26.md` → `plans/archive/work-p5-c16-l1-40-ka-s26.md` | `work` | yes | — | 188 | `3e8a6c4754e26fcb5bf8fa91a47ac83a94cc3aa3ac2b93443d56e8f39fca5982` |
| 1622 | `plans/work-p5-c16-l1-40-kh-s26.md` → `plans/archive/work-p5-c16-l1-40-kh-s26.md` | `work` | yes | — | 302 | `01a89ff14d6607cd15b122ec8c0695bb6c0a66fea75ea7dab4fe64d4b8debd0a` |
| 1623 | `plans/work-p5-c16-l1-40-kn-s26.md` → `plans/archive/work-p5-c16-l1-40-kn-s26.md` | `work` | yes | — | 188 | `f41fc96bd992479504c917123d3e875aa7c74624c006898599bc791985324098` |
| 1624 | `plans/work-p5-c16-l1-40-kw-s26.md` → `plans/archive/work-p5-c16-l1-40-kw-s26.md` | `work` | yes | — | 213 | `5e99f7206cc03f132f1cbcd888569af09e7ac4f0bcc8ced6f41e5b5f3da1b4ef` |
| 1625 | `plans/work-p5-c16-l1-40-ld-s26.md` → `plans/archive/work-p5-c16-l1-40-ld-s26.md` | `work` | yes | — | 315 | `ba96b9a4ff0a6066848829609bd1446d1b6928ed9ebcce586bb84db2fc41421b` |
| 1626 | `plans/work-p5-c16-l1-40-lh-s26.md` → `plans/archive/work-p5-c16-l1-40-lh-s26.md` | `work` | yes | — | 213 | `fb54063880db55ad74b8aafaa1e270665e22dca9d80ea285048248931c2794a4` |
| 1627 | `plans/work-p5-c16-l1-40-lj-s26.md` → `plans/archive/work-p5-c16-l1-40-lj-s26.md` | `work` | yes | — | 318 | `f05ba477b33b0d1e0164e3b8d3855779061c3ae0fd945fe721bf35bcc0dbcf76` |
| 1628 | `plans/work-p5-c16-l1-40-ll-s26.md` → `plans/archive/work-p5-c16-l1-40-ll-s26.md` | `work` | yes | — | 213 | `4703e84d590319cdebdc7e3675dd47b58e3751d7fd0bff8e88d84baa2eec8ab4` |
| 1629 | `plans/work-p5-c16-l1-40-lp-s26.md` → `plans/archive/work-p5-c16-l1-40-lp-s26.md` | `work` | yes | — | 70 | `7416e0b853c0eaac51c15708e35ed954c1d30797a4b1b9987b82f74c0c02af53` |
| 1630 | `plans/work-p5-c16-l1-40-lq-s26.md` → `plans/archive/work-p5-c16-l1-40-lq-s26.md` | `work` | yes | — | 322 | `3dcc1215c7552bc9ef6d4ad496fea002abf8920c8b95dc8c4c4925047fc1176f` |
| 1631 | `plans/work-p5-c16-l1-40-lr-s26.md` → `plans/archive/work-p5-c16-l1-40-lr-s26.md` | `work` | yes | — | 53 | `7760e86aeb8a90f1a47b87e598159c88e39f165d204d326c1bb323a56ebbcfc4` |
| 1632 | `plans/work-p5-c16-l1-40-lt-s26.md` → `plans/archive/work-p5-c16-l1-40-lt-s26.md` | `work` | yes | — | 70 | `dcd6f729506bee263386694409d331390aaf92eef85631ea75bf32fa0f8b8bc3` |
| 1633 | `plans/work-p5-c16-l1-40-lu-s26.md` → `plans/archive/work-p5-c16-l1-40-lu-s26.md` | `work` | yes | — | 327 | `715af2c10f36fc5bb5f94c1c2a39b8d3b6d65c6fb01bf3c0a50d2114e67a8809` |
| 1634 | `plans/work-p5-c16-l1-40-lv-s26.md` → `plans/archive/work-p5-c16-l1-40-lv-s26.md` | `work` | yes | — | 188 | `293474e0c992ffb14a4d5c2428c8b6d2bfdf3622e4e5ddd02e1f5e4bb9156ee2` |
| 1635 | `plans/work-p5-c16-l1-40-lw-s26.md` → `plans/archive/work-p5-c16-l1-40-lw-s26.md` | `work` | yes | — | 326 | `d6d222824fe0e5c770ad0796ad33541f3e7f3c42f4255319321c721db8599fc0` |
| 1636 | `plans/work-p5-c16-l1-40-ly-s26.md` → `plans/archive/work-p5-c16-l1-40-ly-s26.md` | `work` | yes | — | 70 | `17d4c2f438405b9654661c5cdff85826faf6d22db66f19094877e7382e30b9d2` |
| 1637 | `plans/work-p5-c16-l1-40-lz-s26.md` → `plans/archive/work-p5-c16-l1-40-lz-s26.md` | `work` | yes | — | 70 | `5255c0dab6f6f35d7341e7ee18908e5603322802282b56d52555e8ba5f926b95` |
| 1638 | `plans/work-p5-c16-l1-40-mc-s26.md` → `plans/archive/work-p5-c16-l1-40-mc-s26.md` | `work` | yes | — | 70 | `b640a098b793657e7a47ae0ee83def46d2f1554869771a1da91efeb22cf19f13` |
| 1639 | `plans/work-p5-c16-l1-40-md-s26.md` → `plans/archive/work-p5-c16-l1-40-md-s26.md` | `work` | yes | — | 53 | `3d49298b0a02747746e32a3ffc77afa57e232dc2e5f987e1076051b4c3183195` |
| 1640 | `plans/work-p5-c16-l1-40-mi-s26.md` → `plans/archive/work-p5-c16-l1-40-mi-s26.md` | `work` | yes | — | 53 | `259ea8c865dd52a972556b2da97ee22c1ed821d1c4e5c1629ddf831cc8e203e2` |
| 1641 | `plans/work-p5-c16-l1-40-ml-s26.md` → `plans/archive/work-p5-c16-l1-40-ml-s26.md` | `work` | yes | — | 53 | `480bb00fbc25c432a365ee9c8117a83d5cea68fdd8a2c1eb37852c8038d7b986` |
| 1642 | `plans/work-p5-c16-l1-40-mm-s26.md` → `plans/archive/work-p5-c16-l1-40-mm-s26.md` | `work` | yes | — | 332 | `a46a40a57cfeafef3c36327fa1f714097c13a9cf04b13f802d221ff0384bebfc` |
| 1643 | `plans/work-p5-c16-l1-40-mo-s26.md` → `plans/archive/work-p5-c16-l1-40-mo-s26.md` | `work` | yes | — | 329 | `f476c8365fe67bf5dbe5a54826045fc9042f52a5c2d998f243790ac78b0a8e45` |
| 1644 | `plans/work-p5-c16-l1-40-mq-s26.md` → `plans/archive/work-p5-c16-l1-40-mq-s26.md` | `work` | yes | — | 53 | `82a93fdef988e105e345b0c8e0deea0122998806f9f6d980ff854a5fa558e612` |
| 1645 | `plans/work-p5-c16-l1-40-mt-s26.md` → `plans/archive/work-p5-c16-l1-40-mt-s26.md` | `work` | yes | — | 70 | `63944d4123b7ec9761e48743aa91f9216058998c2f726e19db3b5c52567a8894` |
| 1646 | `plans/work-p5-c16-l1-40-mu-s26.md` → `plans/archive/work-p5-c16-l1-40-mu-s26.md` | `work` | yes | — | 53 | `4c5aec92a7fa02036b982e4f60f683b36a907b969367c5d0b4d8acfddace28a1` |
| 1647 | `plans/work-p5-c16-l1-40-mx-s26.md` → `plans/archive/work-p5-c16-l1-40-mx-s26.md` | `work` | yes | — | 70 | `a7427510d28729906f9d0e44962be0a1e779e7173e4f6e22afb25c1dbfcb1694` |
| 1648 | `plans/work-p5-c16-l1-40-mz-s26.md` → `plans/archive/work-p5-c16-l1-40-mz-s26.md` | `work` | yes | — | 70 | `74d7de70cf5e7b5ea5c2664b8e1e9943e0566f766213b98087729320a187b52a` |
| 1649 | `plans/work-p5-c16-l1-40-nb-s26.md` → `plans/archive/work-p5-c16-l1-40-nb-s26.md` | `work` | yes | — | 70 | `93c1f20be6912c38dfaccafdd0177e82903907a30f8b1aa5658328a68e24d51c` |
| 1650 | `plans/work-p5-c16-l1-40-nd-s26.md` → `plans/archive/work-p5-c16-l1-40-nd-s26.md` | `work` | yes | — | 343 | `86a508e73fb164b3d52996911e1cc55a59962fa975ec542fee525b235b881b0b` |
| 1651 | `plans/work-p5-c16-l1-40-nf-s26.md` → `plans/archive/work-p5-c16-l1-40-nf-s26.md` | `work` | yes | — | 53 | `fda2b8f25124770d9d5c634863bb2fe9d4134fd4175d5c0ffd300f22ce40d05b` |
| 1652 | `plans/work-p5-c16-l1-40-ni-s26.md` → `plans/archive/work-p5-c16-l1-40-ni-s26.md` | `work` | yes | — | 348 | `9bef3d165ce0de5162db8138f55860975cfe6978af869f6915e194854536586a` |
| 1653 | `plans/work-p5-c16-l1-40-nl-s26.md` → `plans/archive/work-p5-c16-l1-40-nl-s26.md` | `work` | yes | — | 202 | `304fbb4caeac390e4787f0d4dc1d6addce54fc4a0675c1b40b45b1514b99e988` |
| 1654 | `plans/work-p5-c16-l1-40-nm-s26.md` → `plans/archive/work-p5-c16-l1-40-nm-s26.md` | `work` | yes | — | 53 | `fa8d920985e7a8c2e8b21abab036048360b6167075c695bfddb55a97c44cf5dd` |
| 1655 | `plans/work-p5-c16-l1-40-nr-s26.md` → `plans/archive/work-p5-c16-l1-40-nr-s26.md` | `work` | yes | — | 70 | `3353c6d2edf4d5a0c74baa4cf8b2af9db83ba2b819943c40a0958f374449d105` |
| 1656 | `plans/work-p5-c16-l1-40-nt-s26.md` → `plans/archive/work-p5-c16-l1-40-nt-s26.md` | `work` | yes | — | 202 | `e04548feff0b9db3d529970200f139feb75190a05aabb180436d24f04671a985` |
| 1657 | `plans/work-p5-c16-l1-40-nw-s26.md` → `plans/archive/work-p5-c16-l1-40-nw-s26.md` | `work` | yes | — | 360 | `8a986984cd5816015e9b16559d246dd3206c4a18658e1787c734bdf2e7c191d0` |
| 1658 | `plans/work-p5-c16-l1-40-o-s26.md` → `plans/archive/work-p5-c16-l1-40-o-s26.md` | `work` | yes | — | 364 | `027b7b7a22b3cce549936634f725879065973ad6a6ac3d2663fb63a33aacb81e` |
| 1659 | `plans/work-p5-c16-l1-40-oq-s26.md` → `plans/archive/work-p5-c16-l1-40-oq-s26.md` | `work` | yes | — | 354 | `25378c95ffd287e113c476dbfb76842483062d1d4767b1b1fcb26afd015abc8d` |
| 1660 | `plans/work-p5-c16-l1-40-ot-s26.md` → `plans/archive/work-p5-c16-l1-40-ot-s26.md` | `work` | yes | — | 365 | `e3b6cf6565fb4004c958179c54348a4ed489d90b28ad4625c286dbc52b3402de` |
| 1661 | `plans/work-p5-c16-l1-40-ox-s26.md` → `plans/archive/work-p5-c16-l1-40-ox-s26.md` | `work` | yes | — | 70 | `7dfb0d9b2b8636eba4076bfa47bad5dc594a6825af54644df832637eceb6608f` |
| 1662 | `plans/work-p5-c16-l1-40-oy-s26.md` → `plans/archive/work-p5-c16-l1-40-oy-s26.md` | `work` | yes | — | 358 | `20c39ffc21f956653ed182a6786a64cb433d8050023da75eaa7bf6f34433630b` |
| 1663 | `plans/work-p5-c16-l1-40-pb-s26.md` → `plans/archive/work-p5-c16-l1-40-pb-s26.md` | `work` | yes | — | 53 | `06cf85d8961ccc1941f8c79fd57c09329c54cb21ed6877f780d617b7bb89af30` |
| 1664 | `plans/work-p5-c16-l1-40-pc-s26.md` → `plans/archive/work-p5-c16-l1-40-pc-s26.md` | `work` | yes | — | 188 | `2f2b7d5af1583da313ab249139e35888c5cd37edcef27e3ccee3dc5ab6b7b5ca` |
| 1665 | `plans/work-p5-c16-l1-40-pd-s26.md` → `plans/archive/work-p5-c16-l1-40-pd-s26.md` | `work` | yes | — | 53 | `6d2e7da34be187acf64a1c9265b01beb5cc1f74f9ee12b305ab18a1beb8e7fe8` |
| 1666 | `plans/work-p5-c16-l1-40-pe-s26.md` → `plans/archive/work-p5-c16-l1-40-pe-s26.md` | `work` | yes | — | 53 | `1737c133720fdeea19bc22c7428e85a090e90f434a2dcd969930d0890128f570` |
| 1667 | `plans/work-p5-c16-l1-40-pg-s26.md` → `plans/archive/work-p5-c16-l1-40-pg-s26.md` | `work` | yes | — | 70 | `b7677325f68a0e7b056133016b122f77724ab6b7bd40ab3231229b9d0141b39d` |
| 1668 | `plans/work-p5-c16-l1-40-ph-s26.md` → `plans/archive/work-p5-c16-l1-40-ph-s26.md` | `work` | yes | — | 202 | `d593b52229643f9d9b4b4ac2ef168b9fa0e54d32ee3bde9b5474104a3c6f7263` |
| 1669 | `plans/work-p5-c16-l1-40-pj-s26.md` → `plans/archive/work-p5-c16-l1-40-pj-s26.md` | `work` | yes | — | 188 | `4d081f16a3f9c2290c662a8631afb52e2f0a2b4913b4f61eef8bdc3ff9282905` |
| 1670 | `plans/work-p5-c16-l1-40-pl-s26.md` → `plans/archive/work-p5-c16-l1-40-pl-s26.md` | `work` | yes | — | 70 | `598d9c2556c9e85172823e243208f5bb94a6207b89ae8f86dbfdc58ca2d95fb8` |
| 1671 | `plans/work-p5-c16-l1-40-pm-s26.md` → `plans/archive/work-p5-c16-l1-40-pm-s26.md` | `work` | yes | — | 202 | `958cbe784fc1c78e0d0008b468cf3b4e099f5b8b34c7fbf65c4a74c85c13479b` |
| 1672 | `plans/work-p5-c16-l1-40-po-s26.md` → `plans/archive/work-p5-c16-l1-40-po-s26.md` | `work` | yes | — | 53 | `3d8f7cfef5d8b15da9941db143060a03a476792e278c28b6575a69d90ebd0c64` |
| 1673 | `plans/work-p5-c16-l1-40-pr-s26.md` → `plans/archive/work-p5-c16-l1-40-pr-s26.md` | `work` | yes | — | 384 | `3606a13c0f6a35cc301e1422981d27a861740ec1306ae7dd6f0daaa2a9e67542` |
| 1674 | `plans/work-p5-c16-l1-40-pt-s26.md` → `plans/archive/work-p5-c16-l1-40-pt-s26.md` | `work` | yes | — | 202 | `43e0c02c7447aa5360f9353180f8e41dc92a4edaa330a4ed865a09caab90c528` |
| 1675 | `plans/work-p5-c16-l1-40-px-s26.md` → `plans/archive/work-p5-c16-l1-40-px-s26.md` | `work` | yes | — | 375 | `dc48d4b5e5523bc4a911f81c82542ed5705fd3896287de7b85f217ea7340f429` |
| 1676 | `plans/work-p5-c16-l1-40-pz-s26.md` → `plans/archive/work-p5-c16-l1-40-pz-s26.md` | `work` | yes | — | 202 | `9ae899d7c31b38ad56edb49ab84b2a467229dcf66eb91090e65999ffd20b8762` |
| 1677 | `plans/work-p5-c16-l1-40-qc-s26.md` → `plans/archive/work-p5-c16-l1-40-qc-s26.md` | `work` | yes | — | 390 | `0fbd274f15b79b83b9c125c5ecd9cc0b69f27383bfa55893c40d74e1757cc7b4` |
| 1678 | `plans/work-p5-c16-l1-40-qd-s26.md` → `plans/archive/work-p5-c16-l1-40-qd-s26.md` | `work` | yes | — | 391 | `3c9f17924a6b8c9724c531566d213b0701e783c2f51be7b2aeb043fa4c19bb51` |
| 1679 | `plans/work-p5-c16-l1-40-qf-s26.md` → `plans/archive/work-p5-c16-l1-40-qf-s26.md` | `work` | yes | — | 392 | `565bf07d2ebb8af708e5c6b523b6a9da7c07813f13beff01af8cf2cd4d3a5c7e` |
| 1680 | `plans/work-p5-c16-l1-40-qg-s26.md` → `plans/archive/work-p5-c16-l1-40-qg-s26.md` | `work` | yes | — | 202 | `d99097ab717709e9e3b19cb3babe8811e9acd43a229e49d72787c796dc3b4f55` |
| 1681 | `plans/work-p5-c16-l1-40-qh-s26.md` → `plans/archive/work-p5-c16-l1-40-qh-s26.md` | `work` | yes | — | 202 | `a8c9e97e16d83b7e849f246e9ad6114734f66157645b4dc08477ca2b067da9fa` |
| 1682 | `plans/work-p5-c16-l1-40-qj-s26.md` → `plans/archive/work-p5-c16-l1-40-qj-s26.md` | `work` | yes | — | 53 | `1132951f18ad07c4c0594fc0be359c0a40e4450f5235b42f658a6a9cf43c7781` |
| 1683 | `plans/work-p5-c16-l1-40-ql-s26.md` → `plans/archive/work-p5-c16-l1-40-ql-s26.md` | `work` | yes | — | 188 | `290437f23cf16c3812f3765c0704b2d94c2749bf64dd2402879b8931fa21da48` |
| 1684 | `plans/work-p5-c16-l1-40-qn-s26.md` → `plans/archive/work-p5-c16-l1-40-qn-s26.md` | `work` | yes | — | 188 | `be303e1818b32f98b72cc2be122dbd9a52d54a3b74a7bca2b07146a938719acc` |
| 1685 | `plans/work-p5-c16-l1-40-qo-s26.md` → `plans/archive/work-p5-c16-l1-40-qo-s26.md` | `work` | yes | — | 53 | `3493d3ec4e9c56e583f945f5fe3fe765d58518d7302fb9244d8ed2b68ab9eff9` |
| 1686 | `plans/work-p5-c16-l1-40-qr-s26.md` → `plans/archive/work-p5-c16-l1-40-qr-s26.md` | `work` | yes | — | 53 | `6b2f0e837f764985a4f63ff234e45f4b6ede80101df11e3363d235b007da6497` |
| 1687 | `plans/work-p5-c16-l1-40-qs-s26.md` → `plans/archive/work-p5-c16-l1-40-qs-s26.md` | `work` | yes | — | 53 | `6f62c05fffe1912053a6985b11ff4a4b86534fbfbb4a96afbdcb52581b2df2aa` |
| 1688 | `plans/work-p5-c16-l1-40-qu-s26.md` → `plans/archive/work-p5-c16-l1-40-qu-s26.md` | `work` | yes | — | 390 | `9030eb394f092d84bf6b29863985fb5d2292e339eb66bf9f24358a479f0efd7b` |
| 1689 | `plans/work-p5-c16-l1-40-qv-s26.md` → `plans/archive/work-p5-c16-l1-40-qv-s26.md` | `work` | yes | — | 393 | `1272d0a288ce7eacfd2c47b2c944eba90ce599cd4426edf4770fcf4ac8eb51d2` |
| 1690 | `plans/work-p5-c16-l1-40-qw-s26.md` → `plans/archive/work-p5-c16-l1-40-qw-s26.md` | `work` | yes | — | 70 | `0a727ead748d93427370f22b1d37187fd66cf25c24c904b0e92d174f143f8100` |
| 1691 | `plans/work-p5-c16-l1-40-qz-s26.md` → `plans/archive/work-p5-c16-l1-40-qz-s26.md` | `work` | yes | — | 70 | `94f64da536ab95253bd1249fd9217a24043ca5bfaa9e38b3648e924f75af56d6` |
| 1692 | `plans/work-p5-c16-l1-40-rb-s26.md` → `plans/archive/work-p5-c16-l1-40-rb-s26.md` | `work` | yes | — | 70 | `252869547e1a3cc0bd9c68607fefbb1993dd49e549802d2e97f1c897d99dec64` |
| 1693 | `plans/work-p5-c16-l1-40-re-s26.md` → `plans/archive/work-p5-c16-l1-40-re-s26.md` | `work` | yes | — | 53 | `a67b622002efd2c50fb32b6a8328d26086b4272f722f896e343e2e8424fa9e46` |
| 1694 | `plans/work-p5-c16-l1-40-ri-s26.md` → `plans/archive/work-p5-c16-l1-40-ri-s26.md` | `work` | yes | — | 58 | `3b020dfcbe2a0dc0822bf689e27ef3875af4800337e5a1cff1385f32c173a53f` |
| 1695 | `plans/work-p5-c16-l1-40-rk-s26.md` → `plans/archive/work-p5-c16-l1-40-rk-s26.md` | `work` | yes | — | 405 | `454cb31175a88ac439ae7386dfae608dd768fa39b466b9d869ad650893fa3cb2` |
| 1696 | `plans/work-p5-c16-l1-40-rn-s26.md` → `plans/archive/work-p5-c16-l1-40-rn-s26.md` | `work` | yes | — | 58 | `98e9310cc9c5bf05909210cd6becf53729d21f4d6d5625b7d8f4c9554c9bbd1d` |
| 1697 | `plans/work-p5-c16-l1-40-rp-s26.md` → `plans/archive/work-p5-c16-l1-40-rp-s26.md` | `work` | yes | — | 53 | `82fb5970240a79cbcd90352b557a0aa915ef99cd492af9ac4c681f5af5dacb8a` |
| 1698 | `plans/work-p5-c16-l1-40-rr-s26.md` → `plans/archive/work-p5-c16-l1-40-rr-s26.md` | `work` | yes | — | 64 | `692496fffe14b25ce00212d47130716215f49435984b638edfb77ead13a07e87` |
| 1699 | `plans/work-p5-c16-l1-40-ru-s26.md` → `plans/archive/work-p5-c16-l1-40-ru-s26.md` | `work` | yes | — | 202 | `bd7740204b316171f23c72dab08248268a0901f62bc3fe22cf3d0dd9b4054a22` |
| 1700 | `plans/work-p5-c16-l1-40-ry-s26.md` → `plans/archive/work-p5-c16-l1-40-ry-s26.md` | `work` | yes | — | 64 | `0cd4c81adf705d826e112fb10d9d930e312b16d6feb9face482083f43bb143df` |
| 1701 | `plans/work-p5-c16-l1-40-rz-s26.md` → `plans/archive/work-p5-c16-l1-40-rz-s26.md` | `work` | yes | — | 58 | `60d65d6c4083e982c3a4758db536ec172a584b1df9a5b822d45dc6f0230dc82d` |
| 1702 | `plans/work-p5-c16-l1-40-sb-s26.md` → `plans/archive/work-p5-c16-l1-40-sb-s26.md` | `work` | yes | — | 53 | `3f435a0a29681d51e66c228f9b3e509d7f0134c124b78e7a73314ee8b1d300e8` |
| 1703 | `plans/work-p5-c16-l1-40-sc-s26.md` → `plans/archive/work-p5-c16-l1-40-sc-s26.md` | `work` | yes | — | 58 | `8e3988b0dc6acea15d462ae287f70041f73a5912fb47e593df2c77fbc462e84b` |
| 1704 | `plans/work-p5-c16-l1-40-sd-s26.md` → `plans/archive/work-p5-c16-l1-40-sd-s26.md` | `work` | yes | — | 53 | `8f20c2207643cd3982cb44162b3b83b94de120dd630b9c3feaf23dca554088c2` |
| 1705 | `plans/work-p5-c16-l1-40-se-s26.md` → `plans/archive/work-p5-c16-l1-40-se-s26.md` | `work` | yes | — | 64 | `8533525de2cbf78302c570c699b4613d775de2888db7bc04b4a74c356166f6cc` |
| 1706 | `plans/work-p5-c16-l1-40-sf-s26.md` → `plans/archive/work-p5-c16-l1-40-sf-s26.md` | `work` | yes | — | 58 | `e9d5dbb5af32132fa91fc72c4a5d7b82b9ad4368cd368eb0dcbb5c4b6c8d5d1a` |
| 1707 | `plans/work-p5-c16-l1-40-sg-s26.md` → `plans/archive/work-p5-c16-l1-40-sg-s26.md` | `work` | yes | — | 135 | `dec275c038dc9c8b85919c9a9f5732db4bddfc410b4340b8de75c310a9fdfc02` |
| 1708 | `plans/work-p5-c16-l1-40-sh-s26.md` → `plans/archive/work-p5-c16-l1-40-sh-s26.md` | `work` | yes | — | 202 | `de0eb853713325d676e894aab54dbf11a69613c2fa8594769c53ea104fea7040` |
| 1709 | `plans/work-p5-c16-l1-40-si-s26.md` → `plans/archive/work-p5-c16-l1-40-si-s26.md` | `work` | yes | — | 202 | `773befbfba6f38ea651aa4f5425a2c77098c22e8b62e9792b74f60a656b905b8` |
| 1710 | `plans/work-p5-c16-l1-40-sl-s26.md` → `plans/archive/work-p5-c16-l1-40-sl-s26.md` | `work` | yes | — | 238 | `a4a782a7bcc9b9a00f5ab42841feadba2a3922d17dc8975acb8619c5876b85d1` |
| 1711 | `plans/work-p5-c16-l1-40-sm-s26.md` → `plans/archive/work-p5-c16-l1-40-sm-s26.md` | `work` | yes | — | 58 | `9d2775eae37e66bb472d32fa4e44c0a95d1c44582ed6333401e4d583cbf43d09` |
| 1712 | `plans/work-p5-c16-l1-40-sn-s26.md` → `plans/archive/work-p5-c16-l1-40-sn-s26.md` | `work` | yes | — | 58 | `6006a24d6d9f1aae476e0a5b1c12bc57671adc445905e986a5e7dc35658b3fc0` |
| 1713 | `plans/work-p5-c16-l1-40-so-s26.md` → `plans/archive/work-p5-c16-l1-40-so-s26.md` | `work` | yes | — | 58 | `2ef3e11641e0309d0bda3fd32cf3e949e76fbedba88c02076984d744b86bd85f` |
| 1714 | `plans/work-p5-c16-l1-40-sp-s26.md` → `plans/archive/work-p5-c16-l1-40-sp-s26.md` | `work` | yes | — | 135 | `48557e18c07a5e68b00bb2262c3d16ef4033c01ae83374d72d7e270d781a6ccd` |
| 1715 | `plans/work-p5-c16-l1-40-sq-s26.md` → `plans/archive/work-p5-c16-l1-40-sq-s26.md` | `work` | yes | — | 53 | `73296cf986f03b46b3b5589e9df215e8acc94f9e0666cddc91767b02e1d045d2` |
| 1716 | `plans/work-p5-c16-l1-40-sr-s26.md` → `plans/archive/work-p5-c16-l1-40-sr-s26.md` | `work` | yes | — | 53 | `e7135e156f34fe34bd2f969bfaed593788f8d6eb894936f4deccaabae64e643b` |
| 1717 | `plans/work-p5-c16-l1-40-ss-s26.md` → `plans/archive/work-p5-c16-l1-40-ss-s26.md` | `work` | yes | — | 135 | `095e74bcedc4a2815e2e6a94f15ddc57c39fb06115e531197c8c12bb3173e568` |
| 1718 | `plans/work-p5-c16-l1-40-su-s26.md` → `plans/archive/work-p5-c16-l1-40-su-s26.md` | `work` | yes | — | 135 | `a963938988cf30b7cee4154c2685a2e7732e0bdc388264784614a5296d352542` |
| 1719 | `plans/work-p5-c16-l1-40-sv-s26.md` → `plans/archive/work-p5-c16-l1-40-sv-s26.md` | `work` | yes | — | 135 | `24fc63aaf94e8ee5d6506b4aa5373314de629b855dd3e04f6b3bb9165be0005e` |
| 1720 | `plans/work-p5-c16-l1-40-sw-s26.md` → `plans/archive/work-p5-c16-l1-40-sw-s26.md` | `work` | yes | — | 135 | `2adad81fa506aa82470a30e82c3b09dc5ff377fb3a14830baa264152b34b95cc` |
| 1721 | `plans/work-p5-c16-l1-40-sx-s26.md` → `plans/archive/work-p5-c16-l1-40-sx-s26.md` | `work` | yes | — | 64 | `8b39044361d1da90a1842dbdcc17a519800eefb838ca4d27ca2cde6375b05e58` |
| 1722 | `plans/work-p5-c16-l1-40-sz-s26.md` → `plans/archive/work-p5-c16-l1-40-sz-s26.md` | `work` | yes | — | 53 | `3e04ceca1e5d6f067f21571d726cd35de38036c1691603762c08bcf08e2c9c5c` |
| 1723 | `plans/work-p5-c16-l1-40-td-s26.md` → `plans/archive/work-p5-c16-l1-40-td-s26.md` | `work` | yes | — | 53 | `da01763b0bc7b6905d8dda9d31258bfacf4106b9b06e97f1bde0a080f954f1b2` |
| 1724 | `plans/work-p5-c16-l120-180-bp-s26.md` → `plans/archive/work-p5-c16-l120-180-bp-s26.md` | `work` | yes | — | 92 | `48ac503815e1f39cb53f34a2caf484e2a9e6c904b19ad0b6b5f51ae293a489ce` |
| 1725 | `plans/work-p5-c16-l120-180-ce-s26.md` → `plans/archive/work-p5-c16-l120-180-ce-s26.md` | `work` | yes | — | 243 | `3dd412d3e1dd4ede5ed9cc119f7e4c1c34070e91084663cb3633a841c9388b76` |
| 1726 | `plans/work-p5-c16-l121-170-cp-s26.md` → `plans/archive/work-p5-c16-l121-170-cp-s26.md` | `work` | yes | — | 80 | `c673b13299d0f260fe8abaca378d64f0083d6b2c80b9dbb5593a327813969814` |
| 1727 | `plans/work-p5-c16-l121-170-ct-s26.md` → `plans/archive/work-p5-c16-l121-170-ct-s26.md` | `work` | yes | — | 80 | `a9dd2e572a0df259db648a4c27628b9e5f34f55d67683a4f5db264568c70557b` |
| 1728 | `plans/work-p5-c16-l140-200-bb-fix-s26.md` → `plans/archive/work-p5-c16-l140-200-bb-fix-s26.md` | `work` | yes | — | 131 | `6035e6e785075c735ee891c2ca23fbd7fe6e4610eac7426e8cac9140a7b2340d` |
| 1729 | `plans/work-p5-c16-l181-243-bl-fix-s26.md` → `plans/archive/work-p5-c16-l181-243-bl-fix-s26.md` | `work` | yes | — | 187 | `c903f3b6c6ea581123ca8fc5634ebed4d7cdcc015ae5a91424adf544675ba9e3` |
| 1730 | `plans/work-p5-c16-l181-243-bl-s26.md` → `plans/archive/work-p5-c16-l181-243-bl-s26.md` | `work` | yes | — | 181 | `48c38cff6575f5b05655b1bcd326c304ab9b1687fd8c61d488c71d9042b6a1a4` |
| 1731 | `plans/work-p5-c16-l181-243-bo-s26.md` → `plans/archive/work-p5-c16-l181-243-bo-s26.md` | `work` | yes | — | 181 | `c71321deaa5080ca1c94f24b0cdaf5e2d800d5f27e83ba01f678886ab8f3ef8c` |
| 1732 | `plans/work-p5-c16-l181-243-bz-s26.md` → `plans/archive/work-p5-c16-l181-243-bz-s26.md` | `work` | yes | — | 94 | `936cb665d1d9b4554d67ec379e13282210c63896b71ecc0d67ae5e67e691c10b` |
| 1733 | `plans/work-p5-c16-l200-244-az-fix-s26.md` → `plans/archive/work-p5-c16-l200-244-az-fix-s26.md` | `work` | yes | — | 77 | `2cfc10c1a60e594397c754475bbef47211d9796fd9b3a12a439a7856cc11bd26` |
| 1734 | `plans/work-p5-c16-l40-80-bc-fix-s26.md` → `plans/archive/work-p5-c16-l40-80-bc-fix-s26.md` | `work` | yes | — | 54 | `db26a42237dd886f2328df079b0e2297f287c145e0ed7e1010245f50e56c093e` |
| 1735 | `plans/work-p5-c16-l40-80-bc-s26.md` → `plans/archive/work-p5-c16-l40-80-bc-s26.md` | `work` | yes | — | 54 | `db26a42237dd886f2328df079b0e2297f287c145e0ed7e1010245f50e56c093e` |
| 1736 | `plans/work-p5-c16-l41-80-cn-s26.md` → `plans/archive/work-p5-c16-l41-80-cn-s26.md` | `work` | yes | — | 52 | `daf89a3a4877c40b53c58a530fa4ae801862288d15cb5c3cbb463b9ffd14503d` |
| 1737 | `plans/work-p5-c16-l80-120-bd-fix-s26.md` → `plans/archive/work-p5-c16-l80-120-bd-fix-s26.md` | `work` | yes | — | 96 | `b70fdb939948c5dd40e91ecff5af1daf15a7958a6e4bac185ee03272ffee141e` |
| 1738 | `plans/work-p5-c16-l81-120-co-s26.md` → `plans/archive/work-p5-c16-l81-120-co-s26.md` | `work` | yes | — | 52 | `6551c5db10f267c131429c5daf714db23a3d4d45fc2f2c4dfb5a120ec9071390` |
| 1739 | `plans/work-p5-c16-latest-check-s26.md` → `plans/archive/work-p5-c16-latest-check-s26.md` | `work` | yes | — | 196 | `3a2488a55c20d7ecdf84b5db3db2f14a37b7b294adba49f3402689fb05b2049a` |
| 1740 | `plans/work-p5-c16-latest-facts-s26.md` → `plans/archive/work-p5-c16-latest-facts-s26.md` | `work` | yes | — | 110 | `5c2c20bedda561a4d54b22845c90e2d7c8332ad757f7917db1612affd269f917` |
| 1741 | `plans/work-p5-c16-latest-state-s26.md` → `plans/archive/work-p5-c16-latest-state-s26.md` | `work` | yes | — | 438 | `9f688544e5a4d51d657b7570b16165d1f8b9bfb99adfa3687c151f831af81885` |
| 1742 | `plans/work-p5-c16-lines-s26.md` → `plans/archive/work-p5-c16-lines-s26.md` | `work` | yes | — | 212 | `ce3858844c6848ee9760e52a95076fa12fbe42a3486e2e16e12fdfb9df067465` |
| 1743 | `plans/work-p5-c16-manual-review-s24.md` → `plans/archive/work-p5-c16-manual-review-s24.md` | `work` | yes | — | 55 | `0d7ea47a1c10124a851b3bf54884d054117bfe2551ee6e18978592652feb6a6c` |
| 1744 | `plans/work-p5-c16-manual-sync-fix-verify-s24.md` → `plans/archive/work-p5-c16-manual-sync-fix-verify-s24.md` | `work` | yes | — | 146 | `605dd0ad19280174e56ce3031ab5c7dea9319466a0e7cf62377afb77078cdc5b` |
| 1745 | `plans/work-p5-c16-manual-sync-s24.md` → `plans/archive/work-p5-c16-manual-sync-s24.md` | `work` | yes | — | 36 | `1475a271212f69baa918dc0dcb92b60b0286d2601c7f9cdb4093514b5f75606b` |
| 1746 | `plans/work-p5-c16-mid-lines-ax-fix-s26.md` → `plans/archive/work-p5-c16-mid-lines-ax-fix-s26.md` | `work` | yes | — | 156 | `ea1c158fa5c774422c3ef6d9fe8e78fb945d61ce199a0c9e4334cadcb45dadb9` |
| 1747 | `plans/work-p5-c16-options-facts-s26.md` → `plans/archive/work-p5-c16-options-facts-s26.md` | `work` | yes | — | 271 | `1aed1b87c7449ee1534454381b1948ede1466c84b49d2967eb9e83e7214b4f38` |
| 1748 | `plans/work-p5-c16-orig-check-fix-s26.md` → `plans/archive/work-p5-c16-orig-check-fix-s26.md` | `work` | yes | — | 82 | `9066e3282defb1d8b062fc3aef556000d84b21cea5e487eabf236af7eebf311d` |
| 1749 | `plans/work-p5-c16-orig-identity-fix-s27.md` → `plans/archive/work-p5-c16-orig-identity-fix-s27.md` | `work` | yes | — | 31 | `f78077f10f4fed54e415ea860d34d355d53eea4dccdccea4132cb9a57c5a8076` |
| 1750 | `plans/work-p5-c16-package-facts-s26.md` → `plans/archive/work-p5-c16-package-facts-s26.md` | `work` | yes | — | 90 | `9bfa946d2be52eeb5b3739b693781304462bd512dec606b83b01a9b79f3daba5` |
| 1751 | `plans/work-p5-c16-package-review-check-s26.md` → `plans/archive/work-p5-c16-package-review-check-s26.md` | `work` | yes | — | 52 | `2de627b4bdd5dd1cde56e86893744cb7a1f6cd1bf11539b18392c34e9c31ba61` |
| 1752 | `plans/work-p5-c16-pending-facts-s26.md` → `plans/archive/work-p5-c16-pending-facts-s26.md` | `work` | yes | — | 110 | `50af1e0791fd36cb4ad1c9b44c4f125a242fc962edd2ff84daeeddf1c7761137` |
| 1753 | `plans/work-p5-c16-preservation-check-fix-s25.md` → `plans/archive/work-p5-c16-preservation-check-fix-s25.md` | `work` | yes | — | 228 | `b3734314eea27638d97cf521477faba72a36d24cac8e557d9b1bd404efeae112` |
| 1754 | `plans/work-p5-c16-preservation-check-s25.md` → `plans/archive/work-p5-c16-preservation-check-s25.md` | `work` | yes | — | 110 | `c8b8cd70a342d3e58fd1620e82b987659d8ad58c562b6ba52131cff8faa70540` |
| 1755 | `plans/work-p5-c16-preservation-verify-s26.md` → `plans/archive/work-p5-c16-preservation-verify-s26.md` | `work` | yes | — | 92 | `544a10a409d4dc8861b5855ea9976bd261dfa071a560a1c2c21b9a6fcaad63b8` |
| 1756 | `plans/work-p5-c16-probe-verify-s27.md` → `plans/archive/work-p5-c16-probe-verify-s27.md` | `work` | yes | — | 145 | `3221e51f51dc64c0d45f1d3c4b07cb13aa698f38c95de2af96009fc1bc53e102` |
| 1757 | `plans/work-p5-c16-sections-check-s26.md` → `plans/archive/work-p5-c16-sections-check-s26.md` | `work` | yes | — | 66 | `8594af33376501fb52ddf6ec7d7edb0953e8325f67f6d0939dd24243c4f9ebd1` |
| 1758 | `plans/work-p5-c16-status-s25.md` → `plans/archive/work-p5-c16-status-s25.md` | `work` | yes | — | 113 | `64e8596cf0c4c0f554340dd23fac75acde65467f8ec7061f0c7095502451d2fc` |
| 1759 | `plans/work-p5-c16-tail-exact-ay-s26.md` → `plans/archive/work-p5-c16-tail-exact-ay-s26.md` | `work` | yes | — | 99 | `e0c351b4038655779a76a49371aabe62e076e3e93f44ada0767e6d057f6f84cf` |
| 1760 | `plans/work-p5-c16-truncation-context-fix-s24.md` → `plans/archive/work-p5-c16-truncation-context-fix-s24.md` | `work` | yes | — | 138 | `14b64180f0c09cf4b54b4c642fe8def61927bae2d8d1e47c9e2c35ab8fbe8705` |
| 1761 | `plans/work-p5-c16-truncation-context-s24.md` → `plans/archive/work-p5-c16-truncation-context-s24.md` | `work` | yes | — | 121 | `51b60a0119608ba5d8710c4f237f006d37f2a72908c352ce4e855dddc4b4648e` |
| 1762 | `plans/work-p5-c16-truncation-repair-plan-fix-s24.md` → `plans/archive/work-p5-c16-truncation-repair-plan-fix-s24.md` | `work` | yes | — | 426 | `3fa6d3fd851963876f504dc8393bcd58ebc6a0c141a438ccbee5c0217f6ce3e9` |
| 1763 | `plans/work-p5-c16-unblock-options-s26.md` → `plans/archive/work-p5-c16-unblock-options-s26.md` | `work` | yes | — | 260 | `6b022a62b04fc1a8b239054cd245fad930ef520fb0ad4b4ede237f421d46ce81` |
| 1764 | `plans/work-p5-c16-user-brief-fix-s24.md` → `plans/archive/work-p5-c16-user-brief-fix-s24.md` | `work` | yes | — | 88 | `7ef6b1704ed5aa86dc1bf91fa8e043aeed69d96302102d2654d9f91fb7cd38c0` |
| 1765 | `plans/work-p5-c16-user-brief-verify-s26.md` → `plans/archive/work-p5-c16-user-brief-verify-s26.md` | `work` | yes | — | 40 | `4115a0538a653030a09d27a9a453469770e6e87a07f7e1e3b4d9b8e3d6f5ef53` |
| 1766 | `plans/work-p5-c2-approval-facts-bq-s26.md` → `plans/archive/work-p5-c2-approval-facts-bq-s26.md` | `work` | yes | — | 55 | `5365f9b77184c0eb4bdc007a397932f2d5959cf5a01ce2d71a38f871d28d0581` |
| 1767 | `plans/work-p5-c2-byte-parity-s25.md` → `plans/archive/work-p5-c2-byte-parity-s25.md` | `work` | yes | — | 30 | `ebfb30c8ba245b42d0bc97e6d957c62e03adc19a1d3dc37de966bf521fd13180` |
| 1768 | `plans/work-p5-c2-bytes-fix-s26.md` → `plans/archive/work-p5-c2-bytes-fix-s26.md` | `work` | yes | — | 105 | `21be318a44c9959f70234a5d389ee04a61ce85eb7ad5cad44a22a463ad155e72` |
| 1769 | `plans/work-p5-c2-bytes-s26.md` → `plans/archive/work-p5-c2-bytes-s26.md` | `work` | yes | — | 66 | `6b9f7600d0f8aa0c8535ce150e40f46b0ba13b40a984707c850707b385ee556e` |
| 1770 | `plans/work-p5-c2-c6-test-hashes-s26.md` → `plans/archive/work-p5-c2-c6-test-hashes-s26.md` | `work` | yes | — | 56 | `af86cc533c39527b89d9811fa83f79830f0362e8d333109c65cb3d95d7e70066` |
| 1771 | `plans/work-p5-c2-ci-cells-plan-fix-s24.md` → `plans/archive/work-p5-c2-ci-cells-plan-fix-s24.md` | `work` | yes | — | 261 | `4eda7aa66545a83d132254d57905ab7029837dca2742872f1270f4b4fd823295` |
| 1772 | `plans/work-p5-c2-criteria-exact-ad-fix-s26.md` → `plans/archive/work-p5-c2-criteria-exact-ad-fix-s26.md` | `work` | yes | — | 16 | `a8d1ef50a7d3b33b5552f24444694634449b4bc471ac7210438cfc650fb2a187` |
| 1773 | `plans/work-p5-c2-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c2-criteria-exact-ad-s26.md` | `work` | yes | — | 16 | `80363ddb51b06fe3e49da3c606ad87ba6243e8ea6cd11443e5acd6c488c5ab73` |
| 1774 | `plans/work-p5-c2-evidence-command-lines-av-s26.md` → `plans/archive/work-p5-c2-evidence-command-lines-av-s26.md` | `work` | yes | — | 50 | `21a5ce095aaf30770aeeaae11d9f33c54072ef2ae2880fce7f38a85890e2df39` |
| 1775 | `plans/work-p5-c2-evidence-copies-u-s26.md` → `plans/archive/work-p5-c2-evidence-copies-u-s26.md` | `work` | yes | — | 54 | `352cc3ab3161e6837b7ab50631eb500556acea5c532953d61cbe4327f8b815b6` |
| 1776 | `plans/work-p5-c2-evidence-facts-ap-s26.md` → `plans/archive/work-p5-c2-evidence-facts-ap-s26.md` | `work` | yes | — | 82 | `b91b7c6bc25329361b431ebbf8b153fa6200e460adee4981a3bc6f7574eaf145` |
| 1777 | `plans/work-p5-c2-evidence-facts-dw-s26.md` → `plans/archive/work-p5-c2-evidence-facts-dw-s26.md` | `work` | yes | — | 36 | `7c09a2dbd03fe0d5fcfa712e8676b69b68dda79a272d255e6bcb80748058dd2b` |
| 1778 | `plans/work-p5-c2-evidence-facts-ey-s26.md` → `plans/archive/work-p5-c2-evidence-facts-ey-s26.md` | `work` | yes | — | 34 | `93b2b8887f566dbef205caf454ee1b9c911516df29e5de710cbb6e69d9f635f7` |
| 1779 | `plans/work-p5-c2-evidence-facts-fr-s26.md` → `plans/archive/work-p5-c2-evidence-facts-fr-s26.md` | `work` | yes | — | 36 | `f0205b322c5aa4a457dd04dfd0b2f29f9b6bad9ade85c473b8fa651737cb605f` |
| 1780 | `plans/work-p5-c2-evidence-facts-gi-s26.md` → `plans/archive/work-p5-c2-evidence-facts-gi-s26.md` | `work` | yes | — | 37 | `31c3eb77a89e9c84bd83ac7d66ce85c119e4ffa25d865d1b859d4d21218aff5d` |
| 1781 | `plans/work-p5-c2-evidence-facts-hq-s26.md` → `plans/archive/work-p5-c2-evidence-facts-hq-s26.md` | `work` | yes | — | 36 | `ff7d744e2215d29f69912e7dfc56dc7233f1204b504d0f76c066dddb9870de90` |
| 1782 | `plans/work-p5-c2-evidence-facts-if-s26.md` → `plans/archive/work-p5-c2-evidence-facts-if-s26.md` | `work` | yes | — | 35 | `06db45042bb2f3afb353c0d07ae46c22f7f159328b007d527ed34a8cf183ff49` |
| 1783 | `plans/work-p5-c2-evidence-facts-iq-s26.md` → `plans/archive/work-p5-c2-evidence-facts-iq-s26.md` | `work` | yes | — | 34 | `e7e3428bfee311d4cde16c6ad18410055eb185d280da8eb2e390f0710c4a24fa` |
| 1784 | `plans/work-p5-c2-evidence-facts-ls-s26.md` → `plans/archive/work-p5-c2-evidence-facts-ls-s26.md` | `work` | yes | — | 39 | `b1296f38b9c070efd7500e6069d7c946f53b4ba53373c9a6b1e9f41d6cfa59e3` |
| 1785 | `plans/work-p5-c2-evidence-facts-qf-s26.md` → `plans/archive/work-p5-c2-evidence-facts-qf-s26.md` | `work` | yes | — | 78 | `02996664020799f2297b8146b18751e315af973d303429700a7e63517ca7bdb2` |
| 1786 | `plans/work-p5-c2-evidence-facts-qi-s26.md` → `plans/archive/work-p5-c2-evidence-facts-qi-s26.md` | `work` | yes | — | 25 | `8505cc7ed052f1754762cf7752d5f06b82e70a20792134e7d8016d150a9ae30b` |
| 1787 | `plans/work-p5-c2-evidence-facts-qk-s26.md` → `plans/archive/work-p5-c2-evidence-facts-qk-s26.md` | `work` | yes | — | 24 | `dc90d664a02688e48c1ca37494ad82188d704c7aabc8af4706ec3b00fad4308b` |
| 1788 | `plans/work-p5-c2-evidence-facts-qo-s26.md` → `plans/archive/work-p5-c2-evidence-facts-qo-s26.md` | `work` | yes | — | 50 | `33d84235762b9304cbd3f4f749a506c9e7201df07a0f58b95057705a27a6b5a0` |
| 1789 | `plans/work-p5-c2-evidence-facts-qs-s26.md` → `plans/archive/work-p5-c2-evidence-facts-qs-s26.md` | `work` | yes | — | 65 | `45fd891b23b45e60cf2a2eb8842a03fd00731ed60b248ecaeb79deac462a2ba6` |
| 1790 | `plans/work-p5-c2-evidence-facts-qv-s26.md` → `plans/archive/work-p5-c2-evidence-facts-qv-s26.md` | `work` | yes | — | 54 | `a9f83f9609ae7c83aa68b0de1c80b768bb773cac25da8642b6e3aae6aa2b6ea7` |
| 1791 | `plans/work-p5-c2-evidence-facts-ra-s26.md` → `plans/archive/work-p5-c2-evidence-facts-ra-s26.md` | `work` | yes | — | 48 | `0886ddc3fe2bc79edf9acd80c678858706eb6ac61c4240c5696555ee52addf88` |
| 1792 | `plans/work-p5-c2-evidence-facts-re-s26.md` → `plans/archive/work-p5-c2-evidence-facts-re-s26.md` | `work` | yes | — | 26 | `e0a2aee41cc5fc63bd2b6c9d3b376de5c9ee2454f34c4e0fee45ac8e1929e7f3` |
| 1793 | `plans/work-p5-c2-evidence-facts-ri-s26.md` → `plans/archive/work-p5-c2-evidence-facts-ri-s26.md` | `work` | yes | — | 26 | `0110f222d3e3306ee545d7664b213548b89d39df4b385d943c40748cffb4db13` |
| 1794 | `plans/work-p5-c2-evidence-facts-rp-s26.md` → `plans/archive/work-p5-c2-evidence-facts-rp-s26.md` | `work` | yes | — | 46 | `38536a367227c516a3decba1b33d23c2dbc9fb4d818263d145e35df5aff2a48d` |
| 1795 | `plans/work-p5-c2-evidence-facts-rr-s26.md` → `plans/archive/work-p5-c2-evidence-facts-rr-s26.md` | `work` | yes | — | 26 | `976ff365e284f313d73c86f832daab49ae4ebc58010006974655ab2d3c6d53c2` |
| 1796 | `plans/work-p5-c2-evidence-facts-rx-s26.md` → `plans/archive/work-p5-c2-evidence-facts-rx-s26.md` | `work` | yes | — | 49 | `9883309c88c4219ca790f3f08d4b185e12634264003e8e79d7e514b31a41877b` |
| 1797 | `plans/work-p5-c2-evidence-facts-rz-s26.md` → `plans/archive/work-p5-c2-evidence-facts-rz-s26.md` | `work` | yes | — | 70 | `38cf7d1e33d1d7c624c3a606a2fb1e7acc7dded1103d685f2f56a941acdf205a` |
| 1798 | `plans/work-p5-c2-evidence-facts-sa-s26.md` → `plans/archive/work-p5-c2-evidence-facts-sa-s26.md` | `work` | yes | — | 105 | `1ce48b576146407b506418d7440d27dae004a8a526d0c0efa8535b767b05bacf` |
| 1799 | `plans/work-p5-c2-evidence-facts-sb-s26.md` → `plans/archive/work-p5-c2-evidence-facts-sb-s26.md` | `work` | yes | — | 68 | `dc4427e4ec06dd293a51724c1275b3e25479c0f2802de51cc5de4137ff9b6576` |
| 1800 | `plans/work-p5-c2-evidence-facts-sd-s26.md` → `plans/archive/work-p5-c2-evidence-facts-sd-s26.md` | `work` | yes | — | 48 | `6dfe8c989de5183e727ca3acb8e7958af551b6dcfe3c2e16c3f90312b1daa17e` |
| 1801 | `plans/work-p5-c2-evidence-facts-se-s26.md` → `plans/archive/work-p5-c2-evidence-facts-se-s26.md` | `work` | yes | — | 26 | `fc5b38b16f2edc8579535b7a5c1dd4eea9df5bd58a00dfd0d2ffb5301a83ffd4` |
| 1802 | `plans/work-p5-c2-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c2-evidence-facts-sh-s26.md` | `work` | yes | — | 26 | `036b423895ae5eced54d04af327e7d31c3dc8bfb5d51f45483b8a4c70854826d` |
| 1803 | `plans/work-p5-c2-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c2-evidence-facts-sk-s26.md` | `work` | yes | — | 26 | `14de78315fdd1d1888a1ccb8bf576d19919f8a2250df453e7b0b6b46c5ffd7fc` |
| 1804 | `plans/work-p5-c2-evidence-facts-sm-s26.md` → `plans/archive/work-p5-c2-evidence-facts-sm-s26.md` | `work` | yes | — | 112 | `48d3bf15719b4b2af1c33ef5e27d3d14b297f302bc7ea9ade6aff36241f2bde7` |
| 1805 | `plans/work-p5-c2-evidence-facts-sn-s26.md` → `plans/archive/work-p5-c2-evidence-facts-sn-s26.md` | `work` | yes | — | 26 | `a86fd74142a2f1e15924623203c5944da72e058570ec56e2541b72c98e3de79f` |
| 1806 | `plans/work-p5-c2-evidence-recheck-bc-s26.md` → `plans/archive/work-p5-c2-evidence-recheck-bc-s26.md` | `work` | yes | — | 53 | `86a35679c1b38f8373c13172b0e7e9ef005c240bc93e3580d2fffafd3cfd18d7` |
| 1807 | `plans/work-p5-c2-evidence-reverify-bh-fix-s26.md` → `plans/archive/work-p5-c2-evidence-reverify-bh-fix-s26.md` | `work` | yes | — | 64 | `970695ea0ec1c888422366dd182246f2c3e189d7a1a78a2bd4f0bf93abb4de74` |
| 1808 | `plans/work-p5-c2-evidence-tail-bm-s26.md` → `plans/archive/work-p5-c2-evidence-tail-bm-s26.md` | `work` | yes | — | 52 | `11e8c8b40aa485a3786777ce32665951f863f97564e4ee8f15845ac9e467b044` |
| 1809 | `plans/work-p5-c2-evidence-verify-ax-fix-s26.md` → `plans/archive/work-p5-c2-evidence-verify-ax-fix-s26.md` | `work` | yes | — | 56 | `8b53f7540ae422480d091415ac22bcc1b4bf49fd50da471394af1e2fa4ea25d8` |
| 1810 | `plans/work-p5-c2-evidence-verify-bv-s26.md` → `plans/archive/work-p5-c2-evidence-verify-bv-s26.md` | `work` | yes | — | 51 | `112911fb5acf3d5f711ef2652413065f4bca573d45f8af478856a64831bd18a2` |
| 1811 | `plans/work-p5-c2-final-approval-s26.md` → `plans/archive/work-p5-c2-final-approval-s26.md` | `work` | yes | — | 178 | `6f2ec1d4e73d505dffdfe7dc81a4feb50d1399befd72beab921330001baf8da4` |
| 1812 | `plans/work-p5-c2-header-check-an-s26.md` → `plans/archive/work-p5-c2-header-check-an-s26.md` | `work` | yes | — | 35 | `301a772ebce16199c3e984814bae1f57452767dd3d84a01bab4ea4440b751559` |
| 1813 | `plans/work-p5-c2-header-lines-q-s26.md` → `plans/archive/work-p5-c2-header-lines-q-s26.md` | `work` | yes | — | 90 | `728d647a7b3943a33150acec6af9076357417fb1fff30ed55093a33a70b6dad3` |
| 1814 | `plans/work-p5-c2-inventory-s25.md` → `plans/archive/work-p5-c2-inventory-s25.md` | `work` | yes | — | 190 | `3e2c93802c4579cfb23a1aa4610007e796ec007fe5eb961e6f270a61f7b435c4` |
| 1815 | `plans/work-p5-c2-inventory-verify-fix-s26.md` → `plans/archive/work-p5-c2-inventory-verify-fix-s26.md` | `work` | yes | — | 153 | `5a6dec93d57c428f342e857aa980a287638256fbb7daf2a66b67dcf042650dbf` |
| 1816 | `plans/work-p5-c2-inventory-verify-s26.md` → `plans/archive/work-p5-c2-inventory-verify-s26.md` | `work` | yes | — | 77 | `d5a19a7757717617b9b888c64f45b3b79bf52cce31bc6dd068f51f6e4a47ab6f` |
| 1817 | `plans/work-p5-c2-l1-10-bl-s26.md` → `plans/archive/work-p5-c2-l1-10-bl-s26.md` | `work` | yes | — | 93 | `798a9119ced6ac4b59f43d0dfdeea06160808e405126deceeb8a100040e29376` |
| 1818 | `plans/work-p5-c2-l1-20-bw-s26.md` → `plans/archive/work-p5-c2-l1-20-bw-s26.md` | `work` | yes | — | 33 | `38dad29a7d7025785bff3d51df071b70e21687004612fabcc64aca8de463fb39` |
| 1819 | `plans/work-p5-c2-l1-20-ci-s26.md` → `plans/archive/work-p5-c2-l1-20-ci-s26.md` | `work` | yes | — | 113 | `39abfd810f16e1866122a01d14a72fe93bff0a6754c6cc9e520a785488415fa4` |
| 1820 | `plans/work-p5-c2-l1-35-cw-s26.md` → `plans/archive/work-p5-c2-l1-35-cw-s26.md` | `work` | yes | — | 128 | `5631d973a0458e59bae2f9aba4d9bbd3561675cf283ef02391b38e6242c368d6` |
| 1821 | `plans/work-p5-c2-l1-35-cz-s26.md` → `plans/archive/work-p5-c2-l1-35-cz-s26.md` | `work` | yes | — | 410 | `c6d9fc20389fe343667e9ff6c1c2f36886b0ba707d0571fc5298018d7f7a26a5` |
| 1822 | `plans/work-p5-c2-l1-35-dk-s26.md` → `plans/archive/work-p5-c2-l1-35-dk-s26.md` | `work` | yes | — | 48 | `b00db3f386a6bfc4f76aceca09707360ac3c2248626274e250c2dd7f2b128b3b` |
| 1823 | `plans/work-p5-c2-l1-35-eq-s26.md` → `plans/archive/work-p5-c2-l1-35-eq-s26.md` | `work` | yes | — | 65 | `1859b38ccf812db818457c1df5a62cc6a7429459a0d7a19bf14e1d6db0e141ae` |
| 1824 | `plans/work-p5-c2-l1-35-fh-s26.md` → `plans/archive/work-p5-c2-l1-35-fh-s26.md` | `work` | yes | — | 48 | `5f1faa00b8a150017e4ddaa9c436e00526af49f432cdd40387b88a7d09167ad6` |
| 1825 | `plans/work-p5-c2-l1-35-gx-s26.md` → `plans/archive/work-p5-c2-l1-35-gx-s26.md` | `work` | yes | — | 65 | `aec8309f40f3f55e3d0beff1289726c58e56d5d47ca79c9e1c3ad059b937958a` |
| 1826 | `plans/work-p5-c2-l1-35-id-s26.md` → `plans/archive/work-p5-c2-l1-35-id-s26.md` | `work` | yes | — | 65 | `5833e25c574b91f26d38b61774692c31ff2c1ef5f3dd8b62f3e8f494ffc781a7` |
| 1827 | `plans/work-p5-c2-l1-35-im-s26.md` → `plans/archive/work-p5-c2-l1-35-im-s26.md` | `work` | yes | — | 281 | `a0da7dd634b38ab7ea0bbc24d1db59764b94ed45f68db1d29e8dbd80cb71c750` |
| 1828 | `plans/work-p5-c2-l1-35-in-s26.md` → `plans/archive/work-p5-c2-l1-35-in-s26.md` | `work` | yes | — | 65 | `3ab766e2db06b23d9bad92ed2a43f699b03e97dfa96f9b168b380b3edbb6f2e5` |
| 1829 | `plans/work-p5-c2-l1-35-iq-s26.md` → `plans/archive/work-p5-c2-l1-35-iq-s26.md` | `work` | yes | — | 126 | `1b6eb1f64141ec3bb0932731cb2fbec9d6eaf20cbeae98f2a52cdca601708add` |
| 1830 | `plans/work-p5-c2-l1-35-iv-s26.md` → `plans/archive/work-p5-c2-l1-35-iv-s26.md` | `work` | yes | — | 195 | `a4b821af6a04bf35ac2230cb9caac6c5772cbd3d2209ed1b935b6a594f72069d` |
| 1831 | `plans/work-p5-c2-l1-35-jv-s26.md` → `plans/archive/work-p5-c2-l1-35-jv-s26.md` | `work` | yes | — | 126 | `9c26dc015623336ba8768174fc0dbf78d2369e70808f68a9fd37d2c39c135e9f` |
| 1832 | `plans/work-p5-c2-l1-35-jz-s26.md` → `plans/archive/work-p5-c2-l1-35-jz-s26.md` | `work` | yes | — | 65 | `3a29dbcf241c13aa958a3e3cda7e78f5454318773205e04344a02a8824105d77` |
| 1833 | `plans/work-p5-c2-l1-35-kb-s26.md` → `plans/archive/work-p5-c2-l1-35-kb-s26.md` | `work` | yes | — | 48 | `d5383d6f5e8bc37f0947732fc73a41d9bc60e14358056e1a61d34ab9a261d375` |
| 1834 | `plans/work-p5-c2-l1-35-lj-s26.md` → `plans/archive/work-p5-c2-l1-35-lj-s26.md` | `work` | yes | — | 48 | `0d178a9d4f0d2fd258dca050557a6832ff966fe04cdf1b7feb7b5667c3b4f668` |
| 1835 | `plans/work-p5-c2-l1-35-lm-s26.md` → `plans/archive/work-p5-c2-l1-35-lm-s26.md` | `work` | yes | — | 65 | `ac89a1d196bbe46c03361eff00d28f5661cdb7fa3c3a41d7c2283392c822ad46` |
| 1836 | `plans/work-p5-c2-l1-35-lu-s26.md` → `plans/archive/work-p5-c2-l1-35-lu-s26.md` | `work` | yes | — | 294 | `52255ce8497c75c074ad890fa9217a43b7aa8f865a6db4667eed57c273006cf0` |
| 1837 | `plans/work-p5-c2-l1-35-mb-s26.md` → `plans/archive/work-p5-c2-l1-35-mb-s26.md` | `work` | yes | — | 268 | `afdd4fff0d9ae668146be2316f56cde45fcd866ece69776b2af2e4fb2e9b6102` |
| 1838 | `plans/work-p5-c2-l1-35-mm-s26.md` → `plans/archive/work-p5-c2-l1-35-mm-s26.md` | `work` | yes | — | 271 | `d2cd51d863bfde6ac983991bfa1ee28894b4f515613b7f0044d81d1dd3d0d0ed` |
| 1839 | `plans/work-p5-c2-l1-35-mq-s26.md` → `plans/archive/work-p5-c2-l1-35-mq-s26.md` | `work` | yes | — | 128 | `05089cf8767b07c9654567aaae589567d396884da85f95177fe2aea7800dcb5e` |
| 1840 | `plans/work-p5-c2-l1-35-mt-s26.md` → `plans/archive/work-p5-c2-l1-35-mt-s26.md` | `work` | yes | — | 273 | `16df6712c342e844c651dcb167cacda8339f4e7659b760358b8655360b889839` |
| 1841 | `plans/work-p5-c2-l1-35-nn-s26.md` → `plans/archive/work-p5-c2-l1-35-nn-s26.md` | `work` | yes | — | 279 | `8bdce44bea793140a7174c26b8da55bdc740141dc9f613d8502a881a582dc678` |
| 1842 | `plans/work-p5-c2-l1-35-os-s26.md` → `plans/archive/work-p5-c2-l1-35-os-s26.md` | `work` | yes | — | 65 | `132a73d309163c21b42e0c5e6cece63e557c313214d5f4e25bac8cd67e15c08e` |
| 1843 | `plans/work-p5-c2-l1-35-ow-s26.md` → `plans/archive/work-p5-c2-l1-35-ow-s26.md` | `work` | yes | — | 66 | `d978ec732840a6d8e8ca3897bf7d1e67a724938152a4807e113c2e2aff7f71f2` |
| 1844 | `plans/work-p5-c2-l1-35-pg-s26.md` → `plans/archive/work-p5-c2-l1-35-pg-s26.md` | `work` | yes | — | 284 | `71cc2aa3c2084bcf89f27e5e365a09d473837a2910c5820ddfee7722a0bff251` |
| 1845 | `plans/work-p5-c2-l1-35-pn-s26.md` → `plans/archive/work-p5-c2-l1-35-pn-s26.md` | `work` | yes | — | 48 | `7de8f8e037a642539d7f4cf2c02da9a29786186573926cefd3467d561215742f` |
| 1846 | `plans/work-p5-c2-l1-35-pz-s26.md` → `plans/archive/work-p5-c2-l1-35-pz-s26.md` | `work` | yes | — | 66 | `3cfc600d98b9d8373241b15d67123231b2612b3e937740de84b4dafbc0c4cd89` |
| 1847 | `plans/work-p5-c2-l1-35-qa-s26.md` → `plans/archive/work-p5-c2-l1-35-qa-s26.md` | `work` | yes | — | 291 | `29cefe6b018daeb24675f5cb3bb3fcfb4e41621134e0327e9035e81efab1d6e9` |
| 1848 | `plans/work-p5-c2-l1-35-qf-s26.md` → `plans/archive/work-p5-c2-l1-35-qf-s26.md` | `work` | yes | — | 48 | `79916fa9f6f4ac4126971e142a51af392747233a91ddaf42a7958e7a93cfde75` |
| 1849 | `plans/work-p5-c2-l1-35-qj-s26.md` → `plans/archive/work-p5-c2-l1-35-qj-s26.md` | `work` | yes | — | 65 | `4c9f994ee6e0f8e9d73e3c6490c55497420bfe0fd9d7598583e12f7201030ad5` |
| 1850 | `plans/work-p5-c2-l1-35-ql-s26.md` → `plans/archive/work-p5-c2-l1-35-ql-s26.md` | `work` | yes | — | 65 | `8aaefe639cdd9f0d51df849b808aec688a0e40576746d19ef9db358a9bacd163` |
| 1851 | `plans/work-p5-c2-l1-35-qo-s26.md` → `plans/archive/work-p5-c2-l1-35-qo-s26.md` | `work` | yes | — | 65 | `981b341a8e671e464548bc686866a2e03e35b1801f95cc329ff3e577c273f383` |
| 1852 | `plans/work-p5-c2-l1-35-qr-s26.md` → `plans/archive/work-p5-c2-l1-35-qr-s26.md` | `work` | yes | — | 53 | `4e3f6c23259e5131277fdce20ad12edbbcb02e9932e84bf4e943ce4dd2bc9c56` |
| 1853 | `plans/work-p5-c2-l1-35-qt-s26.md` → `plans/archive/work-p5-c2-l1-35-qt-s26.md` | `work` | yes | — | 53 | `458f9320afefb541d9a09fdc29712cff78b27b1c67850ff84df0676e2d628345` |
| 1854 | `plans/work-p5-c2-l1-35-qw-s26.md` → `plans/archive/work-p5-c2-l1-35-qw-s26.md` | `work` | yes | — | 127 | `69d6913f614060befcc7ebae3d00c7bbf5d7f8bfd01c02aa1d137856a70dc4e0` |
| 1855 | `plans/work-p5-c2-l1-35-re-s26.md` → `plans/archive/work-p5-c2-l1-35-re-s26.md` | `work` | yes | — | 48 | `ee3d4e7b60bd9cc5389fa19a8fdcbf9236c81c78acfc9e6e96c14f5e30b8144a` |
| 1856 | `plans/work-p5-c2-l1-35-ri-s26.md` → `plans/archive/work-p5-c2-l1-35-ri-s26.md` | `work` | yes | — | 59 | `1ac9b9874ffe4f0063c9d8ab644ed015a22ea286b4d50747f570e91c6a674fce` |
| 1857 | `plans/work-p5-c2-l1-35-rp-s26.md` → `plans/archive/work-p5-c2-l1-35-rp-s26.md` | `work` | yes | — | 59 | `3f62e1ec3d9033891f64eab7a2767af27dbc9b7cb842860a50d64c29dbb62447` |
| 1858 | `plans/work-p5-c2-l1-35-rr-s26.md` → `plans/archive/work-p5-c2-l1-35-rr-s26.md` | `work` | yes | — | 48 | `bc66571d7b279286f2fbefbd401604c7fe3c59c63341aa8906af51c53fb160d5` |
| 1859 | `plans/work-p5-c2-l1-35-rs-s26.md` → `plans/archive/work-p5-c2-l1-35-rs-s26.md` | `work` | yes | — | 214 | `0e1dbfb60624f6da6667bf0968138d8b2a053e70275fb746c3808a3d136f4b3b` |
| 1860 | `plans/work-p5-c2-l1-35-rz-s26.md` → `plans/archive/work-p5-c2-l1-35-rz-s26.md` | `work` | yes | — | 66 | `5de09214578cf5b6b09248ffdf3f43cdab8e6bce3f7c9bce481c75b67b775754` |
| 1861 | `plans/work-p5-c2-l1-35-sa-s26.md` → `plans/archive/work-p5-c2-l1-35-sa-s26.md` | `work` | yes | — | 59 | `3c2cfc788c5030f4a221f1f8a572ac7bcc72cb8a568e3a7407ae614f8bac77ad` |
| 1862 | `plans/work-p5-c2-l1-35-sb-s26.md` → `plans/archive/work-p5-c2-l1-35-sb-s26.md` | `work` | yes | — | 53 | `8001724264c0869a1ef7d9e49604775d403dc2e69a45c021a5c285aa2b772e14` |
| 1863 | `plans/work-p5-c2-l1-35-sc-s26.md` → `plans/archive/work-p5-c2-l1-35-sc-s26.md` | `work` | yes | — | 48 | `1ab4c75b0f5b61643a5db103910bf6d91bbb1bf3c2ab8e8068e1dcce10fcd600` |
| 1864 | `plans/work-p5-c2-l1-35-sd-s26.md` → `plans/archive/work-p5-c2-l1-35-sd-s26.md` | `work` | yes | — | 215 | `239ad6c8f216bf3293b22f3f5f2a13041b77258d28a8ae3ec1f1552b62f5f42d` |
| 1865 | `plans/work-p5-c2-l1-35-se-s26.md` → `plans/archive/work-p5-c2-l1-35-se-s26.md` | `work` | yes | — | 127 | `d1ce9844e5154282aee0534368fde19b6b663ade10faff3e0f85cd815db4de77` |
| 1866 | `plans/work-p5-c2-l1-35-sf-s26.md` → `plans/archive/work-p5-c2-l1-35-sf-s26.md` | `work` | yes | — | 127 | `aaaedbd4f9fcee872dff93bb2e96cebf84e545ae1b39204f6ea2f7ea6880eac8` |
| 1867 | `plans/work-p5-c2-l1-35-sg-s26.md` → `plans/archive/work-p5-c2-l1-35-sg-s26.md` | `work` | yes | — | 53 | `17773e3e11768e33c471ab65aab5026b873153dcfc814a20f6b72db3b3744bcf` |
| 1868 | `plans/work-p5-c2-l1-35-si-s26.md` → `plans/archive/work-p5-c2-l1-35-si-s26.md` | `work` | yes | — | 127 | `293c1fef13e2685505b76481cf4a4e6a0369a3bdcc131763dae4337cebfe979d` |
| 1869 | `plans/work-p5-c2-l1-35-sj-s26.md` → `plans/archive/work-p5-c2-l1-35-sj-s26.md` | `work` | yes | — | 127 | `929d2b594bdb1f90e94c3c77f5067366db7293aa3a9917ab23395a511f64bf06` |
| 1870 | `plans/work-p5-c2-l1-35-sk-s26.md` → `plans/archive/work-p5-c2-l1-35-sk-s26.md` | `work` | yes | — | 53 | `530ac60299d9ccb7428d24950de285495314f8fe414abe57d5ad2bd34ce4fba6` |
| 1871 | `plans/work-p5-c2-l1-35-sl-s26.md` → `plans/archive/work-p5-c2-l1-35-sl-s26.md` | `work` | yes | — | 53 | `475ec5c46c6e7d916d1d4550a9469faeaee8e69ecfc73f5de03b5391fb62b0f6` |
| 1872 | `plans/work-p5-c2-l1-35-sm-s26.md` → `plans/archive/work-p5-c2-l1-35-sm-s26.md` | `work` | yes | — | 66 | `12a98e0382c3afb3791a640d4447f784f751ad0bf88ccae7b9c534ab06343285` |
| 1873 | `plans/work-p5-c2-l1-35-sn-s26.md` → `plans/archive/work-p5-c2-l1-35-sn-s26.md` | `work` | yes | — | 59 | `9de3ef70b3a63578d7d6ee0ac2a7215d7c5bc48f7e16fc24fa670cd99fd818c8` |
| 1874 | `plans/work-p5-c2-l1-35-so-s26.md` → `plans/archive/work-p5-c2-l1-35-so-s26.md` | `work` | yes | — | 53 | `f31aca89c5c6f4987e1c08b646703ad102daafd01dde9785ca22cf7faa940dfa` |
| 1875 | `plans/work-p5-c2-l1-35-sp-s26.md` → `plans/archive/work-p5-c2-l1-35-sp-s26.md` | `work` | yes | — | 53 | `f1bb3970c383f0ef52b6e3a9a79944a296964a8f8d181f42f3bee3afd21758cb` |
| 1876 | `plans/work-p5-c2-l1-35-ss-s26.md` → `plans/archive/work-p5-c2-l1-35-ss-s26.md` | `work` | yes | — | 66 | `aa76235e64b31d7ac47803fa647c9184e1f93af0086e03c645bf57828c485b05` |
| 1877 | `plans/work-p5-c2-l1-35-sv-s26.md` → `plans/archive/work-p5-c2-l1-35-sv-s26.md` | `work` | yes | — | 48 | `8658245eed5d24a8011b97655b75816708a03f8d917536ec72c4fc1cb74a9896` |
| 1878 | `plans/work-p5-c2-l1-35-td-s26.md` → `plans/archive/work-p5-c2-l1-35-td-s26.md` | `work` | yes | — | 216 | `af05485aac122af10b48e443448dabd8039844d902201379d366edad5b3fa9f2` |
| 1879 | `plans/work-p5-c2-l101-129-bv-s26.md` → `plans/archive/work-p5-c2-l101-129-bv-s26.md` | `work` | yes | — | 229 | `5e5e69d6f313b3a4ace2fff9f746ca4c5c1561ae975bdbdf92155330781930ac` |
| 1880 | `plans/work-p5-c2-l101-129-by-s26.md` → `plans/archive/work-p5-c2-l101-129-by-s26.md` | `work` | yes | — | 151 | `ccde6d35a040bae6736d17ff68fc597af63953397bef9b45dd1c05697564fb47` |
| 1881 | `plans/work-p5-c2-l101-129-cd-s26.md` → `plans/archive/work-p5-c2-l101-129-cd-s26.md` | `work` | yes | — | 42 | `c6985ec30eeae117e412f77f99c2f248c951b7c1d3107d6cf7d2ae6b734bf363` |
| 1882 | `plans/work-p5-c2-l101-148-bj-fix-s26.md` → `plans/archive/work-p5-c2-l101-148-bj-fix-s26.md` | `work` | yes | — | 137 | `9417116adf370ce409cbd73a20e32698784982e6cab9a1337d44a59d4c70ba6b` |
| 1883 | `plans/work-p5-c2-l101-148-bj-s26.md` → `plans/archive/work-p5-c2-l101-148-bj-s26.md` | `work` | yes | — | 134 | `3212941156a2483cbbaf44172ffc2f4c6e0e8970f26d3504a620403f4d2f4622` |
| 1884 | `plans/work-p5-c2-l111-148-db-s26.md` → `plans/archive/work-p5-c2-l111-148-db-s26.md` | `work` | yes | — | 68 | `0e278689d6d26910aeb069a10cb5a8463f81d156d458d57461329bda2fbd3c26` |
| 1885 | `plans/work-p5-c2-l111-148-dk-s26.md` → `plans/archive/work-p5-c2-l111-148-dk-s26.md` | `work` | yes | — | 51 | `bf9eaa78c100d56c71492a01ee0b8a534705dc798c52d70cec36cc102d1884cb` |
| 1886 | `plans/work-p5-c2-l111-148-ei-s26.md` → `plans/archive/work-p5-c2-l111-148-ei-s26.md` | `work` | yes | — | 51 | `4df168030c49d258962f9ab38d36f7b7d9eb617bf69846e8cce0151a6df832cc` |
| 1887 | `plans/work-p5-c2-l111-148-ex-s26.md` → `plans/archive/work-p5-c2-l111-148-ex-s26.md` | `work` | yes | — | 51 | `eb4c8e27e83d15a94eddb28a9aa1cc0be832f4485c48887b36dd33b58cdd581a` |
| 1888 | `plans/work-p5-c2-l111-148-hs-s26.md` → `plans/archive/work-p5-c2-l111-148-hs-s26.md` | `work` | yes | — | 51 | `b1294b6a0f33c5fda9d44134aa27c48cd4aad7ee08f02d12f74b55de55651c6c` |
| 1889 | `plans/work-p5-c2-l111-148-ip-s26.md` → `plans/archive/work-p5-c2-l111-148-ip-s26.md` | `work` | yes | — | 51 | `cb960a000b575f7f3cdef2bd4274533c2c6496e9d771a248b0d93e0e3b571af7` |
| 1890 | `plans/work-p5-c2-l111-148-is-s26.md` → `plans/archive/work-p5-c2-l111-148-is-s26.md` | `work` | yes | — | 51 | `ce75c7c9151d84f7e3dcad12e1f77a8e552c1ca602f51c608453655858db774a` |
| 1891 | `plans/work-p5-c2-l111-148-iy-s26.md` → `plans/archive/work-p5-c2-l111-148-iy-s26.md` | `work` | yes | — | 224 | `abe803828f8deab02fcd05b00649044af27a7290cb72d242bed5211a5fcdcafb` |
| 1892 | `plans/work-p5-c2-l111-148-ji-s26.md` → `plans/archive/work-p5-c2-l111-148-ji-s26.md` | `work` | yes | — | 228 | `bb786c3e60ddde5fe622bd6c2e713f7981d0681ca8d5b18394daa3d1700a3bc5` |
| 1893 | `plans/work-p5-c2-l111-148-jm-s26.md` → `plans/archive/work-p5-c2-l111-148-jm-s26.md` | `work` | yes | — | 233 | `1815a70284982660b62bbf65d34d9ae9850a5387a13a83668bddd644c6acf8ab` |
| 1894 | `plans/work-p5-c2-l111-148-js-s26.md` → `plans/archive/work-p5-c2-l111-148-js-s26.md` | `work` | yes | — | 51 | `91c537ab57416ec825594862423b3150d0b62caad9c4b91859ad4fd7d3c16d43` |
| 1895 | `plans/work-p5-c2-l111-148-jw-s26.md` → `plans/archive/work-p5-c2-l111-148-jw-s26.md` | `work` | yes | — | 51 | `c37b61873b76d70ceb85bae730bc239391b3fd21ed3afe0d0397ec7ae35a2c2c` |
| 1896 | `plans/work-p5-c2-l111-148-ke-s26.md` → `plans/archive/work-p5-c2-l111-148-ke-s26.md` | `work` | yes | — | 68 | `045c17110d77dc282bd05484a9060a7a50fc93e3aee59172d98bf4a712ddeac2` |
| 1897 | `plans/work-p5-c2-l111-148-lg-s26.md` → `plans/archive/work-p5-c2-l111-148-lg-s26.md` | `work` | yes | — | 51 | `14fda4841d84f257322a9963655ecf4284623e243a45afe417f7c45cc5d52dd2` |
| 1898 | `plans/work-p5-c2-l111-148-pd-s26.md` → `plans/archive/work-p5-c2-l111-148-pd-s26.md` | `work` | yes | — | 133 | `ab9afa0efa148def15160143ab04a0f1ba0b753dbf816ff40c371a9a26897f7e` |
| 1899 | `plans/work-p5-c2-l111-148-pz-s26.md` → `plans/archive/work-p5-c2-l111-148-pz-s26.md` | `work` | yes | — | 51 | `9ff62d8edfeaa6630e9ca369944b80552cab43c6ecf775a38cd0dbe71745915b` |
| 1900 | `plans/work-p5-c2-l111-148-qv-s26.md` → `plans/archive/work-p5-c2-l111-148-qv-s26.md` | `work` | yes | — | 51 | `8bee430ce2131cfb29a1fc62e300b6686d634a90bb2b3162096b442aae01da1d` |
| 1901 | `plans/work-p5-c2-l111-148-ra-s26.md` → `plans/archive/work-p5-c2-l111-148-ra-s26.md` | `work` | yes | — | 207 | `2e597b709dca76e9305dc51bd94a45798d6b3277660ef47563c0b7990b77c4bf` |
| 1902 | `plans/work-p5-c2-l111-148-rl-s26.md` → `plans/archive/work-p5-c2-l111-148-rl-s26.md` | `work` | yes | — | 51 | `0d411f2b2becb0250ea748805487c6a9b5e02979fd39b807f13a03541dd2b0e4` |
| 1903 | `plans/work-p5-c2-l111-148-rn-s26.md` → `plans/archive/work-p5-c2-l111-148-rn-s26.md` | `work` | yes | — | 51 | `4fad3fdf5040903ffccfa2181a3f18f5d1500891cee390e8558e19554f67f438` |
| 1904 | `plans/work-p5-c2-l111-148-rr-s26.md` → `plans/archive/work-p5-c2-l111-148-rr-s26.md` | `work` | yes | — | 69 | `b5d4bce03d906d258eebced692bde5b425d1977dea673feabda7474c41c60b19` |
| 1905 | `plans/work-p5-c2-l111-148-rt-s26.md` → `plans/archive/work-p5-c2-l111-148-rt-s26.md` | `work` | yes | — | 56 | `b22389dbcac6f31e9378f6424419fa0e328ec28974dcdab7eaa6db24bd0a19bf` |
| 1906 | `plans/work-p5-c2-l111-148-sa-s26.md` → `plans/archive/work-p5-c2-l111-148-sa-s26.md` | `work` | yes | — | 51 | `66ff4ac36eb11d177ce8165ae9339048316bbfca80b261e068681f2d2f1eee8f` |
| 1907 | `plans/work-p5-c2-l111-148-sb-s26.md` → `plans/archive/work-p5-c2-l111-148-sb-s26.md` | `work` | yes | — | 51 | `7e75e6acd629735a58923e755677c7f4145bb84338b1635d9e04cf728d9432c6` |
| 1908 | `plans/work-p5-c2-l111-148-sc-s26.md` → `plans/archive/work-p5-c2-l111-148-sc-s26.md` | `work` | yes | — | 69 | `ce4774ee627df42f0f7a13694c068c7cb9aae4213bd3450d333e387c3a71fd83` |
| 1909 | `plans/work-p5-c2-l111-148-sd-s26.md` → `plans/archive/work-p5-c2-l111-148-sd-s26.md` | `work` | yes | — | 51 | `c0af77a1556ccb880cc6c8983827ce7917de65055716542ab59e5e5ff248e417` |
| 1910 | `plans/work-p5-c2-l111-148-se-s26.md` → `plans/archive/work-p5-c2-l111-148-se-s26.md` | `work` | yes | — | 51 | `92e7c827747204fc6ff006f492afc1f69dad609f176270fc4d9c6ea5de277730` |
| 1911 | `plans/work-p5-c2-l111-148-sh-s26.md` → `plans/archive/work-p5-c2-l111-148-sh-s26.md` | `work` | yes | — | 129 | `695c6b88397402b426e1a96dcc263969c8bd533dbba139151cd12ba48d24d197` |
| 1912 | `plans/work-p5-c2-l111-148-si-s26.md` → `plans/archive/work-p5-c2-l111-148-si-s26.md` | `work` | yes | — | 129 | `a240ecd88dbda63448126658403fe31cf3305659c066de7db7a18df89309517c` |
| 1913 | `plans/work-p5-c2-l111-148-sj-s26.md` → `plans/archive/work-p5-c2-l111-148-sj-s26.md` | `work` | yes | — | 62 | `cbb8eb69e1bd596e72c3295cd78f17e38ce5d991d592c191f2f4a270d627aa68` |
| 1914 | `plans/work-p5-c2-l111-148-sk-s26.md` → `plans/archive/work-p5-c2-l111-148-sk-s26.md` | `work` | yes | — | 51 | `2c19146b900baebf1c00a672a805e5f83007fe408f68fd9069ab990fd7b273a6` |
| 1915 | `plans/work-p5-c2-l111-148-sl-s26.md` → `plans/archive/work-p5-c2-l111-148-sl-s26.md` | `work` | yes | — | 129 | `f932fb574adaf50a7c40bd51a17a60cd3eed783c1353c3f816be36336cca2bfa` |
| 1916 | `plans/work-p5-c2-l111-148-sm-s26.md` → `plans/archive/work-p5-c2-l111-148-sm-s26.md` | `work` | yes | — | 56 | `7cb01b673a58a932274af9de2302c6c5afa29585941243e621b9dd1542613182` |
| 1917 | `plans/work-p5-c2-l111-148-sp-s26.md` → `plans/archive/work-p5-c2-l111-148-sp-s26.md` | `work` | yes | — | 129 | `1f5547d70760f301fdf996ff560d71ee6ec2c3c5783da77c89b0e18e3216e9be` |
| 1918 | `plans/work-p5-c2-l111-148-sv-s26.md` → `plans/archive/work-p5-c2-l111-148-sv-s26.md` | `work` | yes | — | 62 | `9219024e15dc689b2423166859a0446185086bebbe83dfa2579040eff7395edd` |
| 1919 | `plans/work-p5-c2-l111-148-ta-s26.md` → `plans/archive/work-p5-c2-l111-148-ta-s26.md` | `work` | yes | — | 62 | `d681220d183c0b5b4e543b6994e8184182da7530e57da78a358fbbf066d56831` |
| 1920 | `plans/work-p5-c2-l21-60-bl-s26.md` → `plans/archive/work-p5-c2-l21-60-bl-s26.md` | `work` | yes | — | 53 | `29b9bf6a974e5ccc51a1864f4781943a7fd364b19e5f5d9210d6cec132eb0eb2` |
| 1921 | `plans/work-p5-c2-l21-60-cb-s26.md` → `plans/archive/work-p5-c2-l21-60-cb-s26.md` | `work` | yes | — | 70 | `11ce99a68662b378252d155c45a83aea4a4be2ebbc14e38d62e65041881bc4c4` |
| 1922 | `plans/work-p5-c2-l21-60-cd-s26.md` → `plans/archive/work-p5-c2-l21-60-cd-s26.md` | `work` | yes | — | 53 | `b0d8a81b09a76314b213690b623f9e149fe9b31c229e20598fc8ba62e5748c75` |
| 1923 | `plans/work-p5-c2-l21-60-cf-s26.md` → `plans/archive/work-p5-c2-l21-60-cf-s26.md` | `work` | yes | — | 175 | `486b67e2aa54d85edfaeee5762df3a17048b842c18f5eaa71f4da8a4d409e7a0` |
| 1924 | `plans/work-p5-c2-l21-60-ci-s26.md` → `plans/archive/work-p5-c2-l21-60-ci-s26.md` | `work` | yes | — | 70 | `efaeda38912dad6e42fb22b75c79046619dab98b8eb61451c73a213b5112ac23` |
| 1925 | `plans/work-p5-c2-l36-70-cm-s26.md` → `plans/archive/work-p5-c2-l36-70-cm-s26.md` | `work` | yes | — | 177 | `efef817743a1b67abbdbd2b896286539f80e2d052c313d221a4fbd1628176f2f` |
| 1926 | `plans/work-p5-c2-l36-70-cw-s26.md` → `plans/archive/work-p5-c2-l36-70-cw-s26.md` | `work` | yes | — | 65 | `0152a9f495f32718c1d50b9f6b9dec2048770719fb57081d75ba18777cc70799` |
| 1927 | `plans/work-p5-c2-l36-70-cz-s26.md` → `plans/archive/work-p5-c2-l36-70-cz-s26.md` | `work` | yes | — | 65 | `6dc431cde7134239a561d70647051682b41d6b54dc362038ae874e5416f00caf` |
| 1928 | `plans/work-p5-c2-l36-70-dh-s26.md` → `plans/archive/work-p5-c2-l36-70-dh-s26.md` | `work` | yes | — | 129 | `0a5b5909a529d8bcba5e62a3293510ea6c584b78cd2d7e697be52400852f7a6e` |
| 1929 | `plans/work-p5-c2-l36-70-dp-s26.md` → `plans/archive/work-p5-c2-l36-70-dp-s26.md` | `work` | yes | — | 65 | `010b404290bda9e5646efc734f48e05ae6f896fae5dba5ed73feefada7e6e09c` |
| 1930 | `plans/work-p5-c2-l36-70-ds-s26.md` → `plans/archive/work-p5-c2-l36-70-ds-s26.md` | `work` | yes | — | 65 | `15698f27079b7ced17f0928faf44be88da7cfa06afd24c9e91f964bbbd8d3784` |
| 1931 | `plans/work-p5-c2-l36-70-dt-s26.md` → `plans/archive/work-p5-c2-l36-70-dt-s26.md` | `work` | yes | — | 48 | `78213aa499d380fff379c37e6f3db9d50729d2848ca6f07a4f1a3a6e9e88d93f` |
| 1932 | `plans/work-p5-c2-l36-70-fh-s26.md` → `plans/archive/work-p5-c2-l36-70-fh-s26.md` | `work` | yes | — | 65 | `db5c847cf28b13aaa94f09c6c9bb26907bf02bf4cb43040084de60a1b71923ae` |
| 1933 | `plans/work-p5-c2-l36-70-hg-s26.md` → `plans/archive/work-p5-c2-l36-70-hg-s26.md` | `work` | yes | — | 65 | `0e9b32ba76d0625b4e286fa3793b7b5b93931a545fd0d8ee5841e9eeca1f57f3` |
| 1934 | `plans/work-p5-c2-l36-70-if-s26.md` → `plans/archive/work-p5-c2-l36-70-if-s26.md` | `work` | yes | — | 124 | `b422dd6e2e769f1b0f18e8bd59896df567ae6083a8717efc6c14497d17e4aa74` |
| 1935 | `plans/work-p5-c2-l36-70-in-s26.md` → `plans/archive/work-p5-c2-l36-70-in-s26.md` | `work` | yes | — | 250 | `7fa05546a335d543f214adb988596d2e62ae26a01a94090e40799fb19da2d2af` |
| 1936 | `plans/work-p5-c2-l36-70-iq-s26.md` → `plans/archive/work-p5-c2-l36-70-iq-s26.md` | `work` | yes | — | 48 | `9b9cbabefe94c181a44fb5fae9cc692e3ef3a52abe6706f74693294e3607e592` |
| 1937 | `plans/work-p5-c2-l36-70-ix-s26.md` → `plans/archive/work-p5-c2-l36-70-ix-s26.md` | `work` | yes | — | 124 | `bcc6fa0360adea9c70a8b1405ec8e7de8e5f4b49e5374447bf91286b3582c9b6` |
| 1938 | `plans/work-p5-c2-l36-70-iz-s26.md` → `plans/archive/work-p5-c2-l36-70-iz-s26.md` | `work` | yes | — | 65 | `1bc8c9fadb701c3ac96ede123190a183b5df6e0c6f2e15ee2da6a7d34360f955` |
| 1939 | `plans/work-p5-c2-l36-70-jn-s26.md` → `plans/archive/work-p5-c2-l36-70-jn-s26.md` | `work` | yes | — | 65 | `997516ae37c2629366453dfeaf9fb4192b789b8a522935fc34ca3d29ad9f67d5` |
| 1940 | `plans/work-p5-c2-l36-70-kb-s26.md` → `plans/archive/work-p5-c2-l36-70-kb-s26.md` | `work` | yes | — | 270 | `b95b908e93bb94bcc3ad6e60aec82b83e5ff6e29bc64bf4e5ab2b0ac103062a5` |
| 1941 | `plans/work-p5-c2-l36-70-kc-s26.md` → `plans/archive/work-p5-c2-l36-70-kc-s26.md` | `work` | yes | — | 65 | `b34447dfe624d5513f56af34d7add4e4ed8d7f8af935d986ebfd17d4df78a8e9` |
| 1942 | `plans/work-p5-c2-l36-70-lj-s26.md` → `plans/archive/work-p5-c2-l36-70-lj-s26.md` | `work` | yes | — | 274 | `7e52557fa308d2fca8dff00dad7f9fed7927f533cbcfa851b3ff9eeffc33431c` |
| 1943 | `plans/work-p5-c2-l61-100-bd-s26.md` → `plans/archive/work-p5-c2-l61-100-bd-s26.md` | `work` | yes | — | 70 | `9f80d768cab9bdb838ee9479537cb1b1f328f3dfc8ae44a48d64b3969ccb4c33` |
| 1944 | `plans/work-p5-c2-l61-100-cc-s26.md` → `plans/archive/work-p5-c2-l61-100-cc-s26.md` | `work` | yes | — | 53 | `9652bc19181fb000626863b9b2a02551ddacde76ed5c529303f11429132c3a17` |
| 1945 | `plans/work-p5-c2-l71-110-cm-s26.md` → `plans/archive/work-p5-c2-l71-110-cm-s26.md` | `work` | yes | — | 53 | `89f861cf503a3a6a788c5c3ba25af38f78346396b296100dea160917ceb4e309` |
| 1946 | `plans/work-p5-c2-l71-110-cw-s26.md` → `plans/archive/work-p5-c2-l71-110-cw-s26.md` | `work` | yes | — | 70 | `9d6a515794f4940c2bf9d29ae22712bddc351664ddaa9d918aca9f0b5264dc51` |
| 1947 | `plans/work-p5-c2-l71-110-dh-s26.md` → `plans/archive/work-p5-c2-l71-110-dh-s26.md` | `work` | yes | — | 70 | `5c7a609fb76a64c694df9d5bc590d9fabf4ea66c4f2762b2781bd5d4c6001215` |
| 1948 | `plans/work-p5-c2-l71-110-dk-s26.md` → `plans/archive/work-p5-c2-l71-110-dk-s26.md` | `work` | yes | — | 275 | `a387f0e8dde7b5486ee42e0bb35b398b4360429aceda5f71b778e6b9f56a3aec` |
| 1949 | `plans/work-p5-c2-l71-110-dt-s26.md` → `plans/archive/work-p5-c2-l71-110-dt-s26.md` | `work` | yes | — | 70 | `d79c2440cb3fc404449ce464ed3c2ba7b594ebb5c8bfe4b58324b1557639d1b8` |
| 1950 | `plans/work-p5-c2-l71-110-eg-s26.md` → `plans/archive/work-p5-c2-l71-110-eg-s26.md` | `work` | yes | — | 165 | `e4f159f08a9bbd6044252a07fd7e443935f3a76c789dd2349d43a9747556838c` |
| 1951 | `plans/work-p5-c2-l71-110-fh-s26.md` → `plans/archive/work-p5-c2-l71-110-fh-s26.md` | `work` | yes | — | 243 | `151194ae3de5ebe92a3523baff5e10977e87be6ce49777ed1dd73d177b1b2d95` |
| 1952 | `plans/work-p5-c2-l71-110-ge-s26.md` → `plans/archive/work-p5-c2-l71-110-ge-s26.md` | `work` | yes | — | 53 | `8d03dea1aca83447d0624c369732e05d3de1a5a203f90b7326dc8085ed4958d9` |
| 1953 | `plans/work-p5-c2-l71-110-hs-s26.md` → `plans/archive/work-p5-c2-l71-110-hs-s26.md` | `work` | yes | — | 133 | `348bab274ac8cb280fe8c05d0eb55ff7036a3665ffc4fd7dc875a8efd211c353` |
| 1954 | `plans/work-p5-c2-l71-110-in-s26.md` → `plans/archive/work-p5-c2-l71-110-in-s26.md` | `work` | yes | — | 133 | `b9dbdb9e9e997d79b33bf2e421053f92d0daf1391a309f5344e78462fc6b51ca` |
| 1955 | `plans/work-p5-c2-l71-110-ir-s26.md` → `plans/archive/work-p5-c2-l71-110-ir-s26.md` | `work` | yes | — | 70 | `6de1f5adaf3d2d253978d88635d60227a32ac6581ae2debdaad695eed5c11800` |
| 1956 | `plans/work-p5-c2-l71-110-is-s26.md` → `plans/archive/work-p5-c2-l71-110-is-s26.md` | `work` | yes | — | 291 | `07f60c84e589e365539bdaf5128942105e710828c1883893136b9adaae627a6e` |
| 1957 | `plans/work-p5-c2-l71-110-ix-s26.md` → `plans/archive/work-p5-c2-l71-110-ix-s26.md` | `work` | yes | — | 70 | `960d1f8ceb06b8751b8feb7a8e164cc0fda38c859ff5817f909dfbe8a639d0ef` |
| 1958 | `plans/work-p5-c2-l71-110-jb-s26.md` → `plans/archive/work-p5-c2-l71-110-jb-s26.md` | `work` | yes | — | 70 | `a539637c4591dc643432c71b6ae6c9d435ed82c131589a46ede3c5aba3e1e129` |
| 1959 | `plans/work-p5-c2-l71-110-jl-s26.md` → `plans/archive/work-p5-c2-l71-110-jl-s26.md` | `work` | yes | — | 121 | `2e10457a78e2b563f8a66699cf00fb55f79b274dfba94d36d0d57956885736e5` |
| 1960 | `plans/work-p5-c2-l71-110-js-s26.md` → `plans/archive/work-p5-c2-l71-110-js-s26.md` | `work` | yes | — | 297 | `a89d4c7836fc2001bc893672fcda03b2058c6b0a1e29d5dc4079a4cb5f47b229` |
| 1961 | `plans/work-p5-c2-l71-110-jx-s26.md` → `plans/archive/work-p5-c2-l71-110-jx-s26.md` | `work` | yes | — | 299 | `845e2b2dbe9b0cc1e88426544dbe038060e2c12e57f0becc5fd18fc29f281795` |
| 1962 | `plans/work-p5-c2-l71-110-lm-s26.md` → `plans/archive/work-p5-c2-l71-110-lm-s26.md` | `work` | yes | — | 53 | `7e2c0224f4f590464c2359f4d9d07f5e5d69100f5a63aa95316ff7e5cde337d3` |
| 1963 | `plans/work-p5-c2-l71-110-lu-s26.md` → `plans/archive/work-p5-c2-l71-110-lu-s26.md` | `work` | yes | — | 121 | `e557e1a53d641f0f23b5b6ffe35afd0db280dc75f2b9ad4132ee012667151dd4` |
| 1964 | `plans/work-p5-c2-l71-110-lx-s26.md` → `plans/archive/work-p5-c2-l71-110-lx-s26.md` | `work` | yes | — | 135 | `0a2d5636261b6481a925737ad68ef53ff5eff1d4b5ea29377176cb43450dc104` |
| 1965 | `plans/work-p5-c2-l71-110-mb-s26.md` → `plans/archive/work-p5-c2-l71-110-mb-s26.md` | `work` | yes | — | 135 | `5bb77619385e966a6fd98bad32ac58a598c265ba77a74e9f7d227dae942c1762` |
| 1966 | `plans/work-p5-c2-l71-110-me-s26.md` → `plans/archive/work-p5-c2-l71-110-me-s26.md` | `work` | yes | — | 53 | `033696b2a8a401b17b742a3b41477ce507f8455be4fc30180b6983ed5e975b23` |
| 1967 | `plans/work-p5-c2-l71-110-pd-s26.md` → `plans/archive/work-p5-c2-l71-110-pd-s26.md` | `work` | yes | — | 53 | `ab223e5f5798aa0bb1ed800bba77a7ba85044a2845295b52190b91c1ab756dc3` |
| 1968 | `plans/work-p5-c2-l71-110-qf-s26.md` → `plans/archive/work-p5-c2-l71-110-qf-s26.md` | `work` | yes | — | 70 | `626dc82bf3bfd55a9904beab0ab15758ea20aeb5d15ea5b64841f69cf636d9ad` |
| 1969 | `plans/work-p5-c2-l71-110-rg-s26.md` → `plans/archive/work-p5-c2-l71-110-rg-s26.md` | `work` | yes | — | 121 | `f151b66e31b948666dcd54ea64fc60ba0e1db43c2de0dbdb8c26daf09e56b8bd` |
| 1970 | `plans/work-p5-c2-l71-110-rn-s26.md` → `plans/archive/work-p5-c2-l71-110-rn-s26.md` | `work` | yes | — | 53 | `5466a78c17cbc6bac8ad82792be63d9108bfe853c373bfcda8f60d3f23b6518a` |
| 1971 | `plans/work-p5-c2-l71-110-rp-s26.md` → `plans/archive/work-p5-c2-l71-110-rp-s26.md` | `work` | yes | — | 58 | `12f8545502604b1de98fe8afa31e247644bbf70468bf9ec2b5cd003cbc6d3e7c` |
| 1972 | `plans/work-p5-c2-l71-110-rr-s26.md` → `plans/archive/work-p5-c2-l71-110-rr-s26.md` | `work` | yes | — | 131 | `6860c6facdc5228c88be5022d5dc5b3d073b2539675f3fdb0dcd6e8a1d160a33` |
| 1973 | `plans/work-p5-c2-l71-110-rt-s26.md` → `plans/archive/work-p5-c2-l71-110-rt-s26.md` | `work` | yes | — | 64 | `4820e8de99dac1357b8382f90d6af2ab4fed3f0f5e5e99de9b1269396daa0cad` |
| 1974 | `plans/work-p5-c2-l71-110-ry-s26.md` → `plans/archive/work-p5-c2-l71-110-ry-s26.md` | `work` | yes | — | 53 | `d49219e05fbf62df0d4f350524f59229f176023f662aab6bdfc37b9807d110f9` |
| 1975 | `plans/work-p5-c2-l71-110-sa-s26.md` → `plans/archive/work-p5-c2-l71-110-sa-s26.md` | `work` | yes | — | 131 | `a32e306022f2883c7c15c0345de09f95faae127645e01869b17ff2374bdf43c3` |
| 1976 | `plans/work-p5-c2-l71-110-sb-s26.md` → `plans/archive/work-p5-c2-l71-110-sb-s26.md` | `work` | yes | — | 131 | `84a89060505c479f0a734a262c832553c3b32b0c44c94f285907b8ba7bff5e99` |
| 1977 | `plans/work-p5-c2-l71-110-sc-s26.md` → `plans/archive/work-p5-c2-l71-110-sc-s26.md` | `work` | yes | — | 131 | `ce204ffc058368bb96fe9305b6f0bc190419b9cf8ddd4f8399d2e12620dc99d4` |
| 1978 | `plans/work-p5-c2-l71-110-sd-s26.md` → `plans/archive/work-p5-c2-l71-110-sd-s26.md` | `work` | yes | — | 131 | `e20a2f8b710a06e5975553d645effbcba3c09c6ad98a37d08bd7eceb53305452` |
| 1979 | `plans/work-p5-c2-l71-110-se-s26.md` → `plans/archive/work-p5-c2-l71-110-se-s26.md` | `work` | yes | — | 53 | `ce53d790b2f129cb63f057343e557a650b64586b8f9efa58a83be3554bcb950d` |
| 1980 | `plans/work-p5-c2-l71-110-sf-s26.md` → `plans/archive/work-p5-c2-l71-110-sf-s26.md` | `work` | yes | — | 121 | `325bbd7a7eed9f45681b3eca837db49aafe3dd438635de6e832608dcfc23f101` |
| 1981 | `plans/work-p5-c2-l71-110-sh-s26.md` → `plans/archive/work-p5-c2-l71-110-sh-s26.md` | `work` | yes | — | 53 | `638e51d02a1a12c261af8f0ab2a8c21c0a302cd685cd3ea79bb8fa25c70cdb11` |
| 1982 | `plans/work-p5-c2-l71-110-si-s26.md` → `plans/archive/work-p5-c2-l71-110-si-s26.md` | `work` | yes | — | 53 | `8ebbcf3a54ed18131bd33ed5ed969aff93135752ab3a3a3885305fcea17ca36e` |
| 1983 | `plans/work-p5-c2-l71-110-sj-s26.md` → `plans/archive/work-p5-c2-l71-110-sj-s26.md` | `work` | yes | — | 121 | `90d4d3aedf258f6d6e08aaaa397ca44decd6efaf408c21cc45ddcbcb151c3a0d` |
| 1984 | `plans/work-p5-c2-l71-110-sl-s26.md` → `plans/archive/work-p5-c2-l71-110-sl-s26.md` | `work` | yes | — | 213 | `bdfac031f2bc81e63b091d60e2d364986766cd8893b0d62a899a5c0953390394` |
| 1985 | `plans/work-p5-c2-l71-110-sm-s26.md` → `plans/archive/work-p5-c2-l71-110-sm-s26.md` | `work` | yes | — | 64 | `87b799188d3f4c45ac8e8bff71612d5050c0f12071514fb71c4798cd0990cf60` |
| 1986 | `plans/work-p5-c2-l71-110-sn-s26.md` → `plans/archive/work-p5-c2-l71-110-sn-s26.md` | `work` | yes | — | 58 | `a10f602f9b4de118c24edb94021d1946cf74fb6f93145174d9749b9bd0a356a7` |
| 1987 | `plans/work-p5-c2-l71-110-so-s26.md` → `plans/archive/work-p5-c2-l71-110-so-s26.md` | `work` | yes | — | 64 | `d999c7b9624585084349c49dcf86ee99bb429ae955a02177ad6b6536e4b0a408` |
| 1988 | `plans/work-p5-c2-l71-110-sp-s26.md` → `plans/archive/work-p5-c2-l71-110-sp-s26.md` | `work` | yes | — | 214 | `deec5f02eb868eff892018b11fae94843a16c601b3476ba25c710bbe25410811` |
| 1989 | `plans/work-p5-c2-l71-110-sq-s26.md` → `plans/archive/work-p5-c2-l71-110-sq-s26.md` | `work` | yes | — | 215 | `42e083c79da29be2cd360aad10076a835c44388dbdae7469db254068ed0ce5cc` |
| 1990 | `plans/work-p5-c2-l71-110-su-s26.md` → `plans/archive/work-p5-c2-l71-110-su-s26.md` | `work` | yes | — | 58 | `1cbbb421505170ae8862761ecf5b065915c6884c11f665f0b1e7b360faf147cf` |
| 1991 | `plans/work-p5-c2-l71-110-sv-s26.md` → `plans/archive/work-p5-c2-l71-110-sv-s26.md` | `work` | yes | — | 58 | `6369a4493bcbcdcea43bd37817dc53c2ef90c7c7360a497afc70c2b853ce5c4a` |
| 1992 | `plans/work-p5-c2-l71-110-ta-s26.md` → `plans/archive/work-p5-c2-l71-110-ta-s26.md` | `work` | yes | — | 53 | `d00d37e1734e0ca3373a950d50f651bc2d42f4c81b2427e69d74bc8a819de037` |
| 1993 | `plans/work-p5-c2-l71-110-td-s26.md` → `plans/archive/work-p5-c2-l71-110-td-s26.md` | `work` | yes | — | 131 | `fccccefa9442dd642755f5c030bc585aec5537ccf3f3d610123e0d035af6dd65` |
| 1994 | `plans/work-p5-c2-manifest-diff-ab-s26.md` → `plans/archive/work-p5-c2-manifest-diff-ab-s26.md` | `work` | yes | — | 33 | `f2dbf9e25a198a9d352140b4a04bb60ceca8dbcfe26d846a8a0699790d7876b2` |
| 1995 | `plans/work-p5-c2-parity-facts-s26.md` → `plans/archive/work-p5-c2-parity-facts-s26.md` | `work` | yes | — | 102 | `b3633934dc5b3bbb9dea1552284ad410168da5e77302f65ee746434e2f8451ec` |
| 1996 | `plans/work-p5-c2-parity-test-count-c-fix-s26.md` → `plans/archive/work-p5-c2-parity-test-count-c-fix-s26.md` | `work` | yes | — | 62 | `7d4bad88c37674dd0cf17b29e965d34b700c788e6bee09c13ae5689efc9e2285` |
| 1997 | `plans/work-p5-c2-review-status-check-s26.md` → `plans/archive/work-p5-c2-review-status-check-s26.md` | `work` | yes | — | 144 | `89537208dcc1cc28620044fc86358c3cd15ae52d8537957b6b9c33f38229dedb` |
| 1998 | `plans/work-p5-c2-review-status-fix-s26.md` → `plans/archive/work-p5-c2-review-status-fix-s26.md` | `work` | yes | — | 268 | `ba914f2008fddf5722c3b7652e1d6337dee006ce83ebfe5ad25249d8d0a0faf1` |
| 1999 | `plans/work-p5-c2-snapshot-diff-ab-s26.md` → `plans/archive/work-p5-c2-snapshot-diff-ab-s26.md` | `work` | yes | — | 26 | `e6ee3c0eb7213af01806e24392e130f17f48c1d405f2d7e3664e3c9e064512ee` |
| 2000 | `plans/work-p5-c2-tail-exact-au-fix-s26.md` → `plans/archive/work-p5-c2-tail-exact-au-fix-s26.md` | `work` | yes | — | 77 | `314ed39ee8fcbb695e8ccb18ad43f103ffc734429a12c2a61dce88157af42956` |
| 2001 | `plans/work-p5-c2-ubuntu-identity-w-s26.md` → `plans/archive/work-p5-c2-ubuntu-identity-w-s26.md` | `work` | yes | — | 29 | `e597f05b45f68dc7459deaccdd36892d537b973c9db6dc65d8510960ab17d3b9` |
| 2002 | `plans/work-p5-c2-unpinned-s26.md` → `plans/archive/work-p5-c2-unpinned-s26.md` | `work` | yes | — | 32 | `b5c90686b80e1cdf50174b3c418e561aeffb4d2edd00c359314e4e51cfc84a04` |
| 2003 | `plans/work-p5-c3-approval-status-check-fix-s26.md` → `plans/archive/work-p5-c3-approval-status-check-fix-s26.md` | `work` | yes | — | 77 | `fbcf2cd812c57a98f58123144117f0cab6569e44544e3a287f6de5a4488bf0e7` |
| 2004 | `plans/work-p5-c3-approval-status-s26.md` → `plans/archive/work-p5-c3-approval-status-s26.md` | `work` | yes | — | 204 | `3464df92c9d0d0b4365859048f9a6024a788d799950e7d8e6f7fddc9cff0c4f5` |
| 2005 | `plans/work-p5-c3-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c3-criteria-exact-aa-s26.md` | `work` | yes | — | 31 | `c54ef46cdfdd304f0d09e414971ee50dda85bec3f479f0898c3e5593840ac9d1` |
| 2006 | `plans/work-p5-c3-criteria-exact-ae-s26.md` → `plans/archive/work-p5-c3-criteria-exact-ae-s26.md` | `work` | yes | — | 59 | `fcbd9784bb666d97264e2fd231840b200a26c0dc480cc6056dd7fbdb417cb2c7` |
| 2007 | `plans/work-p5-c3-distinct-variants-v-s26.md` → `plans/archive/work-p5-c3-distinct-variants-v-s26.md` | `work` | yes | — | 35 | `20a09581c34de7bc8cbe20a450bd76442a986f34b839854b884aa5175b1809ed` |
| 2008 | `plans/work-p5-c3-evidence-command-lines-av-s26.md` → `plans/archive/work-p5-c3-evidence-command-lines-av-s26.md` | `work` | yes | — | 151 | `75f35b03aff269817fd5e772f4f8131e180ca7c09c3dd0800e6cbc6c10f7092d` |
| 2009 | `plans/work-p5-c3-evidence-copies-u-s26.md` → `plans/archive/work-p5-c3-evidence-copies-u-s26.md` | `work` | yes | — | 148 | `ef33fc228ce310894fe156ecbd9cba96de8ebe6bfd054a9566d10048a1f5aebe` |
| 2010 | `plans/work-p5-c3-evidence-facts-cr-s26.md` → `plans/archive/work-p5-c3-evidence-facts-cr-s26.md` | `work` | yes | — | 38 | `6ba8d8a8c338ea2a2b26db93b9d1833505722d191e4204445071d54c6e08114c` |
| 2011 | `plans/work-p5-c3-evidence-facts-dd-s26.md` → `plans/archive/work-p5-c3-evidence-facts-dd-s26.md` | `work` | yes | — | 34 | `bf8aea0f285e439ee7e532951d0b7b271bf0e5cd8e2ec88cc203dfb7746e8345` |
| 2012 | `plans/work-p5-c3-evidence-facts-dg-s26.md` → `plans/archive/work-p5-c3-evidence-facts-dg-s26.md` | `work` | yes | — | 35 | `1dae577efb3ca3588a46b6affb10d3724e3a8b071128425d3e033626b78f6e35` |
| 2013 | `plans/work-p5-c3-evidence-facts-fc-s26.md` → `plans/archive/work-p5-c3-evidence-facts-fc-s26.md` | `work` | yes | — | 35 | `bce72f145b1ae7eef0669cc163112cadb11677bcc6644e330f01b82728e701f6` |
| 2014 | `plans/work-p5-c3-evidence-facts-fx-s26.md` → `plans/archive/work-p5-c3-evidence-facts-fx-s26.md` | `work` | yes | — | 34 | `837665afd14533d9c73a47ed54e97d4a086c62753dd61a3ea441ec8473c4b566` |
| 2015 | `plans/work-p5-c3-evidence-facts-hu-s26.md` → `plans/archive/work-p5-c3-evidence-facts-hu-s26.md` | `work` | yes | — | 36 | `e7f2ffd82b068476631097d973b965bb7877733ecf8b1beebef5b961481e2733` |
| 2016 | `plans/work-p5-c3-evidence-facts-kg-s26.md` → `plans/archive/work-p5-c3-evidence-facts-kg-s26.md` | `work` | yes | — | 39 | `c8098a3852b77e8625b7094547db632be008adbe434fb5d93dbbd5bc5656f9cb` |
| 2017 | `plans/work-p5-c3-evidence-facts-li-s26.md` → `plans/archive/work-p5-c3-evidence-facts-li-s26.md` | `work` | yes | — | 39 | `b6eaed3deaa7d329091e942917146f6cd90b6903c574ea8a115371e5b9cdeb5e` |
| 2018 | `plans/work-p5-c3-evidence-facts-lo-s26.md` → `plans/archive/work-p5-c3-evidence-facts-lo-s26.md` | `work` | yes | — | 43 | `7de770eaa756884580eb571c282ad7b209634d7a3089b8d810b08f252b75f3e9` |
| 2019 | `plans/work-p5-c3-evidence-facts-lu-s26.md` → `plans/archive/work-p5-c3-evidence-facts-lu-s26.md` | `work` | yes | — | 39 | `453e037b5849d6e4b1606aa19c85a15bf0ff866f809884c24977ec6b0b2a634e` |
| 2020 | `plans/work-p5-c3-evidence-facts-mj-s26.md` → `plans/archive/work-p5-c3-evidence-facts-mj-s26.md` | `work` | yes | — | 43 | `a9b28e55de4229ca67936b5d4edd82ad9ae3d13abfda222a9db9348a4956e336` |
| 2021 | `plans/work-p5-c3-evidence-facts-mz-s26.md` → `plans/archive/work-p5-c3-evidence-facts-mz-s26.md` | `work` | yes | — | 42 | `97f424ca0dd8757dd70aa2dac8217ed97c77adb8cb02443ebdec802d5e9cdb12` |
| 2022 | `plans/work-p5-c3-evidence-facts-pb-s26.md` → `plans/archive/work-p5-c3-evidence-facts-pb-s26.md` | `work` | yes | — | 43 | `a2a12fd62307132abc70e78f48acb0887e294405a33bc6813e674a0ac110e502` |
| 2023 | `plans/work-p5-c3-evidence-facts-qv-s26.md` → `plans/archive/work-p5-c3-evidence-facts-qv-s26.md` | `work` | yes | — | 24 | `90304b3e62d1535467c7885ce92e658cb07c2a013a7af87fae4f490ecc94902d` |
| 2024 | `plans/work-p5-c3-evidence-facts-qy-s26.md` → `plans/archive/work-p5-c3-evidence-facts-qy-s26.md` | `work` | yes | — | 26 | `5c342b5ba0fa3abf7ff48b26fa426c8b7247002dd8ef207adfb3bcf1857021e0` |
| 2025 | `plans/work-p5-c3-evidence-facts-ra-s26.md` → `plans/archive/work-p5-c3-evidence-facts-ra-s26.md` | `work` | yes | — | 26 | `de3e3e82f696b3f756f7df38116e2d3c23e7bc9ed1ab1e1ee0b5173603757629` |
| 2026 | `plans/work-p5-c3-evidence-facts-re-s26.md` → `plans/archive/work-p5-c3-evidence-facts-re-s26.md` | `work` | yes | — | 106 | `40d44e383a0945a472deb0bd9819aef991b5c465490174c22e490f0a7fe24a7f` |
| 2027 | `plans/work-p5-c3-evidence-facts-ri-s26.md` → `plans/archive/work-p5-c3-evidence-facts-ri-s26.md` | `work` | yes | — | 46 | `3f4cde6b29655eca2af60eb0f04c2b21627e842a1f15edd43bb75f3aec2e6b60` |
| 2028 | `plans/work-p5-c3-evidence-facts-rl-s26.md` → `plans/archive/work-p5-c3-evidence-facts-rl-s26.md` | `work` | yes | — | 87 | `cc26345fe9acadcea706353523cc1ff01ce0bd5a595b3572b3d593975cf9f59b` |
| 2029 | `plans/work-p5-c3-evidence-facts-rp-s26.md` → `plans/archive/work-p5-c3-evidence-facts-rp-s26.md` | `work` | yes | — | 26 | `a78f857ccd282338772d3df9a57583243c3232b7c26080ace6926cc71c9610ed` |
| 2030 | `plans/work-p5-c3-evidence-facts-rs-s26.md` → `plans/archive/work-p5-c3-evidence-facts-rs-s26.md` | `work` | yes | — | 43 | `80ae7465152d763ae0b16a73df143333023606b82fd1712bd1ac50c77aa5b113` |
| 2031 | `plans/work-p5-c3-evidence-facts-rx-s26.md` → `plans/archive/work-p5-c3-evidence-facts-rx-s26.md` | `work` | yes | — | 26 | `b87f027beffd16dd6cb01a1a4d7836821a11d23d029e28e81a49ef241a2de2d9` |
| 2032 | `plans/work-p5-c3-evidence-facts-sa-s26.md` → `plans/archive/work-p5-c3-evidence-facts-sa-s26.md` | `work` | yes | — | 44 | `aea0294ff196661bfe735b57cc4fe4ba2fd8c19d7daef889d649c522e72f07f3` |
| 2033 | `plans/work-p5-c3-evidence-facts-se-s26.md` → `plans/archive/work-p5-c3-evidence-facts-se-s26.md` | `work` | yes | — | 26 | `d7e7c51b319c09269ac240382f2540888216a1a795bf5e007b99c8632c86452e` |
| 2034 | `plans/work-p5-c3-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c3-evidence-facts-sh-s26.md` | `work` | yes | — | 109 | `96b3ededaa7d71122e26e11868678f110d12d4efd4f5703b57b73621ac80ceb9` |
| 2035 | `plans/work-p5-c3-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c3-evidence-facts-sk-s26.md` | `work` | yes | — | 26 | `afe7bf0f4437c43904b026cd6358f41108a27560b93fb8bfd40700677317004e` |
| 2036 | `plans/work-p5-c3-evidence-facts-sm-s26.md` → `plans/archive/work-p5-c3-evidence-facts-sm-s26.md` | `work` | yes | — | 26 | `74add4baf9558f3a0b8d7bace513fc380fb15ae1ea9292b07dcc0000ab0581cc` |
| 2037 | `plans/work-p5-c3-evidence-facts-ss-s26.md` → `plans/archive/work-p5-c3-evidence-facts-ss-s26.md` | `work` | yes | — | 47 | `5482d6285d047f4f89c16b62d8fbd21e7bc099ea68d85ba32f0353fe44dcfa10` |
| 2038 | `plans/work-p5-c3-evidence-facts-sv-s26.md` → `plans/archive/work-p5-c3-evidence-facts-sv-s26.md` | `work` | yes | — | 114 | `31e69225ee972f585206e2f4b4516582279775f45490d1cc4f462599fe1fd921` |
| 2039 | `plans/work-p5-c3-evidence-facts-tb-s26.md` → `plans/archive/work-p5-c3-evidence-facts-tb-s26.md` | `work` | yes | — | 26 | `3a47f5508c4e18cb5447f51b9e84c69c1c5660e87d33d8d748c0cac138a9b011` |
| 2040 | `plans/work-p5-c3-evidence-lines-f-s26.md` → `plans/archive/work-p5-c3-evidence-lines-f-s26.md` | `work` | yes | — | 21 | `b21d12ddf209a171ffc43b8cf6248c61202de9c8adc8c9ef4a5464cd66eb06d6` |
| 2041 | `plans/work-p5-c3-evidence-verify-cf-s26.md` → `plans/archive/work-p5-c3-evidence-verify-cf-s26.md` | `work` | yes | — | 41 | `a6ded005b9f05dffc1977ace74ee53fd0525a53c83a7a828cec5e300ecaa99a8` |
| 2042 | `plans/work-p5-c3-final-approval-fix-s26.md` → `plans/archive/work-p5-c3-final-approval-fix-s26.md` | `work` | yes | — | 115 | `dd449f226d0ffc16db5542ac5b335e3be1fac8a974805230e64e2e706e84ec50` |
| 2043 | `plans/work-p5-c3-hash-fix2-s26.md` → `plans/archive/work-p5-c3-hash-fix2-s26.md` | `work` | yes | — | 40 | `9ca7b7b23d2363c9a50794a554fe1035f7af3df2532b797773bdf1bcf33f4990` |
| 2044 | `plans/work-p5-c3-hash-s26.md` → `plans/archive/work-p5-c3-hash-s26.md` | `work` | yes | — | 115 | `9af1bbdce0a0a3cfb0bcf8b2945a13f8f1ae29a7f6ce023db81ceedc192573a6` |
| 2045 | `plans/work-p5-c3-header-exact-au-s26.md` → `plans/archive/work-p5-c3-header-exact-au-s26.md` | `work` | yes | — | 93 | `26c2f0c8b288b5b84b37ca7ec6b9155469ed33df2e511dde5442b7982d675016` |
| 2046 | `plans/work-p5-c3-header-lines-q-s26.md` → `plans/archive/work-p5-c3-header-lines-q-s26.md` | `work` | yes | — | 43 | `04c79060f1f0ea5c3ee8a2ea7cdf6ac2a36f24f887a5fbe25520fe024a33e6df` |
| 2047 | `plans/work-p5-c3-l1-10-br-s26.md` → `plans/archive/work-p5-c3-l1-10-br-s26.md` | `work` | yes | — | 97 | `c3b1d098f1c5191a4af1e3612b3773cd5d904e89927eeff1ace8389b3b3d9fb6` |
| 2048 | `plans/work-p5-c3-l1-10-bw-s26.md` → `plans/archive/work-p5-c3-l1-10-bw-s26.md` | `work` | yes | — | 111 | `1c1eb57f95ebaa77c05e6a45f9d4c544d83e926c2f6e366e2bf94042d3b51f4e` |
| 2049 | `plans/work-p5-c3-l1-10-bz-s26.md` → `plans/archive/work-p5-c3-l1-10-bz-s26.md` | `work` | yes | — | 207 | `366762182164f58e224ba36c03309d1799240e41ce9b5ed3d16546f19719e15d` |
| 2050 | `plans/work-p5-c3-l1-10-ce-s26.md` → `plans/archive/work-p5-c3-l1-10-ce-s26.md` | `work` | yes | — | 103 | `b1c22c3e03670763a63814b972cc1adc95638636f49218054d21e32b3ff80bee` |
| 2051 | `plans/work-p5-c3-l1-20-bd-s26.md` → `plans/archive/work-p5-c3-l1-20-bd-s26.md` | `work` | yes | — | 158 | `2c0272865da28c029bd810d969a8207bfc6d3395155e8dbe56d0aa812ee9d4d9` |
| 2052 | `plans/work-p5-c3-l1-20-bo-s26.md` → `plans/archive/work-p5-c3-l1-20-bo-s26.md` | `work` | yes | — | 50 | `10c4b5a56da98dc8b904d1cc125364e0db507374524713f8ddd6f62fc5657fa8` |
| 2053 | `plans/work-p5-c3-l1-20-bu-s26.md` → `plans/archive/work-p5-c3-l1-20-bu-s26.md` | `work` | yes | — | 129 | `797f08399ff8589a340e7bcddae6f9d187c6118403d8e84704406e088a30261b` |
| 2054 | `plans/work-p5-c3-l1-20-by-s26.md` → `plans/archive/work-p5-c3-l1-20-by-s26.md` | `work` | yes | — | 212 | `be6355e40f86102c2a501e46629effd4d6bd061aeb22439380b4007b2a442f60` |
| 2055 | `plans/work-p5-c3-l1-20-cf-s26.md` → `plans/archive/work-p5-c3-l1-20-cf-s26.md` | `work` | yes | — | 33 | `be5898a14ec91deaef20ef362bfc8a0cbaaf6fb8458aa01ba14d8b41ea03099e` |
| 2056 | `plans/work-p5-c3-l1-40-cp-s26.md` → `plans/archive/work-p5-c3-l1-40-cp-s26.md` | `work` | yes | — | 70 | `e87d4e93cea9719241c7b8143911a1ba3288aefbde4031642f679e6516e6392c` |
| 2057 | `plans/work-p5-c3-l1-40-ct-s26.md` → `plans/archive/work-p5-c3-l1-40-ct-s26.md` | `work` | yes | — | 298 | `0217f14b4370614f98c600ef58520998c9a1f58ef3514b0d933566d3bad89b6d` |
| 2058 | `plans/work-p5-c3-l1-40-cv-s26.md` → `plans/archive/work-p5-c3-l1-40-cv-s26.md` | `work` | yes | — | 276 | `ff92557eb3d053790ddb6d70169660838e22f6f7d1898773ff906e9e50bd8677` |
| 2059 | `plans/work-p5-c3-l1-40-cw-s26.md` → `plans/archive/work-p5-c3-l1-40-cw-s26.md` | `work` | yes | — | 187 | `c444d2a20da8d99b80b0f5d45f4e97a4dce13f27cdc11028607976cda167840a` |
| 2060 | `plans/work-p5-c3-l1-40-dk-s26.md` → `plans/archive/work-p5-c3-l1-40-dk-s26.md` | `work` | yes | — | 137 | `870083e0f24ab43866c49527b1309c2ca4e73fec921a84c95555d5943683e4c9` |
| 2061 | `plans/work-p5-c3-l1-40-er-s26.md` → `plans/archive/work-p5-c3-l1-40-er-s26.md` | `work` | yes | — | 129 | `212e5af69715e764edad7f7b744b8829d7135168177f897ca181189c04215fa6` |
| 2062 | `plans/work-p5-c3-l1-40-hs-s26.md` → `plans/archive/work-p5-c3-l1-40-hs-s26.md` | `work` | yes | — | 188 | `dc43d073adbffb52baf4a27d22f094e4c39540587ec75d66000cda0d4aee2f3e` |
| 2063 | `plans/work-p5-c3-l21-29-bf-s26.md` → `plans/archive/work-p5-c3-l21-29-bf-s26.md` | `work` | yes | — | 88 | `f158adb7b4b48c4502c8b45a9f77e4fed1180ce15fff74909c394d2562e6d35d` |
| 2064 | `plans/work-p5-c3-l21-54-bj-s26.md` → `plans/archive/work-p5-c3-l21-54-bj-s26.md` | `work` | yes | — | 158 | `77cc32aee99a18a0a107f390c4cca2ef783bd4b8b59d48a4dc7175a4e0193b61` |
| 2065 | `plans/work-p5-c3-l21-54-ci-s26.md` → `plans/archive/work-p5-c3-l21-54-ci-s26.md` | `work` | yes | — | 214 | `9b44096eed0b3b3d0dc6667a56da8cd9b4aac9745b8026b81c3155aa89a63abc` |
| 2066 | `plans/work-p5-c3-l30-54-bb-s26.md` → `plans/archive/work-p5-c3-l30-54-bb-s26.md` | `work` | yes | — | 173 | `3d09ca70837e548eb8fe38a8e3b095ad5658c199802b5308cda257eccec2bf32` |
| 2067 | `plans/work-p5-c3-l30-54-bi-s26.md` → `plans/archive/work-p5-c3-l30-54-bi-s26.md` | `work` | yes | — | 38 | `6575b1bdf064253eda42c77233c01c69681e329d8111bbc6a4a99170ad8db007` |
| 2068 | `plans/work-p5-c3-l30-54-bl-s26.md` → `plans/archive/work-p5-c3-l30-54-bl-s26.md` | `work` | yes | — | 55 | `00de7bc6f0b15f900059dbfec4d24cb48cd101a5c0396918b8f70edc2d6e2f61` |
| 2069 | `plans/work-p5-c3-l30-54-bt-s26.md` → `plans/archive/work-p5-c3-l30-54-bt-s26.md` | `work` | yes | — | 38 | `cc2ba884e69142edfdfc17d13fb1e03a9f8f5996f197f9d68acaef7ec62aa1c3` |
| 2070 | `plans/work-p5-c3-l30-54-bx-s26.md` → `plans/archive/work-p5-c3-l30-54-bx-s26.md` | `work` | yes | — | 265 | `930e01f0143def3034f8341543d504ba36057470dbb4b9f62a9514bc1cc4f253` |
| 2071 | `plans/work-p5-c3-l30-54-cb-s26.md` → `plans/archive/work-p5-c3-l30-54-cb-s26.md` | `work` | yes | — | 273 | `9fa3fe54f83dd10ac3fbada9fd7ef051e0e7403fda0a0ebbef51438ab869ca6f` |
| 2072 | `plans/work-p5-c3-l30-54-cd-s26.md` → `plans/archive/work-p5-c3-l30-54-cd-s26.md` | `work` | yes | — | 115 | `450f6f83b7d7a6d10940952c76cc2e4986c1c09f1f502127bc5ccf78961edc65` |
| 2073 | `plans/work-p5-c3-l37-73-co-s26.md` → `plans/archive/work-p5-c3-l37-73-co-s26.md` | `work` | yes | — | 267 | `e074285ccab1ef567a51dff3ba1d66b5f906d11c83cc457945b7dd8cbdbfe96a` |
| 2074 | `plans/work-p5-c3-l41-73-ct-s26.md` → `plans/archive/work-p5-c3-l41-73-ct-s26.md` | `work` | yes | — | 63 | `4a945f379354e2c909f79ede3248ad2b2cd088d4ee80bfce0d23fe8729a0328d` |
| 2075 | `plans/work-p5-c3-l41-73-cw-s26.md` → `plans/archive/work-p5-c3-l41-73-cw-s26.md` | `work` | yes | — | 46 | `f5f7252d360d668429641e9dbaf418d059151536a99d81aa2d5a5ff96484d8b0` |
| 2076 | `plans/work-p5-c3-l41-73-dk-s26.md` → `plans/archive/work-p5-c3-l41-73-dk-s26.md` | `work` | yes | — | 63 | `e6fde8d5b1c9bbd8ad7ae5ff861568775abef3840f5883a9ebdf6847dbf92a1b` |
| 2077 | `plans/work-p5-c3-l41-73-dm-s26.md` → `plans/archive/work-p5-c3-l41-73-dm-s26.md` | `work` | yes | — | 259 | `7d8a60afbad539416175d1ac8480eba6be632748aa1f51e81b80a44a65976759` |
| 2078 | `plans/work-p5-c3-l41-73-ec-s26.md` → `plans/archive/work-p5-c3-l41-73-ec-s26.md` | `work` | yes | — | 131 | `2278b26e47ee29e0dade826e3f019f7d6d66240be22181cd74878bb85a44d220` |
| 2079 | `plans/work-p5-c3-l41-73-ei-s26.md` → `plans/archive/work-p5-c3-l41-73-ei-s26.md` | `work` | yes | — | 63 | `14a1f1bbe691703a4a66c160953909e7b26d7cf72347e13046806992d7718a0d` |
| 2080 | `plans/work-p5-c3-l41-73-et-s26.md` → `plans/archive/work-p5-c3-l41-73-et-s26.md` | `work` | yes | — | 240 | `a7d52d431b4eb6a1ec4bcf8aa76b8046fdb2f612c00fb7776dfaab0675ad7b12` |
| 2081 | `plans/work-p5-c3-l41-73-fw-s26.md` → `plans/archive/work-p5-c3-l41-73-fw-s26.md` | `work` | yes | — | 46 | `04118ae0d0888b81b226c34f4ce6695a82bc3434f10b5d1ef5b96b3410e57446` |
| 2082 | `plans/work-p5-c3-l41-73-gz-s26.md` → `plans/archive/work-p5-c3-l41-73-gz-s26.md` | `work` | yes | — | 131 | `d3a7258d2eb8e872c0709cfa6017dcade4ff8be12ccc6e5e66de87b913dd3cb9` |
| 2083 | `plans/work-p5-c3-l55-73-bg-s26.md` → `plans/archive/work-p5-c3-l55-73-bg-s26.md` | `work` | yes | — | 112 | `5c4e49983575f674b922f803f65c5de66c4a9422e1b4864e1c654fe07a51c7e4` |
| 2084 | `plans/work-p5-c3-l55-73-bv-s26.md` → `plans/archive/work-p5-c3-l55-73-bv-s26.md` | `work` | yes | — | 32 | `83c5983bedb7d9d07b46e8a2a96257387a20e6c444c04ea30c84e9e9f18d8ac7` |
| 2085 | `plans/work-p5-c3-l55-73-by-s26.md` → `plans/archive/work-p5-c3-l55-73-by-s26.md` | `work` | yes | — | 32 | `12c062dc11915b2d65f38e055105add959e086fb9fe08ca3be20ddde68ff1be4` |
| 2086 | `plans/work-p5-c3-l55-73-ce-s26.md` → `plans/archive/work-p5-c3-l55-73-ce-s26.md` | `work` | yes | — | 32 | `8632987c7bbdc461c72bd0f7f554c70f0cf00b539ebf0da8c730dc4676718e95` |
| 2087 | `plans/work-p5-c3-manifest-entries-ag-s26.md` → `plans/archive/work-p5-c3-manifest-entries-ag-s26.md` | `work` | yes | — | 82 | `18b5c93d8ff3a4ca0bf4d31bc7c6cd066cab5107d31d759ffd43731e9b7b733f` |
| 2088 | `plans/work-p5-c3-mid-exit-az-s26.md` → `plans/archive/work-p5-c3-mid-exit-az-s26.md` | `work` | yes | — | 160 | `d7b960844b06105f9e2066412d67cd2d59368ef881ad474267e6cb614d185aba` |
| 2089 | `plans/work-p5-c3-native-facts-s26.md` → `plans/archive/work-p5-c3-native-facts-s26.md` | `work` | yes | — | 97 | `b85e1f498e0efeed584f219824756b8d19bfed53d9135291887b99db701122d5` |
| 2090 | `plans/work-p5-c3-native-parity-s25.md` → `plans/archive/work-p5-c3-native-parity-s25.md` | `work` | yes | — | 134 | `1aaaf5eff3b8f4635cd64e2eadc45b3056d5a1a27de758c42616627eb4805b30` |
| 2091 | `plans/work-p5-c3-native-test-s26.md` → `plans/archive/work-p5-c3-native-test-s26.md` | `work` | yes | — | 160 | `6b1ea7752b77646feb83051e51be9f212f169a778a869e07dc62e66031b89857` |
| 2092 | `plans/work-p5-c3-native-tests-c-s26.md` → `plans/archive/work-p5-c3-native-tests-c-s26.md` | `work` | yes | — | 61 | `e54d1a1b8202f88803f0209f7935aaf215360af560ee8fd9c01b59333b99cd96` |
| 2093 | `plans/work-p5-c3-parity-test-s26.md` → `plans/archive/work-p5-c3-parity-test-s26.md` | `work` | yes | — | 17 | `77aef2d37b0d5e25718b71237a14d16f79ea8a337760194b87c7dd0718f31034` |
| 2094 | `plans/work-p5-c3-parity-verify-s26.md` → `plans/archive/work-p5-c3-parity-verify-s26.md` | `work` | yes | — | 29 | `f02af64643279f62e662e0d70f7ff5cf6d4cddf51178b956e1ca7c54e75ec1e8` |
| 2095 | `plans/work-p5-c3-shim-q-s26.md` → `plans/archive/work-p5-c3-shim-q-s26.md` | `work` | yes | — | 149 | `b9a235ba263423fb62850ddeae5baa15a3bba47948174878bf61557543b0b5fe` |
| 2096 | `plans/work-p5-c3-snapshot-pairing-s26.md` → `plans/archive/work-p5-c3-snapshot-pairing-s26.md` | `work` | yes | — | 20 | `6b3ddf43f8d0bf03e37525b5a93b5c0d629afaf901f35f90dca249adfc940906` |
| 2097 | `plans/work-p5-c3-tail-lines-am-s26.md` → `plans/archive/work-p5-c3-tail-lines-am-s26.md` | `work` | yes | — | 96 | `2207e80d608f36a87867bc25b6d9696b81f80948203216a1da3dc9cfe990562a` |
| 2098 | `plans/work-p5-c3-test-count-fix2-s26.md` → `plans/archive/work-p5-c3-test-count-fix2-s26.md` | `work` | yes | — | 355 | `885a4c8013f1c69a52b5f00b4da0b8c880303cc230882c677a7925da6e90c2ac` |
| 2099 | `plans/work-p5-c3-test-count-fix3-s26.md` → `plans/archive/work-p5-c3-test-count-fix3-s26.md` | `work` | yes | — | 350 | `8d66b2e42b17db75603d09b3d5621a64b48935be47e83e8c5b7cf5c109da3b31` |
| 2100 | `plans/work-p5-c3-test-exist-s26.md` → `plans/archive/work-p5-c3-test-exist-s26.md` | `work` | yes | — | 44 | `fc0b03e45b08dec8746c3174d76d4daf0e3d366a8a60def4ffdf359341869ed7` |
| 2101 | `plans/work-p5-c3-test-lines-s26.md` → `plans/archive/work-p5-c3-test-lines-s26.md` | `work` | yes | — | 33 | `17263b4fb5aa3afaa059a1dbfb3d0a644be8e6898a8d96ba248bbd891ed7598c` |
| 2102 | `plans/work-p5-c4-approval-status-check-s26.md` → `plans/archive/work-p5-c4-approval-status-check-s26.md` | `work` | yes | — | 80 | `4c68db385848a16a7e5388416f57677f813c493b9cc5629caee290c4faef4526` |
| 2103 | `plans/work-p5-c4-approval-status-s26.md` → `plans/archive/work-p5-c4-approval-status-s26.md` | `work` | yes | — | 175 | `d4f0820aa377525e81f9d028c7931e4fc971c14feaf5d5708d22b1aa87761d87` |
| 2104 | `plans/work-p5-c4-criteria-exact-ac-s26.md` → `plans/archive/work-p5-c4-criteria-exact-ac-s26.md` | `work` | yes | — | 16 | `a9b0f57203cc44ac10973d2b2b46c6bd7051bf3a75678b43eb8b88576ac823b0` |
| 2105 | `plans/work-p5-c4-criteria-exact-ae-s26.md` → `plans/archive/work-p5-c4-criteria-exact-ae-s26.md` | `work` | yes | — | 85 | `328acef7f994a4114bcd98777194dfec4afa7ba01981ae264111fa898c7c3349` |
| 2106 | `plans/work-p5-c4-evidence-command-lines-av-s26.md` → `plans/archive/work-p5-c4-evidence-command-lines-av-s26.md` | `work` | yes | — | 105 | `2bf917e996ae2f8a0318f5f00a004ac0d7ab09c7c545fb464a07128b8dde20af` |
| 2107 | `plans/work-p5-c4-evidence-facts-ar-s26.md` → `plans/archive/work-p5-c4-evidence-facts-ar-s26.md` | `work` | yes | — | 110 | `7a67f1bc0420e7e5936ae3e76ee78d3933b718a5a083f73ad427d15a29c49edc` |
| 2108 | `plans/work-p5-c4-evidence-facts-co-s26.md` → `plans/archive/work-p5-c4-evidence-facts-co-s26.md` | `work` | yes | — | 41 | `8750b5b107d841c6152a1358b1b8422518a47897f6bb9c7f5409e0f7bcbba5c8` |
| 2109 | `plans/work-p5-c4-evidence-facts-dr-s26.md` → `plans/archive/work-p5-c4-evidence-facts-dr-s26.md` | `work` | yes | — | 36 | `aa65c02aecfe920f242549aa18e27c88e819c44522cd95cffb386b1261404501` |
| 2110 | `plans/work-p5-c4-evidence-facts-el-s26.md` → `plans/archive/work-p5-c4-evidence-facts-el-s26.md` | `work` | yes | — | 36 | `46f791d04bab96fd30bf034ec04972178278feba3586b6f95e96f88bf6781ea2` |
| 2111 | `plans/work-p5-c4-evidence-facts-fe-s26.md` → `plans/archive/work-p5-c4-evidence-facts-fe-s26.md` | `work` | yes | — | 36 | `e6ae9343ffd8ec347e35ca70a96671b0a03258be077a54847ad25baa9821898f` |
| 2112 | `plans/work-p5-c4-evidence-facts-hb-s26.md` → `plans/archive/work-p5-c4-evidence-facts-hb-s26.md` | `work` | yes | — | 37 | `6b1ab068378b300369fd3efe552c5360988ce6e53bf7a41c6ffb5800e583f09d` |
| 2113 | `plans/work-p5-c4-evidence-facts-hx-s26.md` → `plans/archive/work-p5-c4-evidence-facts-hx-s26.md` | `work` | yes | — | 36 | `885467b525fa2256a98c43e192ccbcc7988ecc00db3582fa3ef4e5d0604337aa` |
| 2114 | `plans/work-p5-c4-evidence-facts-ii-s26.md` → `plans/archive/work-p5-c4-evidence-facts-ii-s26.md` | `work` | yes | — | 37 | `14862a6631dfbaf090043387df9c125a94e98f93e30e09b0d4a79db640cf9c9b` |
| 2115 | `plans/work-p5-c4-evidence-facts-iy-s26.md` → `plans/archive/work-p5-c4-evidence-facts-iy-s26.md` | `work` | yes | — | 36 | `dbdfb7e0ad307d3f7f8a9d7a8b5174a6162e8fd04f43f2b811195e7bf76e014c` |
| 2116 | `plans/work-p5-c4-evidence-facts-jh-s26.md` → `plans/archive/work-p5-c4-evidence-facts-jh-s26.md` | `work` | yes | — | 39 | `52d366372e25dd7ece422821bfb3e9dd9d99704c27b4f1ac742d1cc5b5ee7541` |
| 2117 | `plans/work-p5-c4-evidence-facts-ki-s26.md` → `plans/archive/work-p5-c4-evidence-facts-ki-s26.md` | `work` | yes | — | 41 | `4c43d0bafe69175f60426de927cf983633c0b0c77c082dc307d2fdf4966e5ea5` |
| 2118 | `plans/work-p5-c4-evidence-facts-ks-s26.md` → `plans/archive/work-p5-c4-evidence-facts-ks-s26.md` | `work` | yes | — | 40 | `9f41552c2f709616c1c5848c21ee26dbd28860e5213946b205bae4f31292e00b` |
| 2119 | `plans/work-p5-c4-evidence-facts-lg-s26.md` → `plans/archive/work-p5-c4-evidence-facts-lg-s26.md` | `work` | yes | — | 40 | `ae6b7b43257d3428caf1522bcadf82cd1357ca8f699b20d471f03692d95e314e` |
| 2120 | `plans/work-p5-c4-evidence-facts-lj-s26.md` → `plans/archive/work-p5-c4-evidence-facts-lj-s26.md` | `work` | yes | — | 40 | `8a274e2d966e5231ff9cfcd0acb93cce2e3e958c48617c51272fee21078480ef` |
| 2121 | `plans/work-p5-c4-evidence-facts-lm-s26.md` → `plans/archive/work-p5-c4-evidence-facts-lm-s26.md` | `work` | yes | — | 43 | `0696d6d8e4694d821516a91e4f254913f331b76ad89c5bcf6bea548fedac99e6` |
| 2122 | `plans/work-p5-c4-evidence-facts-lq-s26.md` → `plans/archive/work-p5-c4-evidence-facts-lq-s26.md` | `work` | yes | — | 40 | `0c493c562e9fb8ece2c4458b389e99155f654a92b46ae5e73e65639201c3b6bf` |
| 2123 | `plans/work-p5-c4-evidence-facts-mb-s26.md` → `plans/archive/work-p5-c4-evidence-facts-mb-s26.md` | `work` | yes | — | 44 | `b44e8c2e58e04a42ed3525fcf0abbfad905fe94d9bceaaa5312271a3bf7acf15` |
| 2124 | `plans/work-p5-c4-evidence-facts-oq-s26.md` → `plans/archive/work-p5-c4-evidence-facts-oq-s26.md` | `work` | yes | — | 49 | `82f9810798fd239396cb3d2859e680d48290baa952b5122336396dbb436deb64` |
| 2125 | `plans/work-p5-c4-evidence-facts-pz-s26.md` → `plans/archive/work-p5-c4-evidence-facts-pz-s26.md` | `work` | yes | — | 48 | `7b13fbfe088b2fc6830fa41b1e5649ca692e741bd95e133f9738bf4dcafd13ae` |
| 2126 | `plans/work-p5-c4-evidence-facts-qf-s26.md` → `plans/archive/work-p5-c4-evidence-facts-qf-s26.md` | `work` | yes | — | 24 | `e0ee834764e16971ae8c8adb3c858b20915431f15441e691e2dc353b2025d991` |
| 2127 | `plans/work-p5-c4-evidence-facts-qi-s26.md` → `plans/archive/work-p5-c4-evidence-facts-qi-s26.md` | `work` | yes | — | 75 | `bb84d333edc775cad798198603f6ad669c12b11b7c772b7382115d7a073bdb3c` |
| 2128 | `plans/work-p5-c4-evidence-facts-qk-s26.md` → `plans/archive/work-p5-c4-evidence-facts-qk-s26.md` | `work` | yes | — | 48 | `ef43767dc8b5be771ba05f29634e369741a634bdc1a2d661c42d3144117340e7` |
| 2129 | `plans/work-p5-c4-evidence-facts-qo-s26.md` → `plans/archive/work-p5-c4-evidence-facts-qo-s26.md` | `work` | yes | — | 55 | `8462aaf5d8b4ab91b3e82948e470f6f6b3c62a91423475a3b4f9929406e0e487` |
| 2130 | `plans/work-p5-c4-evidence-facts-qs-s26.md` → `plans/archive/work-p5-c4-evidence-facts-qs-s26.md` | `work` | yes | — | 20 | `3502163232eb3a4c9bad33c66ad8df6d2e0dfb96e7364c4179cd3e05820fe0d2` |
| 2131 | `plans/work-p5-c4-evidence-facts-qv-s26.md` → `plans/archive/work-p5-c4-evidence-facts-qv-s26.md` | `work` | yes | — | 42 | `86450b11c7f041aaf57ec337902016b363a05d322fd643e9fc23270accda936c` |
| 2132 | `plans/work-p5-c4-evidence-facts-ri-s26.md` → `plans/archive/work-p5-c4-evidence-facts-ri-s26.md` | `work` | yes | — | 22 | `f352408c0e94936c765e0fb53038105fce84ca967a80eec5fdbec716a5752846` |
| 2133 | `plans/work-p5-c4-evidence-facts-rj-s26.md` → `plans/archive/work-p5-c4-evidence-facts-rj-s26.md` | `work` | yes | — | 69 | `d541673f3e693090322d1ef82bcd0818d97fa8b68be73ba559328a20ef437fb6` |
| 2134 | `plans/work-p5-c4-evidence-facts-rl-s26.md` → `plans/archive/work-p5-c4-evidence-facts-rl-s26.md` | `work` | yes | — | 22 | `cf839c7af2631e40c605bbe93ecd03dc5dac7b03654bb7e45634b2b8e23d48f1` |
| 2135 | `plans/work-p5-c4-evidence-facts-rn-s26.md` → `plans/archive/work-p5-c4-evidence-facts-rn-s26.md` | `work` | yes | — | 22 | `881e0ce4d959810d6d5d710575d7ba61ecff4010c043f08727a0b424e1317849` |
| 2136 | `plans/work-p5-c4-evidence-facts-rs-s26.md` → `plans/archive/work-p5-c4-evidence-facts-rs-s26.md` | `work` | yes | — | 22 | `67212d58115482f8d2cd81a06cc2c476bbd2efc2ae64a3300a64294f91f53319` |
| 2137 | `plans/work-p5-c4-evidence-facts-rx-s26.md` → `plans/archive/work-p5-c4-evidence-facts-rx-s26.md` | `work` | yes | — | 103 | `c792e22756344831f5e0d59116dcec35743b51a49dd591d56e3983962331de4a` |
| 2138 | `plans/work-p5-c4-evidence-facts-sb-s26-x.md` → `plans/archive/work-p5-c4-evidence-facts-sb-s26-x.md` | `work` | yes | — | 22 | `a3ff70aa29e48516da21ac0e81c9637f28af4fe14cf26d5bb539196d1d4fcf26` |
| 2139 | `plans/work-p5-c4-evidence-facts-sb-s26.md` → `plans/archive/work-p5-c4-evidence-facts-sb-s26.md` | `work` | yes | — | 106 | `7f83193c81269e6042b2b009caf085e23170bab37aeecf63f7bd1c3727ec577b` |
| 2140 | `plans/work-p5-c4-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c4-evidence-facts-sk-s26.md` | `work` | yes | — | 115 | `b11ca0090fb32b496d06d7cd1f7db50870c0ec19a2b64fb3177700128cafa702` |
| 2141 | `plans/work-p5-c4-evidence-facts-sm-s26.md` → `plans/archive/work-p5-c4-evidence-facts-sm-s26.md` | `work` | yes | — | 61 | `749f1d1e1ca74be1960047ec8683c44446fbdc7ffe423dd4de7310194bb8f67d` |
| 2142 | `plans/work-p5-c4-evidence-facts-sn-s26.md` → `plans/archive/work-p5-c4-evidence-facts-sn-s26.md` | `work` | yes | — | 22 | `e26f45ad3f693631e2eb6bbd82b09255545a58d2eb37956390b48ae94df99ad8` |
| 2143 | `plans/work-p5-c4-evidence-facts-sp-s26.md` → `plans/archive/work-p5-c4-evidence-facts-sp-s26.md` | `work` | yes | — | 63 | `e203987d740dde7802d26ec385a3a95b9d26a007837e1b225bc47f9c62e09058` |
| 2144 | `plans/work-p5-c4-evidence-facts-sv-s26.md` → `plans/archive/work-p5-c4-evidence-facts-sv-s26.md` | `work` | yes | — | 50 | `3677556e42fcab8afbdea24b4d653eef6befd08a4fd2016a692c04cffc21a6ae` |
| 2145 | `plans/work-p5-c4-evidence-headers-y-s26.md` → `plans/archive/work-p5-c4-evidence-headers-y-s26.md` | `work` | yes | — | 67 | `ab41e11acfbf5390bd6bbf75ffc5ce401731cdcb536d356904452355134be042` |
| 2146 | `plans/work-p5-c4-evidence-lines-f-fix-s26.md` → `plans/archive/work-p5-c4-evidence-lines-f-fix-s26.md` | `work` | yes | — | 53 | `98e15923ccc138155d31d3f87f6328166a7c57b51526c857801066a2fabf38ff` |
| 2147 | `plans/work-p5-c4-evidence-lines-f-s26.md` → `plans/archive/work-p5-c4-evidence-lines-f-s26.md` | `work` | yes | — | 53 | `98e15923ccc138155d31d3f87f6328166a7c57b51526c857801066a2fabf38ff` |
| 2148 | `plans/work-p5-c4-evidence-mid-lines-ax-s26.md` → `plans/archive/work-p5-c4-evidence-mid-lines-ax-s26.md` | `work` | yes | — | 157 | `d08dbec00e8b7b64ef09522e370b000e17feb53b2885c5e05baa1cd1f609c0de` |
| 2149 | `plans/work-p5-c4-evidence-tail-r-s26.md` → `plans/archive/work-p5-c4-evidence-tail-r-s26.md` | `work` | yes | — | 63 | `4792fa09ad5bb2e3393e101fa6d676b07936b88def2ce2b9f1a018055bc37c79` |
| 2150 | `plans/work-p5-c4-footer-j-s26.md` → `plans/archive/work-p5-c4-footer-j-s26.md` | `work` | yes | — | 73 | `6c1506694b0ace6dc3f2f5601e03213ca3ba673fc4b80a066404c22391b916d9` |
| 2151 | `plans/work-p5-c4-header-claims-s26.md` → `plans/archive/work-p5-c4-header-claims-s26.md` | `work` | yes | — | 35 | `c34f64922196e5ece57aec8376a5ddbd4231d4836769d8447d17aa6fee9f9237` |
| 2152 | `plans/work-p5-c4-header-compliance-fix-s26.md` → `plans/archive/work-p5-c4-header-compliance-fix-s26.md` | `work` | yes | — | 146 | `18528627c912c859965d759f7b20c8ec6ece542e417a4ba79a4394acccca11c7` |
| 2153 | `plans/work-p5-c4-header-compliance-s26.md` → `plans/archive/work-p5-c4-header-compliance-s26.md` | `work` | yes | — | 25 | `f937637bd17c53cc11a9045748ad2c2b3e2af2c886d833498c73915374f25736` |
| 2154 | `plans/work-p5-c4-header-lines-check-s26.md` → `plans/archive/work-p5-c4-header-lines-check-s26.md` | `work` | yes | — | 53 | `d63590c692784b62b7babb921cf2ecd14bd140e425460d41e4e4c5c60d6a67eb` |
| 2155 | `plans/work-p5-c4-header-lines-fix2-s26.md` → `plans/archive/work-p5-c4-header-lines-fix2-s26.md` | `work` | yes | — | 109 | `673ea5c085fd1e999b10016cf9d261a0030b933b5d689ccc905948088cab5567` |
| 2156 | `plans/work-p5-c4-header-lines-s26.md` → `plans/archive/work-p5-c4-header-lines-s26.md` | `work` | yes | — | 267 | `0430b9848f0c1e9f8f9dd10dc793cb057ad574ee06a91fb5869cb5f032cbff3f` |
| 2157 | `plans/work-p5-c4-header-missing-s26.md` → `plans/archive/work-p5-c4-header-missing-s26.md` | `work` | yes | — | 48 | `d8e4594107b11f3519551b3aec40c3f36643b4c4aaf9e061ef12db22b872e276` |
| 2158 | `plans/work-p5-c4-headers-s26.md` → `plans/archive/work-p5-c4-headers-s26.md` | `work` | yes | — | 77 | `94125fc3a0b54e5e73727d63f33819844409a66750e21711f46ec71c5c090519` |
| 2159 | `plans/work-p5-c4-l1-10-bl-s26.md` → `plans/archive/work-p5-c4-l1-10-bl-s26.md` | `work` | yes | — | 220 | `8e9756e1f779ab09148ba3d4abfedbf777e5d43367056b6c6e108295f51324fb` |
| 2160 | `plans/work-p5-c4-l1-10-br-s26.md` → `plans/archive/work-p5-c4-l1-10-br-s26.md` | `work` | yes | — | 113 | `58e039883058d36c8601af6ab46e0f4360a1f36cff5edfb8dc118159aea0982e` |
| 2161 | `plans/work-p5-c4-l1-10-by-s26.md` → `plans/archive/work-p5-c4-l1-10-by-s26.md` | `work` | yes | — | 39 | `f94b3eb8b320d9d0a14d9e960fa0b9c28edce990d7fabcb028d3b77fe6b76bac` |
| 2162 | `plans/work-p5-c4-l1-10-cb-s26.md` → `plans/archive/work-p5-c4-l1-10-cb-s26.md` | `work` | yes | — | 156 | `7c8c27d8f4ba6b7afe7221e4431619ef7b46fbeb733e2e7f6f88f087aeb38e00` |
| 2163 | `plans/work-p5-c4-l1-10-cf-s26.md` → `plans/archive/work-p5-c4-l1-10-cf-s26.md` | `work` | yes | — | 177 | `61294086b6d829cf46993716d5235ee77774aed1d58260bcd541fd95c361b6c5` |
| 2164 | `plans/work-p5-c4-l1-14-bc-fix-s26.md` → `plans/archive/work-p5-c4-l1-14-bc-fix-s26.md` | `work` | yes | — | 140 | `10ffa56da4f0acc853d66c4593b670aa098dc74a77090d5f50dbcc47a5b01d3d` |
| 2165 | `plans/work-p5-c4-l1-14-bc-s26.md` → `plans/archive/work-p5-c4-l1-14-bc-s26.md` | `work` | yes | — | 141 | `7a2f4cb9b5ba29b97c9eddeaf906d932735c3f1e2a5d1f41e28cde126c0ca1ce` |
| 2166 | `plans/work-p5-c4-l1-34-cs-s26.md` → `plans/archive/work-p5-c4-l1-34-cs-s26.md` | `work` | yes | — | 274 | `d77114659c463c89c91628a60f4ed382205b9465f9ef59d94291ec93fc94868f` |
| 2167 | `plans/work-p5-c4-l1-34-ct-s26.md` → `plans/archive/work-p5-c4-l1-34-ct-s26.md` | `work` | yes | — | 347 | `d24a92aeaf58da86b090718288195a8801c3c8b9c8d104a2b1d92c691bbe88f4` |
| 2168 | `plans/work-p5-c4-l1-34-cu-s26.md` → `plans/archive/work-p5-c4-l1-34-cu-s26.md` | `work` | yes | — | 85 | `42948d8994a0ff92ec1b79578b835d4241c8e46182cb8b33ac645fb67ea592df` |
| 2169 | `plans/work-p5-c4-l1-34-dh-s26.md` → `plans/archive/work-p5-c4-l1-34-dh-s26.md` | `work` | yes | — | 85 | `dded1099138861045ce73225c743b38171c91a0360fc03e8809d29e5a8eda95c` |
| 2170 | `plans/work-p5-c4-l1-34-di-s26.md` → `plans/archive/work-p5-c4-l1-34-di-s26.md` | `work` | yes | — | 183 | `736b28707f6fa2b8c72e1836f12f003a48523d8971764a170a4a8ddd9f67fb54` |
| 2171 | `plans/work-p5-c4-l1-34-dk-s26.md` → `plans/archive/work-p5-c4-l1-34-dk-s26.md` | `work` | yes | — | 274 | `61cb81ecc88b6cd1453e97fbe1ae45c31b5a9a77f93998383ba4569d82668c16` |
| 2172 | `plans/work-p5-c4-l1-34-dt-s26.md` → `plans/archive/work-p5-c4-l1-34-dt-s26.md` | `work` | yes | — | 102 | `640d6690e2b3b49638bc185441141b37accf58c3705e0d27f93f14111d116f0d` |
| 2173 | `plans/work-p5-c4-l1-34-ee-s26.md` → `plans/archive/work-p5-c4-l1-34-ee-s26.md` | `work` | yes | — | 102 | `f7bde70688898b00a3974da453248d08ca754bd3e1d438a4fe993ce9bebff4ca` |
| 2174 | `plans/work-p5-c4-l1-34-fa-s26.md` → `plans/archive/work-p5-c4-l1-34-fa-s26.md` | `work` | yes | — | 213 | `ac88f69d97d90f77dea1d940c6943386de192a87be0cfc7f8cec46dfc86f9f61` |
| 2175 | `plans/work-p5-c4-l1-34-fj-s26.md` → `plans/archive/work-p5-c4-l1-34-fj-s26.md` | `work` | yes | — | 102 | `4382272f4f808720b927fbc3a2730cf0db01e27e7ec237a4f0a4270d95e5cd74` |
| 2176 | `plans/work-p5-c4-l11-20-bv-s26.md` → `plans/archive/work-p5-c4-l11-20-bv-s26.md` | `work` | yes | — | 115 | `daf2e7d756228965fd55c119cbc5f1730263173427671aef75fb14e0e4912267` |
| 2177 | `plans/work-p5-c4-l15-24-bi-s26.md` → `plans/archive/work-p5-c4-l15-24-bi-s26.md` | `work` | yes | — | 121 | `a4c0b0b8d3f6761f93b383090d727794df6e4548f92c55c52abba8661e264f31` |
| 2178 | `plans/work-p5-c4-l15-24-bm-s26.md` → `plans/archive/work-p5-c4-l15-24-bm-s26.md` | `work` | yes | — | 37 | `0d08d42b5bbe329453806672dbf73481cb031b5e61c9363f6c1135af4a4fd821` |
| 2179 | `plans/work-p5-c4-l15-24-bs-s26.md` → `plans/archive/work-p5-c4-l15-24-bs-s26.md` | `work` | yes | — | 37 | `9c2d64df66d0479e737f9ca9bda9cc79d0baf0cbd0d18d239d4d203b75b9c080` |
| 2180 | `plans/work-p5-c4-l15-24-bv-s26.md` → `plans/archive/work-p5-c4-l15-24-bv-s26.md` | `work` | yes | — | 54 | `3139460ceaf935726be6b55412612b17fdf011da9b5a9941b14f9c4c06e3badb` |
| 2181 | `plans/work-p5-c4-l15-24-by-s26.md` → `plans/archive/work-p5-c4-l15-24-by-s26.md` | `work` | yes | — | 54 | `6930627b86fa6d9b389403ff0dfad837deec02a5519d305827bf7efcd5f0189f` |
| 2182 | `plans/work-p5-c4-l15-24-cc-s26.md` → `plans/archive/work-p5-c4-l15-24-cc-s26.md` | `work` | yes | — | 256 | `d906fb4447432642be8d4241d5c469eaea5389b5b06b07d9ef8f8e96b5961a29` |
| 2183 | `plans/work-p5-c4-l18-34-co-s26.md` → `plans/archive/work-p5-c4-l18-34-co-s26.md` | `work` | yes | — | 240 | `ec9e82395fef3db64ba1b19b5905343bf96de04fae8f0d2ece5c745faf6f62c9` |
| 2184 | `plans/work-p5-c4-l25-34-bz-s26.md` → `plans/archive/work-p5-c4-l25-34-bz-s26.md` | `work` | yes | — | 119 | `1ce0d606d1c608e868be0cac868146ad2f78dfe89907bb75335ed6b8232913d9` |
| 2185 | `plans/work-p5-c4-l25-34-facts-az-fix-s26.md` → `plans/archive/work-p5-c4-l25-34-facts-az-fix-s26.md` | `work` | yes | — | 119 | `3494622f13bbc0baaf41d64e8c729afee372e838e0cefbf627f4b852383bfff1` |
| 2186 | `plans/work-p5-c4-l25-34-facts-az-s26.md` → `plans/archive/work-p5-c4-l25-34-facts-az-s26.md` | `work` | yes | — | 109 | `a1db47ecec548321ce0a61a91cea2eff910a685018a629531b48e98874a98c58` |
| 2187 | `plans/work-p5-c4567-recheck-fix-s26.md` → `plans/archive/work-p5-c4567-recheck-fix-s26.md` | `work` | yes | — | 148 | `b95579f15eaf064c97e8844eac40693ff522acaa3a0242b0d4669e213ee38a4c` |
| 2188 | `plans/work-p5-c4567-recheck-s26.md` → `plans/archive/work-p5-c4567-recheck-s26.md` | `work` | yes | — | 150 | `a6e8c800fe23622063e5602494c6500d5cdec208593789d5fcf04ef3f5dfae4d` |
| 2189 | `plans/work-p5-c5-approval-status-check-s26.md` → `plans/archive/work-p5-c5-approval-status-check-s26.md` | `work` | yes | — | 95 | `342ec3230578a54d7127aed0d4f744cb1df2bde8e8e880c22f4f1fb7bf8883b0` |
| 2190 | `plans/work-p5-c5-criteria-exact-ac-s26.md` → `plans/archive/work-p5-c5-criteria-exact-ac-s26.md` | `work` | yes | — | 49 | `1a55d99196d07c83f020ab2613d131e2f915766aa7de6b553dbf06ec608caac1` |
| 2191 | `plans/work-p5-c5-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c5-criteria-exact-ad-s26.md` | `work` | yes | — | 54 | `d84200de69bf9aea75c9229463ef21de02434579edcc33beb2cbd1e041b0a985` |
| 2192 | `plans/work-p5-c5-criteria-exact-ae-s26.md` → `plans/archive/work-p5-c5-criteria-exact-ae-s26.md` | `work` | yes | — | 69 | `0279d3faf594870913e366476edaaca6292fc034aecae6e47f36113ff4f85151` |
| 2193 | `plans/work-p5-c5-evidence-facts-pj-s26.md` → `plans/archive/work-p5-c5-evidence-facts-pj-s26.md` | `work` | yes | — | 47 | `9a436fc5fe27f0c15e7050da640c529062499dcae8fb15a8f75d473fa52ba257` |
| 2194 | `plans/work-p5-c5-evidence-facts-qv-s26.md` → `plans/archive/work-p5-c5-evidence-facts-qv-s26.md` | `work` | yes | — | 26 | `7deea3b68fedd69936a78b49470e21530dbb87f3b3bb0eb322ea08ee0c7e00a8` |
| 2195 | `plans/work-p5-c5-evidence-facts-rj-s26.md` → `plans/archive/work-p5-c5-evidence-facts-rj-s26.md` | `work` | yes | — | 88 | `9c3f12ecfd88872fa1eda1f562d7d9300a8f1c836dcb9b533b3bf4493a31c21a` |
| 2196 | `plans/work-p5-c5-evidence-facts-rs-s26.md` → `plans/archive/work-p5-c5-evidence-facts-rs-s26.md` | `work` | yes | — | 70 | `293f4a81784fac442699175b311cc101ffeb545ee61bc4e9fc38866d77b752bb` |
| 2197 | `plans/work-p5-c5-evidence-facts-s26.md` → `plans/archive/work-p5-c5-evidence-facts-s26.md` | `work` | yes | — | 74 | `eec4871a22411904e382b01fd32da304e5890401bbcc53afc8108f34527e1642` |
| 2198 | `plans/work-p5-c5-evidence-facts-sa-s26.md` → `plans/archive/work-p5-c5-evidence-facts-sa-s26.md` | `work` | yes | — | 70 | `ba198a5607638cbdbf782e8373bceba48c33bc91f3c76781b92d4a9c97f466d7` |
| 2199 | `plans/work-p5-c5-evidence-facts-sb-s26.md` → `plans/archive/work-p5-c5-evidence-facts-sb-s26.md` | `work` | yes | — | 110 | `b89d45a9b641501794857a329a097121121ac5c3babb354a5c72b0f9c194bd04` |
| 2200 | `plans/work-p5-c5-evidence-facts-sd-s26.md` → `plans/archive/work-p5-c5-evidence-facts-sd-s26.md` | `work` | yes | — | 109 | `dbde175050a955866eedef31709099b325df94ed69f164d01ff07347c8089eb2` |
| 2201 | `plans/work-p5-c5-evidence-facts-se-s26.md` → `plans/archive/work-p5-c5-evidence-facts-se-s26.md` | `work` | yes | — | 26 | `b1f866f7c389a9e18c1d5759a5c9d031302e04aa01464f56e9f4517a40249194` |
| 2202 | `plans/work-p5-c5-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c5-evidence-facts-sh-s26.md` | `work` | yes | — | 26 | `0661a75ef36bbbeee48ff096992720e29d6ad9fc98e9f2d3a0bcf7a37e0c8bf6` |
| 2203 | `plans/work-p5-c5-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c5-evidence-facts-sk-s26.md` | `work` | yes | — | 26 | `1080a61495d07ef59d3784b716fe94a1ca9d1015208e7af22cff81319f50bd39` |
| 2204 | `plans/work-p5-c5-evidence-facts-sv-s26.md` → `plans/archive/work-p5-c5-evidence-facts-sv-s26.md` | `work` | yes | — | 26 | `555314413b489c9a19ec46b88aab5cacf8b7de4ca077a2e3d78f90220f22f1ac` |
| 2205 | `plans/work-p5-c5-evidence-lines-f-s26.md` → `plans/archive/work-p5-c5-evidence-lines-f-s26.md` | `work` | yes | — | 17 | `aebf9d228b56c60c909bd05cd4231938d920ca80817ce47789bb357b05e2e235` |
| 2206 | `plans/work-p5-c5-evidence-ls-s26.md` → `plans/archive/work-p5-c5-evidence-ls-s26.md` | `work` | yes | — | 41 | `fd96eaefc926fbc53144c32043c76ca1417d1a25dcbc8e5542dbc307e89f7d05` |
| 2207 | `plans/work-p5-c5-exit-check-fix-s26.md` → `plans/archive/work-p5-c5-exit-check-fix-s26.md` | `work` | yes | — | 157 | `a1fd61ec311d2fbfe694010776e70aea92b8d1c3a73d4e125d0308a2cfe3f554` |
| 2208 | `plans/work-p5-c5-files-s26.md` → `plans/archive/work-p5-c5-files-s26.md` | `work` | yes | — | 131 | `3d809047d7eed8a8b1258d52cc1b2ce3825e381d88dd211cdf96aa066b60eaca` |
| 2209 | `plans/work-p5-c5-final-approval-s26.md` → `plans/archive/work-p5-c5-final-approval-s26.md` | `work` | yes | — | 165 | `3f9dca1f7560f4657ce4f71244e1c076ac7f0a321f39b0e19189c505cdd76251` |
| 2210 | `plans/work-p5-c5-hash-s26.md` → `plans/archive/work-p5-c5-hash-s26.md` | `work` | yes | — | 39 | `6733ffac8ddf9d266d7f7e51c0a458121f6112f3d26e63a2d78190ae18fac78d` |
| 2211 | `plans/work-p5-c5-l1-10-cn-s26.md` → `plans/archive/work-p5-c5-l1-10-cn-s26.md` | `work` | yes | — | 101 | `2858022b029318e106d61096810048a35028e71cca36867431a6a7b009f444ce` |
| 2212 | `plans/work-p5-c5-l1-10-co-s26.md` → `plans/archive/work-p5-c5-l1-10-co-s26.md` | `work` | yes | — | 99 | `4895a9202eb5d1553154b7aa3bd487214d9e2dd5a66b581dfd7df790e426f15b` |
| 2213 | `plans/work-p5-c5-l1-19-cp-s26.md` → `plans/archive/work-p5-c5-l1-19-cp-s26.md` | `work` | yes | — | 49 | `2c18b46d3441d63b084b19705e1a9366b89857afa8bd9edc9c6a09c6763abadb` |
| 2214 | `plans/work-p5-c5-l1-19-ct-s26.md` → `plans/archive/work-p5-c5-l1-19-ct-s26.md` | `work` | yes | — | 32 | `63d241d73a848fc4fb1761c28b18004da2016a795f56be19fc665a797d4ea214` |
| 2215 | `plans/work-p5-c5-l1-19-cu-s26.md` → `plans/archive/work-p5-c5-l1-19-cu-s26.md` | `work` | yes | — | 115 | `3f4d654be988983fb77fb6c025fe785affed680a4b787725df87d856662335b5` |
| 2216 | `plans/work-p5-c5-l1-19-cw-s26.md` → `plans/archive/work-p5-c5-l1-19-cw-s26.md` | `work` | yes | — | 49 | `c3ac12301dc2142dacfdca7fe07b461a7e094a66068e50438323c6fb9398939d` |
| 2217 | `plans/work-p5-c5-l1-19-cz-s26.md` → `plans/archive/work-p5-c5-l1-19-cz-s26.md` | `work` | yes | — | 32 | `a55a1e7df761b24ca418508bd773b47d7dfa0d3b587cde022c21436cecccaad2` |
| 2218 | `plans/work-p5-c5-l1-19-dk-s26.md` → `plans/archive/work-p5-c5-l1-19-dk-s26.md` | `work` | yes | — | 32 | `66418e3a1457bb117d7cf8dd42f3e2ffc2cb7194f4e1b56c16b0bbde1d75f975` |
| 2219 | `plans/work-p5-c5-l1-19-dt-s26.md` → `plans/archive/work-p5-c5-l1-19-dt-s26.md` | `work` | yes | — | 32 | `2be413e0cccfd52491c06c93c6a88baf260fc10a2c0530b963d39dc094b897eb` |
| 2220 | `plans/work-p5-c5-l1-19-ee-s26.md` → `plans/archive/work-p5-c5-l1-19-ee-s26.md` | `work` | yes | — | 32 | `01280c007f4289b9e3dfbfb712fca17a1e90b9cb9aab8c144adb923a8ef57eae` |
| 2221 | `plans/work-p5-c5-l1-19-ew-s26.md` → `plans/archive/work-p5-c5-l1-19-ew-s26.md` | `work` | yes | — | 49 | `07f0d287a360f3f0c67d4e419e0bdf0d2910878ae3a6f650555c4620c4f5cfd2` |
| 2222 | `plans/work-p5-c5-l1-19-sd-s26.md` → `plans/archive/work-p5-c5-l1-19-sd-s26.md` | `work` | yes | — | 107 | `4bf0f61e967c05c37145d6022f335350855be62120ab3242dc51f19d135fd20d` |
| 2223 | `plans/work-p5-c5-l1-19-sf-s26.md` → `plans/archive/work-p5-c5-l1-19-sf-s26.md` | `work` | yes | — | 286 | `27f45e4b7061c3cbcf0d4229e050e0a2b89e38bc28501abf475e237e60ea4656` |
| 2224 | `plans/work-p5-c5-l1-19-sh-s26.md` → `plans/archive/work-p5-c5-l1-19-sh-s26.md` | `work` | yes | — | 286 | `eff28879090f943d2861a4dc89e81852843f8954ce9f858d2f0a77b3e2e8fb5c` |
| 2225 | `plans/work-p5-c5-l1-19-sp-s26.md` → `plans/archive/work-p5-c5-l1-19-sp-s26.md` | `work` | yes | — | 286 | `18312bba0e0e098ba02325ebbae3618774003f6b64a918dd88330da4278ae23a` |
| 2226 | `plans/work-p5-c5-l1-19-sr-s26.md` → `plans/archive/work-p5-c5-l1-19-sr-s26.md` | `work` | yes | — | 74 | `d56cb40f05de275498502274ab3c5516d21590c2a5c7210f9a603521c9c527df` |
| 2227 | `plans/work-p5-c5-l1-9-bb-fix-s26.md` → `plans/archive/work-p5-c5-l1-9-bb-fix-s26.md` | `work` | yes | — | 86 | `537cd4a8cc9f68b2761e87c603736552d72cfb78b3515cf8377530131c86dcfc` |
| 2228 | `plans/work-p5-c5-l1-9-bn-s26.md` → `plans/archive/work-p5-c5-l1-9-bn-s26.md` | `work` | yes | — | 100 | `7ef1532e5e98344d168d39d3b14fbb3bcefc8ce94878108981af9cda66a7ee32` |
| 2229 | `plans/work-p5-c5-l1-9-bu-s26.md` → `plans/archive/work-p5-c5-l1-9-bu-s26.md` | `work` | yes | — | 39 | `8af3e90f2510e1d28eb2c3985561a61138ae6be317cf52933b96587f595d9521` |
| 2230 | `plans/work-p5-c5-l1-9-bx-s26.md` → `plans/archive/work-p5-c5-l1-9-bx-s26.md` | `work` | yes | — | 22 | `70fa3582e59ca9bb4610553ce81ff0a38a6ca41406b85e61ff214c336c6d6ccb` |
| 2231 | `plans/work-p5-c5-l1-9-bz-s26.md` → `plans/archive/work-p5-c5-l1-9-bz-s26.md` | `work` | yes | — | 22 | `47ce1238be4f3158b004e1f6feadcd77bcf00271fbe5d067a764e2962fb178e2` |
| 2232 | `plans/work-p5-c5-l1-9-cb-s26.md` → `plans/archive/work-p5-c5-l1-9-cb-s26.md` | `work` | yes | — | 97 | `66a595dbb8f83391af72825c8a5909f4d2ca373823eb031aa08bb92c9a04a37c` |
| 2233 | `plans/work-p5-c5-l1-9-cd-s26.md` → `plans/archive/work-p5-c5-l1-9-cd-s26.md` | `work` | yes | — | 22 | `f998c0a118b8ac847f3f228dfbe2baf541613955d74a512d479857afd2b3652a` |
| 2234 | `plans/work-p5-c5-l1-9-ce-s26.md` → `plans/archive/work-p5-c5-l1-9-ce-s26.md` | `work` | yes | — | 190 | `4e33664241293e06ed73fc8d0e935a82864c944b237d3063a742eed7975d86a9` |
| 2235 | `plans/work-p5-c5-l1-9-cf-s26.md` → `plans/archive/work-p5-c5-l1-9-cf-s26.md` | `work` | yes | — | 97 | `e884b054d975877668eff63c918649e908e6c0ac784bd614ceacb2a00e7639ef` |
| 2236 | `plans/work-p5-c5-l10-19-bi-s26.md` → `plans/archive/work-p5-c5-l10-19-bi-s26.md` | `work` | yes | — | 92 | `569e8c854216500019fdee4c36276fcd993ac5beba5c43d0c36851a1269f53c8` |
| 2237 | `plans/work-p5-c5-l10-19-bs-s26.md` → `plans/archive/work-p5-c5-l10-19-bs-s26.md` | `work` | yes | — | 92 | `7ae41d083de5d753de3de6221214d34d0b8339887c65144a8b9e7d0d426dd349` |
| 2238 | `plans/work-p5-c5-l10-19-bt-s26.md` → `plans/archive/work-p5-c5-l10-19-bt-s26.md` | `work` | yes | — | 97 | `9ff1308ca136ecfa14515d0dd46c82f40a38c4dbec89787ba2bc86ea4049288c` |
| 2239 | `plans/work-p5-c5-l10-19-bv-s26.md` → `plans/archive/work-p5-c5-l10-19-bv-s26.md` | `work` | yes | — | 99 | `b97c9cbff592e33496a24d830da92c0287df6685d653060f929380445b223e6c` |
| 2240 | `plans/work-p5-c5-l10-19-by-s26.md` → `plans/archive/work-p5-c5-l10-19-by-s26.md` | `work` | yes | — | 23 | `fa53352152bbe51c88771e413523c7468744991253fc886a9d0cd93a2177b80f` |
| 2241 | `plans/work-p5-c5-l10-19-cc-s26.md` → `plans/archive/work-p5-c5-l10-19-cc-s26.md` | `work` | yes | — | 99 | `11809d9d2ff0d4ebec163d43bf4f01a0e6c75d8bab760d0ac81ab6f319635c05` |
| 2242 | `plans/work-p5-c5-l10-19-cd-s26.md` → `plans/archive/work-p5-c5-l10-19-cd-s26.md` | `work` | yes | — | 40 | `ec81b45d0ec8b7909fad399e0781a77bb3628c257c582d6687db28c6a41b60c1` |
| 2243 | `plans/work-p5-c5-l11-19-co-s26.md` → `plans/archive/work-p5-c5-l11-19-co-s26.md` | `work` | yes | — | 39 | `b7167616f678260e8fa097da8a3a45ec793f522f685aa91a38c9aa350437bde5` |
| 2244 | `plans/work-p5-c5-latest-facts-check-s26.md` → `plans/archive/work-p5-c5-latest-facts-check-s26.md` | `work` | yes | — | 25 | `b682455fb56a2d26965af9b5ab3edfa8c58792be471371c9e4d3325dc1e8b707` |
| 2245 | `plans/work-p5-c5-manifest-entries-v-s26.md` → `plans/archive/work-p5-c5-manifest-entries-v-s26.md` | `work` | yes | — | 24 | `f90f5b69ce6e33e31734dd71430fa5959113741ef912ad5de68a60fc47d6872e` |
| 2246 | `plans/work-p5-c5-mid-lines-az-s26.md` → `plans/archive/work-p5-c5-mid-lines-az-s26.md` | `work` | yes | — | 23 | `65ac9b0ae54bc184310bfa028f991fa3d7ac3601529c2b6880c5d3609b8d7ba6` |
| 2247 | `plans/work-p5-c5-snapshot-copies-s-s26.md` → `plans/archive/work-p5-c5-snapshot-copies-s-s26.md` | `work` | yes | — | 104 | `63bedab50d9099457a8358c9bd7c76ab47d6f0e2e477aa40c9d0f73ee2caf9fd` |
| 2248 | `plans/work-p5-c5-test-count-fix-s26.md` → `plans/archive/work-p5-c5-test-count-fix-s26.md` | `work` | yes | — | 144 | `7b0295bf400abc95ecbb1ee79b2883108a00406430e5181f1d2b6399680e4f13` |
| 2249 | `plans/work-p5-c5-test-exist-s26.md` → `plans/archive/work-p5-c5-test-exist-s26.md` | `work` | yes | — | 121 | `69877f3a39db52b240468d33f15b3146becabc1967ad6254ab8c94429b88718b` |
| 2250 | `plans/work-p5-c5-test-lines-s26.md` → `plans/archive/work-p5-c5-test-lines-s26.md` | `work` | yes | — | 35 | `451976d1767005fe8a3c9b0b017f38113f499f67a90b68dff9386431efd417f6` |
| 2251 | `plans/work-p5-c6-approval-status-check-s26.md` → `plans/archive/work-p5-c6-approval-status-check-s26.md` | `work` | yes | — | 33 | `04d813abcb32cf85b3c66c557f44ac3155bc950a699575df2174499b51074fc2` |
| 2252 | `plans/work-p5-c6-approval-status-fix-s26.md` → `plans/archive/work-p5-c6-approval-status-fix-s26.md` | `work` | yes | — | 118 | `faab425d2d07cf6202fe0e7d9497f9f9a143947914c7151c9c78448ec167e76d` |
| 2253 | `plans/work-p5-c6-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c6-criteria-exact-aa-s26.md` | `work` | yes | — | 63 | `5799a55366647b89d37507ca91823ccd7cc18a2ab13f88e75da22bc31ed3082f` |
| 2254 | `plans/work-p5-c6-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c6-criteria-exact-ad-s26.md` | `work` | yes | — | 16 | `9606bf6e629f42c038e8e0bead7bbcf9ac93963e74f40185502c74b3387f2023` |
| 2255 | `plans/work-p5-c6-evidence-exist-check-s26.md` → `plans/archive/work-p5-c6-evidence-exist-check-s26.md` | `work` | yes | — | 72 | `8404dc5f0bed14fdabac0cf4211e62c0863a4b0e92a57b995b0293597f2c4d9b` |
| 2256 | `plans/work-p5-c6-evidence-exist-s26.md` → `plans/archive/work-p5-c6-evidence-exist-s26.md` | `work` | yes | — | 119 | `8ce7bda0814f727389ea4b622d3e48fce9d0929ba9feabbd42bba4617455cfd3` |
| 2257 | `plans/work-p5-c6-evidence-facts-ap-s26.md` → `plans/archive/work-p5-c6-evidence-facts-ap-s26.md` | `work` | yes | — | 24 | `031fbb5210b50414978c49c9dd0f7429ebce046775997895b97ffe721c01e5cd` |
| 2258 | `plans/work-p5-c6-evidence-facts-qy-s26.md` → `plans/archive/work-p5-c6-evidence-facts-qy-s26.md` | `work` | yes | — | 64 | `0209ce3ca309815e074ac171885ec9d1d2d254e21a64d8a276ef868e731cc57b` |
| 2259 | `plans/work-p5-c6-evidence-facts-rg-s26.md` → `plans/archive/work-p5-c6-evidence-facts-rg-s26.md` | `work` | yes | — | 60 | `51fb380aa7422d187ca963b060044f343fd80278a3ff2391cb355109186471a4` |
| 2260 | `plans/work-p5-c6-evidence-facts-sa-s26.md` → `plans/archive/work-p5-c6-evidence-facts-sa-s26.md` | `work` | yes | — | 47 | `7373c6b7fd017744382298245232858d28391b4d9b34cb3939c66a38e27b014d` |
| 2261 | `plans/work-p5-c6-evidence-facts-sb-s26.md` → `plans/archive/work-p5-c6-evidence-facts-sb-s26.md` | `work` | yes | — | 49 | `5c6f1f6f48aea9bfcfa8d44e6d38d59f87283d58eb4cb3e6c02631f513b68c2e` |
| 2262 | `plans/work-p5-c6-evidence-facts-sd-s26.md` → `plans/archive/work-p5-c6-evidence-facts-sd-s26.md` | `work` | yes | — | 26 | `d9cbd983db3a0b88416b0d89d0c58f2f6fa50b7a7558159b097f8e7bb94875c2` |
| 2263 | `plans/work-p5-c6-evidence-facts-sn-s26.md` → `plans/archive/work-p5-c6-evidence-facts-sn-s26.md` | `work` | yes | — | 69 | `e7ab416912c59e37e66a479e7e6f078397db908826b99f18ac779d2ae1d2a69f` |
| 2264 | `plans/work-p5-c6-evidence-facts-ss-s26.md` → `plans/archive/work-p5-c6-evidence-facts-ss-s26.md` | `work` | yes | — | 114 | `3a6317391b94376e587d5d5b50e9cbad96beecdec70aafe47084181534462388` |
| 2265 | `plans/work-p5-c6-evidence-facts-tc-s26.md` → `plans/archive/work-p5-c6-evidence-facts-tc-s26.md` | `work` | yes | — | 52 | `780f2601982cf822a4c4858b46a155a6e4ba3336b350c8b56929d1a49f064810` |
| 2266 | `plans/work-p5-c6-evidence-lines-f-s26.md` → `plans/archive/work-p5-c6-evidence-lines-f-s26.md` | `work` | yes | — | 52 | `c2e0824e1c3c029b2822fc0ee5b024011cd4fecab064bb3f9e5e69b30fc98a84` |
| 2267 | `plans/work-p5-c6-evidence-lines-s26.md` → `plans/archive/work-p5-c6-evidence-lines-s26.md` | `work` | yes | — | 233 | `806f6241d372dbc361477f31bde45872e1634ec90e235f63b5ba47e47db9516c` |
| 2268 | `plans/work-p5-c6-evidence-tail-r-s26.md` → `plans/archive/work-p5-c6-evidence-tail-r-s26.md` | `work` | yes | — | 112 | `46c09bd7078614dee812602f6050366b04105677101ea9c8c8901e7531762cdb` |
| 2269 | `plans/work-p5-c6-files-s26.md` → `plans/archive/work-p5-c6-files-s26.md` | `work` | yes | — | 84 | `f3f5bd80c1511756675c7832e1da889ffad5932d1990a4482f81c682ecfb3b4d` |
| 2270 | `plans/work-p5-c6-footer-j-s26.md` → `plans/archive/work-p5-c6-footer-j-s26.md` | `work` | yes | — | 58 | `0c7e4ce5f8cfaac82f39c318d4931b240be1c75376718e022e1df23ab81e1082` |
| 2271 | `plans/work-p5-c6-header-identity-w-s26.md` → `plans/archive/work-p5-c6-header-identity-w-s26.md` | `work` | yes | — | 34 | `03211a09ed844a18ffc438419cff4e62b4b6eec8b697b4fbea54fa2bcdeee140` |
| 2272 | `plans/work-p5-c6-l1-12-cn-s26.md` → `plans/archive/work-p5-c6-l1-12-cn-s26.md` | `work` | yes | — | 42 | `2057bd39af2cb39d479f860416500f6235b5f9b8b4d497dc880f66d34538cf36` |
| 2273 | `plans/work-p5-c6-l1-24-bj-s26.md` → `plans/archive/work-p5-c6-l1-24-bj-s26.md` | `work` | yes | — | 54 | `04803436eac926945aa6ee119ef0f33aa4305797fd4db94e17df7846e47b8883` |
| 2274 | `plans/work-p5-c6-l1-24-bt-s26.md` → `plans/archive/work-p5-c6-l1-24-bt-s26.md` | `work` | yes | — | 54 | `fcece33cdc118ebdc8c717f6888a737dad30fe683023e13d8748570adf6168f5` |
| 2275 | `plans/work-p5-c6-l1-24-cb-s26.md` → `plans/archive/work-p5-c6-l1-24-cb-s26.md` | `work` | yes | — | 37 | `891008c436e037773831e2017e23806de1cdc7ce3d82fadf2c7c1957d43d1f5c` |
| 2276 | `plans/work-p5-c6-l1-24-cp-s26.md` → `plans/archive/work-p5-c6-l1-24-cp-s26.md` | `work` | yes | — | 150 | `9b99b660fc456e0aa18c4b81f00627f15da2e4571144720eb94d990795c277f4` |
| 2277 | `plans/work-p5-c6-l1-24-ct-s26.md` → `plans/archive/work-p5-c6-l1-24-ct-s26.md` | `work` | yes | — | 120 | `f95ee39b9e6b5b06e9909b28e5483ebb73a0d49d04acc75539f717a01584accb` |
| 2278 | `plans/work-p5-c6-l1-24-dh-s26.md` → `plans/archive/work-p5-c6-l1-24-dh-s26.md` | `work` | yes | — | 54 | `c29a814de7e52017922036caaae1ea885144e3fd0422a56dfd53b8742915271b` |
| 2279 | `plans/work-p5-c6-l1-24-dp-s26.md` → `plans/archive/work-p5-c6-l1-24-dp-s26.md` | `work` | yes | — | 54 | `2ecbe835c959476cf5a855004ac3d407a37a80c6dc0127b2b3dd84c7ccf8c198` |
| 2280 | `plans/work-p5-c6-l1-24-dt-s26.md` → `plans/archive/work-p5-c6-l1-24-dt-s26.md` | `work` | yes | — | 54 | `27c985434d58f3957f2d22be3e06b9c358e64f66eb71ad4cee154147bd842084` |
| 2281 | `plans/work-p5-c6-l1-24-ew-s26.md` → `plans/archive/work-p5-c6-l1-24-ew-s26.md` | `work` | yes | — | 232 | `59670a599446dbccc7496a12892cbaaf98d476b5a6a087c797ed1a97d968ff3a` |
| 2282 | `plans/work-p5-c6-l1-24-facts-ba-s26.md` → `plans/archive/work-p5-c6-l1-24-facts-ba-s26.md` | `work` | yes | — | 33 | `87397076aa555a0b8321eed6ac262e44937682aaa833e3faedfd78b8f6e912cf` |
| 2283 | `plans/work-p5-c6-l1-24-re-s26.md` → `plans/archive/work-p5-c6-l1-24-re-s26.md` | `work` | yes | — | 37 | `b32cd82352705eeb959f62529357ec4130ae027414ce8073435da454f1e0787f` |
| 2284 | `plans/work-p5-c6-l1-24-ri-s26.md` → `plans/archive/work-p5-c6-l1-24-ri-s26.md` | `work` | yes | — | 169 | `d8e135d671b66c2b0036e07c5bfb5912517cfa2cdc68699d8a5042c187b5891e` |
| 2285 | `plans/work-p5-c6-l1-24-rn-s26.md` → `plans/archive/work-p5-c6-l1-24-rn-s26.md` | `work` | yes | — | 199 | `9a626bd34deab9b35c3559f6bee93b80bdd2d7157dc851204710fd8bef8767fd` |
| 2286 | `plans/work-p5-c6-l1-24-rq-s26.md` → `plans/archive/work-p5-c6-l1-24-rq-s26.md` | `work` | yes | — | 96 | `435ab8bd59ab7c4848385b56b77cc5bfa5d6cb12c6429dedafbcecbac312a6d9` |
| 2287 | `plans/work-p5-c6-l1-24-rs-s26.md` → `plans/archive/work-p5-c6-l1-24-rs-s26.md` | `work` | yes | — | 37 | `31b43db14f6d312b937dff7b90c718cb8a79033821a4f5037505a0070352f09b` |
| 2288 | `plans/work-p5-c6-l1-24-sa-s26.md` → `plans/archive/work-p5-c6-l1-24-sa-s26.md` | `work` | yes | — | 96 | `057bd4eeaa6d5dc0aeb884c711626b5a788b4eba8f54d205b8a62cbe67102384` |
| 2289 | `plans/work-p5-c6-l1-24-sc-s26.md` → `plans/archive/work-p5-c6-l1-24-sc-s26.md` | `work` | yes | — | 104 | `33ba1bcbdd019a2866dc5570cd6a7dc0eae5f4ddb306cdba08f14d8c778623e3` |
| 2290 | `plans/work-p5-c6-l1-24-sd-s26.md` → `plans/archive/work-p5-c6-l1-24-sd-s26.md` | `work` | yes | — | 37 | `9e13b0a469ffdced9aaf9dd1d1a4330f32b1194aa54f274d4f15f2db65ceada4` |
| 2291 | `plans/work-p5-c6-l1-24-se-s26.md` → `plans/archive/work-p5-c6-l1-24-se-s26.md` | `work` | yes | — | 104 | `bf81c1f47ed403f3e828ea36668fdb57e8bfe3f731e8f5d87ae550ccb857eafe` |
| 2292 | `plans/work-p5-c6-l1-24-sf-s26.md` → `plans/archive/work-p5-c6-l1-24-sf-s26.md` | `work` | yes | — | 104 | `5dc436d59e267d63a443739a7cece687b46d4633f6ee79250df13cec150923aa` |
| 2293 | `plans/work-p5-c6-l1-24-sh-s26.md` → `plans/archive/work-p5-c6-l1-24-sh-s26.md` | `work` | yes | — | 37 | `afc844fa975df3a02f8ed8342201bd4abc56479e3a1d4d364d2f61d0676972a9` |
| 2294 | `plans/work-p5-c6-l1-24-sj-s26.md` → `plans/archive/work-p5-c6-l1-24-sj-s26.md` | `work` | yes | — | 104 | `cff7436775033ae49265fdccdf930d7ab37d5a0f85de8b072d0c2913ce7961ca` |
| 2295 | `plans/work-p5-c6-l1-24-sk-s26.md` → `plans/archive/work-p5-c6-l1-24-sk-s26.md` | `work` | yes | — | 48 | `b95e739a8f95a1682fa3712bcaef52c56e0465f8b52350b4534501b6760c9209` |
| 2296 | `plans/work-p5-c6-l1-24-sp-s26.md` → `plans/archive/work-p5-c6-l1-24-sp-s26.md` | `work` | yes | — | 42 | `28a50324ef1260d8e4b5238d62d90de97d32026bccf075ec1631cff055c24e53` |
| 2297 | `plans/work-p5-c6-l1-24-ss-s26.md` → `plans/archive/work-p5-c6-l1-24-ss-s26.md` | `work` | yes | — | 42 | `8f32b0d0c502c7a4937b00b658d7153301b58c4fbc7845e63937dcdb6f4d9cf3` |
| 2298 | `plans/work-p5-c6-l1-24-tb-s26.md` → `plans/archive/work-p5-c6-l1-24-tb-s26.md` | `work` | yes | — | 42 | `bb8fd43439d7fac9e4259fdad4e637f127b15e215159f5a6568931ac04f31a70` |
| 2299 | `plans/work-p5-c6-l1-9-be-s26.md` → `plans/archive/work-p5-c6-l1-9-be-s26.md` | `work` | yes | — | 132 | `577f589fc5f4117f9579c483808429db44f39e4752e3e58532cecade6a1c2a7e` |
| 2300 | `plans/work-p5-c6-l1-9-br-s26.md` → `plans/archive/work-p5-c6-l1-9-br-s26.md` | `work` | yes | — | 97 | `f1eed45524dcb139fa9b74be128b7396c71a92cf18660cda361b2e2083592f1e` |
| 2301 | `plans/work-p5-c6-l1-9-bv-s26.md` → `plans/archive/work-p5-c6-l1-9-bv-s26.md` | `work` | yes | — | 22 | `c3e2f9720aa49214f53cfd8e0a72b8cb24e0756e7ce6e5543adea2cef08d7dd5` |
| 2302 | `plans/work-p5-c6-l1-9-by-s26.md` → `plans/archive/work-p5-c6-l1-9-by-s26.md` | `work` | yes | — | 97 | `dbc44a650b132584b878603319b15f822a6a1d90f249f9c1b218b01b5529eb35` |
| 2303 | `plans/work-p5-c6-l1-9-cd-s26.md` → `plans/archive/work-p5-c6-l1-9-cd-s26.md` | `work` | yes | — | 22 | `ef40690dcd197eda92f68ea087fe17fa25d9e01848ce3162aa6a372eb639cbfd` |
| 2304 | `plans/work-p5-c6-l1-9-facts-az-s26.md` → `plans/archive/work-p5-c6-l1-9-facts-az-s26.md` | `work` | yes | — | 84 | `b6aa86a3a9fed03305926a295f3845ced921609c3b4a51a4e7c8ecfbf04950a5` |
| 2305 | `plans/work-p5-c6-l10-24-bb-s26.md` → `plans/archive/work-p5-c6-l10-24-bb-s26.md` | `work` | yes | — | 28 | `74cd7bf9c0f3c9e88aaf81261efc8c867c120822544fb1960791de7e40d47f6b` |
| 2306 | `plans/work-p5-c6-l10-24-bi-fix-s26.md` → `plans/archive/work-p5-c6-l10-24-bi-fix-s26.md` | `work` | yes | — | 45 | `415c7910e8f22eec307a4e43dcc111dff65d77d16e3dae6e54f1738f78d1d6c1` |
| 2307 | `plans/work-p5-c6-l10-24-bi-s26.md` → `plans/archive/work-p5-c6-l10-24-bi-s26.md` | `work` | yes | — | 45 | `8e251229f8cdc1685199e80dbbfab31edcaf3ff43b95c144c26c63de506e4944` |
| 2308 | `plans/work-p5-c6-l10-24-bu-s26.md` → `plans/archive/work-p5-c6-l10-24-bu-s26.md` | `work` | yes | — | 207 | `38d94e928b49b9c4232ec34e61eafefbd231c2390403a768e1ea09c237105571` |
| 2309 | `plans/work-p5-c6-l10-24-bz-s26.md` → `plans/archive/work-p5-c6-l10-24-bz-s26.md` | `work` | yes | — | 196 | `666fb4856f4a75f9a279017ba0627ad697784590dcbcd73be41ec2af2d67ddba` |
| 2310 | `plans/work-p5-c6-l10-24-ce-s26.md` → `plans/archive/work-p5-c6-l10-24-ce-s26.md` | `work` | yes | — | 108 | `235cf53b01c5ebcbd1e95723b58b0f0af754defd974cff42287727e091135a0b` |
| 2311 | `plans/work-p5-c6-l13-24-ci-s26.md` → `plans/archive/work-p5-c6-l13-24-ci-s26.md` | `work` | yes | — | 106 | `e06cd19a7c769851d9542db6e91db107e695eed6ca5bf1443f93239ef00ac54f` |
| 2312 | `plans/work-p5-c6-l13-24-co-s26.md` → `plans/archive/work-p5-c6-l13-24-co-s26.md` | `work` | yes | — | 117 | `b1dd43f3fcef0f5ab5a3f1c3831509b66cf90c5f6feead58f3b7116dd3f92727` |
| 2313 | `plans/work-p5-c6-l14-24-bl-s26.md` → `plans/archive/work-p5-c6-l14-24-bl-s26.md` | `work` | yes | — | 24 | `765d05b6f2811bbf44392e643f22359618fba5e7d7a9d24db2e77a870b14400d` |
| 2314 | `plans/work-p5-c6-l14-24-bo-s26.md` → `plans/archive/work-p5-c6-l14-24-bo-s26.md` | `work` | yes | — | 24 | `c8a13ef682b7d0e0b72709eacf86144547f726ece27a7c29f7509141cf03fcb8` |
| 2315 | `plans/work-p5-c6-l14-24-bw-s26.md` → `plans/archive/work-p5-c6-l14-24-bw-s26.md` | `work` | yes | — | 41 | `70e20852d631bbd269a8b88df138e12ba22930fcc2310e3decac832acd1563bd` |
| 2316 | `plans/work-p5-c6-l14-24-by-s26.md` → `plans/archive/work-p5-c6-l14-24-by-s26.md` | `work` | yes | — | 179 | `9eaa4797b48cf59e658775a80869ee55c8cdccdc6cbe0603f75c75409bceeaab` |
| 2317 | `plans/work-p5-c6-l14-24-ce-s26.md` → `plans/archive/work-p5-c6-l14-24-ce-s26.md` | `work` | yes | — | 99 | `9252f9ba5f4717f50bb940d1528eb5f3aa0b349040d95d6ee9b50ae6529c769f` |
| 2318 | `plans/work-p5-c6-l20-24-qf-s26.md` → `plans/archive/work-p5-c6-l20-24-qf-s26.md` | `work` | yes | — | 18 | `9761086c595ed47297863d6b6291ba1b59986eb53864805366f51fca7b415dbd` |
| 2319 | `plans/work-p5-c6-l20-24-qv-s26.md` → `plans/archive/work-p5-c6-l20-24-qv-s26.md` | `work` | yes | — | 33 | `2c74f9101bd6b369e6073430d1b907088252cf64b29eb093c93ffe37df98c7db` |
| 2320 | `plans/work-p5-c6-l20-24-ra-s26.md` → `plans/archive/work-p5-c6-l20-24-ra-s26.md` | `work` | yes | — | 18 | `cd85b25deeddbef5f8e6426273bb0b53a99f51caeb6f20cc2eac871722ac707c` |
| 2321 | `plans/work-p5-c6-l20-24-rg-s26.md` → `plans/archive/work-p5-c6-l20-24-rg-s26.md` | `work` | yes | — | 129 | `39ae2b72c45c3a6e05ae66275b60b2c6a755edb52e071d4fd18deddc6263f657` |
| 2322 | `plans/work-p5-c6-l20-24-ri-s26.md` → `plans/archive/work-p5-c6-l20-24-ri-s26.md` | `work` | yes | — | 57 | `80de79101054635ab7098cf1d89b17b30b8d428f62a714f26a92a35132b393e0` |
| 2323 | `plans/work-p5-c6-l20-24-rj-s26.md` → `plans/archive/work-p5-c6-l20-24-rj-s26.md` | `work` | yes | — | 18 | `f204732713ef58720dc1abbf32ba9dfd0f4ab2a1641512ac19f71a8423d3f9db` |
| 2324 | `plans/work-p5-c6-l20-24-rl-s26.md` → `plans/archive/work-p5-c6-l20-24-rl-s26.md` | `work` | yes | — | 29 | `13a3b3a57359bbb80b60c203792981f3f08467c3ff03ea5c749510b888571133` |
| 2325 | `plans/work-p5-c6-l20-24-rn-s26.md` → `plans/archive/work-p5-c6-l20-24-rn-s26.md` | `work` | yes | — | 29 | `b9e92e204ae02b57d4ecf7a9c8110741c50e70bba60da8ca5402c898e5d5836c` |
| 2326 | `plans/work-p5-c6-l20-24-rr-s26.md` → `plans/archive/work-p5-c6-l20-24-rr-s26.md` | `work` | yes | — | 23 | `b47b5344a71f792bb6cc5bb1ca7287351d023e046e3588f0d89fa22768a168ee` |
| 2327 | `plans/work-p5-c6-l20-24-sa-s26.md` → `plans/archive/work-p5-c6-l20-24-sa-s26.md` | `work` | yes | — | 29 | `54277549e2c5b1a9fa6aa9c83940f75d336290efbe2a7e8d2395939aa11a3fa9` |
| 2328 | `plans/work-p5-c6-l20-24-sb-s26.md` → `plans/archive/work-p5-c6-l20-24-sb-s26.md` | `work` | yes | — | 29 | `5f9c7336457b3775644d55aeb97101d31d77ddd188509b98f619fcbd5791b32f` |
| 2329 | `plans/work-p5-c6-l20-24-sc-s26.md` → `plans/archive/work-p5-c6-l20-24-sc-s26.md` | `work` | yes | — | 23 | `b979fd98335402a83f7753b1cf9c11984fa76e728edc11cf4b06f7b143643e98` |
| 2330 | `plans/work-p5-c6-l20-24-sd-s26.md` → `plans/archive/work-p5-c6-l20-24-sd-s26.md` | `work` | yes | — | 29 | `ddeef1ee3941ff63cd6bc050857808dadb1809b298cb3b1988c80bfda1ded942` |
| 2331 | `plans/work-p5-c6-l20-24-se-s26.md` → `plans/archive/work-p5-c6-l20-24-se-s26.md` | `work` | yes | — | 29 | `279dee6f1b40f159d6e1e897bbb8de4d349a3d7f1f9cdc06ebac7653b0dea26c` |
| 2332 | `plans/work-p5-c6-l20-24-sf-s26.md` → `plans/archive/work-p5-c6-l20-24-sf-s26.md` | `work` | yes | — | 120 | `044ee78def083fc6ea8eb1904b73acb8869943039da9855a423ab533596c2a31` |
| 2333 | `plans/work-p5-c6-l20-24-sh-s26.md` → `plans/archive/work-p5-c6-l20-24-sh-s26.md` | `work` | yes | — | 23 | `1d5c547f221630e9e6c2b11a20ca72e1160cd411fe2a18a8c86d640612180232` |
| 2334 | `plans/work-p5-c6-l20-24-si-s26.md` → `plans/archive/work-p5-c6-l20-24-si-s26.md` | `work` | yes | — | 23 | `e65e8974b0a7cf8317360a3d89b3b846279b85ba124c275b39f1b40eb2f2565e` |
| 2335 | `plans/work-p5-c6-l20-24-sj-s26.md` → `plans/archive/work-p5-c6-l20-24-sj-s26.md` | `work` | yes | — | 123 | `2dceb6478741d1d94000872771bf76fee85a1a01c31739e95379261a32ee9a75` |
| 2336 | `plans/work-p5-c6-l20-24-sk-s26.md` → `plans/archive/work-p5-c6-l20-24-sk-s26.md` | `work` | yes | — | 23 | `b9643ff41f650e3ad5ee3fbdb786be27b51970442d4158332ceb7a8bffa1556f` |
| 2337 | `plans/work-p5-c6-l20-24-sm-s26.md` → `plans/archive/work-p5-c6-l20-24-sm-s26.md` | `work` | yes | — | 18 | `84516561942d34de272e0e3f24717d9e18b94ceb6c71ae5b99ec263832e3bc3b` |
| 2338 | `plans/work-p5-c6-l20-24-sn-s26.md` → `plans/archive/work-p5-c6-l20-24-sn-s26.md` | `work` | yes | — | 18 | `c5dac9fd1486d48cf8fba6783fef95c2135db6e9ecdf1b849448b8f785a70990` |
| 2339 | `plans/work-p5-c6-l20-24-ss-s26.md` → `plans/archive/work-p5-c6-l20-24-ss-s26.md` | `work` | yes | — | 18 | `d844407f0be0534e111ecc10a7e823c7b640f48cbe9cd91558d4770a0f25c9e4` |
| 2340 | `plans/work-p5-c6-loader-header-s26.md` → `plans/archive/work-p5-c6-loader-header-s26.md` | `work` | yes | — | 90 | `abb5c670feed0aa8862afa10b97eba03f0541fc79990ac6338a5f10f5a781a1c` |
| 2341 | `plans/work-p5-c6-loader-tests-c-s26.md` → `plans/archive/work-p5-c6-loader-tests-c-s26.md` | `work` | yes | — | 47 | `9d797ba2901e6ba516603663aad38217355c3d771e076ce8c001d211c0ba12ef` |
| 2342 | `plans/work-p5-c6-manifest-entries-u-s26.md` → `plans/archive/work-p5-c6-manifest-entries-u-s26.md` | `work` | yes | — | 55 | `c67736968e6966bbcb40d45ca54c0d6f544af73e779833ce93257cf1161c6968` |
| 2343 | `plans/work-p5-c6-matrix-s26.md` → `plans/archive/work-p5-c6-matrix-s26.md` | `work` | yes | — | 63 | `b2eef34c6f662edb9b8ac00094d396bce07bcc2bd9563216f611d1c761e94f76` |
| 2344 | `plans/work-p5-c6-mid-lines-ax-s26.md` → `plans/archive/work-p5-c6-mid-lines-ax-s26.md` | `work` | yes | — | 73 | `37889ea3abad83947fdbb764cec11a22f3376ed554fce1270a3bd8c648eafc9a` |
| 2345 | `plans/work-p5-c6-pipeline-check-s26.md` → `plans/archive/work-p5-c6-pipeline-check-s26.md` | `work` | yes | — | 37 | `6836aabb9cc1fa3c9e3235737e8dc9c559781dc2931707f827ec59b891a4c89e` |
| 2346 | `plans/work-p5-c6-tail-lines-ai-s26.md` → `plans/archive/work-p5-c6-tail-lines-ai-s26.md` | `work` | yes | — | 21 | `76d0536fc4d1e4a7c04d6686d83610dfd157fade05a544a53b1173482279d24c` |
| 2347 | `plans/work-p5-c6-testcount-verify-s26.md` → `plans/archive/work-p5-c6-testcount-verify-s26.md` | `work` | yes | — | 32 | `6585ce3ce853cfcc677ce7cf2a19cfa0ff39f507009d53935e33447316365153` |
| 2348 | `plans/work-p5-c7-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c7-criteria-exact-ad-s26.md` | `work` | yes | — | 30 | `5092ecbfa95e17a704279f27a5a863fd75ddd59bfb16257bf2a5aa46da3aa0cc` |
| 2349 | `plans/work-p5-c7-criteria-exact-ae-s26.md` → `plans/archive/work-p5-c7-criteria-exact-ae-s26.md` | `work` | yes | — | 16 | `28bb3aaed17d44c42e4e9c92813f9095914cd011ad0418942390a8ebce727338` |
| 2350 | `plans/work-p5-c7-distinct-variants-v-s26.md` → `plans/archive/work-p5-c7-distinct-variants-v-s26.md` | `work` | yes | — | 128 | `88c9c21be1529f3dbc2cef0fae62ddb7fe9ee53c75356df4be5d84320e30ccba` |
| 2351 | `plans/work-p5-c7-evidence-check-s26.md` → `plans/archive/work-p5-c7-evidence-check-s26.md` | `work` | yes | — | 88 | `8e507a348dbf6358f3ad559c0bd3fa03cee0815efd2418bb408e7163dddfe39b` |
| 2352 | `plans/work-p5-c7-evidence-facts-ck-s26.md` → `plans/archive/work-p5-c7-evidence-facts-ck-s26.md` | `work` | yes | — | 38 | `ff9defa8c39a333317278427bd2a2f14b64da7aea545014d910df71e193cdf2d` |
| 2353 | `plans/work-p5-c7-evidence-facts-cr-s26.md` → `plans/archive/work-p5-c7-evidence-facts-cr-s26.md` | `work` | yes | — | 35 | `0d9d3bfebe8bdd856195ea66cf3cf4e295c948f847c15c9a02d5806fddb00549` |
| 2354 | `plans/work-p5-c7-evidence-facts-re-s26.md` → `plans/archive/work-p5-c7-evidence-facts-re-s26.md` | `work` | yes | — | 78 | `4d44089588d1a07a2250d68fc61e04fbe75badf186c3c98656f81bee7bb0e3ea` |
| 2355 | `plans/work-p5-c7-evidence-facts-rj-s26.md` → `plans/archive/work-p5-c7-evidence-facts-rj-s26.md` | `work` | yes | — | 26 | `c8e40911334e051bd7dca09604ebf872be5ce1fe06bc7397e13e95a22754b246` |
| 2356 | `plans/work-p5-c7-evidence-facts-rl-s26.md` → `plans/archive/work-p5-c7-evidence-facts-rl-s26.md` | `work` | yes | — | 76 | `2c31fcaa50e23d834468416ab520c5e64ab84c72b068f3f1b21fc1ee2be07563` |
| 2357 | `plans/work-p5-c7-evidence-facts-sa-s26.md` → `plans/archive/work-p5-c7-evidence-facts-sa-s26.md` | `work` | yes | — | 26 | `85b387fa0d355e53c73546a6d0e51e66272d5d1fa6df079ede8e4333fac294fc` |
| 2358 | `plans/work-p5-c7-evidence-facts-sb-s26.md` → `plans/archive/work-p5-c7-evidence-facts-sb-s26.md` | `work` | yes | — | 26 | `eaab1ba37699980d4504db46e35eac21b7b297707d7c270b583e67025fbd529a` |
| 2359 | `plans/work-p5-c7-evidence-facts-sf-s26.md` → `plans/archive/work-p5-c7-evidence-facts-sf-s26.md` | `work` | yes | — | 53 | `0bae4e5ce45788431b56592d739cfba32c6d62f4a0e563c2c8c6448ee4c03978` |
| 2360 | `plans/work-p5-c7-evidence-facts-sh-s26.md` → `plans/archive/work-p5-c7-evidence-facts-sh-s26.md` | `work` | yes | — | 119 | `7ef9be1911ea134e80e596f153f3f9f15c17d1512341eb2d0627ebc8503e084c` |
| 2361 | `plans/work-p5-c7-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c7-evidence-facts-sk-s26.md` | `work` | yes | — | 50 | `601901c8da7f4f4436a6d3d3f2f0673ba9ed2c83ee186c7e2f5106a95bc5244c` |
| 2362 | `plans/work-p5-c7-evidence-facts-sn-s26.md` → `plans/archive/work-p5-c7-evidence-facts-sn-s26.md` | `work` | yes | — | 108 | `5215eaceed02358e7c929f187d55273072f5653b5b45eb33f5b3ac8d7193da8f` |
| 2363 | `plans/work-p5-c7-evidence-facts-ss-s26.md` → `plans/archive/work-p5-c7-evidence-facts-ss-s26.md` | `work` | yes | — | 46 | `a7cc16e7afb1056eb7f6b7663c068e49eb933c1b75c74086f822725bbdbeff4a` |
| 2364 | `plans/work-p5-c7-evidence-facts-tc-s26.md` → `plans/archive/work-p5-c7-evidence-facts-tc-s26.md` | `work` | yes | — | 26 | `9e495db71812d153ae00d1d199dbe8f64a027721130e1e161ec15a0e6a86f2ab` |
| 2365 | `plans/work-p5-c7-evidence-head-r-s26.md` → `plans/archive/work-p5-c7-evidence-head-r-s26.md` | `work` | yes | — | 23 | `52f81150de73bd2a577678000e00b186414c2cf21ad7e9c3680f77a9319a6b54` |
| 2366 | `plans/work-p5-c7-evidence-lines-f-s26.md` → `plans/archive/work-p5-c7-evidence-lines-f-s26.md` | `work` | yes | — | 54 | `e6ebb88a7539085354de6f94ed3ed94925a4405a794d69d82fb74415f5e02024` |
| 2367 | `plans/work-p5-c7-evidence-lines-fix-s26.md` → `plans/archive/work-p5-c7-evidence-lines-fix-s26.md` | `work` | yes | — | 153 | `174d1297d3c40e7b6e57e4c354e6d2d37f3c8745cfaf14fb786163df2e2dcc8e` |
| 2368 | `plans/work-p5-c7-evidence-lines-s26.md` → `plans/archive/work-p5-c7-evidence-lines-s26.md` | `work` | yes | — | 139 | `1bda3aedf8627d9ef5abdd30a8f8c70c753fef1a539a83398bc07c12b63a9946` |
| 2369 | `plans/work-p5-c7-evidence-sha-check-s26.md` → `plans/archive/work-p5-c7-evidence-sha-check-s26.md` | `work` | yes | — | 27 | `2580b5085ad935b511a19a05ee4d613080299eab09d64599f660f8e4a31dcab2` |
| 2370 | `plans/work-p5-c7-files-s26.md` → `plans/archive/work-p5-c7-files-s26.md` | `work` | yes | — | 40 | `e852e9d16eeec4b14f9982a978f3f5e485d01d866c9da5a52a9a2d12f9284748` |
| 2371 | `plans/work-p5-c7-footer-j-s26.md` → `plans/archive/work-p5-c7-footer-j-s26.md` | `work` | yes | — | 71 | `d6929c07909b306ace68b6776da1cb4e172a328d82184d1d42246eb456937da2` |
| 2372 | `plans/work-p5-c7-l1-16-bg-s26.md` → `plans/archive/work-p5-c7-l1-16-bg-s26.md` | `work` | yes | — | 108 | `449c06796035676c6f2ec3cc5951f9b5970daaddcf4822e2811baeb0195c8950` |
| 2373 | `plans/work-p5-c7-l1-16-bw-s26.md` → `plans/archive/work-p5-c7-l1-16-bw-s26.md` | `work` | yes | — | 103 | `73d23d0faa4c20229638e5996ed54e66e09a2145c653274c81f3a1fd5b4e976c` |
| 2374 | `plans/work-p5-c7-l1-16-by-s26.md` → `plans/archive/work-p5-c7-l1-16-by-s26.md` | `work` | yes | — | 246 | `4603da4b01dd2893e2330f21df5e893109971f7574027de4a8785478c4114424` |
| 2375 | `plans/work-p5-c7-l1-16-cf-s26.md` → `plans/archive/work-p5-c7-l1-16-cf-s26.md` | `work` | yes | — | 46 | `cc39b271f77276c0cdd7907bfb827eb29838506fb2492ff16032b5ca069ba4e6` |
| 2376 | `plans/work-p5-c7-l1-16-de-s26.md` → `plans/archive/work-p5-c7-l1-16-de-s26.md` | `work` | yes | — | 108 | `216c8376a5649ea6a2f71cad8caa7334e749d40051a7b15a94734972be232e00` |
| 2377 | `plans/work-p5-c7-l1-16-dh-s26.md` → `plans/archive/work-p5-c7-l1-16-dh-s26.md` | `work` | yes | — | 214 | `94c3df25a44e8c656639c32c190fd956280250448f01367b993b0d774b3f1f19` |
| 2378 | `plans/work-p5-c7-l1-16-ea-s26.md` → `plans/archive/work-p5-c7-l1-16-ea-s26.md` | `work` | yes | — | 82 | `3be96b0684caf41ec06e6901fd8c8a7d3da737735e9c97d7598664a5b06c7748` |
| 2379 | `plans/work-p5-c7-l1-16-ee-s26.md` → `plans/archive/work-p5-c7-l1-16-ee-s26.md` | `work` | yes | — | 46 | `5b6947d5c96cdd1b0af6fd5da73cff5bebc671140717952afa49b28b247f77a3` |
| 2380 | `plans/work-p5-c7-l1-16-eo-s26.md` → `plans/archive/work-p5-c7-l1-16-eo-s26.md` | `work` | yes | — | 46 | `ee4df23a3cce7286955c66c047b315c642f8855d1ccbd6219a4eddc9e591db57` |
| 2381 | `plans/work-p5-c7-l1-16-fa-s26.md` → `plans/archive/work-p5-c7-l1-16-fa-s26.md` | `work` | yes | — | 210 | `f5f24b7197c3d9b74056fe1994c017fcf1757abb5b3a0841b3ce703ced6d1a71` |
| 2382 | `plans/work-p5-c7-l1-16-ff-s26.md` → `plans/archive/work-p5-c7-l1-16-ff-s26.md` | `work` | yes | — | 29 | `735523f130fefc6668f3b1caf049cc3d09d3ec3d4aaffceff09aa382d44ee663` |
| 2383 | `plans/work-p5-c7-l1-16-fo-s26.md` → `plans/archive/work-p5-c7-l1-16-fo-s26.md` | `work` | yes | — | 46 | `58cbb6982c8714741495bc331ea998d15fbd57b1f4e248e7b51334c9e830a4ca` |
| 2384 | `plans/work-p5-c7-l1-16-gc-s26.md` → `plans/archive/work-p5-c7-l1-16-gc-s26.md` | `work` | yes | — | 108 | `e9f4ca13644e149c79038f6c43931918f85625c1d8c085d1c4cc645c51be7ccf` |
| 2385 | `plans/work-p5-c7-l1-16-hj-s26.md` → `plans/archive/work-p5-c7-l1-16-hj-s26.md` | `work` | yes | — | 29 | `337498f66d332a54ce3cb34a67651b2ad6fcc597e7b24efa08c227ca5633d966` |
| 2386 | `plans/work-p5-c7-l1-16-qu-s26.md` → `plans/archive/work-p5-c7-l1-16-qu-s26.md` | `work` | yes | — | 63 | `e0361f132a51fa51bb458f9c9d83c35ee9a869e3099f3c9c887378ade3c3f2ec` |
| 2387 | `plans/work-p5-c7-l1-16-re-s26.md` → `plans/archive/work-p5-c7-l1-16-re-s26.md` | `work` | yes | — | 87 | `fd613a6fb25237f203088fabd6fd8e230f65d205cf8046415cfe2413cb7d6678` |
| 2388 | `plans/work-p5-c7-l1-16-rg-s26.md` → `plans/archive/work-p5-c7-l1-16-rg-s26.md` | `work` | yes | — | 31 | `f86d09a145013491356e176d902647b9986ede00bbf13b5d5178654cb41e3e7f` |
| 2389 | `plans/work-p5-c7-l1-16-sa-s26.md` → `plans/archive/work-p5-c7-l1-16-sa-s26.md` | `work` | yes | — | 34 | `6a5c38df91370d5b95fe5a06262d4221110e7019caf4501911767c6c4cb88097` |
| 2390 | `plans/work-p5-c7-l1-16-sd-s26.md` → `plans/archive/work-p5-c7-l1-16-sd-s26.md` | `work` | yes | — | 40 | `bc790da60447e9a4161f4b403b4335a0133379d4849856ba479dd585280325e7` |
| 2391 | `plans/work-p5-c7-l1-16-se-s26.md` → `plans/archive/work-p5-c7-l1-16-se-s26.md` | `work` | yes | — | 98 | `d54a1445dc7e2428820f3802c2816a85e828d164e38fd4e07d2f656899d8b913` |
| 2392 | `plans/work-p5-c7-l1-16-sl-s26.md` → `plans/archive/work-p5-c7-l1-16-sl-s26.md` | `work` | yes | — | 47 | `e12317353d9823f7b3c34454067268a513a7b2ddedbbb3e529bc2e2419aac799` |
| 2393 | `plans/work-p5-c7-l1-16-sm-s26.md` → `plans/archive/work-p5-c7-l1-16-sm-s26.md` | `work` | yes | — | 261 | `fb5da744e8f4d0413f102ac7cca1ba4455201956881fe5f95b87fb9fd2c8b37b` |
| 2394 | `plans/work-p5-c7-manifest-diff-ab-s26.md` → `plans/archive/work-p5-c7-manifest-diff-ab-s26.md` | `work` | yes | — | 68 | `818e99ed8c0618f5d6596325190b4226ce51dcfbfe733645d35687e9a14853cf` |
| 2395 | `plans/work-p5-c7-manifest-entries-ag-s26.md` → `plans/archive/work-p5-c7-manifest-entries-ag-s26.md` | `work` | yes | — | 54 | `021d75c4d1c3629d3d9144e87c9ae87e09fd6dba089b384a2a2821c07242bf76` |
| 2396 | `plans/work-p5-c7-opt-out-tests-c-fix-s26.md` → `plans/archive/work-p5-c7-opt-out-tests-c-fix-s26.md` | `work` | yes | — | 36 | `c5ad45f6435fe467481568ca1920e2521a75589a1c4dca949b38a381b06c8fa5` |
| 2397 | `plans/work-p5-c7-opt-out-tests-c-s26.md` → `plans/archive/work-p5-c7-opt-out-tests-c-s26.md` | `work` | yes | — | 27 | `44b3fa8279d4c1566d57edef2e0d4d2ecc40d14389de9b4c5c5a48a8be3f9a09` |
| 2398 | `plans/work-p5-c7-optin-q-s26.md` → `plans/archive/work-p5-c7-optin-q-s26.md` | `work` | yes | — | 17 | `8c880a8fdd3ac6f5451c1429b50797e7b3678b885be35a052ea4706aa7f63a1e` |
| 2399 | `plans/work-p5-c7-optout-claims-fix-s26.md` → `plans/archive/work-p5-c7-optout-claims-fix-s26.md` | `work` | yes | — | 94 | `1c33c81e457bf763f154b158a523b91fb479baf9ef01a4ca4780a96e6a03df6e` |
| 2400 | `plans/work-p5-c7-optout-exit-s26.md` → `plans/archive/work-p5-c7-optout-exit-s26.md` | `work` | yes | — | 61 | `97b8d8b8d78103c7fc6705d0e419b047d8ee8efb373caa4405e08482341f3c11` |
| 2401 | `plans/work-p5-c7-review-status-s26.md` → `plans/archive/work-p5-c7-review-status-s26.md` | `work` | yes | — | 28 | `5a2bf7cb9b1ce5d757d1831b7c4c33ed8bb1773c46438a56cc35b57f8c3f6b8e` |
| 2402 | `plans/work-p5-c7-selfcheck-tests-c-s26.md` → `plans/archive/work-p5-c7-selfcheck-tests-c-s26.md` | `work` | yes | — | 99 | `27f7cdb88cfe73595a80e0abf5908f6692bceaebfdf6ac435bbc6ec0de8d69f6` |
| 2403 | `plans/work-p5-c7-snapshot-copies-s-s26.md` → `plans/archive/work-p5-c7-snapshot-copies-s-s26.md` | `work` | yes | — | 15 | `85f3bb88b487f0319fedf48c4c98efd3dd9ebd8ba11edac58542fe25338c87f1` |
| 2404 | `plans/work-p5-c7-status-check-fix-s26.md` → `plans/archive/work-p5-c7-status-check-fix-s26.md` | `work` | yes | — | 115 | `56fb72437e1bc57071d7e735930caa938e0cb8f09d34885470526a4ebace54b8` |
| 2405 | `plans/work-p5-c7-status-claims-s26.md` → `plans/archive/work-p5-c7-status-claims-s26.md` | `work` | yes | — | 40 | `63f1d4077faa32e0b541ff40fd7230edd8cfcca4ea31217f4816d1034a1930c8` |
| 2406 | `plans/work-p5-c7-status-fix-s25.md` → `plans/archive/work-p5-c7-status-fix-s25.md` | `work` | yes | — | 49 | `eaee58a55053d18ffb09962acb7a8b2d5ded65f17bd53c1534402839b39ebd15` |
| 2407 | `plans/work-p5-c7-status-s25.md` → `plans/archive/work-p5-c7-status-s25.md` | `work` | yes | — | 22 | `237cf5f8cf3ac1d052967c8e184a78e23722c0005ffa899d2e63a4d3dbbc3434` |
| 2408 | `plans/work-p5-c7-status-verify-s26.md` → `plans/archive/work-p5-c7-status-verify-s26.md` | `work` | yes | — | 28 | `15e4216d60f55943877990f2c7c1e026413858ab2d2208ca241546228095606f` |
| 2409 | `plans/work-p5-c7-tail-lines-ai-s26.md` → `plans/archive/work-p5-c7-tail-lines-ai-s26.md` | `work` | yes | — | 67 | `c0920e1feb0fef526ba22e83a671208894f4b6d0fa24543b2f97c89777da83b0` |
| 2410 | `plans/work-p5-c8-approval-facts-bp-s26.md` → `plans/archive/work-p5-c8-approval-facts-bp-s26.md` | `work` | yes | — | 52 | `c6a3d58435b8d7afde5d0d975a9099f66e651fc1fbcdd903564414b3e9b47048` |
| 2411 | `plans/work-p5-c8-approval-status-fix-s26.md` → `plans/archive/work-p5-c8-approval-status-fix-s26.md` | `work` | yes | — | 247 | `216db7fc8f6b030bc7d4d3169c962dc5324241dded8a9eaba370a728c9d231f3` |
| 2412 | `plans/work-p5-c8-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c8-criteria-exact-aa-s26.md` | `work` | yes | — | 114 | `ceac8c27b60fe467677e5b1fd15ad3ead2dc9c378ba2500b213ceeb5c89c40a8` |
| 2413 | `plans/work-p5-c8-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c8-criteria-exact-ad-s26.md` | `work` | yes | — | 38 | `fb3f7d58da47e4f6b6028e3e20fb995411aee367a579921775bc9fc7cd5e2077` |
| 2414 | `plans/work-p5-c8-evidence-facts-cx-s26.md` → `plans/archive/work-p5-c8-evidence-facts-cx-s26.md` | `work` | yes | — | 35 | `fd3eb975dbfaa3cf6215e9eeb5ccab1a101b2401f93a5d704d2297b2f9942a3a` |
| 2415 | `plans/work-p5-c8-evidence-facts-dd-s26.md` → `plans/archive/work-p5-c8-evidence-facts-dd-s26.md` | `work` | yes | — | 36 | `2ed28d292c721fa2fff7ef1349c5a25c4abb6d4593a2a4b9a67ce0bb22522bb2` |
| 2416 | `plans/work-p5-c8-evidence-facts-dg-s26.md` → `plans/archive/work-p5-c8-evidence-facts-dg-s26.md` | `work` | yes | — | 36 | `951163b0458795dd93d6edbc68e11fbe995bf1a3c37688d4a12547255b4d62dd` |
| 2417 | `plans/work-p5-c8-evidence-facts-du-s26.md` → `plans/archive/work-p5-c8-evidence-facts-du-s26.md` | `work` | yes | — | 37 | `30d89c82e317d1537ab715d665fbf7bfc6d69584d3053b47c6ca9a4f260f65f8` |
| 2418 | `plans/work-p5-c8-evidence-facts-en-s26.md` → `plans/archive/work-p5-c8-evidence-facts-en-s26.md` | `work` | yes | — | 36 | `413ad8f3394171132fdca60e3f43755b1950292dcbd04fa9c5438f40de61bfd5` |
| 2419 | `plans/work-p5-c8-evidence-facts-fi-s26.md` → `plans/archive/work-p5-c8-evidence-facts-fi-s26.md` | `work` | yes | — | 38 | `57ef7b453ff223eb8509a1d7558dd88585c9b7296c26a7c8c64ba5f773c91de3` |
| 2420 | `plans/work-p5-c8-evidence-facts-ss-s26.md` → `plans/archive/work-p5-c8-evidence-facts-ss-s26.md` | `work` | yes | — | 22 | `411bd984245af3cbdc3bffcd9e30e98e48dd37e1cf46701bbefffdd8d3568106` |
| 2421 | `plans/work-p5-c8-evidence-header-s26.md` → `plans/archive/work-p5-c8-evidence-header-s26.md` | `work` | yes | — | 102 | `a1bafcd27bbfdf8d14c4306a86c711ec6be88e76cc8f7fe21fe07de7f043255d` |
| 2422 | `plans/work-p5-c8-evidence-heads-r-fix-s26.md` → `plans/archive/work-p5-c8-evidence-heads-r-fix-s26.md` | `work` | yes | — | 65 | `75df35cfb734c175f0c9b549ddb6b9f5f9a62254fd9a1fb824fa421b4d331260` |
| 2423 | `plans/work-p5-c8-evidence-heads-r-s26.md` → `plans/archive/work-p5-c8-evidence-heads-r-s26.md` | `work` | yes | — | 65 | `b5a7072912986809a75ae5fdfd54de26a167ed0ea2164521d6155e38a4493702` |
| 2424 | `plans/work-p5-c8-evidence-lines-f-s26.md` → `plans/archive/work-p5-c8-evidence-lines-f-s26.md` | `work` | yes | — | 24 | `6dfc9e4d1d2b3a0470ef806f14c3abb1a88183ea5e7f94acfafaa81d5eccd36a` |
| 2425 | `plans/work-p5-c8-evidence-sha-s26.md` → `plans/archive/work-p5-c8-evidence-sha-s26.md` | `work` | yes | — | 42 | `b3986656aff3fb37e46a4c80579c8bfdf55025ff0c1d483958e27e893ae5ff75` |
| 2426 | `plans/work-p5-c8-evidence-verify-bv-s26.md` → `plans/archive/work-p5-c8-evidence-verify-bv-s26.md` | `work` | yes | — | 46 | `cc8943ceb6f33b04188b350534c0259d96d7e8297d4a6f8790125dedb18f6a97` |
| 2427 | `plans/work-p5-c8-files-s26.md` → `plans/archive/work-p5-c8-files-s26.md` | `work` | yes | — | 15 | `a619a216239e829937c202ea147c65a258e7a9078ed2b51c1a1229e020b8607b` |
| 2428 | `plans/work-p5-c8-green-full-az-s26.md` → `plans/archive/work-p5-c8-green-full-az-s26.md` | `work` | yes | — | 91 | `a58b2691c58e04bcae92d260322e2e4225ca435382c9a16882567a8c817e1bd3` |
| 2429 | `plans/work-p5-c8-green-header-e-s26.md` → `plans/archive/work-p5-c8-green-header-e-s26.md` | `work` | yes | — | 49 | `71feb514f709bd8b366d1985d871fb02ae56c31ac13792a282fe1b9bb295d6ab` |
| 2430 | `plans/work-p5-c8-green-l1-11-bu-s26.md` → `plans/archive/work-p5-c8-green-l1-11-bu-s26.md` | `work` | yes | — | 105 | `d70da602d7fde323d21b8bbcec20a23644e639a6ff429c0cf03dfe92c7e79a03` |
| 2431 | `plans/work-p5-c8-green-l1-11-ck-s26.md` → `plans/archive/work-p5-c8-green-l1-11-ck-s26.md` | `work` | yes | — | 52 | `dd9a9afaf974fbf6f7b559e498be80e9de1ae869a6b0609d54ff4fcfc6e9b2c9` |
| 2432 | `plans/work-p5-c8-green-l1-11-sa-s26.md` → `plans/archive/work-p5-c8-green-l1-11-sa-s26.md` | `work` | yes | — | 211 | `e8ad2330bd959462761a5d8f10871af780582f2e50c7791a8ecc04533a49c1f2` |
| 2433 | `plans/work-p5-c8-manifest-entries-u-fix-s26.md` → `plans/archive/work-p5-c8-manifest-entries-u-fix-s26.md` | `work` | yes | — | 86 | `3db37ee81541285fa47ccea1dd2f62a30b6d2ca32e12bc53d72cdf4963e1b6c2` |
| 2434 | `plans/work-p5-c8-manifest-entries-u-s26.md` → `plans/archive/work-p5-c8-manifest-entries-u-s26.md` | `work` | yes | — | 84 | `9790e751d03228ce01ef3f9dd7bf097bfd77fd74dceb68b58241d9b3973c79b7` |
| 2435 | `plans/work-p5-c8-ready-final-note-s24.md` → `plans/archive/work-p5-c8-ready-final-note-s24.md` | `work` | yes | — | 20 | `d5b188be5e3f56fce73af8744cb0bbb96ba9d5b203ee8c246d2c7e8e296552be` |
| 2436 | `plans/work-p5-c8-red-content-w-s26.md` → `plans/archive/work-p5-c8-red-content-w-s26.md` | `work` | yes | — | 70 | `0790d71d07a4425a0a94a653983816027cb948bb3fe82e2f24dcd3ef260f0da7` |
| 2437 | `plans/work-p5-c8-red-l1-19-bh-s26.md` → `plans/archive/work-p5-c8-red-l1-19-bh-s26.md` | `work` | yes | — | 93 | `6948b0e0cbf6b1826eb04f9a45d8b94f3fe493e3ee148396f3db59739dd950b0` |
| 2438 | `plans/work-p5-c8-red-l1-19-bq-s26.md` → `plans/archive/work-p5-c8-red-l1-19-bq-s26.md` | `work` | yes | — | 107 | `dd519de07c281be6c176856967fde34665fe6568b46b88addd62f5595d615b48` |
| 2439 | `plans/work-p5-c8-red-l1-19-bu-s26.md` → `plans/archive/work-p5-c8-red-l1-19-bu-s26.md` | `work` | yes | — | 109 | `e49be159e2d86c5c6272f819a1f42ca12ec54b04fccbf7be05b16f413cccdf0b` |
| 2440 | `plans/work-p5-c8-red-l1-19-ce-s26.md` → `plans/archive/work-p5-c8-red-l1-19-ce-s26.md` | `work` | yes | — | 49 | `cfe4e4317d52368249644b0f4e9da399f18a1c78a6bd7c00eb157bda8fcc8285` |
| 2441 | `plans/work-p5-c8-red-l1-20-bk-fix-s26.md` → `plans/archive/work-p5-c8-red-l1-20-bk-fix-s26.md` | `work` | yes | — | 208 | `e15f4bfd7e4c84a44390c62fef1d890391fd0eb46c215a4f57619028dc444211` |
| 2442 | `plans/work-p5-c8-red-l1-40-cn-s26.md` → `plans/archive/work-p5-c8-red-l1-40-cn-s26.md` | `work` | yes | — | 53 | `54373476cca452104ab90bcfea346856b834efdaf577474cf165311554277a1a` |
| 2443 | `plans/work-p5-c8-red-l1-60-db-s26.md` → `plans/archive/work-p5-c8-red-l1-60-db-s26.md` | `work` | yes | — | 60 | `40f9723603bd8a6fd58cb9d26cf51ec848395d668ab95e62464d00b83cea5604` |
| 2444 | `plans/work-p5-c8-red-l120-160-bn-fix-s26.md` → `plans/archive/work-p5-c8-red-l120-160-bn-fix-s26.md` | `work` | yes | — | 61 | `521fc0e4490d239f5d71ae8ee02e27642815b39feea6c9ddf3c065400fe255c0` |
| 2445 | `plans/work-p5-c8-red-l120-160-bn-s26.md` → `plans/archive/work-p5-c8-red-l120-160-bn-s26.md` | `work` | yes | — | 143 | `29d470895c3db5932ca753647d52a19f2ea542b40462e68b3d89e127668ffe6f` |
| 2446 | `plans/work-p5-c8-red-l120-160-by-s26.md` → `plans/archive/work-p5-c8-red-l120-160-by-s26.md` | `work` | yes | — | 54 | `a3b96ec5764915dff094564d8456b819bccd5b79960adc8d2c6082ba42b18a55` |
| 2447 | `plans/work-p5-c8-red-l121-160-co-s26.md` → `plans/archive/work-p5-c8-red-l121-160-co-s26.md` | `work` | yes | — | 241 | `fd5cd755f8f914a064a1706259edc33070ecc2fb236ff0fabdd42263a0760623` |
| 2448 | `plans/work-p5-c8-red-l121-180-lm-s26.md` → `plans/archive/work-p5-c8-red-l121-180-lm-s26.md` | `work` | yes | — | 90 | `58df2bb669d0231ff6017c34247a73d52c13c1ad9a92f528ebb6c3d99916f054` |
| 2449 | `plans/work-p5-c8-red-l161-200-cp-s26.md` → `plans/archive/work-p5-c8-red-l161-200-cp-s26.md` | `work` | yes | — | 285 | `df6d2aeb19047497e5a806a6cecf2a9c33f75cda2bf736288cab0b9c6bf792e6` |
| 2450 | `plans/work-p5-c8-red-l161-200-ct-s26.md` → `plans/archive/work-p5-c8-red-l161-200-ct-s26.md` | `work` | yes | — | 70 | `92101264713e1990e023f336013907441029138e339c66c97a922cacd8a0e472` |
| 2451 | `plans/work-p5-c8-red-l20-60-bt-s26.md` → `plans/archive/work-p5-c8-red-l20-60-bt-s26.md` | `work` | yes | — | 274 | `97c23285d7a531461c032df6a4c3572fef080322dd8690e99a4487f4f6bb8dc2` |
| 2452 | `plans/work-p5-c8-red-l20-60-cb-s26.md` → `plans/archive/work-p5-c8-red-l20-60-cb-s26.md` | `work` | yes | — | 71 | `9af7682e63a63233a3be27035e92aada299ab24c13dfdc141160f7ed308740a7` |
| 2453 | `plans/work-p5-c8-red-l20-60-mv-s26.md` → `plans/archive/work-p5-c8-red-l20-60-mv-s26.md` | `work` | yes | — | 206 | `2beb32869bd823cdba2f4466cd4b2bf36e4801a8dbc9c4310e864be4d1d51f58` |
| 2454 | `plans/work-p5-c8-red-l20-60-pd-s26.md` → `plans/archive/work-p5-c8-red-l20-60-pd-s26.md` | `work` | yes | — | 71 | `c1cd474e8125f0dcf932dd8536e9d6b358a66ed2903fffc112ff85521748c662` |
| 2455 | `plans/work-p5-c8-red-l20-60-qf-s26.md` → `plans/archive/work-p5-c8-red-l20-60-qf-s26.md` | `work` | yes | — | 148 | `90ce4e5cfcb6a605164c94e883d0708e3897e094d8794a2874048cea372b5f7a` |
| 2456 | `plans/work-p5-c8-red-l20-60-qv-s26.md` → `plans/archive/work-p5-c8-red-l20-60-qv-s26.md` | `work` | yes | — | 72 | `9b9258d03d93c34dfdcf0f4951bb248fc2d51dded6a9b294d0da5627b04ea102` |
| 2457 | `plans/work-p5-c8-red-l20-60-rn-s26.md` → `plans/archive/work-p5-c8-red-l20-60-rn-s26.md` | `work` | yes | — | 72 | `014ef1e8c9e86b776966798b924c78deef150d544ff7a69b77fdeb4a2ae6b132` |
| 2458 | `plans/work-p5-c8-red-l20-60-rr-s26.md` → `plans/archive/work-p5-c8-red-l20-60-rr-s26.md` | `work` | yes | — | 65 | `ac57d9016e85cda1242ba63a06bdba405e44f9ae09d1ca938ba0424f8cd8126a` |
| 2459 | `plans/work-p5-c8-red-l20-60-rs-s26.md` → `plans/archive/work-p5-c8-red-l20-60-rs-s26.md` | `work` | yes | — | 65 | `302083240a88b000b6f8b9c3b6b336578e1406f93eb92e2326df02ef24da5c5a` |
| 2460 | `plans/work-p5-c8-red-l20-60-rt-s26.md` → `plans/archive/work-p5-c8-red-l20-60-rt-s26.md` | `work` | yes | — | 148 | `bd3020e3ba35da5a28b2c6d60f860190c8a0baac37e85c159cc37015d1857a14` |
| 2461 | `plans/work-p5-c8-red-l20-60-sa-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sa-s26.md` | `work` | yes | — | 148 | `e81c07146d3b2f6a3464d8759f011e50a8121c5c5252e7916d8107b733209523` |
| 2462 | `plans/work-p5-c8-red-l20-60-sb-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sb-s26.md` | `work` | yes | — | 148 | `c16f74abc37bc4920d60a73fe4321d9f9808beb6dfd0d4ef77fd9c70fad494a7` |
| 2463 | `plans/work-p5-c8-red-l20-60-sc-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sc-s26.md` | `work` | yes | — | 65 | `367d6bfbb1ec677994df5a7c21b25ed05d864b1ac32ab8951db9399889b5daa1` |
| 2464 | `plans/work-p5-c8-red-l20-60-sd-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sd-s26.md` | `work` | yes | — | 65 | `5ba94b818a437ce501a075ebf6d7b48b53709212243696bd1722bd9bd2a666c9` |
| 2465 | `plans/work-p5-c8-red-l20-60-se-s26.md` → `plans/archive/work-p5-c8-red-l20-60-se-s26.md` | `work` | yes | — | 72 | `a06f9be041b26cb5b8ae54552f770166cc09b2354ee809d5aa28e2af89ff18c0` |
| 2466 | `plans/work-p5-c8-red-l20-60-sf-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sf-s26.md` | `work` | yes | — | 67 | `73f5f7c2753f22f63fca6a3d30cd9be546cc86bac068dae97aa84a75d7d29a7e` |
| 2467 | `plans/work-p5-c8-red-l20-60-sg-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sg-s26.md` | `work` | yes | — | 54 | `01a25ab37386fd155a8e9a87bf10c95b4f2961db4b69fe920117af24368f9706` |
| 2468 | `plans/work-p5-c8-red-l20-60-sh-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sh-s26.md` | `work` | yes | — | 65 | `fcfed2c47bf69794979ca02c78a10c86a1855a2f62ac6a547681f7deafe43ab6` |
| 2469 | `plans/work-p5-c8-red-l20-60-si-s26.md` → `plans/archive/work-p5-c8-red-l20-60-si-s26.md` | `work` | yes | — | 65 | `cbb256a66bf92299ee5668dab6cd04a77340b2319f66d4877fd7bbd0e97b7cfb` |
| 2470 | `plans/work-p5-c8-red-l20-60-sj-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sj-s26.md` | `work` | yes | — | 67 | `a3ea0274842d620a7ccbee9145e61c9cb0d34b632411cf9343f578d856d67f54` |
| 2471 | `plans/work-p5-c8-red-l20-60-sk-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sk-s26.md` | `work` | yes | — | 65 | `08d296656d3aa601e9ff5fe6035938e147541a55aaebe1ea73967289de842afe` |
| 2472 | `plans/work-p5-c8-red-l20-60-sl-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sl-s26.md` | `work` | yes | — | 54 | `23ee4c3f501e864eaa207a2613ae8861d443b26ff81c0a7fb989bb2fc0c062f4` |
| 2473 | `plans/work-p5-c8-red-l20-60-sm-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sm-s26.md` | `work` | yes | — | 210 | `89a734870b11296467d9891ffbd7c2bb3ff0b7f3855ac50008f22e1cb96de35c` |
| 2474 | `plans/work-p5-c8-red-l20-60-sn-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sn-s26.md` | `work` | yes | — | 148 | `525168e7790d33e297e85c447be058a48da8843bc211b489edaa393f79f09f34` |
| 2475 | `plans/work-p5-c8-red-l20-60-sp-s26.md` → `plans/archive/work-p5-c8-red-l20-60-sp-s26.md` | `work` | yes | — | 54 | `12f9016068233bd8bf1f8688894f7d4d088f494d1106f325191eda2638d05668` |
| 2476 | `plans/work-p5-c8-red-l20-60-su-s26.md` → `plans/archive/work-p5-c8-red-l20-60-su-s26.md` | `work` | yes | — | 148 | `51f7abb82e2ce7767db7fd3a59ed6850f172153b2b48dea33cbae7b798208c9d` |
| 2477 | `plans/work-p5-c8-red-l20-60-ta-s26.md` → `plans/archive/work-p5-c8-red-l20-60-ta-s26.md` | `work` | yes | — | 65 | `49326ccf3e3a6fd9e815654cb130444f7a021f8392a0729dd3218059b16b247e` |
| 2478 | `plans/work-p5-c8-red-l200-250-ba-fix-s26.md` → `plans/archive/work-p5-c8-red-l200-250-ba-fix-s26.md` | `work` | yes | — | 117 | `da854b67de93b7da387f6e02bdcd27e6bd155228a6f7ae4711203509e663d543` |
| 2479 | `plans/work-p5-c8-red-l200-250-ba-s26.md` → `plans/archive/work-p5-c8-red-l200-250-ba-s26.md` | `work` | yes | — | 123 | `74cccf98a87248ac7d7f839ce46934c06de41160d314133b378dec1a674508b7` |
| 2480 | `plans/work-p5-c8-red-l200-250-bp-s26.md` → `plans/archive/work-p5-c8-red-l200-250-bp-s26.md` | `work` | yes | — | 142 | `5c233a8c09e33a6026ecb39747c98ed7fde602d2f04be825379db5dbac217444` |
| 2481 | `plans/work-p5-c8-red-l40-80-be-s26.md` → `plans/archive/work-p5-c8-red-l40-80-be-s26.md` | `work` | yes | — | 67 | `36bfb995ffa58cd336e0ae062a457a50a5e972dcc57d6b2b51f3e779faf40fc6` |
| 2482 | `plans/work-p5-c8-red-l61-120-bj-s26.md` → `plans/archive/work-p5-c8-red-l61-120-bj-s26.md` | `work` | yes | — | 285 | `c11c75d035fee8717ea2436c6e2b6d920303749654e42e68c1b5574b2d125f71` |
| 2483 | `plans/work-p5-c8-red-l61-120-bs-s26.md` → `plans/archive/work-p5-c8-red-l61-120-bs-s26.md` | `work` | yes | — | 73 | `ffd4a4837e5b7f0fe78ae7af96cde7e1b44821db85bf11f610270c226caa9094` |
| 2484 | `plans/work-p5-c8-red-l61-120-bv-s26.md` → `plans/archive/work-p5-c8-red-l61-120-bv-s26.md` | `work` | yes | — | 297 | `3fc0469b288b41b86dcd0ada6a85436408ea049cfa7431f5564625b3da1472fa` |
| 2485 | `plans/work-p5-c8-red-l61-120-cw-s26.md` → `plans/archive/work-p5-c8-red-l61-120-cw-s26.md` | `work` | yes | — | 562 | `4c12391473ccb25f73aa8249a54e6a133c8fe9f6dc252288f5be8014d4b2c183` |
| 2486 | `plans/work-p5-c8-red-l61-120-ea-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ea-s26.md` | `work` | yes | — | 90 | `5f2e2740d898e3e9c63448e6b9aacde3e9bc9de52ae162004bfd7726f5e10350` |
| 2487 | `plans/work-p5-c8-red-l61-120-gy-s26.md` → `plans/archive/work-p5-c8-red-l61-120-gy-s26.md` | `work` | yes | — | 90 | `38a4cb244eecbbafdd7dd0efc3dccc7a4069dbad9eed6ab41b21e5387bac1289` |
| 2488 | `plans/work-p5-c8-red-l61-120-he-s26.md` → `plans/archive/work-p5-c8-red-l61-120-he-s26.md` | `work` | yes | — | 291 | `48c341793f02e03954cdfb5936e54dc8978efa31bc8abb6659c000347dbc5865` |
| 2489 | `plans/work-p5-c8-red-l61-120-hm-s26.md` → `plans/archive/work-p5-c8-red-l61-120-hm-s26.md` | `work` | yes | — | 291 | `32476af560a7c68dd46fddab16bbf2c7578511ac30cc726bbc66add91ba30fe1` |
| 2490 | `plans/work-p5-c8-red-l61-120-hz-s26.md` → `plans/archive/work-p5-c8-red-l61-120-hz-s26.md` | `work` | yes | — | 90 | `e2b7d01a5878c99e96378d51d06f4ee8f6f5fdd966e7824981fabec63c627c84` |
| 2491 | `plans/work-p5-c8-red-l61-120-ib-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ib-s26.md` | `work` | yes | — | 73 | `192a9c8e5d4ea81655fb7254f1d1d48fba565feb80fc0aaf28c0e61dbe601c50` |
| 2492 | `plans/work-p5-c8-red-l61-120-in-s26.md` → `plans/archive/work-p5-c8-red-l61-120-in-s26.md` | `work` | yes | — | 90 | `e5d7048b4a6e3440f31ae2b4d115ea8759d1171477629e1c404236b4f5418ee2` |
| 2493 | `plans/work-p5-c8-red-l61-120-iv-s26.md` → `plans/archive/work-p5-c8-red-l61-120-iv-s26.md` | `work` | yes | — | 291 | `3fd59f0187dfc2c4cef7dca8982d615622e5a25cb2d067f8074580adb772c87b` |
| 2494 | `plans/work-p5-c8-red-l61-120-je-s26.md` → `plans/archive/work-p5-c8-red-l61-120-je-s26.md` | `work` | yes | — | 176 | `4c2cb2b39d4b1a79172d930bfc7732026996d094234a841da9bdc839a26b7e10` |
| 2495 | `plans/work-p5-c8-red-l61-120-jf-s26.md` → `plans/archive/work-p5-c8-red-l61-120-jf-s26.md` | `work` | yes | — | 90 | `e4dd4ec24a3de017bd5bf24d2b13468e9882328c6d747a2be41b30763769f606` |
| 2496 | `plans/work-p5-c8-red-l61-120-jk-s26.md` → `plans/archive/work-p5-c8-red-l61-120-jk-s26.md` | `work` | yes | — | 312 | `1b672c55e30f9e29f87333429bce708e6c87351c1dbd15a21a44297ad392545f` |
| 2497 | `plans/work-p5-c8-red-l61-120-ju-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ju-s26.md` | `work` | yes | — | 90 | `63160f05fdaf34ff0dd95eda83d7ff343fcec490871eb1811db7e02dc288467b` |
| 2498 | `plans/work-p5-c8-red-l61-120-ka-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ka-s26.md` | `work` | yes | — | 73 | `f7921b4f1297ab9bad498134c94adbc48c00b5c0c0dc213b3845291c601eae3a` |
| 2499 | `plans/work-p5-c8-red-l61-120-kd-s26.md` → `plans/archive/work-p5-c8-red-l61-120-kd-s26.md` | `work` | yes | — | 176 | `0702510207108c05b4dbda76113772bc766c5c586c70a8c97e9b04c02be75a5c` |
| 2500 | `plans/work-p5-c8-red-l61-120-kg-s26.md` → `plans/archive/work-p5-c8-red-l61-120-kg-s26.md` | `work` | yes | — | 318 | `1c357b35546854295d2e5ef04b653a08f536d33425ddebb2582e6b310a53032e` |
| 2501 | `plans/work-p5-c8-red-l61-120-kh-s26.md` → `plans/archive/work-p5-c8-red-l61-120-kh-s26.md` | `work` | yes | — | 200 | `9a1dd8fbbc449d2c785e4c1d063449d78e168bc9bab6ec9e92b2a8ca7a98b092` |
| 2502 | `plans/work-p5-c8-red-l61-120-ki-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ki-s26.md` | `work` | yes | — | 200 | `811b4c5870b4015e9d78fdf220a04cb7d64d8658fde741dd90cc63727bd086cc` |
| 2503 | `plans/work-p5-c8-red-l61-120-kj-s26.md` → `plans/archive/work-p5-c8-red-l61-120-kj-s26.md` | `work` | yes | — | 291 | `7e5204883b95ca16697d87c3558f9166f8b985c4004dab1cb90660760cdc2a51` |
| 2504 | `plans/work-p5-c8-red-l61-120-kn-s26.md` → `plans/archive/work-p5-c8-red-l61-120-kn-s26.md` | `work` | yes | — | 73 | `18f6dab8360e4643a79016cbf28c5c7198eb7b5131e1eedda7742355d1fd51cc` |
| 2505 | `plans/work-p5-c8-red-l61-120-lg-s26.md` → `plans/archive/work-p5-c8-red-l61-120-lg-s26.md` | `work` | yes | — | 200 | `39c0146be17abc07b52f0322cbbb44139eb4a980a8492cda57686e88f98728af` |
| 2506 | `plans/work-p5-c8-red-l61-120-lj-s26.md` → `plans/archive/work-p5-c8-red-l61-120-lj-s26.md` | `work` | yes | — | 73 | `fda678f42427d87bdd5fc263373b64b73506eab921267dc38160ca36f37b2027` |
| 2507 | `plans/work-p5-c8-red-l61-120-lq-s26.md` → `plans/archive/work-p5-c8-red-l61-120-lq-s26.md` | `work` | yes | — | 333 | `b826f82308e15c2f866b82e85541e5c48c84fb4856909521a30baf05534aca88` |
| 2508 | `plans/work-p5-c8-red-l61-120-lr-s26.md` → `plans/archive/work-p5-c8-red-l61-120-lr-s26.md` | `work` | yes | — | 291 | `ffabdd776a158dd7f0f8a52b5715b55a1ed81fbada63a54a09a750a866acef34` |
| 2509 | `plans/work-p5-c8-red-l61-120-lt-s26.md` → `plans/archive/work-p5-c8-red-l61-120-lt-s26.md` | `work` | yes | — | 291 | `cf31a6334870d9dc84dc07cb67383f6ea93078a468f5171f97975b05b1b4dd98` |
| 2510 | `plans/work-p5-c8-red-l61-120-lw-s26.md` → `plans/archive/work-p5-c8-red-l61-120-lw-s26.md` | `work` | yes | — | 73 | `825537bf024c47a1a567eb1125b9d4a20d81fcf4f7b92f6ad7daf350fca1528b` |
| 2511 | `plans/work-p5-c8-red-l61-120-lz-s26.md` → `plans/archive/work-p5-c8-red-l61-120-lz-s26.md` | `work` | yes | — | 73 | `ab00c1684aca537ba641ee72e46597215ed4911160d1f50ea109f334aba6984f` |
| 2512 | `plans/work-p5-c8-red-l61-120-mm-s26.md` → `plans/archive/work-p5-c8-red-l61-120-mm-s26.md` | `work` | yes | — | 293 | `2982b4445b53cdc448cf13620f2df9b40ead72d5873c51971c233d48f8842008` |
| 2513 | `plans/work-p5-c8-red-l61-120-mq-s26.md` → `plans/archive/work-p5-c8-red-l61-120-mq-s26.md` | `work` | yes | — | 291 | `f980a5c1f35424a84185e287371ee5249eb5a55a7491af38bc1dc79ea78238b1` |
| 2514 | `plans/work-p5-c8-red-l61-120-ms-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ms-s26.md` | `work` | yes | — | 187 | `9ddd61d7a52fc4b628122f32b1a31c00579deecab68c792e31c639f5239b4552` |
| 2515 | `plans/work-p5-c8-red-l61-120-mt-s26.md` → `plans/archive/work-p5-c8-red-l61-120-mt-s26.md` | `work` | yes | — | 73 | `8b97d91c8fabe2d8eeae99a1c4367a107e073d917122d6ec6f9e8a841ddec6b3` |
| 2516 | `plans/work-p5-c8-red-l61-120-mx-s26.md` → `plans/archive/work-p5-c8-red-l61-120-mx-s26.md` | `work` | yes | — | 73 | `866914c2f2e70efaec3019b93661ba06d522847fcbcefebf8044a2d12bd5352f` |
| 2517 | `plans/work-p5-c8-red-l61-120-mz-s26.md` → `plans/archive/work-p5-c8-red-l61-120-mz-s26.md` | `work` | yes | — | 344 | `171aef08d822e89e47337fcb2bb6031a8421724eb6da3c985b46fad96548761f` |
| 2518 | `plans/work-p5-c8-red-l61-120-ne-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ne-s26.md` | `work` | yes | — | 187 | `cceb1afe10ebff5f843c3b5c1482ef4e96d1cf9239e60a8e9526d37642890cad` |
| 2519 | `plans/work-p5-c8-red-l61-120-ng-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ng-s26.md` | `work` | yes | — | 73 | `e4124f90f4df952c903ba4e6c332b09b26572f3a2bb550663a9b470d7101f6d4` |
| 2520 | `plans/work-p5-c8-red-l61-120-nh-s26.md` → `plans/archive/work-p5-c8-red-l61-120-nh-s26.md` | `work` | yes | — | 187 | `114926ea48cb5d19d9d05fbd5ecc04ac5a72d4bfda5ae75f713047cf1f0a1a53` |
| 2521 | `plans/work-p5-c8-red-l61-120-nk-s26.md` → `plans/archive/work-p5-c8-red-l61-120-nk-s26.md` | `work` | yes | — | 73 | `1a01dd9377fbd8ce5f29be879ab304a560345c6e4183001bd028e6313da67008` |
| 2522 | `plans/work-p5-c8-red-l61-120-nm-s26.md` → `plans/archive/work-p5-c8-red-l61-120-nm-s26.md` | `work` | yes | — | 90 | `962a73bada621e0b3b7137f08622cc1aedd9d679fac979c53df5ef7accbcc15d` |
| 2523 | `plans/work-p5-c8-red-l61-120-nn-s26.md` → `plans/archive/work-p5-c8-red-l61-120-nn-s26.md` | `work` | yes | — | 73 | `5f1a95af8ee2c5fe927f31177a7dc3c10e133907a94b65cdfef7b5a1399d8cc2` |
| 2524 | `plans/work-p5-c8-red-l61-120-nq-s26.md` → `plans/archive/work-p5-c8-red-l61-120-nq-s26.md` | `work` | yes | — | 73 | `796aafa280c16cc6c8148fd03a1f316816682b756d7d6a1a546cf84fbe8515d5` |
| 2525 | `plans/work-p5-c8-red-l61-120-nz-s26.md` → `plans/archive/work-p5-c8-red-l61-120-nz-s26.md` | `work` | yes | — | 90 | `c1aad02861d69f467c545bd134b2040a3776812d94707c264896040c10e6b9b9` |
| 2526 | `plans/work-p5-c8-red-l61-120-os-s26.md` → `plans/archive/work-p5-c8-red-l61-120-os-s26.md` | `work` | yes | — | 73 | `2f015d113e593a61fab10b627aa5ad9b2317084d154ca55f250c30782ae1e9de` |
| 2527 | `plans/work-p5-c8-red-l61-120-ot-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ot-s26.md` | `work` | yes | — | 187 | `ca8b168c99344a687f054e9b43fd515ec698deaf0836b968891658db48635983` |
| 2528 | `plans/work-p5-c8-red-l61-120-ow-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ow-s26.md` | `work` | yes | — | 73 | `d98bd2b50be54d6bc8decf94c32c364f8554615a87d781c358f694ff3e7caf22` |
| 2529 | `plans/work-p5-c8-red-l61-120-pd-s26.md` → `plans/archive/work-p5-c8-red-l61-120-pd-s26.md` | `work` | yes | — | 293 | `40e83f329dea870692f7f115035208b8bd65940c68dab612ed8684e4bff05aac` |
| 2530 | `plans/work-p5-c8-red-l61-120-pf-s26.md` → `plans/archive/work-p5-c8-red-l61-120-pf-s26.md` | `work` | yes | — | 73 | `e520e89383498b8a674397d12c1fa357c5b8c513068c02343b569008a338ca63` |
| 2531 | `plans/work-p5-c8-red-l61-120-pg-s26.md` → `plans/archive/work-p5-c8-red-l61-120-pg-s26.md` | `work` | yes | — | 73 | `baa7361d340f52bc6a65cf59c06790ce82550346f64b19f37cab7da1fe17012e` |
| 2532 | `plans/work-p5-c8-red-l61-120-pj-s26.md` → `plans/archive/work-p5-c8-red-l61-120-pj-s26.md` | `work` | yes | — | 196 | `5e0bcc20ed62d7afce29decfd6f4ca448c65d9a8887b0f717957986b80b48504` |
| 2533 | `plans/work-p5-c8-red-l61-120-po-s26.md` → `plans/archive/work-p5-c8-red-l61-120-po-s26.md` | `work` | yes | — | 187 | `a92483b22283df94ba9cfde93c3cf53c0cd4f7ffda1baf607a396e6b75a7ca83` |
| 2534 | `plans/work-p5-c8-red-l61-120-pr-s26.md` → `plans/archive/work-p5-c8-red-l61-120-pr-s26.md` | `work` | yes | — | 187 | `8e2aca0790e7e80d8d4d90bd5a6149b2ce56bb2f16e52a056167fed72c9d292d` |
| 2535 | `plans/work-p5-c8-red-l61-120-pv-s26.md` → `plans/archive/work-p5-c8-red-l61-120-pv-s26.md` | `work` | yes | — | 372 | `84cc8793d3f06b6933d1f092a335d4f875bbb84d3c53caf0017cadbd71e65ba3` |
| 2536 | `plans/work-p5-c8-red-l61-120-qb-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qb-s26.md` | `work` | yes | — | 293 | `35ff9401cd0f04bc24f9666e5c156531ca693779f92d3ec496f2d98c3179e886` |
| 2537 | `plans/work-p5-c8-red-l61-120-qc-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qc-s26.md` | `work` | yes | — | 90 | `9ca8833919e8122501fe70df1806a5a9169f2eb0eb279322d638c343a1d1f499` |
| 2538 | `plans/work-p5-c8-red-l61-120-qd-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qd-s26.md` | `work` | yes | — | 90 | `8d9fff95e15911b5a1f7da42ed307ecfc2d015b010ac99c1632639f38997cb44` |
| 2539 | `plans/work-p5-c8-red-l61-120-qg-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qg-s26.md` | `work` | yes | — | 73 | `531b1ba61a43e64e6f854f80a253c6dcf4f65d5f1ccf7035cf608d7d7a0fec17` |
| 2540 | `plans/work-p5-c8-red-l61-120-qj-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qj-s26.md` | `work` | yes | — | 196 | `929d404b7a9dd95fcf440ac0e1eb349becea01f0c89d10928081fc112fd2e920` |
| 2541 | `plans/work-p5-c8-red-l61-120-qk-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qk-s26.md` | `work` | yes | — | 196 | `e2a5b2a5c782072bb1438120966e57124d8bca508c17570b33174a7bbcd2b049` |
| 2542 | `plans/work-p5-c8-red-l61-120-ql-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ql-s26.md` | `work` | yes | — | 196 | `1d50ad6e98ab8f18ec6a26a82a8d6bd47dad62ee1ed60570322ca734d1b0d416` |
| 2543 | `plans/work-p5-c8-red-l61-120-qo-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qo-s26.md` | `work` | yes | — | 196 | `b90d83bd99b75e098e58b15bde679d45562cfdf33747dc1d2d43bc8070c3f7dc` |
| 2544 | `plans/work-p5-c8-red-l61-120-qr-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qr-s26.md` | `work` | yes | — | 90 | `e08f7e8d2cf4231321cb4fce2438a8bd1c0467a6f3050a15f289ca8fb437617e` |
| 2545 | `plans/work-p5-c8-red-l61-120-qs-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qs-s26.md` | `work` | yes | — | 196 | `71989e99ee8dcc13877b05c563bc1f2e645e1a913f1b5d22bfe97481be1f6aa6` |
| 2546 | `plans/work-p5-c8-red-l61-120-qt-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qt-s26.md` | `work` | yes | — | 73 | `c296a3a82c35be83694ff7c8eb7f4fe59ff899eb0528896ec65868fc6238723f` |
| 2547 | `plans/work-p5-c8-red-l61-120-qv-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qv-s26.md` | `work` | yes | — | 78 | `3402df01d95c52b7dcef19aa2df6442ce702e52068cc8af4d207607e10f7d388` |
| 2548 | `plans/work-p5-c8-red-l61-120-qw-s26.md` → `plans/archive/work-p5-c8-red-l61-120-qw-s26.md` | `work` | yes | — | 293 | `e4bb5041dde94c3fd8e4f93d0aa69b1c73366e877fe541cc46304fade192fca7` |
| 2549 | `plans/work-p5-c8-red-l61-120-ra-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ra-s26.md` | `work` | yes | — | 196 | `7857ce191ae56222d71e85c7cc09296d2b2fabc498d008df9531a03ace574daa` |
| 2550 | `plans/work-p5-c8-red-l61-120-re-s26.md` → `plans/archive/work-p5-c8-red-l61-120-re-s26.md` | `work` | yes | — | 187 | `25e9aa9dfd409f8a16a31471ad2a0d9ffa90f47245fac4d6f9783e15a8a7b628` |
| 2551 | `plans/work-p5-c8-red-l61-120-rk-s26.md` → `plans/archive/work-p5-c8-red-l61-120-rk-s26.md` | `work` | yes | — | 90 | `8156c0da9f0ea3cc9d9c23e354c30551990e5a8d104d1bcbe13a44789a11a965` |
| 2552 | `plans/work-p5-c8-red-l61-120-rn-s26.md` → `plans/archive/work-p5-c8-red-l61-120-rn-s26.md` | `work` | yes | — | 90 | `103237f1f9d295e2733c91154ab48cbf9c902e0ee69931fb88965441f8fa64b7` |
| 2553 | `plans/work-p5-c8-red-l61-120-rq-s26.md` → `plans/archive/work-p5-c8-red-l61-120-rq-s26.md` | `work` | yes | — | 187 | `38bb5696d70c3abd794b8ae66399b8528fd645134611a1f81ecd3d76fb0ef395` |
| 2554 | `plans/work-p5-c8-red-l61-120-rr-s26.md` → `plans/archive/work-p5-c8-red-l61-120-rr-s26.md` | `work` | yes | — | 187 | `ca4baf0fe4a84629722cf5e9ddaa0fc54d6a87d40a29624c3c6c222efd874145` |
| 2555 | `plans/work-p5-c8-red-l61-120-rt-s26.md` → `plans/archive/work-p5-c8-red-l61-120-rt-s26.md` | `work` | yes | — | 73 | `93419cb4d0529790ac79b35400164e66b26a3d2ed354efbb728e7778f8d0bdf1` |
| 2556 | `plans/work-p5-c8-red-l61-120-ry-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ry-s26.md` | `work` | yes | — | 278 | `e24573cc68b09d3901dc7022c96fdd7497dee0027fd84b2e5517ff1a32f98b9a` |
| 2557 | `plans/work-p5-c8-red-l61-120-sa-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sa-s26.md` | `work` | yes | — | 73 | `5c49778cd5bf9094f4ff3152ec6c98276ac13b848952b503101089fb41e311fe` |
| 2558 | `plans/work-p5-c8-red-l61-120-sb-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sb-s26.md` | `work` | yes | — | 84 | `bdfca5059084e40ec6f7ba44cc5531d482382150cdc9348dd922e319325ba9e5` |
| 2559 | `plans/work-p5-c8-red-l61-120-sc-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sc-s26.md` | `work` | yes | — | 187 | `a841630ebb00cae938e8bef5f463f0322fe1b6395f4bba5b87bcee8eaf3fb7d1` |
| 2560 | `plans/work-p5-c8-red-l61-120-sd-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sd-s26.md` | `work` | yes | — | 84 | `98feae0567c8c0fd8f33689c2afe0d81efc5f6a794bada360772a50ee997bf0f` |
| 2561 | `plans/work-p5-c8-red-l61-120-se-s26.md` → `plans/archive/work-p5-c8-red-l61-120-se-s26.md` | `work` | yes | — | 279 | `d24da661e14b1216c4c6cea85cb01a931142d1ef54029b0960be1281d2c5fd59` |
| 2562 | `plans/work-p5-c8-red-l61-120-sf-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sf-s26.md` | `work` | yes | — | 73 | `b6f52780ef315cbb914ec783fdaec3955a75043ebfc0d39cf5201bc46b28f1ac` |
| 2563 | `plans/work-p5-c8-red-l61-120-sg-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sg-s26.md` | `work` | yes | — | 73 | `9a543109cc8ac5ae34f95095db40c19168f921c733fdf4073fb8ffac1a85f573` |
| 2564 | `plans/work-p5-c8-red-l61-120-si-s26.md` → `plans/archive/work-p5-c8-red-l61-120-si-s26.md` | `work` | yes | — | 90 | `6dc029dc03460724b197d86d24062a078e95380987e0a69457a0e743bc9cf941` |
| 2565 | `plans/work-p5-c8-red-l61-120-sj-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sj-s26.md` | `work` | yes | — | 73 | `6522c12e4a74561c5d2cec640b775c627036b7b17540d0e3d2f456ee1e566c0a` |
| 2566 | `plans/work-p5-c8-red-l61-120-sk-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sk-s26.md` | `work` | yes | — | 84 | `3f116561195b162461dd23c008da0e4bbd512b443ff9a70e31b15c1f115bcdef` |
| 2567 | `plans/work-p5-c8-red-l61-120-sl-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sl-s26.md` | `work` | yes | — | 84 | `cb3424f083dc4eec66495d30efe8672330f916def0539cbc305d9ed57957f9c9` |
| 2568 | `plans/work-p5-c8-red-l61-120-sm-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sm-s26.md` | `work` | yes | — | 73 | `f26e5b507ea8d41226fd0ad5325e11c5328baa7ec710922428b943250caf9fac` |
| 2569 | `plans/work-p5-c8-red-l61-120-sn-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sn-s26.md` | `work` | yes | — | 73 | `870b2b0589e01423372f7678e85a62ff13fbbd6d11f65de578492e1115584c65` |
| 2570 | `plans/work-p5-c8-red-l61-120-so-s26.md` → `plans/archive/work-p5-c8-red-l61-120-so-s26.md` | `work` | yes | — | 73 | `36e0c8f969e267926f1d1b1c95bc28849c8db89c1751ef00e1869a037e420f43` |
| 2571 | `plans/work-p5-c8-red-l61-120-sp-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sp-s26.md` | `work` | yes | — | 84 | `e3a0cd405f597af1e0112784da1fdc2589453015cb88acc33687d77a2ebe0dc4` |
| 2572 | `plans/work-p5-c8-red-l61-120-sq-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sq-s26.md` | `work` | yes | — | 84 | `fd7624076796555cf1b55b1802578f903ee074fc340b4c41728e4cf853ea9ead` |
| 2573 | `plans/work-p5-c8-red-l61-120-su-s26.md` → `plans/archive/work-p5-c8-red-l61-120-su-s26.md` | `work` | yes | — | 84 | `f72398dfd3d35f7c8997f90b447109dfc88d4fff48738ce2b3810b87d3dd0c32` |
| 2574 | `plans/work-p5-c8-red-l61-120-sv-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sv-s26.md` | `work` | yes | — | 187 | `515bd25fa545a9ff7118075ccd497bfab072a774c48a6fdb0dbcca7a60c5f3ec` |
| 2575 | `plans/work-p5-c8-red-l61-120-sw-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sw-s26.md` | `work` | yes | — | 187 | `227cb7290ed740ae3c6946c8f361529f7017278d042b760e922cb3b31449837d` |
| 2576 | `plans/work-p5-c8-red-l61-120-sx-s26.md` → `plans/archive/work-p5-c8-red-l61-120-sx-s26.md` | `work` | yes | — | 187 | `7c94db4c32ea0342f8c9e55a92bc1400f207bdfbb648adaf928d08ad58c2cf31` |
| 2577 | `plans/work-p5-c8-red-l61-120-ta-s26.md` → `plans/archive/work-p5-c8-red-l61-120-ta-s26.md` | `work` | yes | — | 90 | `e7ea0db54d013049bccbc5fb552b7bd429bbe9a1f57a6218dda1170d719d82b3` |
| 2578 | `plans/work-p5-c8-red-l61-120-td-s26.md` → `plans/archive/work-p5-c8-red-l61-120-td-s26.md` | `work` | yes | — | 90 | `0a4fe18183347eb9036205c0392b3c6207b8c31c6fa0dbd412d8ed0f140b2fd9` |
| 2579 | `plans/work-p5-c8-red-l80-120-bf-s26.md` → `plans/archive/work-p5-c8-red-l80-120-bf-s26.md` | `work` | yes | — | 135 | `15005be14fd8b2b23a7883ded6991564310a3f139c6a76e2f8f09fb0c91f7826` |
| 2580 | `plans/work-p5-c8-red-l81-120-co-s26.md` → `plans/archive/work-p5-c8-red-l81-120-co-s26.md` | `work` | yes | — | 53 | `a5d2d248e18283ea111480dffdbd32ec3600f06ee00ea8626a178fbfff12029e` |
| 2581 | `plans/work-p5-c8-snapshot-diff-z-s26.md` → `plans/archive/work-p5-c8-snapshot-diff-z-s26.md` | `work` | yes | — | 58 | `8237c782973f99db013ff4175b81b149b4d607f437ca2e99dee7787448b66f06` |
| 2582 | `plans/work-p5-c8-snapshot-entry-s26.md` → `plans/archive/work-p5-c8-snapshot-entry-s26.md` | `work` | yes | — | 101 | `4de995a0c768452362ec190569aeb64a345d59b82e3f17d7bdf30f722219eda6` |
| 2583 | `plans/work-p5-c8-status-check-s26.md` → `plans/archive/work-p5-c8-status-check-s26.md` | `work` | yes | — | 54 | `ec1e0e7ea0e4dcb65437e195bc577708945f8cd242a38359c37821bb4e1ce7ad` |
| 2584 | `plans/work-p5-c8-status-verify-ax-s26.md` → `plans/archive/work-p5-c8-status-verify-ax-s26.md` | `work` | yes | — | 42 | `d013ac14cdd293e941802df82e8b92594fb69f6ec950e315af341b4b9013ccea` |
| 2585 | `plans/work-p5-c8-status-verify-s26.md` → `plans/archive/work-p5-c8-status-verify-s26.md` | `work` | yes | — | 250 | `c24d3d002aec43819b0eb468613db54e1bd7553594adc9ac22f737a7a21ab3af` |
| 2586 | `plans/work-p5-c9-c10-c11-c15-recheck-fix-s25.md` → `plans/archive/work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | `work` | yes | — | 326 | `72034861da573fd9a9932cb90a6c37e6aa4af48b6c76d631ab22c014f2fba4f5` |
| 2587 | `plans/work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` → `plans/archive/work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` | `work` | yes | — | 78 | `29d4ed1d00559dda15d140bffb8ae91b76a10a92bbe46bbae457ba5e196f4802` |
| 2588 | `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` → `plans/archive/work-p5-c9-c10-c11-c15-recheck-s25.md` | `work` | yes | — | 112 | `066309d2acafa5892aa26f3e124d3df6e255f41203bc958eda20ddbc6fa90fc8` |
| 2589 | `plans/work-p5-c9-c10-c11-grep-s26.md` → `plans/archive/work-p5-c9-c10-c11-grep-s26.md` | `work` | yes | — | 34 | `0152d3dc3636b105c63a0d22d08341e7fcc080f803b9b782382cc1124546fa96` |
| 2590 | `plans/work-p5-c9-c10-c15-recheck2-verify-s24.md` → `plans/archive/work-p5-c9-c10-c15-recheck2-verify-s24.md` | `work` | yes | — | 4 | `409f172c47ed9311e00d13dd971436802bc1217a5c76764417a1562e1c2697f4` |
| 2591 | `plans/work-p5-c9-c10-c15-status-fix-s24.md` → `plans/archive/work-p5-c9-c10-c15-status-fix-s24.md` | `work` | yes | — | 204 | `5f38fbb5ab4456444fc410086887cf627e619510863ec6ef049c7e0d6faf1d20` |
| 2592 | `plans/work-p5-c9-c10-c15-status-s24.md` → `plans/archive/work-p5-c9-c10-c15-status-s24.md` | `work` | yes | — | 132 | `1d1b9e4467e0ae57eca8a09992d2aee6594c1d4a7bfd122b5e85f74290625451` |
| 2593 | `plans/work-p5-c9-claims-check-fix-s26.md` → `plans/archive/work-p5-c9-claims-check-fix-s26.md` | `work` | yes | — | 96 | `7ea309424e4866339bcc0365b50ffb1544204b5762b168f2b9602b14a095485e` |
| 2594 | `plans/work-p5-c9-claims-check-s26.md` → `plans/archive/work-p5-c9-claims-check-s26.md` | `work` | yes | — | 47 | `67cd90e0279fa8b5b45fe07e5bbd154b398b75756530733d737dccdf79731773` |
| 2595 | `plans/work-p5-c9-claims-s26.md` → `plans/archive/work-p5-c9-claims-s26.md` | `work` | yes | — | 86 | `ad6fdddbb827dab8115e50555cc688e56e9db9601f2193d8955e1d29043e73ba` |
| 2596 | `plans/work-p5-c9-command-line-w-s26.md` → `plans/archive/work-p5-c9-command-line-w-s26.md` | `work` | yes | — | 85 | `348670165a4e57fc52d58c171b8d806162fc98be50a525e2510a33aead065f7c` |
| 2597 | `plans/work-p5-c9-conditional-s26.md` → `plans/archive/work-p5-c9-conditional-s26.md` | `work` | yes | — | 167 | `85eedcc34eeabc12be05ac9d2bcb1eebdf41a39e0cd349cdd13bd8263f713436` |
| 2598 | `plans/work-p5-c9-criteria-exact-aa-s26.md` → `plans/archive/work-p5-c9-criteria-exact-aa-s26.md` | `work` | yes | — | 69 | `dea2aff898607db5093f39446a543a38e02c46238b83a50318d5049f914947d1` |
| 2599 | `plans/work-p5-c9-criteria-exact-ab-s26.md` → `plans/archive/work-p5-c9-criteria-exact-ab-s26.md` | `work` | yes | — | 76 | `cbe0cc40d23e709b750f17aa9d955254d5e9e05784b84aa7c7d3f52c3e8725ad` |
| 2600 | `plans/work-p5-c9-criteria-exact-ad-s26.md` → `plans/archive/work-p5-c9-criteria-exact-ad-s26.md` | `work` | yes | — | 218 | `0e3092c4612f20dd06e4175d73370134b1bc45b1c9a1d329909365efc161a0d7` |
| 2601 | `plans/work-p5-c9-criteria-exact-ae-s26.md` → `plans/archive/work-p5-c9-criteria-exact-ae-s26.md` | `work` | yes | — | 67 | `11207d65dee363f88eaf50a476992248d690a3f25373e3620271f10029dce8ef` |
| 2602 | `plans/work-p5-c9-evidence-claims-s26.md` → `plans/archive/work-p5-c9-evidence-claims-s26.md` | `work` | yes | — | 128 | `6e43d45eb3c67927d39254e10ca337612529826cad73344f223c0577c730dc11` |
| 2603 | `plans/work-p5-c9-evidence-count-s26.md` → `plans/archive/work-p5-c9-evidence-count-s26.md` | `work` | yes | — | 239 | `baf70d1d217e0172d3995514e811dcef4739c25a13fb3f7d08d6a249f36798db` |
| 2604 | `plans/work-p5-c9-evidence-facts-bx-s26.md` → `plans/archive/work-p5-c9-evidence-facts-bx-s26.md` | `work` | yes | — | 58 | `cc409f64c0e0f5ea7baa33cf9f9bd5e4e8f50ef5b5d9aa391dcd60632c3a17d5` |
| 2605 | `plans/work-p5-c9-evidence-facts-cx-s26.md` → `plans/archive/work-p5-c9-evidence-facts-cx-s26.md` | `work` | yes | — | 31 | `d5bcfbdfbeb1f7450a4d42604b0be7a6c78ac027d35bf108b84a5d99e844c45f` |
| 2606 | `plans/work-p5-c9-evidence-facts-po-s26.md` → `plans/archive/work-p5-c9-evidence-facts-po-s26.md` | `work` | yes | — | 48 | `4d8d6f4b037b0047d9381a152ab59c6b2be8c4ffc997c1f3d21291b4e33e8cb3` |
| 2607 | `plans/work-p5-c9-evidence-facts-rh-s26.md` → `plans/archive/work-p5-c9-evidence-facts-rh-s26.md` | `work` | yes | — | 48 | `aa180ff68933653cf33dddfa7760b24a648a70d67243d717e56f94b15b76d780` |
| 2608 | `plans/work-p5-c9-evidence-facts-rj-s26.md` → `plans/archive/work-p5-c9-evidence-facts-rj-s26.md` | `work` | yes | — | 68 | `a7fbf45850c0983aa348680bb2a1214f8a4fe6f6980bf74b049985ddfd3513d7` |
| 2609 | `plans/work-p5-c9-evidence-facts-rs-s26.md` → `plans/archive/work-p5-c9-evidence-facts-rs-s26.md` | `work` | yes | — | 26 | `50eaaceec811c2c9b1240bdb90cabc3cfb28851dbb271689308d4cb264a9e2b0` |
| 2610 | `plans/work-p5-c9-evidence-facts-rw-s26.md` → `plans/archive/work-p5-c9-evidence-facts-rw-s26.md` | `work` | yes | — | 69 | `3554746219e3b86427274f9cf9118310194f55b4b563776afeb9088f4eeb0926` |
| 2611 | `plans/work-p5-c9-evidence-facts-sd-s26.md` → `plans/archive/work-p5-c9-evidence-facts-sd-s26.md` | `work` | yes | — | 49 | `5c38928cefc29d71f20a463f143dccda10755f8d90ec4d6077353d1b7d40d0a9` |
| 2612 | `plans/work-p5-c9-evidence-facts-sk-s26.md` → `plans/archive/work-p5-c9-evidence-facts-sk-s26.md` | `work` | yes | — | 26 | `60870604b7cf06d62d73f772146fa6296263feae40904c7446496b815d3ce186` |
| 2613 | `plans/work-p5-c9-evidence-facts-so-s26.md` → `plans/archive/work-p5-c9-evidence-facts-so-s26.md` | `work` | yes | — | 51 | `50dc1ff0d5f3c89db0351ee68c2b4ccafbf6566aba7cea2321eb935a764a1ddc` |
| 2614 | `plans/work-p5-c9-evidence-facts-sq-s26.md` → `plans/archive/work-p5-c9-evidence-facts-sq-s26.md` | `work` | yes | — | 53 | `6b181611c463dc9cdf8d6e36987044820cc0235a13104e55de86a58170a7acf3` |
| 2615 | `plans/work-p5-c9-evidence-facts-su-s26.md` → `plans/archive/work-p5-c9-evidence-facts-su-s26.md` | `work` | yes | — | 73 | `44f8d65a27b075923e3e445ebd5c16ecb03f3f6b63ef51337dab84a1993e8497` |
| 2616 | `plans/work-p5-c9-evidence-sha-check-fix-s26.md` → `plans/archive/work-p5-c9-evidence-sha-check-fix-s26.md` | `work` | yes | — | 119 | `eb25c213cd9bb9b3164995c2507f9e2cbc1009bdcd36a9db10b970422970c432` |
| 2617 | `plans/work-p5-c9-evidence-sha-check-s26.md` → `plans/archive/work-p5-c9-evidence-sha-check-s26.md` | `work` | yes | — | 24 | `9fc08caa43689c018543117b0959149a33c2d4f7525cdb07781e471327594d05` |
| 2618 | `plans/work-p5-c9-evidence-size-s26.md` → `plans/archive/work-p5-c9-evidence-size-s26.md` | `work` | yes | — | 133 | `3e226c06abab84c71b868b21c27d178928720113aa6763ce2660c7c1ff725dfd` |
| 2619 | `plans/work-p5-c9-exit-line-s26.md` → `plans/archive/work-p5-c9-exit-line-s26.md` | `work` | yes | — | 51 | `c314cbba8eb91d2d206494d23bfae022c1f05d311cf35e12d5dc303109a4d361` |
| 2620 | `plans/work-p5-c9-grep-facts-s26.md` → `plans/archive/work-p5-c9-grep-facts-s26.md` | `work` | yes | — | 170 | `78877bef25656695106fc77c0e9f21e4e41096ff1f4e9574fe54daf21010126e` |
| 2621 | `plans/work-p5-c9-grep-rerun-q-s26.md` → `plans/archive/work-p5-c9-grep-rerun-q-s26.md` | `work` | yes | — | 57 | `e422b4a3c4af5b14df74fc9a2e80f4a322b7c6e154d2c60da25f0199ccad5117` |
| 2622 | `plans/work-p5-c9-header-lines-ah-s26.md` → `plans/archive/work-p5-c9-header-lines-ah-s26.md` | `work` | yes | — | 35 | `afc0ea128fb9d8b9cdf159707b85196eb14d6ab32f301f273c5f225be0018010` |
| 2623 | `plans/work-p5-c9-header-lines-q-s26.md` → `plans/archive/work-p5-c9-header-lines-q-s26.md` | `work` | yes | — | 75 | `77430c2bc2f1f1548e8db5b432f1b78e044b843d25053c5c187d65ca874f431e` |
| 2624 | `plans/work-p5-c9-l1-13-bp-s26.md` → `plans/archive/work-p5-c9-l1-13-bp-s26.md` | `work` | yes | — | 43 | `5a3ef4d635a9da968c33e225fced2dfc28abcbcbd778077f45a020f6dd6cae79` |
| 2625 | `plans/work-p5-c9-l1-13-bu-s26.md` → `plans/archive/work-p5-c9-l1-13-bu-s26.md` | `work` | yes | — | 43 | `06d6330b995c3b50ae3be85171c458542c77d619ea766e69cbcf2a76f33066dc` |
| 2626 | `plans/work-p5-c9-l1-13-bw-s26.md` → `plans/archive/work-p5-c9-l1-13-bw-s26.md` | `work` | yes | — | 26 | `e2b4ba5629d29b0ba4cf0304ee16c6cb50ff56b5fc3579117ecd3aa5ac024f3f` |
| 2627 | `plans/work-p5-c9-l1-13-cb-s26.md` → `plans/archive/work-p5-c9-l1-13-cb-s26.md` | `work` | yes | — | 119 | `8c3faa66c6e019a30c73c613dc123053c0691005ffe1fae041f4042c36525b55` |
| 2628 | `plans/work-p5-c9-l1-13-cf-s26.md` → `plans/archive/work-p5-c9-l1-13-cf-s26.md` | `work` | yes | — | 26 | `1dfcefb63b69942432550c35ccc3146ec9cebba50bdba97ce1d5d9315e712443` |
| 2629 | `plans/work-p5-c9-l1-13-cz-s26.md` → `plans/archive/work-p5-c9-l1-13-cz-s26.md` | `work` | yes | — | 119 | `5951afc64b202362f278f2741b6c2e35f23519a988399de9530d094f8a5bdc29` |
| 2630 | `plans/work-p5-c9-l1-13-eo-s26.md` → `plans/archive/work-p5-c9-l1-13-eo-s26.md` | `work` | yes | — | 43 | `802a3b8d5fb28104edbd1adee36adc9fa018363bb2e940dc35b16a27edb5cc23` |
| 2631 | `plans/work-p5-c9-l1-13-fa-s26.md` → `plans/archive/work-p5-c9-l1-13-fa-s26.md` | `work` | yes | — | 159 | `08820609f4b298ee5de2c56b0c660988702f8acca5e377fc59fb6509be5dc3d6` |
| 2632 | `plans/work-p5-c9-l1-13-facts-az-s26.md` → `plans/archive/work-p5-c9-l1-13-facts-az-s26.md` | `work` | yes | — | 43 | `cb633bf7ae4354ca1c197fc577ef990b17bdf53ea737a534022485ab8e21a8c9` |
| 2633 | `plans/work-p5-c9-l1-13-ff-s26.md` → `plans/archive/work-p5-c9-l1-13-ff-s26.md` | `work` | yes | — | 43 | `6d96c3c5493b3dc4462ff5d862d3269325e8e3f6261f2b4399a86f4427f9876f` |
| 2634 | `plans/work-p5-c9-l1-13-hj-s26.md` → `plans/archive/work-p5-c9-l1-13-hj-s26.md` | `work` | yes | — | 43 | `6fdf9082c6ad1f303a3cc39ed05f9fde14703376ed642cfd0b54b6c289f205d9` |
| 2635 | `plans/work-p5-c9-l1-13-hv-s26.md` → `plans/archive/work-p5-c9-l1-13-hv-s26.md` | `work` | yes | — | 26 | `53db422f2fffc3d792cbe295d40a3eaf1b1a708d885bd7eae5091a070358315a` |
| 2636 | `plans/work-p5-c9-l1-13-in-s26.md` → `plans/archive/work-p5-c9-l1-13-in-s26.md` | `work` | yes | — | 26 | `e2683f6e7cd1579facfcb38c485a16388c870ebf44f8b4a23ed387c64baf18dc` |
| 2637 | `plans/work-p5-c9-l1-13-iq-s26.md` → `plans/archive/work-p5-c9-l1-13-iq-s26.md` | `work` | yes | — | 106 | `46be071769e6d25485f6e06ed4310f6a4e656a7bfe1d3106ea85036a25a36e19` |
| 2638 | `plans/work-p5-c9-l1-13-iu-s26.md` → `plans/archive/work-p5-c9-l1-13-iu-s26.md` | `work` | yes | — | 26 | `f8dd3e44098487e37da0a38afea1051686eab998652536eea83e4a6bfc969b96` |
| 2639 | `plans/work-p5-c9-l1-13-ix-s26.md` → `plans/archive/work-p5-c9-l1-13-ix-s26.md` | `work` | yes | — | 83 | `bb9ea21c23e3d7eba7eaf5cdcb7fdb667152d8312ce5939fcfb122b4ba7f9c48` |
| 2640 | `plans/work-p5-c9-l1-13-jg-s26.md` → `plans/archive/work-p5-c9-l1-13-jg-s26.md` | `work` | yes | — | 26 | `d9380e065e02da1259b02f55ef54e9ff836471b72b9548bab7c2b9d0d46dfa83` |
| 2641 | `plans/work-p5-c9-l1-13-jl-s26.md` → `plans/archive/work-p5-c9-l1-13-jl-s26.md` | `work` | yes | — | 223 | `14d8e605ac55ebde18c06bf695829e9d55854f99bd0f8fa1a62f4655fb808fcf` |
| 2642 | `plans/work-p5-c9-l1-13-jn-s26.md` → `plans/archive/work-p5-c9-l1-13-jn-s26.md` | `work` | yes | — | 83 | `e13861f1e104b7733652afa8101568c7f0028b7b5858589b20caa38e47a3b72b` |
| 2643 | `plans/work-p5-c9-l1-13-js-s26.md` → `plans/archive/work-p5-c9-l1-13-js-s26.md` | `work` | yes | — | 43 | `108c6ec0094b83569f572656004cb54d00c939e068d52804ea4048239513edd4` |
| 2644 | `plans/work-p5-c9-l1-13-jv-s26.md` → `plans/archive/work-p5-c9-l1-13-jv-s26.md` | `work` | yes | — | 199 | `9e5f6fd574f6338fef56e5ee0c21a022fcf2338cd4c484116ed36f818e1b1e4c` |
| 2645 | `plans/work-p5-c9-l1-13-jx-s26.md` → `plans/archive/work-p5-c9-l1-13-jx-s26.md` | `work` | yes | — | 26 | `85eb8234d44fad182d65a8f588e816dc88485745eaef33f467868cba2a43d91c` |
| 2646 | `plans/work-p5-c9-l1-13-kb-s26.md` → `plans/archive/work-p5-c9-l1-13-kb-s26.md` | `work` | yes | — | 106 | `5c52b1a711574ffed32013343e0e408547071b8479ad4a0b3e5a9338248f0c7d` |
| 2647 | `plans/work-p5-c9-l1-13-lj-s26.md` → `plans/archive/work-p5-c9-l1-13-lj-s26.md` | `work` | yes | — | 106 | `99a4d4aac7626d2db02432b3c9f2f1cfb68c30a190d70e076b22ed0c81567e0e` |
| 2648 | `plans/work-p5-c9-l1-13-lm-s26.md` → `plans/archive/work-p5-c9-l1-13-lm-s26.md` | `work` | yes | — | 83 | `3fb5377721cbb9112cf8aca3d7e5036128f098a8228576eff751edef62be4c42` |
| 2649 | `plans/work-p5-c9-l1-13-rj-s26.md` → `plans/archive/work-p5-c9-l1-13-rj-s26.md` | `work` | yes | — | 100 | `b34518725e48f5895a594e8c8cbbdf16015fd732e5153418ab39d3308cc8ea47` |
| 2650 | `plans/work-p5-c9-l1-13-rn-s26.md` → `plans/archive/work-p5-c9-l1-13-rn-s26.md` | `work` | yes | — | 31 | `8a167e71111a63709300a19e9e44c0328b7140e774dc55603059da7d41dd3670` |
| 2651 | `plans/work-p5-c9-l1-13-rs-s26.md` → `plans/archive/work-p5-c9-l1-13-rs-s26.md` | `work` | yes | — | 37 | `03f8f4d071931b689cd917fd5d94bfc6ab1c1400f652609c50cc101b320c2c04` |
| 2652 | `plans/work-p5-c9-l1-13-rt-s26.md` → `plans/archive/work-p5-c9-l1-13-rt-s26.md` | `work` | yes | — | 38 | `1c81baa6d3c57d7c30bb88afb436372cc7e2e32ef13e4b0a7bb9381beed76c9b` |
| 2653 | `plans/work-p5-c9-l1-13-sb-s26.md` → `plans/archive/work-p5-c9-l1-13-sb-s26.md` | `work` | yes | — | 26 | `38e55217e3c1abe89066fc682ec9d93b96fe174151677806af98833b95551299` |
| 2654 | `plans/work-p5-c9-l1-13-se-s26.md` → `plans/archive/work-p5-c9-l1-13-se-s26.md` | `work` | yes | — | 26 | `d32861c9b858140a1245529f05e4722e87bd13194bc5149f3cc506ffc69ae340` |
| 2655 | `plans/work-p5-c9-l1-13-sj-s26.md` → `plans/archive/work-p5-c9-l1-13-sj-s26.md` | `work` | yes | — | 31 | `f3c286d581c734e3cc35ec0c9bb242d79414d31413f5c0f3e0148d84cb49c9bb` |
| 2656 | `plans/work-p5-c9-l1-13-ss-s26.md` → `plans/archive/work-p5-c9-l1-13-ss-s26.md` | `work` | yes | — | 26 | `dc636439d1045e901418852012602db05bcbabafba7a97de7519ecaaafaf5731` |
| 2657 | `plans/work-p5-c9-l1-8-bh-s26.md` → `plans/archive/work-p5-c9-l1-8-bh-s26.md` | `work` | yes | — | 21 | `c1a1a89d2ab5bce7301f579b728511f61559d9def98bc714fc77569a33ebec5a` |
| 2658 | `plans/work-p5-c9-l1-8-bl-s26.md` → `plans/archive/work-p5-c9-l1-8-bl-s26.md` | `work` | yes | — | 101 | `227915c816824137cefa6db3004719fb7e37137c07702855bf8d74d40276f54b` |
| 2659 | `plans/work-p5-c9-lastline-s26.md` → `plans/archive/work-p5-c9-lastline-s26.md` | `work` | yes | — | 39 | `507108a79edafd00a4cb8f6314bfca8d2d5298c787721e5af84232c616de18a5` |
| 2660 | `plans/work-p5-c9-manifest-diff-ad-s26.md` → `plans/archive/work-p5-c9-manifest-diff-ad-s26.md` | `work` | yes | — | 66 | `e7eeb46806a9389d326201ad25cbcef6696b20a28069609cc7e9905a45fbef45` |
| 2661 | `plans/work-p5-c9-manifest-entries-ag-s26.md` → `plans/archive/work-p5-c9-manifest-entries-ag-s26.md` | `work` | yes | — | 24 | `013457a8d2d84f5eb47d2362737f0e6148360eb782d3fecda24178cd0fadce24` |
| 2662 | `plans/work-p5-c9-tail-exact-ay-s26.md` → `plans/archive/work-p5-c9-tail-exact-ay-s26.md` | `work` | yes | — | 18 | `6fb41afdecd9301013b5240c80e3ce0727101d1ee501fff4a7c44c6375079fed` |
| 2663 | `plans/work-p5-c91011-exits-s26.md` → `plans/archive/work-p5-c91011-exits-s26.md` | `work` | yes | — | 17 | `626bb95fdca88d51ef17936bcbdb7eed70ca6eded7ec2739e7d8d3cfeb1a6cc7` |
| 2664 | `plans/work-p5-ci-evidence-plan-check-x-s26.md` → `plans/archive/work-p5-ci-evidence-plan-check-x-s26.md` | `work` | yes | — | 115 | `5713da4ef77d5bb2209929383815c324a0a801b9404910dae423929eeed88510` |
| 2665 | `plans/work-p5-citations-noncn-fix-s24.md` → `plans/archive/work-p5-citations-noncn-fix-s24.md` | `work` | yes | — | 59 | `99c09d02766d3f7d2b33a6633f5254fe09968f699440b08ca2e080cdf32eeb3b` |
| 2666 | `plans/work-p5-collect-fix-s26.md` → `plans/archive/work-p5-collect-fix-s26.md` | `work` | yes | — | 103 | `e69e406e2cc14f6978e9ee7c0b7c90d76ea80aac91336078230d8516af61dfa4` |
| 2667 | `plans/work-p5-commit-staging-fix2-s24.md` → `plans/archive/work-p5-commit-staging-fix2-s24.md` | `work` | yes | — | 1080 | `556c0316249804fae847373d15a13278fb7de5c9fb9469daad276d812373308d` |
| 2668 | `plans/work-p5-criteria-files-s26.md` → `plans/archive/work-p5-criteria-files-s26.md` | `work` | yes | — | 258 | `f49070fc9ed06e1843b12d6cb098d186a5c5055ccba165ca3a71a8713cffe3b1` |
| 2669 | `plans/work-p5-decisions-digest-s26.md` → `plans/archive/work-p5-decisions-digest-s26.md` | `work` | yes | — | 57 | `24e76dd519fe66752b02d11ce281f8c3a32ac4a79c2c64befb1ab2b7a9e6528b` |
| 2670 | `plans/work-p5-decisions-scan-s26.md` → `plans/archive/work-p5-decisions-scan-s26.md` | `work` | yes | — | 70 | `e47cb5d1ed03ae890472752e14ca5cfceded65ef84adcd6cc25a4aa7feedbfa3` |
| 2671 | `plans/work-p5-deferrals-recheck-s24.md` → `plans/archive/work-p5-deferrals-recheck-s24.md` | `work` | yes | — | 369 | `74c68556d5434ae753e8426132a09223302ad81066695ee7b712c85a2f8b8573` |
| 2672 | `plans/work-p5-encoder-tests-g-s26.md` → `plans/archive/work-p5-encoder-tests-g-s26.md` | `work` | yes | — | 40 | `1bba5d4942e2077e682d10670b94006b3b0903d87172130e913a32e3a6bb1eb2` |
| 2673 | `plans/work-p5-ev-c1-identity-s26.md` → `plans/archive/work-p5-ev-c1-identity-s26.md` | `work` | yes | — | 22 | `8f5cc1c716286e1d5cbe83b8c7748ea1dc5200582c1df3f8a3a5f9c7bc3f6fac` |
| 2674 | `plans/work-p5-ev-c10-identity-s26.md` → `plans/archive/work-p5-ev-c10-identity-s26.md` | `work` | yes | — | 37 | `82597da71eb6d78a12c3e70e9d10599bd9e0f8299c07b2707266b3c34938ef28` |
| 2675 | `plans/work-p5-ev-c14-identity-s26.md` → `plans/archive/work-p5-ev-c14-identity-s26.md` | `work` | yes | — | 70 | `e1abece307e236c1da2a3f6d46a9301046e56cdee43644568c66525817a5ac47` |
| 2676 | `plans/work-p5-ev-c16-identity-s26.md` → `plans/archive/work-p5-ev-c16-identity-s26.md` | `work` | yes | — | 17 | `d9c83a35e73ba63de90f38d16f3c92834a31f6c20c91b49debab933a3c0cec56` |
| 2677 | `plans/work-p5-ev-c3-identity-s26.md` → `plans/archive/work-p5-ev-c3-identity-s26.md` | `work` | yes | — | 17 | `3af2b2a75ef772b71938ba80e1b2b252f5039058030d3bed8e8f3c8e2d26055f` |
| 2678 | `plans/work-p5-ev-c6-identity-s26.md` → `plans/archive/work-p5-ev-c6-identity-s26.md` | `work` | yes | — | 37 | `377eb324b734970486d18d90484960733c6b03a119b928721b187178261c4de8` |
| 2679 | `plans/work-p5-ev-c7-identity-s26.md` → `plans/archive/work-p5-ev-c7-identity-s26.md` | `work` | yes | — | 17 | `9f1f47ad58bcb0031a7369be9137ef09a7c09fc63d5c2e351e631ee9a0a70b7f` |
| 2680 | `plans/work-p5-ev-c8-green-identity-s26.md` → `plans/archive/work-p5-ev-c8-green-identity-s26.md` | `work` | yes | — | 46 | `595ffb401da97f927f47fe30f19f8f99fc2468f3c9e2f25f8c6e11b60bee983c` |
| 2681 | `plans/work-p5-ev-c8-identity-s26.md` → `plans/archive/work-p5-ev-c8-identity-s26.md` | `work` | yes | — | 48 | `e261d710c6751b769864885dd0765f2dce6e86b94ceab12b43582af5982395aa` |
| 2682 | `plans/work-p5-evidence-citation-spotcheck-prep-s24.md` → `plans/archive/work-p5-evidence-citation-spotcheck-prep-s24.md` | `work` | yes | — | 48 | `a05eb04c3bf3e551ceb825f897269b928665f1451240004e7fc8e4f213b3446a` |
| 2683 | `plans/work-p5-evidence-count-s26.md` → `plans/archive/work-p5-evidence-count-s26.md` | `work` | yes | — | 161 | `9b281640cdd4aa6a4949c445599eb1ef884b75b440cd12fb8eef828fea3b08eb` |
| 2684 | `plans/work-p5-evidence-file-audit-note-s24.md` → `plans/archive/work-p5-evidence-file-audit-note-s24.md` | `work` | yes | — | 7 | `97251fd2a84ca3583c3d1bd456b655f833710e2c0d354f5ab155f3d10b1d0d53` |
| 2685 | `plans/work-p5-evidence-file-audit-s24.md` → `plans/archive/work-p5-evidence-file-audit-s24.md` | `work` | yes | — | 11 | `cdc0966caab4c265075b0158502557fa9e64981bb72cb6e07eb7324c5583e98f` |
| 2686 | `plans/work-p5-evidence-header-audit-final-fix-s24.md` → `plans/archive/work-p5-evidence-header-audit-final-fix-s24.md` | `work` | yes | — | 162 | `8bd02b2901de5ddaad072c10602d52b39bc84acb35219c3f8e8c92a800148db7` |
| 2687 | `plans/work-p5-evidence-header-audit-final-s24.md` → `plans/archive/work-p5-evidence-header-audit-final-s24.md` | `work` | yes | — | 222 | `4bc8cc37e9cbc787a679161794d3e8831f75312f729dc43e07477b1eeec5acb9` |
| 2688 | `plans/work-p5-evidence-header-remediation-plan-s24.md` → `plans/archive/work-p5-evidence-header-remediation-plan-s24.md` | `work` | yes | — | 226 | `68805f52aad489f67a5d0d1ede7a69cf3a14780ce591046a3b2af1c96fc35e8c` |
| 2689 | `plans/work-p5-evidence-map-s26.md` → `plans/archive/work-p5-evidence-map-s26.md` | `work` | yes | — | 177 | `9db680e9150d3d38446c67411ed87092a63277fdaf8af8c00d0454f784d7a4fb` |
| 2690 | `plans/work-p5-evidence-sizes-s26.md` → `plans/archive/work-p5-evidence-sizes-s26.md` | `work` | yes | — | 11 | `a855ec25c081d93fded3563989785b2ae9e1533635224b1306fbbc2ac04729d1` |
| 2691 | `plans/work-p5-evidence-staleness-s27.md` → `plans/archive/work-p5-evidence-staleness-s27.md` | `work` | yes | — | 121 | `82711fd90002eb49e34800b3cacc2b73555ae16e72a5d5385f910c00c76d4473` |
| 2692 | `plans/work-p5-evidence-tree-verify-s26.md` → `plans/archive/work-p5-evidence-tree-verify-s26.md` | `work` | yes | — | 84 | `2214548a40dca2627ce17b10f9f8022e281523d388b632cca56594819a43b601` |
| 2693 | `plans/work-p5-evidence-workflow-env-check-s24.md` → `plans/archive/work-p5-evidence-workflow-env-check-s24.md` | `work` | yes | — | 60 | `ba059d1c429afd640ab8dcd2b5cbfbedc1c2c132277ba5152a3423743fe4307e` |
| 2694 | `plans/work-p5-exit-align-s26.md` → `plans/archive/work-p5-exit-align-s26.md` | `work` | yes | — | 71 | `934d0f1fb777cc031e3623b38d3a97a841651b150a382115d7668e5c05c2381f` |
| 2695 | `plans/work-p5-exit-citations-fix2-s26.md` → `plans/archive/work-p5-exit-citations-fix2-s26.md` | `work` | yes | — | 81 | `2ca7150d04698e02e2fc5daf9cc46a0b29fff18947866c871069f98ca437f115` |
| 2696 | `plans/work-p5-exit-citations-s26.md` → `plans/archive/work-p5-exit-citations-s26.md` | `work` | yes | — | 81 | `2b1c66cb67d2395100220b7356cccd1ac663fceeedd3ab9009c0c2a3fad7aef9` |
| 2697 | `plans/work-p5-exit-criteria-verify-s27.md` → `plans/archive/work-p5-exit-criteria-verify-s27.md` | `work` | yes | — | 87 | `39c95b72af620568f6a689124f088b939ad71de695a1fd977556dd043fcedb5a` |
| 2698 | `plans/work-p5-exit-gate-state-s26.md` → `plans/archive/work-p5-exit-gate-state-s26.md` | `work` | yes | — | 256 | `d1cb640f7b077e90fee921570c2aae76bc63ef8ec5d183576b7f59607221d500` |
| 2699 | `plans/work-p5-exit-table-s26.md` → `plans/archive/work-p5-exit-table-s26.md` | `work` | yes | — | 304 | `c1307091cfda9f6edef8c016c91233c3364f59ad68605e94ba799bcc957656a6` |
| 2700 | `plans/work-p5-final-evidence-citation-check-s24.md` → `plans/archive/work-p5-final-evidence-citation-check-s24.md` | `work` | yes | — | 139 | `9c9e9ad7a1c074ba2b583461ce230c8e1187bab0c594afea7d0a38c28ace1114` |
| 2701 | `plans/work-p5-final-freeze-audit-fix-s24.md` → `plans/archive/work-p5-final-freeze-audit-fix-s24.md` | `work` | yes | — | 241 | `2d9340d33af14ec9b0e69a4c8688800a9bc2e7b4fe7d63a69c8baf44068f6047` |
| 2702 | `plans/work-p5-final-freeze-audit-s24.md` → `plans/archive/work-p5-final-freeze-audit-s24.md` | `work` | yes | — | 185 | `6c37f4542c80008ca139764daf9248bf08f8bb6d6f2171f5d1c783eb4bc13339` |
| 2703 | `plans/work-p5-fix-triage-s26.md` → `plans/archive/work-p5-fix-triage-s26.md` | `work` | yes | — | 239 | `f0145fc318ddb702e34552fbe7425d93c56f903cfc0f56cac23e599976438308` |
| 2704 | `plans/work-p5-gap-table-fix-s24.md` → `plans/archive/work-p5-gap-table-fix-s24.md` | `work` | yes | — | 96 | `a7f49e9730fe828cd20f51fc0401c491e5af0c0b74d40b0b061e866abe62c969` |
| 2705 | `plans/work-p5-gate-decision-needs-s26.md` → `plans/archive/work-p5-gate-decision-needs-s26.md` | `work` | yes | — | 232 | `809e257a7021f4d9c4b3b68d832ada8770f8fd17fc521faa7c9ea22f63e2852e` |
| 2706 | `plans/work-p5-greps-s26.md` → `plans/archive/work-p5-greps-s26.md` | `work` | yes | — | 74 | `04554363af5e11bf5e75280f1bc7855b05dfbebde0a7d09348adb3e32d12af03` |
| 2707 | `plans/work-p5-header-check-verify-s26.md` → `plans/archive/work-p5-header-check-verify-s26.md` | `work` | yes | — | 77 | `2948cf0828b60486875853338b349d6a168a50c1cf289fb747e2c027cb4e2c60` |
| 2708 | `plans/work-p5-index-audit-fix-s24.md` → `plans/archive/work-p5-index-audit-fix-s24.md` | `work` | yes | — | 458 | `b3df79e0b48f938ac5e35443f8b6b2bfbe91d4d09e422e193022822467e2b0e8` |
| 2709 | `plans/work-p5-index-c11-row-s26.md` → `plans/archive/work-p5-index-c11-row-s26.md` | `work` | yes | — | 48 | `a305b35606ba86dfcd36452ee50eca6b0bf03be98268817ab71298dfb467fd21` |
| 2710 | `plans/work-p5-index-c15-row-s26.md` → `plans/archive/work-p5-index-c15-row-s26.md` | `work` | yes | — | 100 | `415989935758c57ee6a55d5d4c4540388870198543e5b02b592485cef1d44908` |
| 2711 | `plans/work-p5-index-c3-row-s26.md` → `plans/archive/work-p5-index-c3-row-s26.md` | `work` | yes | — | 98 | `cbea111ba43e5530eedcc20836377f2d9cc8a57cbf9cadfa44100fcff9a0a390` |
| 2712 | `plans/work-p5-index-c4-row-s26.md` → `plans/archive/work-p5-index-c4-row-s26.md` | `work` | yes | — | 124 | `7d4a13fb8f23ce7ce6435ef92bef98fd3cbcc0ee8c77e5c8a8ee721aebcbfc16` |
| 2713 | `plans/work-p5-index-c6-row-s26.md` → `plans/archive/work-p5-index-c6-row-s26.md` | `work` | yes | — | 42 | `0a20deeb308eba2edc8d1bfd999d29bd783f9487f1347d97b2dea4e2d317d82f` |
| 2714 | `plans/work-p5-index-c7-row-s26.md` → `plans/archive/work-p5-index-c7-row-s26.md` | `work` | yes | — | 142 | `10a217b4b81d6f47d4133c7c832991b5137e6ed1e7d45e7c25febff7633f4ce4` |
| 2715 | `plans/work-p5-index-c8-row-s26.md` → `plans/archive/work-p5-index-c8-row-s26.md` | `work` | yes | — | 94 | `5529c553ae22b763fc6b6e0d2230ba311566966a9f35d0305b156192d5d3c9bd` |
| 2716 | `plans/work-p5-index-c9-row-s26.md` → `plans/archive/work-p5-index-c9-row-s26.md` | `work` | yes | — | 31 | `0260bae284e6645e9b87122473bd028af52fedbdf7bc18393575d698353f40b5` |
| 2717 | `plans/work-p5-index-refresh-fix-s25.md` → `plans/archive/work-p5-index-refresh-fix-s25.md` | `work` | yes | — | 40 | `5b6f9a10538adfa785e40ed0e10e18d25935706361d6a91d1dbe5e1bf66a770d` |
| 2718 | `plans/work-p5-index-refresh-verify-s26.md` → `plans/archive/work-p5-index-refresh-verify-s26.md` | `work` | yes | — | 149 | `1f819bbed758a07b2d11412eed644f4f83aebc60dd2571743aa7d1bb51d2e999` |
| 2719 | `plans/work-p5-index-root-inventory-check-fix-s24.md` → `plans/archive/work-p5-index-root-inventory-check-fix-s24.md` | `work` | yes | — | 118 | `fc338c49eb64a837035de4fb1ee3a3477e8a9cdad30cffd667c81e198602bf5b` |
| 2720 | `plans/work-p5-index-root-inventory-check-s24.md` → `plans/archive/work-p5-index-root-inventory-check-s24.md` | `work` | yes | — | 174 | `b036277a69f426aa8dedc58b109b67ad7aefeea6a888eb48c22048457fe86034` |
| 2721 | `plans/work-p5-index-update-proposal-fix2-s24.md` → `plans/archive/work-p5-index-update-proposal-fix2-s24.md` | `work` | yes | — | 231 | `80b6a2ee861c5aaa4c43898405cb24bf021d7ade33e1a33922357c9c16808f70` |
| 2722 | `plans/work-p5-ledger-e2-update-s27.md` → `plans/archive/work-p5-ledger-e2-update-s27.md` | `work` | yes | — | 65 | `3e3f690679f6fdda16ad1ff7e8347a95e95e6c570c7c3ccbc4b2a658ab0a7582` |
| 2723 | `plans/work-p5-ledger-final-row-check-s27.md` → `plans/archive/work-p5-ledger-final-row-check-s27.md` | `work` | yes | — | 116 | `35b4d4270ce271061dc521710f236f665a3cc5ae89589a8786eacd663748f522` |
| 2724 | `plans/work-p5-link-test-count-e-s26.md` → `plans/archive/work-p5-link-test-count-e-s26.md` | `work` | yes | — | 75 | `25211bdb9ab87c2e64f68ae31b09b343d6909b3fac266eb4cebbd3bc029edf0d` |
| 2725 | `plans/work-p5-low-backlog-lines-l-s26.md` → `plans/archive/work-p5-low-backlog-lines-l-s26.md` | `work` | yes | — | 42 | `9970d9c3a5c01c0b9079821e7dc71d12cf780b7bae9a0e5a02fe6b5c319c184d` |
| 2726 | `plans/work-p5-low-criteria-1-ac-fix-s26.md` → `plans/archive/work-p5-low-criteria-1-ac-fix-s26.md` | `work` | yes | — | 38 | `b72a531b26a4556bf1ee18e29cc9b6a9333987a7f38f4efb4bbcd667b04275ee` |
| 2727 | `plans/work-p5-low-criteria-1-ac-s26.md` → `plans/archive/work-p5-low-criteria-1-ac-s26.md` | `work` | yes | — | 38 | `ca62fd4f55f4be41f08c125e42312991e4d1e25dcff504986c76659087c08efb` |
| 2728 | `plans/work-p5-low-criteria-1-aq-s26.md` → `plans/archive/work-p5-low-criteria-1-aq-s26.md` | `work` | yes | — | 39 | `ea90b3e6c338e5755424913be87ef091dac98828e8eef6b368a5c5a0cd55372d` |
| 2729 | `plans/work-p5-low-criteria-1-cs-s26.md` → `plans/archive/work-p5-low-criteria-1-cs-s26.md` | `work` | yes | — | 77 | `b99acff943ff0298a3b3b5cc3a9357b609c16946985fe3e98184b33f31f7414b` |
| 2730 | `plans/work-p5-low-criteria-1-dv-s26.md` → `plans/archive/work-p5-low-criteria-1-dv-s26.md` | `work` | yes | — | 27 | `76e2d6b82dd11c528569c1e1b3f5272cbcc9804b03c5a362f89d59018643253e` |
| 2731 | `plans/work-p5-low-criteria-10-au-s26.md` → `plans/archive/work-p5-low-criteria-10-au-s26.md` | `work` | yes | — | 44 | `07d2feb125abb03cdf01023b65d5057341b301f025767e7ef7eb7c4ea714dfac` |
| 2732 | `plans/work-p5-low-criteria-10-bb-s26.md` → `plans/archive/work-p5-low-criteria-10-bb-s26.md` | `work` | yes | — | 44 | `b91c80fedd0a875629bade26e59abb10d1b49c8736941d0e85a4c138fa52cce4` |
| 2733 | `plans/work-p5-low-criteria-10-cf-s26.md` → `plans/archive/work-p5-low-criteria-10-cf-s26.md` | `work` | yes | — | 73 | `85657a20335b8a52a24dece5e8c5486cfe2c1b805f24f619fcbbb88d9b7085a8` |
| 2734 | `plans/work-p5-low-criteria-10-ln-s26.md` → `plans/archive/work-p5-low-criteria-10-ln-s26.md` | `work` | yes | — | 41 | `968f2278c675ea3eeb832f0b65b9e67a1b96189a86fbb8c9da2d48c75ad8f375` |
| 2735 | `plans/work-p5-low-criteria-10-nh-s26.md` → `plans/archive/work-p5-low-criteria-10-nh-s26.md` | `work` | yes | — | 40 | `164b7cd240dc150e781c524a387a0648e4e67c8585f9d1c88d6b616adb249e9c` |
| 2736 | `plans/work-p5-low-criteria-10-po-s26.md` → `plans/archive/work-p5-low-criteria-10-po-s26.md` | `work` | yes | — | 83 | `3d56d511860156927f60788bfacb8a9e6e228111f0eb260e308ce89d55c192ef` |
| 2737 | `plans/work-p5-low-criteria-11-bf-s26.md` → `plans/archive/work-p5-low-criteria-11-bf-s26.md` | `work` | yes | — | 37 | `f34230a1f92951204eee61baaaa53ec86e599a5a6064bb8a15b6322cf8d8abd7` |
| 2738 | `plans/work-p5-low-criteria-11-bg-s26.md` → `plans/archive/work-p5-low-criteria-11-bg-s26.md` | `work` | yes | — | 43 | `8c20ac1e91e153899bdb875e6e6a21f98105a210bcd7d76a2c86595ce8b2e65b` |
| 2739 | `plans/work-p5-low-criteria-11-cq-s26.md` → `plans/archive/work-p5-low-criteria-11-cq-s26.md` | `work` | yes | — | 47 | `d5dcdb63eb357c2911a5f7ab1c20247351ce316d4a78bab6d2abbaa62e554805` |
| 2740 | `plans/work-p5-low-criteria-11-dj-s26.md` → `plans/archive/work-p5-low-criteria-11-dj-s26.md` | `work` | yes | — | 44 | `7691dcdb1645cf1372d0cc5a8c6c61f7467b8e7deb9544cd54f343e70dde0cf6` |
| 2741 | `plans/work-p5-low-criteria-11-hw-s26.md` → `plans/archive/work-p5-low-criteria-11-hw-s26.md` | `work` | yes | — | 29 | `e60e40eeb8f8917eb53c1985b647b96d67a9a5fe0776930cb6af7e04831d8e80` |
| 2742 | `plans/work-p5-low-criteria-11-km-s26.md` → `plans/archive/work-p5-low-criteria-11-km-s26.md` | `work` | yes | — | 29 | `b3433cdb404dc331149201da29405964bb61b1e1a5517583cd878a3fb45c4ae2` |
| 2743 | `plans/work-p5-low-criteria-11-rs-s26.md` → `plans/archive/work-p5-low-criteria-11-rs-s26.md` | `work` | yes | — | 61 | `0dea5d42fc7c35a5c60b7237ddc92554df6ea42e9d12e935a60c32f3662cd1b9` |
| 2744 | `plans/work-p5-low-criteria-12-ad-s26.md` → `plans/archive/work-p5-low-criteria-12-ad-s26.md` | `work` | yes | — | 40 | `5af65da8a234525c1c1830028681f3c46cdf3d9dde78bc4c0576b09d2507983f` |
| 2745 | `plans/work-p5-low-criteria-12-or-s26.md` → `plans/archive/work-p5-low-criteria-12-or-s26.md` | `work` | yes | — | 40 | `7b36d632bb78161adcdce1e08aa411b81f8a9c9750ccf2aae5edd2c8828fae9b` |
| 2746 | `plans/work-p5-low-criteria-12-pb-s26.md` → `plans/archive/work-p5-low-criteria-12-pb-s26.md` | `work` | yes | — | 40 | `f5076169a4c3933472fee755f81ed056286d90e21043d0f66398807b4262c4b6` |
| 2747 | `plans/work-p5-low-criteria-13-ax-s26.md` → `plans/archive/work-p5-low-criteria-13-ax-s26.md` | `work` | yes | — | 44 | `cd0e78a91662f686555028aa2d844ffb59d103eb5da0c418f96f8aab28f46604` |
| 2748 | `plans/work-p5-low-criteria-13-be-s26.md` → `plans/archive/work-p5-low-criteria-13-be-s26.md` | `work` | yes | — | 47 | `60b4c6dbdf180b74c3b3badb54d78c327320f93bd9f5ff97ce7af63bc26154c3` |
| 2749 | `plans/work-p5-low-criteria-13-df-s26.md` → `plans/archive/work-p5-low-criteria-13-df-s26.md` | `work` | yes | — | 48 | `b334ba814243ed8f1b2310cfd52af7b217086db1f7ed50d5879197d9425b7b41` |
| 2750 | `plans/work-p5-low-criteria-13-gu-s26.md` → `plans/archive/work-p5-low-criteria-13-gu-s26.md` | `work` | yes | — | 42 | `e7ede2ead68875058c6250010fe81a668a5dea395da7062bfa61e45bb0a1cdd9` |
| 2751 | `plans/work-p5-low-criteria-13-ic-s26.md` → `plans/archive/work-p5-low-criteria-13-ic-s26.md` | `work` | yes | — | 80 | `a82d6a1a885b6553b7c02471b19d843cb9d0db4c6ac50e2e77604e6dfee355c3` |
| 2752 | `plans/work-p5-low-criteria-13-il-s26.md` → `plans/archive/work-p5-low-criteria-13-il-s26.md` | `work` | yes | — | 29 | `14e5c394be91c0fa70585690560e65779af5d0c67c37c6256fd0e964354dd99d` |
| 2753 | `plans/work-p5-low-criteria-13-sa-s26.md` → `plans/archive/work-p5-low-criteria-13-sa-s26.md` | `work` | yes | — | 97 | `839a2e82b9f2449abc90f7509bbb6c6cc5ce7eff21608792e90bf8c4758e5ec8` |
| 2754 | `plans/work-p5-low-criteria-14-ad-fix-s26.md` → `plans/archive/work-p5-low-criteria-14-ad-fix-s26.md` | `work` | yes | — | 99 | `5112700117cb82b91f337dc15b7d57f5c8dc52ef789ad517ba999afe27eaa541` |
| 2755 | `plans/work-p5-low-criteria-14-ad-s26.md` → `plans/archive/work-p5-low-criteria-14-ad-s26.md` | `work` | yes | — | 95 | `2641ead6dbafe59adb3c7878985be28c50acc8f5b737e7ecf915df7320ec38e4` |
| 2756 | `plans/work-p5-low-criteria-14-aq-s26.md` → `plans/archive/work-p5-low-criteria-14-aq-s26.md` | `work` | yes | — | 41 | `68f43aba1d9b682295089726d048766dcd6168edbb2d59a90333cc0a2b25722c` |
| 2757 | `plans/work-p5-low-criteria-14-bd-s26.md` → `plans/archive/work-p5-low-criteria-14-bd-s26.md` | `work` | yes | — | 46 | `8698bcdedb635fd64f19c7a707310b4f0c8f158597eb5012ff4619e7f67b3fcc` |
| 2758 | `plans/work-p5-low-criteria-14-cq-s26.md` → `plans/archive/work-p5-low-criteria-14-cq-s26.md` | `work` | yes | — | 74 | `b999a79c23a3cba2639f883cca1720a271a527e9e067595eda8367f691747a72` |
| 2759 | `plans/work-p5-low-criteria-14-or-s26.md` → `plans/archive/work-p5-low-criteria-14-or-s26.md` | `work` | yes | — | 95 | `c6feafbeb6c571a1d617559944af59d63359271241e17f763be51a57ff9662ce` |
| 2760 | `plans/work-p5-low-criteria-15-bb-s26.md` → `plans/archive/work-p5-low-criteria-15-bb-s26.md` | `work` | yes | — | 46 | `d3a2d0fd8d285d22c7f632623a213d0149d94441294913ebb0f28c96b1c896f4` |
| 2761 | `plans/work-p5-low-criteria-15-bc-s26.md` → `plans/archive/work-p5-low-criteria-15-bc-s26.md` | `work` | yes | — | 46 | `c87fb33621e3ae108d6d701641149f2ae24055db41442c0a0cdc52b80f770943` |
| 2762 | `plans/work-p5-low-criteria-15-cl-s26.md` → `plans/archive/work-p5-low-criteria-15-cl-s26.md` | `work` | yes | — | 45 | `6f161aa00eb9c91890154f338c1615a716148cd1e86f9400ec4a020a5595a233` |
| 2763 | `plans/work-p5-low-criteria-15-ep-s26.md` → `plans/archive/work-p5-low-criteria-15-ep-s26.md` | `work` | yes | — | 29 | `16c2a3e3ecaaf04b7365affd2ff0c4275d82a61db3a01a58dd84778b03f42f63` |
| 2764 | `plans/work-p5-low-criteria-15-ic-s26.md` → `plans/archive/work-p5-low-criteria-15-ic-s26.md` | `work` | yes | — | 29 | `fa492980bc2b5e5fd804848302825fedb1f5d414dc43dfccaccd553da1e6a298` |
| 2765 | `plans/work-p5-low-criteria-15-kn-s26.md` → `plans/archive/work-p5-low-criteria-15-kn-s26.md` | `work` | yes | — | 80 | `cf3a3036b24a99f819f344fd03338f2713ae5f2677375c52d1a2c9966c884aa1` |
| 2766 | `plans/work-p5-low-criteria-15-sa-s26.md` → `plans/archive/work-p5-low-criteria-15-sa-s26.md` | `work` | yes | — | 62 | `c86117baab9a635900e76ca63abb05030e043d15a777d131240ba7d84c25eed0` |
| 2767 | `plans/work-p5-low-criteria-16-bb-s26.md` → `plans/archive/work-p5-low-criteria-16-bb-s26.md` | `work` | yes | — | 72 | `43710d0865f3b53abfb330a7ad4e0dd8ff112de1055829e9f750c6c5ec543f55` |
| 2768 | `plans/work-p5-low-criteria-16-be-s26.md` → `plans/archive/work-p5-low-criteria-16-be-s26.md` | `work` | yes | — | 37 | `fba939bab9a3b461676bc3851197c1df44d475d004b2a2271a3b61e878b2e22c` |
| 2769 | `plans/work-p5-low-criteria-16-cn-s26.md` → `plans/archive/work-p5-low-criteria-16-cn-s26.md` | `work` | yes | — | 47 | `721218f8c1f535718ba0062805fcc5fe6cb7b1d62e299e4c9e308037ca04ca25` |
| 2770 | `plans/work-p5-low-criteria-16-fg-s26.md` → `plans/archive/work-p5-low-criteria-16-fg-s26.md` | `work` | yes | — | 26 | `e16c1bca5dc7bc4f0d3d4aebb66ed00fc16182aa492054f163ae0fda9fc45b78` |
| 2771 | `plans/work-p5-low-criteria-16-ln-s26.md` → `plans/archive/work-p5-low-criteria-16-ln-s26.md` | `work` | yes | — | 41 | `ebdfb47c4a00184368206ab52fc0c78c093727bf2bdcad494a375de4f569d6c6` |
| 2772 | `plans/work-p5-low-criteria-2-am-s26.md` → `plans/archive/work-p5-low-criteria-2-am-s26.md` | `work` | yes | — | 39 | `cdba0bfe9dca3ebbd0fb84891a1a70a6f5ad5d17ec40edb16b45361bb1fcd6f2` |
| 2773 | `plans/work-p5-low-criteria-2-aq-s26.md` → `plans/archive/work-p5-low-criteria-2-aq-s26.md` | `work` | yes | — | 77 | `1eebc698a711af08748ad95e3908afe73db421fa9b1d6155a73eb7a2d77c3261` |
| 2774 | `plans/work-p5-low-criteria-2-bb-s26.md` → `plans/archive/work-p5-low-criteria-2-bb-s26.md` | `work` | yes | — | 77 | `82ce9dbb4d7ab530664dae1d8f805d04168de5ab6326b2eb4b84da66ee06a6d6` |
| 2775 | `plans/work-p5-low-criteria-2-cg-s26.md` → `plans/archive/work-p5-low-criteria-2-cg-s26.md` | `work` | yes | — | 44 | `dbee24d58fd60a99d354a9f4f98830aa816d63ed552f85c464bc24ede9e3b23b` |
| 2776 | `plans/work-p5-low-criteria-2-ch-s26.md` → `plans/archive/work-p5-low-criteria-2-ch-s26.md` | `work` | yes | — | 77 | `5065e82839b444986f17dccd0a69ca1f9d55211f8714879e34bc211de2d01027` |
| 2777 | `plans/work-p5-low-criteria-2-sb-s26.md` → `plans/archive/work-p5-low-criteria-2-sb-s26.md` | `work` | yes | — | 102 | `9d829bffbd3b663029c4b56f2c09b9951e746484457033a5d0ad9860073030a2` |
| 2778 | `plans/work-p5-low-criteria-3-ac-s26.md` → `plans/archive/work-p5-low-criteria-3-ac-s26.md` | `work` | yes | — | 77 | `529c6f94c5849ef0a97c150ffe5801a56e8b0a174b734e31303a44a7d361d5aa` |
| 2779 | `plans/work-p5-low-criteria-3-fm-s26.md` → `plans/archive/work-p5-low-criteria-3-fm-s26.md` | `work` | yes | — | 26 | `56acae25672e4db12833aacb202b585b1f6699247585dc9340405aa12141c2b6` |
| 2780 | `plans/work-p5-low-criteria-3-ln-s26.md` → `plans/archive/work-p5-low-criteria-3-ln-s26.md` | `work` | yes | — | 42 | `b0f217930a20a5dc30279af4ba03a5f2502a141a1a22afaf97a08e2fa0710ef8` |
| 2781 | `plans/work-p5-low-criteria-3-ov-s26.md` → `plans/archive/work-p5-low-criteria-3-ov-s26.md` | `work` | yes | — | 40 | `f6a1c77e477061ef801f60db8cef66cf57bcdbeededf7515880b64d3c8809964` |
| 2782 | `plans/work-p5-low-criteria-4-ao-s26.md` → `plans/archive/work-p5-low-criteria-4-ao-s26.md` | `work` | yes | — | 39 | `22d331411cbdbe02545727ae43951e05efcce50a7e9b0a5f2c9c9ea96769cf51` |
| 2783 | `plans/work-p5-low-criteria-4-ax-s26.md` → `plans/archive/work-p5-low-criteria-4-ax-s26.md` | `work` | yes | — | 78 | `2aa1d65d577839ed155d3812b921c749a911a00ff63bab0f282a23badabe6cc4` |
| 2784 | `plans/work-p5-low-criteria-4-ck-s26.md` → `plans/archive/work-p5-low-criteria-4-ck-s26.md` | `work` | yes | — | 43 | `9de3082fd2769ee1249c17ef675b80462905e699221c04b93c9ba7a8627225c8` |
| 2785 | `plans/work-p5-low-criteria-4-ep-s26.md` → `plans/archive/work-p5-low-criteria-4-ep-s26.md` | `work` | yes | — | 29 | `f5ce2765c98359885cd8ff5f6ef14ce78cc73cd7b468cb5cfdc027b655f25eb0` |
| 2786 | `plans/work-p5-low-criteria-4-lu-s26.md` → `plans/archive/work-p5-low-criteria-4-lu-s26.md` | `work` | yes | — | 41 | `d4e4db7fb3c7dba0b554da91bc30360798bcc93a67c786b14fc2b06592800418` |
| 2787 | `plans/work-p5-low-criteria-4-nw-s26.md` → `plans/archive/work-p5-low-criteria-4-nw-s26.md` | `work` | yes | — | 40 | `ba71f4752f443eaf902393209cfc86b592208ed2d154cda609850065ba8decff` |
| 2788 | `plans/work-p5-low-criteria-4-sc-s26.md` → `plans/archive/work-p5-low-criteria-4-sc-s26.md` | `work` | yes | — | 108 | `32464f8b03aaa9c91ad3f418f4ef201ba436d79eaeb93329be62b9d4c92adfac` |
| 2789 | `plans/work-p5-low-criteria-5-ac-s26.md` → `plans/archive/work-p5-low-criteria-5-ac-s26.md` | `work` | yes | — | 39 | `a8a07316b4256dcc3b3f9801f2c9cc37422f6de3f763c4cacae93a6c05e562a3` |
| 2790 | `plans/work-p5-low-criteria-5-au-s26.md` → `plans/archive/work-p5-low-criteria-5-au-s26.md` | `work` | yes | — | 44 | `6fa1e0a31f5c004afdaf165790f78fd105e0c5eb3edbf8b0fefa5c346ddfb21f` |
| 2791 | `plans/work-p5-low-criteria-5-cs-s26.md` → `plans/archive/work-p5-low-criteria-5-cs-s26.md` | `work` | yes | — | 47 | `dcb4d2dc0a68941e21cb5358a1ccdf14eef985078d2fd452a38f360734551d5e` |
| 2792 | `plans/work-p5-low-criteria-5-hp-s26.md` → `plans/archive/work-p5-low-criteria-5-hp-s26.md` | `work` | yes | — | 29 | `957f1ab62576498f811a160d7f37994a2c54c227db28a74f597e47a10e9d246d` |
| 2793 | `plans/work-p5-low-criteria-5-sd-s26.md` → `plans/archive/work-p5-low-criteria-5-sd-s26.md` | `work` | yes | — | 10 | `5406593eea694c9d1ba72e976fb36319a3609d25c626509c47fe40ea09345c58` |
| 2794 | `plans/work-p5-low-criteria-6-bd-s26.md` → `plans/archive/work-p5-low-criteria-6-bd-s26.md` | `work` | yes | — | 44 | `fe0035d3f50633f35591c7b229087dcd685aa33aecff49464962018ee9ed6ffb` |
| 2795 | `plans/work-p5-low-criteria-6-cg-s26.md` → `plans/archive/work-p5-low-criteria-6-cg-s26.md` | `work` | yes | — | 44 | `60a896ed75fa64c8395c1bfe0c2980a248d4febc50837e767dc581a68df8c247` |
| 2796 | `plans/work-p5-low-criteria-6-cj-s26.md` → `plans/archive/work-p5-low-criteria-6-cj-s26.md` | `work` | yes | — | 43 | `65d72c2a47ca6d0a05ece9aeb0525671ff3b2dc81924ef5c1ab0c677a7f248a4` |
| 2797 | `plans/work-p5-low-criteria-6-nw-s26.md` → `plans/archive/work-p5-low-criteria-6-nw-s26.md` | `work` | yes | — | 77 | `22bf1deeb147a3723f339ef49976252307012448122438eb998059d106dbdcb0` |
| 2798 | `plans/work-p5-low-criteria-6-rk-s26.md` → `plans/archive/work-p5-low-criteria-6-rk-s26.md` | `work` | yes | — | 27 | `7fad3fb862f00b9862923fd876ce47f41047c62870b5385815e5da21a5cd51ff` |
| 2799 | `plans/work-p5-low-criteria-7-ab-s26.md` → `plans/archive/work-p5-low-criteria-7-ab-s26.md` | `work` | yes | — | 78 | `c33224215047e53920cc788b5ed3102768a0d544464cdad4d77a7f6f2134a652` |
| 2800 | `plans/work-p5-low-criteria-7-ae-s26.md` → `plans/archive/work-p5-low-criteria-7-ae-s26.md` | `work` | yes | — | 39 | `f2efb68a5e53ec526baddb0f0b0987d93264084c353f60d6494d05ed0c731b61` |
| 2801 | `plans/work-p5-low-criteria-7-bg-s26.md` → `plans/archive/work-p5-low-criteria-7-bg-s26.md` | `work` | yes | — | 77 | `4148e1c71d7d53fcc0c0a82ee470f7cbe20be44fb1c527a4e37bcb110bf2523f` |
| 2802 | `plans/work-p5-low-criteria-7-ce-s26.md` → `plans/archive/work-p5-low-criteria-7-ce-s26.md` | `work` | yes | — | 42 | `5486ca156edb0da3a0aed7c02798decf608fa940d853c5e1cca16f0cd6566669` |
| 2803 | `plans/work-p5-low-criteria-7-mw-s26.md` → `plans/archive/work-p5-low-criteria-7-mw-s26.md` | `work` | yes | — | 40 | `5f7fc6402a8acc78a465f5ba8511acc09069e96096574fcff43d93ceca93dc8f` |
| 2804 | `plans/work-p5-low-criteria-7-pl-s26.md` → `plans/archive/work-p5-low-criteria-7-pl-s26.md` | `work` | yes | — | 44 | `fdc497fbd01d306529e67458772ff682c41811096382c11452867aa21678e596` |
| 2805 | `plans/work-p5-low-criteria-7-rl-s26.md` → `plans/archive/work-p5-low-criteria-7-rl-s26.md` | `work` | yes | — | 60 | `fa6d0e159557e7caaf42b57e14e80750836b8d777a8607fa7b5207893b5b09bd` |
| 2806 | `plans/work-p5-low-criteria-7-sd-s26.md` → `plans/archive/work-p5-low-criteria-7-sd-s26.md` | `work` | yes | — | 117 | `afbbf68b7230ab72559358e2534ed43fc3bde2ec57f9032a9e0436675465ca39` |
| 2807 | `plans/work-p5-low-criteria-8-ax-s26.md` → `plans/archive/work-p5-low-criteria-8-ax-s26.md` | `work` | yes | — | 44 | `a4f5abedd3df1baba0bcf50c7dcb53314dccef7e6116c3314e877580d4e51ba1` |
| 2808 | `plans/work-p5-low-criteria-8-cf-s26.md` → `plans/archive/work-p5-low-criteria-8-cf-s26.md` | `work` | yes | — | 81 | `23b32e6db2ede4bbecd6b50a8e295f646c1d985e1449f05134957175b4719529` |
| 2809 | `plans/work-p5-low-criteria-8-ch-s26.md` → `plans/archive/work-p5-low-criteria-8-ch-s26.md` | `work` | yes | — | 43 | `d65c87f0bf8454e25a198d904e13614ddd070c8991fa654aa5124dab6af13107` |
| 2810 | `plans/work-p5-low-criteria-8-df-s26.md` → `plans/archive/work-p5-low-criteria-8-df-s26.md` | `work` | yes | — | 43 | `c16017efb14f18e58b04da4ca744ac5ec5edcdddcb6c2acd2703ba466bfc48ad` |
| 2811 | `plans/work-p5-low-criteria-8-fb-s26.md` → `plans/archive/work-p5-low-criteria-8-fb-s26.md` | `work` | yes | — | 26 | `5ea09a09d1b03a5e9cd8152e0ae260aba7f0e2aa898d75a982a81ad9b9d60edd` |
| 2812 | `plans/work-p5-low-criteria-8-hw-s26.md` → `plans/archive/work-p5-low-criteria-8-hw-s26.md` | `work` | yes | — | 81 | `1ec649694d2017c7bb9e8169e431d4f0a743d99551b227aa653154b7b822213f` |
| 2813 | `plans/work-p5-low-criteria-8-rg-s26.md` → `plans/archive/work-p5-low-criteria-8-rg-s26.md` | `work` | yes | — | 48 | `bb4a3bf248cbb56da35ec2f4fbc66fae7fc4b05df4af5c97075bb83cd27260d8` |
| 2814 | `plans/work-p5-low-criteria-9-ad-s26.md` → `plans/archive/work-p5-low-criteria-9-ad-s26.md` | `work` | yes | — | 74 | `ca3a0fc362fc9f7f9a5b0f68b338611fe4601c41eace25aa129e5256ff1559d1` |
| 2815 | `plans/work-p5-low-criteria-9-bc-s26.md` → `plans/archive/work-p5-low-criteria-9-bc-s26.md` | `work` | yes | — | 45 | `b9d29b148dcf5d92523ee798d451f871d4095db08681602698ba7ac730270b3f` |
| 2816 | `plans/work-p5-low-criteria-9-bd-s26.md` → `plans/archive/work-p5-low-criteria-9-bd-s26.md` | `work` | yes | — | 45 | `6ca9241cc62836b02f4fc0b96a2d7578563341a4b7674a5a36c414a49413f6bd` |
| 2817 | `plans/work-p5-low-criteria-9-dv-s26.md` → `plans/archive/work-p5-low-criteria-9-dv-s26.md` | `work` | yes | — | 29 | `72782f34a4585a81ffeea073cc05ad59a26e6ecf85d81e36a34ad6135e9cfa4d` |
| 2818 | `plans/work-p5-low-criteria-9-en-s26.md` → `plans/archive/work-p5-low-criteria-9-en-s26.md` | `work` | yes | — | 29 | `aab912f272d75e650ac053c5fbac8dfcaad17065d4c8a6c6c443aed008aa2b41` |
| 2819 | `plans/work-p5-low-criteria-9-ig-s26.md` → `plans/archive/work-p5-low-criteria-9-ig-s26.md` | `work` | yes | — | 29 | `82ec9f4e9a26c34953bf75e4c9979bcf52ed9ea21f8c2b5f65b6d7c8ad121035` |
| 2820 | `plans/work-p5-low-criteria-9-mr-s26.md` → `plans/archive/work-p5-low-criteria-9-mr-s26.md` | `work` | yes | — | 42 | `15bd6b7b0a6d2adedd6c24df1c031fd1df75c91392f246d1d72299bdc5e267ed` |
| 2821 | `plans/work-p5-low-criteria-9-pi-s26.md` → `plans/archive/work-p5-low-criteria-9-pi-s26.md` | `work` | yes | — | 42 | `ba3c33b2f64939f78cec85fb918716f991e7f2348d3d59021d30cf1f685e96fc` |
| 2822 | `plans/work-p5-low-criteria-9-sf-s26.md` → `plans/archive/work-p5-low-criteria-9-sf-s26.md` | `work` | yes | — | 51 | `feb00514d6ced0d1238a1fa33c7ca25af387fcfe3826aa98aaafc1b0d5970344` |
| 2823 | `plans/work-p5-low-phase-plan-g-s26.md` → `plans/archive/work-p5-low-phase-plan-g-s26.md` | `work` | yes | — | 50 | `40767074d687d3a2a0544469a5d6498dba0375140de688d72d71c10586c4f459` |
| 2824 | `plans/work-p5-low-phase-plan-r5-h-s26.md` → `plans/archive/work-p5-low-phase-plan-r5-h-s26.md` | `work` | yes | — | 47 | `d8603ec32c973091d4560819caa3b4be1cabfc431784229ffc142c692c25334c` |
| 2825 | `plans/work-p5-low-pyproject-toml-t-s26.md` → `plans/archive/work-p5-low-pyproject-toml-t-s26.md` | `work` | yes | — | 45 | `262bd0a8da3c40e33ab233b5fbbe702f0cb6cde75b833d487ddf15fe7fdd720c` |
| 2826 | `plans/work-p5-low-readme-head-ae-s26.md` → `plans/archive/work-p5-low-readme-head-ae-s26.md` | `work` | yes | — | 47 | `1d1e4cc23174336d53c1da6f1ed23ab7f28c670caa22dcadd60fb11d5df28bf8` |
| 2827 | `plans/work-p5-low-readme-lines-s26.md` → `plans/archive/work-p5-low-readme-lines-s26.md` | `work` | yes | — | 237 | `81d2a00bc21a0e59837ff1eab95b6851b7c9f8019c289f162b361d609cd4c560` |
| 2828 | `plans/work-p5-low-status-head-v-s26.md` → `plans/archive/work-p5-low-status-head-v-s26.md` | `work` | yes | — | 49 | `4e94e87acd932b2d980e726894de25182cd501067fc820877e25b01d6b97c0c7` |
| 2829 | `plans/work-p5-low-status-lines-l-s26.md` → `plans/archive/work-p5-low-status-lines-l-s26.md` | `work` | yes | — | 42 | `33648c08aac03f028fbb4da2302b06efdb5c8719a74978aa2eff2780d8a95eff` |
| 2830 | `plans/work-p5-low-tests-count-w-s26.md` → `plans/archive/work-p5-low-tests-count-w-s26.md` | `work` | yes | — | 61 | `f0d143dee16006d1cf5b3b368d46a59c1645ae5683a8671400f461ab6c36d94f` |
| 2831 | `plans/work-p5-low-workflow-head-t-s26.md` → `plans/archive/work-p5-low-workflow-head-t-s26.md` | `work` | yes | — | 50 | `d6eb209aea07ef72ec593dacf8df6767a7672510855b2ec318d1b9342381700e` |
| 2832 | `plans/work-p5-new-freeze-manifest-draft-s27.md` → `plans/archive/work-p5-new-freeze-manifest-draft-s27.md` | `work` | yes | — | 18 | `2104ec2a11bdec2ee7bbd64275aac0d06227bbe052c39242901482cfc9466e88` |
| 2833 | `plans/work-p5-noise-inventory-s27.md` → `plans/archive/work-p5-noise-inventory-s27.md` | `work` | yes | — | 149 | `e12729b43fae5c7d33304f01667392d1162b74d3a7a891c0a6086e8bb4bf2f81` |
| 2834 | `plans/work-p5-open-census-verify-s26.md` → `plans/archive/work-p5-open-census-verify-s26.md` | `work` | yes | — | 66 | `6d98c7cbc77b4563bab653384830f352ba4c044571b33279a5695295dda88222` |
| 2835 | `plans/work-p5-open-review-census-s25.md` → `plans/archive/work-p5-open-review-census-s25.md` | `work` | yes | — | 281 | `c5045348a7bcde22f5dcccd797f8491925313e1a30fcf935d4a32472ea8034aa` |
| 2836 | `plans/work-p5-open-review-triage-fix2-s24.md` → `plans/archive/work-p5-open-review-triage-fix2-s24.md` | `work` | yes | — | 1321 | `af369e6df9aa6e8994abdbc98de8e273a4a6e39b976506756941dcd1461d37a4` |
| 2837 | `plans/work-p5-open-reviews-audit-s27.md` → `plans/archive/work-p5-open-reviews-audit-s27.md` | `work` | yes | — | 121 | `b8ab9b4d2ac69ffe958d82a68cdc6181c339d817f8d95aca24f6176745936319` |
| 2838 | `plans/work-p5-open-reviews-fresh-census-fix-s24.md` → `plans/archive/work-p5-open-reviews-fresh-census-fix-s24.md` | `work` | yes | — | 187 | `4496ed9e98ebc5ca19fa5a51808ef6e11d26f8214791a89eb14b240402e54199` |
| 2839 | `plans/work-p5-open-reviews-fresh-census-s24.md` → `plans/archive/work-p5-open-reviews-fresh-census-s24.md` | `work` | yes | — | 348 | `11ff0328dd66fb1a8b4ee8d138475b0a35d39d6ac17c88d1cda09caeaa9f7ffa` |
| 2840 | `plans/work-p5-open-reviews-reconcile-s24.md` → `plans/archive/work-p5-open-reviews-reconcile-s24.md` | `work` | yes | — | 84 | `7e74b3fa1420787335aac9c5d79aa4bf083492f3a889d9d9d4dd0c4265f92976` |
| 2841 | `plans/work-p5-parity-doc-new-test-plan-s27.md` → `plans/archive/work-p5-parity-doc-new-test-plan-s27.md` | `work` | yes | — | 77 | `5063830f2786cb90342663245a9e5d589ea7ec53b01e27a82d8dd586a27a256c` |
| 2842 | `plans/work-p5-parity-file-count-s26.md` → `plans/archive/work-p5-parity-file-count-s26.md` | `work` | yes | — | 28 | `7b6b776c1c19817a5f614dc1fc44eb3a6412e9a35a2e33456b72a85ec4e36f03` |
| 2843 | `plans/work-p5-parity-locator-tests-e-fix-s26.md` → `plans/archive/work-p5-parity-locator-tests-e-fix-s26.md` | `work` | yes | — | 87 | `f2ceac6d71d6a87bf5a7df9f2601adcc81387ed913cadbc24a0d9299137ce2fe` |
| 2844 | `plans/work-p5-parity-locator-tests-e-s26.md` → `plans/archive/work-p5-parity-locator-tests-e-s26.md` | `work` | yes | — | 77 | `08309fc902a531b9d0cfa51e5dbfa1a63530e5509cbd21455e2a246c1d82cf94` |
| 2845 | `plans/work-p5-phase4-rounds-i-s26.md` → `plans/archive/work-p5-phase4-rounds-i-s26.md` | `work` | yes | — | 116 | `f61e89001a0f9468c79dfcbc2203c4a8b4cca91c6bca5257a81ab7332b938f21` |
| 2846 | `plans/work-p5-phase5-final-report-draft-s24.md` → `plans/archive/work-p5-phase5-final-report-draft-s24.md` | `work` | yes | — | 91 | `ce8ef4d320125e8523ce5318d71d3a140aba32b94ff4c9007bef4ce879cea268` |
| 2847 | `plans/work-p5-plans-toplevel-count-s26.md` → `plans/archive/work-p5-plans-toplevel-count-s26.md` | `work` | yes | — | 251 | `bb887367b48b0094735b7001d77ad286e4cab43a9707fd60a5347f40ba36b8b3` |
| 2848 | `plans/work-p5-readme-external-links-s26.md` → `plans/archive/work-p5-readme-external-links-s26.md` | `work` | yes | — | 229 | `c646352f87a46f979be3b9d118a3a8917990c5d91147b3da7228f4cf041c325a` |
| 2849 | `plans/work-p5-readme-final-verify-s27.md` → `plans/archive/work-p5-readme-final-verify-s27.md` | `work` | yes | — | 76 | `2703ba8507bfdd4ecfde4abfda86e28e348790ddd539a5b389877aaa1eb33cc9` |
| 2850 | `plans/work-p5-readme-size-fix-s26.md` → `plans/archive/work-p5-readme-size-fix-s26.md` | `work` | yes | — | 33 | `5d06e93415aa0681cd703b69b4f3ce936ea3e8844dd3a1d63f57ae691c60b31e` |
| 2851 | `plans/work-p5-readme-size-s26.md` → `plans/archive/work-p5-readme-size-s26.md` | `work` | yes | — | 237 | `7627f7da79624d61a7660abbb8c721c6e4f25fce4c4235a2b9133b15fdaf4f5a` |
| 2852 | `plans/work-p5-report-draft-s26.md` → `plans/archive/work-p5-report-draft-s26.md` | `work` | yes | — | 170 | `b7b6f8dc5a4c3282735b49c7f4f4da4b7b144f8adf7ec2cdc83873f2241329be` |
| 2853 | `plans/work-p5-results-dir-count-b-fix-s26.md` → `plans/archive/work-p5-results-dir-count-b-fix-s26.md` | `work` | yes | — | 72 | `719d94d8be2b83de87db2ca7a0be2c201769e4232d44bbb0ee09f0f575cd22c4` |
| 2854 | `plans/work-p5-results-dir-count-b-s26.md` → `plans/archive/work-p5-results-dir-count-b-s26.md` | `work` | yes | — | 65 | `a13848f20fdefa4a1119342a9257f043e25969c5c5a8e0291e85e11a42f41c2e` |
| 2855 | `plans/work-p5-rust-dsp-tests-e-s26.md` → `plans/archive/work-p5-rust-dsp-tests-e-s26.md` | `work` | yes | — | 77 | `8dcff9b224e2d0965e560e18a65931793435c4dbca2964e4beca739436dafdd6` |
| 2856 | `plans/work-p5-rust-ext-tests-e-s26.md` → `plans/archive/work-p5-rust-ext-tests-e-s26.md` | `work` | yes | — | 14 | `9bac1282b4f6c36a8acb3a86a6ff41f561d866b55324a9689f9e98b3d655cf88` |
| 2857 | `plans/work-p5-s24-ledger-fix2-verify-s24.md` → `plans/archive/work-p5-s24-ledger-fix2-verify-s24.md` | `work` | yes | — | 66 | `cd62cde03efdfa80f9baaf9756263a55b72aa6ea9e003e4dfb282d464ad498bf` |
| 2858 | `plans/work-p5-snapshot-final-count-k-s26.md` → `plans/archive/work-p5-snapshot-final-count-k-s26.md` | `work` | yes | — | 104 | `12899cc3831261c12301ed25bfd831b2b954af2567053bf02f17ef7fb7b91eca` |
| 2859 | `plans/work-p5-snapshot-final-integrity-s24.md` → `plans/archive/work-p5-snapshot-final-integrity-s24.md` | `work` | yes | — | 150 | `e0ea9f87dad4a1afd1257b16b5cae9020227e9e21c992298de293a040634729d` |
| 2860 | `plans/work-p5-snapshot-final-recheck-s26.md` → `plans/archive/work-p5-snapshot-final-recheck-s26.md` | `work` | yes | — | 110 | `1bdd233e4f2c7edc8a57edc926910d41b47fa2d9cd806aee4b41bb0255c51e6e` |
| 2861 | `plans/work-p5-snapshot-integrity-s26.md` → `plans/archive/work-p5-snapshot-integrity-s26.md` | `work` | yes | — | 43 | `2e5e3f3f265fad253ba25dfda0685a2a86b6a4ffff73b8392216916db42fa2cd` |
| 2862 | `plans/work-p5-snapshot-integrity-verify-s26.md` → `plans/archive/work-p5-snapshot-integrity-verify-s26.md` | `work` | yes | — | 21 | `f7103af740fdb0ec42ac755618ef3b429b2e3676f1e8817a611c395e11cae3e8` |
| 2863 | `plans/work-p5-snapshot-pairing-s26.md` → `plans/archive/work-p5-snapshot-pairing-s26.md` | `work` | yes | — | 149 | `af9a4ce6d295c6cfdf0fc642ee61282002d4a14ddf98ce62a4ba8128d4bec432` |
| 2864 | `plans/work-p5-stale-reviews-s26.md` → `plans/archive/work-p5-stale-reviews-s26.md` | `work` | yes | — | 155 | `9ce715269a693bff5a12a60eb639ebce7c0432648ea7d2512bf0f31d725a82bb` |
| 2865 | `plans/work-p5-suffix-count-sl-s26.md` → `plans/archive/work-p5-suffix-count-sl-s26.md` | `work` | yes | — | 1350 | `f3a3370c7733ffb67fa860bfccb8ec87136df96e171bbe61108e48add623a882` |
| 2866 | `plans/work-p5-test-env-s27.md` → `plans/archive/work-p5-test-env-s27.md` | `work` | yes | — | 24 | `1ee633458494cfd7c5296be406b60db20da3b87c365fc5b9cc5b5a8ea7c3f21f` |
| 2867 | `plans/work-p5-tests-api-r-s26.md` → `plans/archive/work-p5-tests-api-r-s26.md` | `work` | yes | — | 62 | `6f1671f4138f6992bf5b287423ef0c821366cad5661376a2a933cb6a3c833c74` |
| 2868 | `plans/work-p5-tests-auth-m-s26.md` → `plans/archive/work-p5-tests-auth-m-s26.md` | `work` | yes | — | 26 | `b66c0579ebb50ccbdc38a5d20583df2d01f7826f7e73c4103eff8aabe6eebbb3` |
| 2869 | `plans/work-p5-tests-benchmark-base-q-s26.md` → `plans/archive/work-p5-tests-benchmark-base-q-s26.md` | `work` | yes | — | 16 | `5b2a410464ea95e4e55532a80b176bb6dec7e8f95bdd5adb45d3e0ceddc0e678` |
| 2870 | `plans/work-p5-tests-benchmark-empty-n-s26.md` → `plans/archive/work-p5-tests-benchmark-empty-n-s26.md` | `work` | yes | — | 16 | `da085334efe0478ff08325a7b7ad07c36d97cc394eac67b7e9229a924382f033` |
| 2871 | `plans/work-p5-tests-benchmark_base_dir_cleanup-h-s26.md` → `plans/archive/work-p5-tests-benchmark_base_dir_cleanup-h-s26.md` | `work` | yes | — | 16 | `51c78e0e143e5c04783776934189fbb8bd984de16510d9c2bf087aad302ba321` |
| 2872 | `plans/work-p5-tests-bridge-l-s26.md` → `plans/archive/work-p5-tests-bridge-l-s26.md` | `work` | yes | — | 16 | `802f2aff5d248792169c2820cec4b6ae366ec3dcd30ed32d434a2e91ab08b111` |
| 2873 | `plans/work-p5-tests-cli-h-s26.md` → `plans/archive/work-p5-tests-cli-h-s26.md` | `work` | yes | — | 58 | `868b2c9060ad48a4df2b0b1bc6f77c43e3cfd7fdd96b2b529b10ff88b896603b` |
| 2874 | `plans/work-p5-tests-dates-h-s26.md` → `plans/archive/work-p5-tests-dates-h-s26.md` | `work` | yes | — | 76 | `dec3c16ff1d571a7a9b46bb1dfc7146b0f3db390b59f26f5fb1d97e237ca66a1` |
| 2875 | `plans/work-p5-tests-exhaustive-l-s26.md` → `plans/archive/work-p5-tests-exhaustive-l-s26.md` | `work` | yes | — | 88 | `f5d7ac7a3c7b174bf88b052415f0a6e6f36dcb57e167899288f0b7ceab141217` |
| 2876 | `plans/work-p5-tests-facts-p-s26.md` → `plans/archive/work-p5-tests-facts-p-s26.md` | `work` | yes | — | 80 | `5fa7a51dcfecae3ca6ed63e7ace383c13070ea99abb3b31308df4f62ce8e0ad6` |
| 2877 | `plans/work-p5-tests-llm-l-fix-s26.md` → `plans/archive/work-p5-tests-llm-l-fix-s26.md` | `work` | yes | — | 40 | `369ad604c9b57ca5552e255f47dd7231079b0fdc0bd286fed0097f231332623a` |
| 2878 | `plans/work-p5-tests-llm-l-s26.md` → `plans/archive/work-p5-tests-llm-l-s26.md` | `work` | yes | — | 32 | `702588f17dfec3c55314a084cae5020196b80e0de584d41f20ca4e9c1517b695` |
| 2879 | `plans/work-p5-tests-mcp-l-s26.md` → `plans/archive/work-p5-tests-mcp-l-s26.md` | `work` | yes | — | 16 | `033a762ed41848ab23c3d9b5f215cd27705cf6ffcd7f0e82ffe205bbdb6817b0` |
| 2880 | `plans/work-p5-tests-multichannel-h-s26.md` → `plans/archive/work-p5-tests-multichannel-h-s26.md` | `work` | yes | — | 42 | `dc7785a7b1c81ff68802c4c628413e03a3cab7f1f299ec242848e95b0a41ced3` |
| 2881 | `plans/work-p5-tests-multichannel-n-s26.md` → `plans/archive/work-p5-tests-multichannel-n-s26.md` | `work` | yes | — | 102 | `2d54a99048e80a17525d1db766a8ebfebae1640e237d846dad194856e74ae81f` |
| 2882 | `plans/work-p5-tests-recall-l-fix-s26.md` → `plans/archive/work-p5-tests-recall-l-fix-s26.md` | `work` | yes | — | 103 | `849fbae76f83489e21952431b293a5f1f86cc8084f33ce0cdfdeee9e7faaf737` |
| 2883 | `plans/work-p5-tests-reeds-n-s26.md` → `plans/archive/work-p5-tests-reeds-n-s26.md` | `work` | yes | — | 16 | `345da59878040a9e5ef7531f4b1d7121f06f452f99bc6fcecb4de90a819ad587` |
| 2884 | `plans/work-p5-tests-reedsolo_dependency-h-s26.md` → `plans/archive/work-p5-tests-reedsolo_dependency-h-s26.md` | `work` | yes | — | 75 | `21cac91f47a2dd6c79d2cc89576873498ed7e751eb96671a69a5e64f3ae32af3` |
| 2885 | `plans/work-p5-tests-rerank-h-s26.md` → `plans/archive/work-p5-tests-rerank-h-s26.md` | `work` | yes | — | 104 | `fcdc8f491fa191a7114f6234b50de4033399cb3859e43c426114b10abd2ce490` |
| 2886 | `plans/work-p5-tests-rerank-q-s26.md` → `plans/archive/work-p5-tests-rerank-q-s26.md` | `work` | yes | — | 61 | `0b45239c6cf338165d7848780ccb27eb5e751952b3d988394e01042a5280dd92` |
| 2887 | `plans/work-p5-tests-retrieval_v4-r-s26.md` → `plans/archive/work-p5-tests-retrieval_v4-r-s26.md` | `work` | yes | — | 81 | `fc519985b7b2dace877d22a1295349684031432b25b61ecb496b95794858d5f2` |
| 2888 | `plans/work-p5-tests-runfilter-i-s26.md` → `plans/archive/work-p5-tests-runfilter-i-s26.md` | `work` | yes | — | 64 | `faa3a87f81b3c154b67a349b2140a64c0deb822d4051d3d56a7ea36eddb96765` |
| 2889 | `plans/work-p5-tests-rust-loader-m-s26.md` → `plans/archive/work-p5-tests-rust-loader-m-s26.md` | `work` | yes | — | 62 | `e69758475b20151f30c64f0aab91840f628230d61bbd1c0d6b253736c2ea2495` |
| 2890 | `plans/work-p5-tests-storage-r-s26.md` → `plans/archive/work-p5-tests-storage-r-s26.md` | `work` | yes | — | 44 | `47cabc10d5627d57c0c6dd5c87a0e0ec0e67c344206e330bb9b3db44ca5f1863` |
| 2891 | `plans/work-p5-tests-validators-q-s26.md` → `plans/archive/work-p5-tests-validators-q-s26.md` | `work` | yes | — | 16 | `c1e99a46a064c06a61b895f4010b3c6beef537497213b87e06c17d0b6176bc96` |
| 2892 | `plans/work-p5-tool-versions-audit-fix-s24.md` → `plans/archive/work-p5-tool-versions-audit-fix-s24.md` | `work` | yes | — | 162 | `17d8a14e7db1d18b90afe3fb4ddfa43c9b61f86c200820c93e66c096b2d25081` |
| 2893 | `plans/work-p5-versions-provenance-digest-s24.md` → `plans/archive/work-p5-versions-provenance-digest-s24.md` | `work` | yes | — | 134 | `08c2c64fd3bf873f9b9f28ecff772b0302adbf5e410583659c981d62ed38a85f` |
| 2894 | `plans/work-p5-wording-s26.md` → `plans/archive/work-p5-wording-s26.md` | `work` | yes | — | 103 | `25e21f3b84e4fad14d87cd9bbeefcfee34c67595a8ad07c804129bc36b0d4dc8` |
| 2895 | `plans/work-p6-archive-prep-check-f-s26.md` → `plans/archive/work-p6-archive-prep-check-f-s26.md` | `work` | yes | — | 98 | `ed754b8d73fd5c7017276fde1349b1ee1d7af07fb4afe7f464e62eadb684f046` |
| 2896 | `plans/work-p6-archive-prep-final-state-s27.md` → `plans/archive/work-p6-archive-prep-final-state-s27.md` | `work` | yes | — | 19 | `a4ddf02b5a2a32a6f0ec19c22bddcff0aebe50456725e797e4aeca1fa7e334bb` |
| 2897 | `plans/work-p6-archive-prep-lines-ar-s26.md` → `plans/archive/work-p6-archive-prep-lines-ar-s26.md` | `work` | yes | — | 27 | `eac9e527a0d5c329bca195e5ba9ff9c48f3701cc82b4f339f242061909cacd59` |
| 2898 | `plans/work-p6-archive-summary-prep-s23-lines-au-s26.md` → `plans/archive/work-p6-archive-summary-prep-s23-lines-au-s26.md` | `work` | yes | — | 111 | `e641fc858d1b77764073969b9a0e89e5df6e1355748d3df1b4bba7ccc1a5d51e` |
| 2899 | `plans/work-p6-c1-baseline-s26.md` → `plans/archive/work-p6-c1-baseline-s26.md` | `work` | yes | — | 19 | `2ff06fe9e208aa1b4ad31e4c6df29ba3402d4f493fdaa7a23f132aaf8768ec94` |
| 2900 | `plans/work-p6-c1-baseline-verify-s26.md` → `plans/archive/work-p6-c1-baseline-verify-s26.md` | `work` | yes | — | 76 | `a9e50efe5452765c7b2f3fdb7c5b43e8b923658c7c1853629713441778e52d8c` |
| 2901 | `plans/work-p6-c1-census-check-s26.md` → `plans/archive/work-p6-c1-census-check-s26.md` | `work` | yes | — | 23 | `742642536cc2b5f1bda8d63112e9a37070306e7798efb04f7b01ff9c53c9a963` |
| 2902 | `plans/work-p6-c1-checklist-check-b-s26.md` → `plans/archive/work-p6-c1-checklist-check-b-s26.md` | `work` | yes | — | 123 | `1320de8ab26764e7ae1045a4df5310b87e5bf2028ae0456e0512c76a0f447a27` |
| 2903 | `plans/work-p6-c1-exec-draft-check-h-s26.md` → `plans/archive/work-p6-c1-exec-draft-check-h-s26.md` | `work` | yes | — | 145 | `5f3a7788ae6864cacba7b46945ba2bb5c6f4029451d5f6724de4759b9c90da39` |
| 2904 | `plans/work-p6-c1-exec-draft-s24-lines-as-s26.md` → `plans/archive/work-p6-c1-exec-draft-s24-lines-as-s26.md` | `work` | yes | — | 36 | `07f107b58e27a44ba8f47553a44dd1771b01b608ce84b157a867a6abd0dde66e` |
| 2905 | `plans/work-p6-c1-exec-plan-draft-verify-s24.md` → `plans/archive/work-p6-c1-exec-plan-draft-verify-s24.md` | `work` | yes | — | 171 | `46f3307de064880e942068c1c32191aa777bf29c5c3a93f4383ae314fe39903b` |
| 2906 | `plans/work-p6-c1-facts-reverify-s27.md` → `plans/archive/work-p6-c1-facts-reverify-s27.md` | `work` | yes | — | 44 | `19985af7220f24b5d67ce33452d93557d867b84726548212c73cec840f08efd7` |
| 2907 | `plans/work-p6-c1-gate-facts-s26.md` → `plans/archive/work-p6-c1-gate-facts-s26.md` | `work` | yes | — | 52 | `07afd2db89fc70fb7af886f9ed7c979d88280f34fbb1e1a1489573d334d66c5e` |
| 2908 | `plans/work-p6-c1-link-audit-verify-s26.md` → `plans/archive/work-p6-c1-link-audit-verify-s26.md` | `work` | yes | — | 196 | `4ab3ddb579f0698ba3847eeb6492c2fbd6eede5a58889f5b375a0449ece45765` |
| 2909 | `plans/work-p6-c1-link-fail-list-s26.md` → `plans/archive/work-p6-c1-link-fail-list-s26.md` | `work` | yes | — | 161 | `623f958bd4c0e32dc2d90e7d83291246c06453c9842e4affedc7c7dc40127451` |
| 2910 | `plans/work-p6-c1-path-check-s26.md` → `plans/archive/work-p6-c1-path-check-s26.md` | `work` | yes | — | 26 | `159d150eea3c24d03c3954c34689509906eabcef1b6938f590d0deab24a69a7f` |
| 2911 | `plans/work-p6-c2-approval-status-s26.md` → `plans/archive/work-p6-c2-approval-status-s26.md` | `work` | yes | — | 43 | `d05a3ad75fc185b95e87d2890d0d8b3a5d91005107301c35d0d5ba6a35b69ea5` |
| 2912 | `plans/work-p6-c2-disposition-final-table-fix-s24.md` → `plans/archive/work-p6-c2-disposition-final-table-fix-s24.md` | `work` | yes | — | 173 | `e238e79bd4a0f4863e5c57d05f48cbf23e6957b2c285c2a9e792dfb0f67e8a7a` |
| 2913 | `plans/work-p6-c2-gemini-audit-check-r-s26.md` → `plans/archive/work-p6-c2-gemini-audit-check-r-s26.md` | `work` | yes | — | 119 | `367c6b880e4d9b1afb211d9de04e80417b50c0092a2bec0b39ff68783e36b70f` |
| 2914 | `plans/work-p6-c2-latest-check-fix-s26.md` → `plans/archive/work-p6-c2-latest-check-fix-s26.md` | `work` | yes | — | 183 | `781fffe0ae2f7f73c63570d840b4ae89dba5e812dbb7af33f4d15a7f0b1a6b1b` |
| 2915 | `plans/work-p6-c2-latest-check-s26.md` → `plans/archive/work-p6-c2-latest-check-s26.md` | `work` | yes | — | 169 | `31f245f6cd762b972b87a08cc6d996c1d9fb355b51a1655099ed5a88596b2681` |
| 2916 | `plans/work-p6-c2-latest-facts-fix-s26.md` → `plans/archive/work-p6-c2-latest-facts-fix-s26.md` | `work` | yes | — | 124 | `9b5aa83979af5b3659247e531be7216147899fd8ffb0402bdc5d7043e94dacf3` |
| 2917 | `plans/work-p6-c2-latest-facts-s26.md` → `plans/archive/work-p6-c2-latest-facts-s26.md` | `work` | yes | — | 32 | `28032cdfdd2a7fae2776bbe83e7aba70aeb6b476f8093f3bb44fa3b6dc282b83` |
| 2918 | `plans/work-p6-c2-link-baseline-repro-ao-s26.md` → `plans/archive/work-p6-c2-link-baseline-repro-ao-s26.md` | `work` | yes | — | 50 | `133bc84da3c4faf4fe0db30afa44a5a4c40ab77407ca16e8c94137267589fe5f` |
| 2919 | `plans/work-p6-c2-live-verify-check-s26.md` → `plans/archive/work-p6-c2-live-verify-check-s26.md` | `work` | yes | — | 29 | `682d6e5ecc8b2c9226b8501b6b92079a39f12dcad7b46ae1c67492fa77d242f3` |
| 2920 | `plans/work-p6-c2-live-verify-s25.md` → `plans/archive/work-p6-c2-live-verify-s25.md` | `work` | yes | — | 194 | `4522db551e7ad43bcac97d4619c1096b65a04b66e98d2c6f59fc9dbf8f258f6c` |
| 2921 | `plans/work-p6-c2-q1-draft-fix-s27.md` → `plans/archive/work-p6-c2-q1-draft-fix-s27.md` | `work` | yes | — | 98 | `ea2c12db14a24d57f44a9b5bdfed88cb32cdb3fb89327dd6ca6149f264cbadc9` |
| 2922 | `plans/work-p6-c2-q1-files-s26.md` → `plans/archive/work-p6-c2-q1-files-s26.md` | `work` | yes | — | 17 | `9e42322d8a50f0f91f8a03c32e2fcdfdaca78d0bdd8ba5c715609d4bf1c218b1` |
| 2923 | `plans/work-p6-c2-q1-q5-consistency2-s24.md` → `plans/archive/work-p6-c2-q1-q5-consistency2-s24.md` | `work` | yes | — | 56 | `2cb2678d3a14d19cd63992081896c6672f87d69e5c3d123036ff8f695578c9ba` |
| 2924 | `plans/work-p6-c2-q2-draft-check-b-s26.md` → `plans/archive/work-p6-c2-q2-draft-check-b-s26.md` | `work` | yes | — | 83 | `317dc7acffd5a7010e0bea805f6d47a272d12f2f22621abdf660537237955939` |
| 2925 | `plans/work-p6-c2-q2-files-s26.md` → `plans/archive/work-p6-c2-q2-files-s26.md` | `work` | yes | — | 107 | `d3898a8d1a484566b268771a2bfc4dc4e4edeb82931b3093c4508d3152575e2b` |
| 2926 | `plans/work-p6-c2-q2-fix3-live-verify-fix-s24.md` → `plans/archive/work-p6-c2-q2-fix3-live-verify-fix-s24.md` | `work` | yes | — | 233 | `0fc5604d733b89819d7cfae6beb56847f6adb5e11e379d0746fcd085a5da3a24` |
| 2927 | `plans/work-p6-c2-q2-fix3-live-verify-s24.md` → `plans/archive/work-p6-c2-q2-fix3-live-verify-s24.md` | `work` | yes | — | 47 | `4a0d00574755816714032a143818bbb053c7c35a6a9cdd1333794d25e717dfc5` |
| 2928 | `plans/work-p6-c2-q2-fix3-prep-fix-s24.md` → `plans/archive/work-p6-c2-q2-fix3-prep-fix-s24.md` | `work` | yes | — | 129 | `2b2a4a0241c9af030113e3e0d6a9bf87a62a262764db4f8bee0a6f1fdf2e9ef0` |
| 2929 | `plans/work-p6-c2-q2-memdio-issues-recheck-s24.md` → `plans/archive/work-p6-c2-q2-memdio-issues-recheck-s24.md` | `work` | yes | — | 104 | `b8bd9b8882cc7d4a9f31b9a25c09fe046f85663bd440ed047511c8f7a9fbbec3` |
| 2930 | `plans/work-p6-c2-q2-options-check-h-s26.md` → `plans/archive/work-p6-c2-q2-options-check-h-s26.md` | `work` | yes | — | 95 | `06f933a0709bb81404b74a57e39c68675068d3941288c9ce4f191866b14accda` |
| 2931 | `plans/work-p6-c2-q2-path-count-s26.md` → `plans/archive/work-p6-c2-q2-path-count-s26.md` | `work` | yes | — | 85 | `34c9bb7888a777f9d06888412e7d95318ae7eb82b2a423b787264c933c7c54c2` |
| 2932 | `plans/work-p6-c2-q5-facts-verify-s26.md` → `plans/archive/work-p6-c2-q5-facts-verify-s26.md` | `work` | yes | — | 23 | `37cf09e9722e594cb9125ef805782553ec0d110534da39e0aaab95accd52e633` |
| 2933 | `plans/work-p6-c2-q5-line-count-s26.md` → `plans/archive/work-p6-c2-q5-line-count-s26.md` | `work` | yes | — | 100 | `a0e42a184a362352c73940fab63f4ae626db0a9e5240415e1ea33419f8783420` |
| 2934 | `plans/work-p6-c2-q5-readme-state-s26.md` → `plans/archive/work-p6-c2-q5-readme-state-s26.md` | `work` | yes | — | 27 | `dfce4a53e0d2549b8c5dc2a27e339756803a4902cff72456a990d01a717235aa` |
| 2935 | `plans/work-p6-c2-q5-state-s26.md` → `plans/archive/work-p6-c2-q5-state-s26.md` | `work` | yes | — | 54 | `341266c275cd56e114c6771c964c42c2f21e10c1e438d52b57904a514d4b1c8f` |
| 2936 | `plans/work-p6-c2-q5-verify-s26.md` → `plans/archive/work-p6-c2-q5-verify-s26.md` | `work` | yes | — | 210 | `61a70ef0622f6b8db37fc6c14f8485f8b9aaac2d7b714f7a2088d71c96fb41f2` |
| 2937 | `plans/work-p6-c2-rulings-check-f-s26.md` → `plans/archive/work-p6-c2-rulings-check-f-s26.md` | `work` | yes | — | 144 | `a9d4e19291bff8d97c3498b6519caefe5a59a2dba5c20180bbc3f75637d2aa22` |
| 2938 | `plans/work-p6-c2-vote-final-note-s24.md` → `plans/archive/work-p6-c2-vote-final-note-s24.md` | `work` | yes | — | 9 | `e6e8960d75081a02524c4d6b501aaecc00cb38ddb37b8a9742e8b5e6e4f628c5` |
| 2939 | `plans/work-p6-c3-archive-pairing-audit-fix-s24.md` → `plans/archive/work-p6-c3-archive-pairing-audit-fix-s24.md` | `work` | yes | — | 167 | `9152a172ab421b6db60770728fa4478aae01e78f13b7c81cea100eedcfe841b7` |
| 2940 | `plans/work-p6-c3-archive-pairing-audit-s24.md` → `plans/archive/work-p6-c3-archive-pairing-audit-s24.md` | `work` | yes | — | 67 | `5629f310efaad9c8a4269f69542a116c48ae51f59d825ccd0206b022ed21000b` |
| 2941 | `plans/work-p6-c3-archive-pairing-s26.md` → `plans/archive/work-p6-c3-archive-pairing-s26.md` | `work` | yes | — | 67 | `d6d19f1f66a0dc5c182451c54ff4a448d8bf6db3c93034d34bc2fef2f267e7d7` |
| 2942 | `plans/work-p6-c3-census-script-s24.md` → `plans/archive/work-p6-c3-census-script-s24.md` | `work` | yes | — | 124 | `810f07f961536514eac9e373a64eaf1c84fcb02d38268f9161c4e26675b61fdc` |
| 2943 | `plans/work-p6-c3-checklist-check-b-s26.md` → `plans/archive/work-p6-c3-checklist-check-b-s26.md` | `work` | yes | — | 185 | `b75dd8a27982146de8a148bc40c8886e822c57b76e6bb4d21cf51993cd2a8fa4` |
| 2944 | `plans/work-p6-c3-classifier-fix3-review-s34.md` → `plans/archive/work-p6-c3-classifier-fix3-review-s34.md` | `work` | no | ?? | 14 | `ec988d0b7e683060afbc42c0d651f39d5d8a27f0882cfbd8a345f1c7299e2260` |
| 2945 | `plans/work-p6-c3-classifier-fix4-s34-wording-result.md` → `plans/archive/work-p6-c3-classifier-fix4-s34-wording-result.md` | `work` | no | ?? | 28 | `46d0accdc7fdd481a325b97f9859d598203cce792e6e7dc9ffb39dec4089f862` |
| 2946 | `plans/work-p6-c3-control-facts-s26.md` → `plans/archive/work-p6-c3-control-facts-s26.md` | `work` | yes | — | 40 | `8d7348a58c9ede910193b3cd0b707bc4733030b1e2afcf6e479621a4fb1a82d7` |
| 2947 | `plans/work-p6-c3-control-files-fix-s25.md` → `plans/archive/work-p6-c3-control-files-fix-s25.md` | `work` | yes | — | 77 | `10881ba1c04e37ff9b7f73265eb07c5881914b694cb6ba953c3464ff387c2647` |
| 2948 | `plans/work-p6-c3-control-unique-s26.md` → `plans/archive/work-p6-c3-control-unique-s26.md` | `work` | yes | — | 91 | `21091a5b541800b12f465cca78b0b12fd873769d20bdfd2a6848cedf93073edd` |
| 2949 | `plans/work-p6-c3-control-verify-fix-s26.md` → `plans/archive/work-p6-c3-control-verify-fix-s26.md` | `work` | yes | — | 86 | `4016587c2b5a1c80b543ea6fbf98d3512a5dd80d3aff0634b206022b7210e944` |
| 2950 | `plans/work-p6-c3-exec-draft-lines-ar-s26.md` → `plans/archive/work-p6-c3-exec-draft-lines-ar-s26.md` | `work` | yes | — | 41 | `9699957c05f7cf6c9067247c6d7c892c3705e8a8633dc258bce39710d2a0e25e` |
| 2951 | `plans/work-p6-c3-exec-draft-s24-headings-as-s26.md` → `plans/archive/work-p6-c3-exec-draft-s24-headings-as-s26.md` | `work` | yes | — | 92 | `ee1219db0abaf4b59845a786688b679b2eeac71b5afa6e11d697eea2caefb7ef` |
| 2952 | `plans/work-p6-c3-inv-fix-check-h-s26.md` → `plans/archive/work-p6-c3-inv-fix-check-h-s26.md` | `work` | yes | — | 120 | `6d01dbbbe584c878da4779df4782d889d0183cdc245265c1c7dee9b71afe948d` |
| 2953 | `plans/work-p6-c3-latest-facts-check-s26.md` → `plans/archive/work-p6-c3-latest-facts-check-s26.md` | `work` | yes | — | 69 | `44e94eb898aecda6c809005712c810ccc10bec1c78466976a5fe37f47d74892c` |
| 2954 | `plans/work-p6-c3-link-checker-rereview-s34.md` → `plans/archive/work-p6-c3-link-checker-rereview-s34.md` | `work` | no | ?? | 21 | `d71ab557461ae3b90908bded32ab78179412a4aeaacc99b07a204c4772660c19` |
| 2955 | `plans/work-p6-c3-live-set-s26.md` → `plans/archive/work-p6-c3-live-set-s26.md` | `work` | yes | — | 25 | `98830291b4ce1f1eb4b027104e7dd824063203e71fed1dc2e6aec27c7415cb6a` |
| 2956 | `plans/work-p6-c3-move-checklist-s25.md` → `plans/archive/work-p6-c3-move-checklist-s25.md` | `work` | yes | — | 182 | `d605a4dc25dd0818984fe61fe8e0d69bc3257faa714937f9dbea41cf10e7bfc4` |
| 2957 | `plans/work-p6-c3-move-set-s26.md` → `plans/archive/work-p6-c3-move-set-s26.md` | `work` | yes | — | 148 | `7476ddbe6f36086e87ae7a89c034269649524f26a6cbffdd612ff7c6ad657a0a` |
| 2958 | `plans/work-p6-c3-movecheck-facts-s26.md` → `plans/archive/work-p6-c3-movecheck-facts-s26.md` | `work` | yes | — | 81 | `fd50aefe03415fcdc5a34250d037f9f36dc0a744ac51152046ec03c33fffc919` |
| 2959 | `plans/work-p6-c3-moves-check-fix-fix-s26.md` → `plans/archive/work-p6-c3-moves-check-fix-fix-s26.md` | `work` | yes | — | 102 | `f3abf4875273147462a3e5f70ed1db39af664a06bd26ab3b88951e385f4f490d` |
| 2960 | `plans/work-p6-c3-moveset-verify-s26.md` → `plans/archive/work-p6-c3-moveset-verify-s26.md` | `work` | yes | — | 60 | `d4d99d81bbe84595f2ad4b4103ced38a4b8facb50d301ebdb6e038535fa035c7` |
| 2961 | `plans/work-p6-c3-readme-fix-s34.md` → `plans/archive/work-p6-c3-readme-fix-s34.md` | `work` | no | ?? | 30 | `e7244ce1a64bdf8f6ff4748a5d14253ee159eff5ba71672685d999640f8e971a` |
| 2962 | `plans/work-p6-c3-readme-rereview-s34.md` → `plans/archive/work-p6-c3-readme-rereview-s34.md` | `work` | no | ?? | 23 | `b736ca5a902400534aea66551c814f292fa5c75d03de945f819fccab4017ba8e` |
| 2963 | `plans/work-p6-c3-sample-review-s34.md` → `plans/archive/work-p6-c3-sample-review-s34.md` | `work` | no | ?? | 23 | `ebd9c5a661629b526364bd74faeca368833d33362705e59dab5f7821b6de27d7` |
| 2964 | `plans/work-p6-c4-addendum-fix3-verify-s24.md` → `plans/archive/work-p6-c4-addendum-fix3-verify-s24.md` | `work` | yes | — | 8 | `adb3971f754d103778d9dd7ef43e89465614827036efbc25bbc054d730197342` |
| 2965 | `plans/work-p6-c4-addendum-hash-s26.md` → `plans/archive/work-p6-c4-addendum-hash-s26.md` | `work` | yes | — | 74 | `61eb07fd70a3b9df5d8d7ed18a9a2e99bfd58c4435dff6124fba9037ccf641a5` |
| 2966 | `plans/work-p6-c4-addendum-target-fix-s25.md` → `plans/archive/work-p6-c4-addendum-target-fix-s25.md` | `work` | yes | — | 84 | `685d92b33782b4a6a713cbc865782a1581e5f64329b871988bf482deafde5e06` |
| 2967 | `plans/work-p6-c4-addendum-targets-fix-s26.md` → `plans/archive/work-p6-c4-addendum-targets-fix-s26.md` | `work` | yes | — | 97 | `4ed9e33ca9c01637d5ad72d5ae6096d524afd51735a05787e0d3d9d2bf4cfe3a` |
| 2968 | `plans/work-p6-c4-addendum-targets-fix2-s26.md` → `plans/archive/work-p6-c4-addendum-targets-fix2-s26.md` | `work` | yes | — | 60 | `4572291b054b436a337572613de357bb2c7177d872928432f6328b64a838b9c2` |
| 2969 | `plans/work-p6-c4-addendum-targets-s26.md` → `plans/archive/work-p6-c4-addendum-targets-s26.md` | `work` | yes | — | 36 | `f9b72af5b75357efffc3f93441b41dce226db11b00110f1d5b72bac6b3e40281` |
| 2970 | `plans/work-p6-c4-addendum-verify-fix2-s24.md` → `plans/archive/work-p6-c4-addendum-verify-fix2-s24.md` | `work` | yes | — | 113 | `14a515c569a8ebb7d9198ec2f0e046b268613bb8e9ca365f0cb6631404f89b32` |
| 2971 | `plans/work-p6-c4-addendum-verify-fix3-s24.md` → `plans/archive/work-p6-c4-addendum-verify-fix3-s24.md` | `work` | yes | — | 59 | `ed62b8104455e80678abbbc8339001b54d0143b328c22d878ad83cf7b4f3711a` |
| 2972 | `plans/work-p6-c4-approved-checklist-diff-fix-s24.md` → `plans/archive/work-p6-c4-approved-checklist-diff-fix-s24.md` | `work` | yes | — | 160 | `1e7c04d3fa77bd2b3b3030130d75c9c254f96cb6d758487eee22ec95cbde0044` |
| 2973 | `plans/work-p6-c4-approved-checklist-diff-s24.md` → `plans/archive/work-p6-c4-approved-checklist-diff-s24.md` | `work` | yes | — | 54 | `87d5df163db170779b2a4812c3562f864ecf21fc95140f97d55b24fc880734cd` |
| 2974 | `plans/work-p6-c4-checklist-check-b-fix-s26.md` → `plans/archive/work-p6-c4-checklist-check-b-fix-s26.md` | `work` | yes | — | 81 | `a5efb20e1e9db1fdbd55ad7e8d15e963fda8bd119ef07067371bc9e21c3c5a3f` |
| 2975 | `plans/work-p6-c4-checklist-check-b-s26.md` → `plans/archive/work-p6-c4-checklist-check-b-s26.md` | `work` | yes | — | 67 | `ab486e3062aec91c389e17b1e55e049886c59dc787eb402d2f4dbdab500c51b8` |
| 2976 | `plans/work-p6-c4-d5-line-recheck-fix-s24.md` → `plans/archive/work-p6-c4-d5-line-recheck-fix-s24.md` | `work` | yes | — | 227 | `51e4f15f29734f614b9a9b203559a4c5ab2218c033f5d0958a3e0000633616f4` |
| 2977 | `plans/work-p6-c4-d5-line-recheck-fix2-s24.md` → `plans/archive/work-p6-c4-d5-line-recheck-fix2-s24.md` | `work` | yes | — | 326 | `1a0d43fcab5b2af10b919c180cf784625196f9663e766cb704c209ed2f908d43` |
| 2978 | `plans/work-p6-c4-d5-map-check-f-s26.md` → `plans/archive/work-p6-c4-d5-map-check-f-s26.md` | `work` | yes | — | 197 | `ecfc734cfa5aacd3c6487377b4f365a9af2e36e4d4f285705d622f67198e29ec` |
| 2979 | `plans/work-p6-c4-exec-checklist-s24-lines-at-s26.md` → `plans/archive/work-p6-c4-exec-checklist-s24-lines-at-s26.md` | `work` | yes | — | 85 | `025a4a95ea4cd2c2b3cc5e08af5163bc1dd9e5b99eaf299a972d4b812fb927d3` |
| 2980 | `plans/work-p6-c4-execution-sequence-snapshot-s24.md` → `plans/archive/work-p6-c4-execution-sequence-snapshot-s24.md` | `work` | yes | — | 9 | `1dd99de9795de5ff903ae52c2cee10d1a584cf90bcbb70fe8c32587b58157754` |
| 2981 | `plans/work-p6-c4-linkgate-approved-note-fix2-s24.md` → `plans/archive/work-p6-c4-linkgate-approved-note-fix2-s24.md` | `work` | yes | — | 45 | `3a8d826e566848e116d00d31a04bab81916c70b642b66a42fe877234b38e3d84` |
| 2982 | `plans/work-p6-c4-linkgate-approved-note-s24.md` → `plans/archive/work-p6-c4-linkgate-approved-note-s24.md` | `work` | yes | — | 116 | `67d7df81d88fcc671c7a717d489195a0a3daeccaa72aa17ae0ddc08052909862` |
| 2983 | `plans/work-p6-c4-linkgate-note-fix-verify-s24.md` → `plans/archive/work-p6-c4-linkgate-note-fix-verify-s24.md` | `work` | yes | — | 356 | `c8cb5429d28dba65beb4e716fa6fe276726fd29517080be85bd27afb8ee570fc` |
| 2984 | `plans/work-p6-c4-rewrite-fix-check-l-s26.md` → `plans/archive/work-p6-c4-rewrite-fix-check-l-s26.md` | `work` | yes | — | 135 | `05a5c55441ce50b1951bb61c6199041f07ebb7fadacfa377919e0e6af1daa9d2` |
| 2985 | `plans/work-p6-c4-rewrite-fix2-check-k-s26.md` → `plans/archive/work-p6-c4-rewrite-fix2-check-k-s26.md` | `work` | yes | — | 127 | `dfd30eb01ffd9c57f11eecf3930832e30ad695f1492f13326e1b0d0b48a93afa` |
| 2986 | `plans/work-p6-c4-route-check-s26.md` → `plans/archive/work-p6-c4-route-check-s26.md` | `work` | yes | — | 105 | `aeb3d8895b7386e9567d4919906e6207e861d57bdbedca5ae5bdfbce2f8b2d5b` |
| 2987 | `plans/work-p6-c4-route-verify-fix-s26.md` → `plans/archive/work-p6-c4-route-verify-fix-s26.md` | `work` | yes | — | 240 | `5488ab8457abbe3eb599288f10c258ab1955c8fc79acd2d7ba369c4ab8f3d05e` |
| 2988 | `plans/work-p6-c4-strict-link-gate-audit-fix-s24.md` → `plans/archive/work-p6-c4-strict-link-gate-audit-fix-s24.md` | `work` | yes | — | 147 | `b33356711a23627f35afc4c4a2a95ababf59dfa663bb2f2a57cee6dd36e045f7` |
| 2989 | `plans/work-p6-c4-strict-link-gate-audit-s24.md` → `plans/archive/work-p6-c4-strict-link-gate-audit-s24.md` | `work` | yes | — | 96 | `ec922edb27acb6126f8be7e13bfded36a35d2a6c77bed1c6620f60dd108a9428` |
| 2990 | `plans/work-p6-c4-targets-check-s26.md` → `plans/archive/work-p6-c4-targets-check-s26.md` | `work` | yes | — | 167 | `0d4f0103435e03104dc655665b141a83207330c54deb416a0bcc453a7b365a49` |
| 2991 | `plans/work-p6-c4-targets-s26.md` → `plans/archive/work-p6-c4-targets-s26.md` | `work` | yes | — | 79 | `a82e0ad24bef8f815be98eaf88856afb9257e5144872e003e2e8b1458c8e9e62` |
| 2992 | `plans/work-p6-c4-validator-options-s24.md` → `plans/archive/work-p6-c4-validator-options-s24.md` | `work` | yes | — | 8 | `797db1f6817b3c9baac9f89c811dd048e29b899a6d21ff55dafcc62ecd6c5276` |
| 2993 | `plans/work-p6-c4-validator-route-draft-verify-fix-s24.md` → `plans/archive/work-p6-c4-validator-route-draft-verify-fix-s24.md` | `work` | yes | — | 133 | `9f2324f4edf13a382a66af8e5b4930f8b5d030f13239542aff3400083ccbd0d4` |
| 2994 | `plans/work-p6-c4-validator-route-draft-verify-s24.md` → `plans/archive/work-p6-c4-validator-route-draft-verify-s24.md` | `work` | yes | — | 62 | `080ac084e9ae03a2f4939feb5667b1f8cc2c66745b174b407725e772d4d99b08` |
| 2995 | `plans/work-p6-c5-approval-ledger-s24.md` → `plans/archive/work-p6-c5-approval-ledger-s24.md` | `work` | yes | — | 4 | `4720200113c634ffa8fa42311ae565bf24f169df9e7ecf188ae3dd7a907d1182` |
| 2996 | `plans/work-p6-c5-audit-trail-prep-s24.md` → `plans/archive/work-p6-c5-audit-trail-prep-s24.md` | `work` | yes | — | 5 | `b42e34c68d7dbdc767c266566a5871ea131043fdf1a7a8bc0e4f55ed0d610357` |
| 2997 | `plans/work-p6-c5-c6-c7-dag-verify-s27.md` → `plans/archive/work-p6-c5-c6-c7-dag-verify-s27.md` | `work` | yes | — | 206 | `6856271da11ca4f6a21208c6eb4e40f242a46a63c32bd47dc57006419aa85601` |
| 2998 | `plans/work-p6-c5-checklist-status-s24.md` → `plans/archive/work-p6-c5-checklist-status-s24.md` | `work` | yes | — | 4 | `2948b634e1b7159de512b8941ccab0a6ab62ada61560e670019f6316ce63bf25` |
| 2999 | `plans/work-p6-c5-exec-draft-lines-ar-s26.md` → `plans/archive/work-p6-c5-exec-draft-lines-ar-s26.md` | `work` | yes | — | 187 | `cd67ad7f5c104b2d42362c938408b50c54534a3f5cf5b133b22a5e5ec36947ef` |
| 3000 | `plans/work-p6-c5-prereqs-s26.md` → `plans/archive/work-p6-c5-prereqs-s26.md` | `work` | yes | — | 179 | `37f56750008219e7eb2b8672114a3a8f5f0368c1240140740905e6a7536796e7` |
| 3001 | `plans/work-p6-c6-c7-final-fix-s26.md` → `plans/archive/work-p6-c6-c7-final-fix-s26.md` | `work` | yes | — | 59 | `da1d80f131e54a8c07c04fd74ee8aa74538970bda82648afa429875e507da676` |
| 3002 | `plans/work-p6-c6-exec-checklist-s24-lines-at-s26.md` → `plans/archive/work-p6-c6-exec-checklist-s24-lines-at-s26.md` | `work` | yes | — | 64 | `d208557a669a76ba017371e500ab8798dded2e68d35057527757559b14529ab8` |
| 3003 | `plans/work-p6-c6-status-verify-s26.md` → `plans/archive/work-p6-c6-status-verify-s26.md` | `work` | yes | — | 144 | `a46a9216f8588bcb7e7cc53c27c1379759353a5b01c75cd0e9db0bef23fdfe1e` |
| 3004 | `plans/work-p6-c7-approval-status-s26.md` → `plans/archive/work-p6-c7-approval-status-s26.md` | `work` | yes | — | 201 | `c842032a238d2e0f786f4d859ba1ee48e10d1403c9f2e987f1d478095e261ee0` |
| 3005 | `plans/work-p6-c7-fix4-check-s-s26.md` → `plans/archive/work-p6-c7-fix4-check-s-s26.md` | `work` | yes | — | 143 | `674d20fbee40580217db885a7299816d58e764cc1781cc223459092bce5e385f` |
| 3006 | `plans/work-p6-c7-fix4-inherited-gate-check-s24.md` → `plans/archive/work-p6-c7-fix4-inherited-gate-check-s24.md` | `work` | yes | — | 62 | `7980eecce718199f14b9cec6dbfcdd3c939de54e56eba3fc3b681589f5fc8480` |
| 3007 | `plans/work-p6-c7-fix4-prep-note-fix2-s24.md` → `plans/archive/work-p6-c7-fix4-prep-note-fix2-s24.md` | `work` | yes | — | 268 | `0d1f0df876bb221a94217040e8606d852adb374d150076a14bbd50133f2ac830` |
| 3008 | `plans/work-p6-docs-plan-check-b-s26.md` → `plans/archive/work-p6-docs-plan-check-b-s26.md` | `work` | yes | — | 141 | `e37b81c7d49f47988cfac3c4388d4f106b9ab98db8447d1932bd0227d341c01c` |
| 3009 | `plans/work-p6-exec-plan-headings-ap-s26.md` → `plans/archive/work-p6-exec-plan-headings-ap-s26.md` | `work` | yes | — | 52 | `226b2374b1eecca102aa79b10f8bc8cca1ab1bfd85b3709e6dd0cac84a28e223` |
| 3010 | `plans/work-p6-exec-plan-refs-check-q-s26.md` → `plans/archive/work-p6-exec-plan-refs-check-q-s26.md` | `work` | yes | — | 103 | `23259f51ed9ca86786a5868ffeba52cb26f39426ece5e58b0d1f045758956f42` |
| 3011 | `plans/work-p6-link-baseline-check-f-s26.md` → `plans/archive/work-p6-link-baseline-check-f-s26.md` | `work` | yes | — | 99 | `40eedf1f3a59d45c3d2dab8e966dfa49695b07c19ea8434fda4683c20e2ce972` |
| 3012 | `plans/work-p6-link-baseline-live2-s24.md` → `plans/archive/work-p6-link-baseline-live2-s24.md` | `work` | yes | — | 81 | `cc0a2037bd594b3ea7b0ff74d17ac9dcd00eaa157fde528df6c49571409a6f56` |
| 3013 | `plans/work-p6-merge-map-check-j-s26.md` → `plans/archive/work-p6-merge-map-check-j-s26.md` | `work` | yes | — | 128 | `c6c6c7d592dc95aa1968d5a514c25574b023301721ac4eca22d654b101874e73` |
| 3014 | `plans/work-p6-release-checklist-check-b-s26.md` → `plans/archive/work-p6-release-checklist-check-b-s26.md` | `work` | yes | — | 162 | `5aeba730f5512fbd259eb6029a4ca528af7d23c7d13f4a1c62d24af944d6fd0a` |
| 3015 | `plans/work-p6-ruling-request-draft-s27.md` → `plans/archive/work-p6-ruling-request-draft-s27.md` | `work` | yes | — | 279 | `b7eb458d97fce11f614674f2b1c61b6dd3f91d87541e3b8ee7878ef47d6e5313` |
| 3016 | `plans/work-p6-rulings-check-fix2-s26.md` → `plans/archive/work-p6-rulings-check-fix2-s26.md` | `work` | yes | — | 59 | `935896be525939f13f58c352784a9a0b45b48b2d51ddbb841ea51604658381d3` |
| 3017 | `plans/work-p6-user-gated-check-c-s26.md` → `plans/archive/work-p6-user-gated-check-c-s26.md` | `work` | yes | — | 114 | `6e826833ee7fe00f6ddaeaa919e2905805b6e21b0b78b42a39832f17ada729c5` |
| 3018 | `plans/work-p6-user-questions-s27.md` → `plans/archive/work-p6-user-questions-s27.md` | `work` | yes | — | 21 | `749d33b88c26f152863dd0a2f7b922516e264eb0d3ca6e97076030b749c7249c` |
| 3019 | `plans/work-p6-user-questions-verify-s27.md` → `plans/archive/work-p6-user-questions-verify-s27.md` | `work` | yes | — | 166 | `2909b07d217756ec84ccbefdb53c7f47b5e2979bf860c6fc8becd7557e7f6793` |
| 3020 | `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` → `plans/archive/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | `work` | yes | — | 625 | `c14264c6808128659e819cac63437a6a2c61ed77dce8a84f913f06e1034c4b3c` |


### 2.1 Supersession and executed-set derivation (v1797778932 A)

Basis = actual executed moves (option A). Commands and exit codes:

| Command | rc | Result |
|---|---:|---|
| `git show e6e42d8 --name-status -M --format=` | 0 | 3,011 `R100` renames of `plans/*.md` (all `.md`); other `A`/`M` in e6e42d8 are review/script/README adds, not C3 moves |
| `git ls-files plans/archive | wc -l` | 0 | 3,030 tracked archive files (3,021 `.md` incl. `CONSOLIDATION-SUMMARY.md`, 6 `.txt`, 2 `.py`) |
| `python3 scripts/c3_archive_move.py --apply --all … (s38, cumulative)` | 0 | `executed=3029` (pilot 100 + remainder 2929); cumulative log = 3,029 |
| `python3 (manifest content_sha256 vs git cat-file HEAD blob)` | 0 | 3,020/3,020 match |

Census vs the frozen 160 (`plans/work-p6-c5-c3-reconcile-s40.md` §1): 93 ARCHIVE CANDIDATE held, 64 KEEP LIVE, 3 DEFER/USER-GATED — all **unmoved**. The 160 are superseded, not re-derived.

### 2.2 Executed census vs frozen 160

| Disposition (frozen 160) | Count | Outcome today |
|---|---:|---|
| ARCHIVE CANDIDATE (held) | 93 | unmoved; manifest was **user-signed at s35** (`bfa34125…`); `approval_status: HOLD — PENDING USER SIGN-OFF` is a **stale pre-signature snapshot field** (identical on all 3,308 ARCHIVE rows, not the execution predicate). The 93 stayed live because they lie in the **execution-time 279-row external-reference hold set** (3,308 archive − 3,029 executed); a separate **strict-link acceptance** still applies to them at C7. |
| KEEP LIVE | 64 | unmoved; `inbound_reference_count > 0` from the 7 root live docs, or membership of an approved live phase-6 control |
| DEFER / USER-GATED | 3 | unmoved; held for **C7-release-gating** and are **user-gated** (no move until the user authorises C7) — the global manifest is **already signed**; these await the C7/user gate, not a missing signature. |

The signed manifest (revision 2, capture 2026-12-19T15:13:34Z, `bfa34125…`) governs C3 execution per its `governance` list and postdates prep s23; the 160 frozen rows are historical only.

### 2.3 Scope mapping for C3 manifest scopes outside C5 SCOPE_VOCAB

The signed manifest uses phase-scoped labels for Phase 5/6 control docs that are outside the validator `SCOPE_VOCAB` (`review`, `evidence`, `analysis`, `verification`, `gates`, `phase-plans`, `phase-specific`, `workflows`, `addenda`, `work`, `legacy-roadmap`, `tracker`). C5 vocabulary has no per-phase or per-chunk scope, so every such label maps to the canonical `phase-specific` bucket (the C5 category for phase-scoped control & working records). `parse_frozen_c3` enforces `scope ∈ SCOPE_VOCAB`; the mapped value in this table is the canonical one.

| C3 manifest scope (outside SCOPE_VOCAB) | mapped to C5 `scope` | example path |
|---|---|---|
| `other` | `phase-specific` | `plans/resolution-phase5-exit-audit-s30.md` |
| `phase5` | `phase-specific` | `plans/phase5-c16-truncation-companion-draft-s24.md` |
| `phase6` | `phase-specific` | `plans/phase6-archive-summary-state-check-s27.md` |
| `phase6-c2` | `phase-specific` | `plans/phase6-c2-disposition-analysis-fix3-s24.md` |
| `phase6-c4` | `phase-specific` | `plans/phase6-c4-execution-checklist-rewrite-s24.md` |
| `phase6-c5` | `phase-specific` | `plans/phase6-c5-checklist-verify-s27.md` |
| `phase6-c6` | `phase-specific` | `plans/phase6-c6-execution-checklist-fix-s27.md` |

**Census (labels, not rows):** this table lists the **7** out-of-vocabulary labels; the executed `.md`
rows carry **16** of them — `phase6-c2`×9, `phase6`×2, `phase5`×1, `phase6-c4`×1, `phase6-c5`×1,
`phase6-c6`×1, `other`×1 (16 rows total). The **16** mapped rows all land on `phase-specific`; the
remaining **3,004** executed `.md` rows keep their in-vocab manifest scope (`review`, `work`).


### 2.4 Fail-closed handling of non-manifest artifacts (summary-only, grammar unchanged)

The validator manifest grammar (validator.py MANIFEST_LINE_RE / §8) requires `<file> ∈ [A-Za-z0-9._ -]+\.md` with a `.md` destination. The 9 executed moves below cannot satisfy that grammar (`.txt` / `.py` / malformed `.md` filename), so they are **not** weakened into manifest rows and are **not** omitted — they are recorded as summary-only, non-manifest artifacts with evidence (source path, extension, and the git/add evidence). The manifest grammar, chunk vocab, checker policy and the protected / KEEP LIVE / DEFER rows are all unchanged.

| source (in archive) | ext | why not a manifest row |
|---|---|---|
| `plans/archive/review-p6-c3-sample-50-s34.txt` | `txt` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/temp_c8_lines.txt` | `txt` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/work-p5-c15-fresh-s27.txt` | `txt` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/work-p5-c16-ecc-fix-s27-cargo-byte-parity.txt` | `txt` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/work-p5-c16-ecc-fix-s27-pytest.txt` | `txt` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/work-p5-c16-ecc-tests-fix-s27-9file-run.txt` | `txt` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/work-p5-c16-probe.py` | `py` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/work-p5-c16-probe2.py` | `py` | has a non-`.md` extension (not `*.md`) |
| `plans/archive/work-p5-c6-exit-claims-s26.md`,content:` | `malformed` | malformed `.md` filename (does not satisfy `[A-Za-z0-9._ -]+\.md`, contains `,`/`:`) |

Evidence: all 9 are tracked in `git ls-files plans/archive` (committed in e6e42d8) and are part of the 3,029 executed moves per the s38 mover log (`executed=3029`, `errors=[]`); none are manifest rows. The C3 mover log `plans/work-p6-c3-remainder-s38-result.md` records the full executed set (3,029) including these.

> **No weakening.** `parse_manifest` (validator.py) still rejects any non-`.md` line; no validator > change and no silent omission. The manifest (§8) remains the only C5 move-record surface; these > 9 are archival side-effects documented in this prep and the summary, not C5 move rows.


### 2.5 Change control

The executed set is the rows in the table above (3,020 `.md` rows) plus the four C1 rows (§4) and any C2 row that a recorded decision activates (§5). The manifest grammar, chunk vocab, checker policy, the protected LIVE set (§3), and the KEEP LIVE / DEFER / held rows are all unchanged. Adding, removing, renaming or re-scoping any row requires a new review of this file; C5 must not "reconcile" a difference by editing the manifest to match the tree.


### 2.6 Historical preserved 160-row snapshot (2026-12-17, superseded; non-parsed evidence)

| historical # (superseded 2026-12-20; non-parsed) | source → destination (owner C3) | scope | tracked | dirty | lines | sha256 |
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

**Deferral (post-execution, 2026-12-20).** All 69 rewrites target **live files that never moved** —
every one of the 69 rewrite source files still exists in its live location (68 move-dependent R1/R2/R3
sources + the R4 typo source), and **0/69** were archived. The 68 move-dependent R1/R2/R3 rewrites are
**deferred** to C6/C7 source-side remediation; their evidence is preserved here as historical (the live
source files still carry their pre-rewrite links). The independent R4/C6 typo repair (row 69,
`plans/phase3-linux-targets.md:320`) is **preserved** and must not be dropped by the deferral. See §9
item 4 and §10 V4.

**Executed-set rewrite-inventory regeneration (post-execution).** The 3,020 executed files were moved
**with their pre-rewrite links intact**, so they contribute fresh link findings and the checker must be
re-measured against the live tree for C6/C7 source-side remediation (a live re-measure is, e.g.,
`OK=608 WARN=0 FAIL=400`) rather than relying on the historical 69-row table. The dated, durable pre
baselines are the signed-manifest `link_baseline` (`OK=594 WARN=0 FAIL=392`) and
`plans/c5-link-baseline-s40.json` (`OK=595 WARN=0 FAIL=392`, captured 2026-12-20T09:37Z; kept distinct
from the manifest baseline per review r3 §5). C6/C7 regenerates the executed-set link/rewrite inventory
from the live tree — not from the historical 69-row table (§7) and not from absent `/tmp` JSON (V5/§11).
See §9 item 4 and §10 V4.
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

## 9. Procedure after execution (draft-first; nothing moves again)

The C1/C3 moves are already executed (`e6e42d8`: 3,011 tracked `R100` renames of `plans/*.md` plus
**18 untracked** plain-path additions = **3,029** executed moves). The 18 untracked adds are **9 valid
Markdown** moves (tracked=no, `dirty=??`) plus **9 non-manifest artifacts** (6 `.txt`, 2 `.py`, 1 malformed
`.md` filename) — the latter are fail-closed summary-only records, not manifest rows (§2.4). Because
nothing moves again, the old pre-execution live-tree steps are replaced below by a draft-first authoring
procedure plus a **separately reviewed validation route/fixture** for historical preflight semantics.

1. **Draft-first authoring (C5, decision v1797759190 A).** C5 issues its initial draft first: the
   manifest (§8) + the append-only execution log on the flat summary
   (`plans/archive/CONSOLIDATION-SUMMARY.md`, decision v1797758846). C5 emits one §8 line per executed
   `.md` move (3,020 rows, §2) with the frozen pre-move `scope`/`sha256`/`lines`; sort order C1 rows
   first, then C3 rows by source path; the optional C2 row last. No `git mv`/`mv`, no `find`
   inference.
2. **Separately reviewed validation route/fixture.** Because unchanged V1 preflight against the live
   tree fails closed (C1/C3 sources are absent, destinations exist), the historical preflight semantics
   are exercised on a **separately reviewed validator run + fixture** (the isolated copy passing the
   94/94 suite) — not as a live-tree gating command. The live-tree V1 parse is informational only.
3. **Fail-closed executed-set reconciliation.** Assert the executed set (3,011 tracked + 18 plain-path
   adds) against authoritative per-file evidence: `git show e6e42d8 --name-status` (tracked renames),
   the signed manifest `content_sha256` (matches archive bytes 3,020/3,020), and archive directory
   contents. The 9 non-manifest artifacts are reconciled as summary-only (not dropped, not weakened);
   `parse_frozen_c3` yields exactly the 3,020 valid `.md` rows.
4. **Rewrite handling (deferred) + executed-set inventory regeneration.** The 68 move-dependent R1/R2/R3
   rewrites are **deferred** to C6/C7 (source-side remediation); their evidence is preserved as historical
   (§7). The independent R4/C6 typo repair (row 69, `plans/phase3-linux-targets.md:320`) is
   **preserved and must not be dropped** by the deferral. C6/C7 source-side remediation operates on a
   **regenerated executed-set link/rewrite inventory**: the 3,020 executed files were moved with their
   pre-rewrite links intact and are re-measured against the live tree (e.g. `OK=608 WARN=0 FAIL=400`),
   using the dated baselines `plans/c5-link-baseline-s40.json` (`OK=595 WARN=0 FAIL=392`, 2026-12-20T09:37Z)
   and the signed-manifest `link_baseline` (`OK=594 WARN=0 FAIL=392`) — **not** the historical 69-row table.
5. **Summary emission (C5):** §12.
6. **Verification:** run the V1–V7 suite (§10) and the absolute gate (§11). The run must **not** fail
   closed on a missing `/tmp/opencode/c5-pre.json` (that stale pre-execution `/tmp` JSON is absent). V5
   uses an executable pre input per V5/§11: a named schema-valid durable raw checker JSON with a `broken`
   identity list, a fail-closed adapter normalizing the durable raw capture into V5's schema, or the
   separately reviewed real-tree fixture from §9 item 2 — never summary counts alone. The absolute gate
   is **exit 0 with `FAIL=0` and `WARN=0`**. Any failure = no sign-off; the file is not "fixed up" to pass.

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

**V2 — actual moves ↔ executed set (authoritative per-file evidence).**
Sources: (a) `git show e6e42d8 --name-status` (the 3,011 tracked `R100` renames of `plans/*.md`);
(b) `git status --porcelain=v2 -z` parsed as (source, destination) pairs, not counted; (c) the
filesystem: every destination exists, every source path is absent; (d) the signed manifest
`content_sha256` (matches archive bytes 3,020/3,020) and archive directory contents. Assert these
describe the same executed set — 3,011 tracked renames + 18 plain-path adds — and that the Markdown
files under `plans/archive/` contain no `.md` outside `{executed destinations} ∪ {CONSOLIDATION-SUMMARY.md}`.
The 18 untracked adds are **9 valid Markdown moves** (tracked=no) plus **9 non-manifest artifacts**
(6 `.txt`, 2 `.py`, 1 malformed `.md`); the latter are reconciled as summary-only, fail-closed records
(not manifest rows, not dropped, not weakened). No claim that the summary JSON is a per-operation TSV.

**V3 — content preservation (hash, with exact rewrite allowance).**
For each row: if `sha256(dst) == frozen sha256`, pass. Otherwise the file must be one with approved
rewrite rows; reconstruct the pre-move content by inverse-applying exactly those rows
(`../../`→`../` for R1, `../phase-plan…`→`phase-plan…` for R2) on the named lines, then require
`sha256(reconstructed) == frozen`, and require that a `difflib.unified_diff` between reconstructed
and frozen shows **no other** changed line. Any other difference = fail (unexpected modification).

**V4 — rewrite identity (R4 preserved; R1/R2/R3 deferred).**
The independent R4 typo repair (row 69, `plans/phase3-linux-targets.md:320`: `phase3-wheel极matrix.md`
→ `phase3-wheel-matrix.md`) is **preserved** and must resolve after the move (it is broken
independently of any move; owner C6). The 68 move-dependent R1/R2/R3 rewrites are **deferred** to
C6/C7 source-side remediation; their pre-move evidence is preserved as historical (§7). Oracle: assert
the preserved R4 row's old target is absent at its line and the new target is present and resolves;
assert the 68 deferred rows carry preserved evidence and are **not** applied to the live tree; and no
rewrite is applied to a file outside its owner set. R4's typo must not disappear under the deferral.

**Regenerated executed-set inventory (C6/C7 step; §9 item 4).** Before its assertions V4 uses the
regenerated executed-set link/rewrite inventory that C6/C7 re-measures against the live tree
(§9 item 4; §7) — the 3,020 executed files moved with their pre-rewrite links intact — rather than the
historical 69-row table. This regeneration is the named step the acceptance condition requires; it does
not change the R4 oracle or the 68-row R1/R2/R3 deferral above.

**V5 — link-failure identity, not count.**
The set of broken `(path, line, target)` triples must contain **no new member**; repairs are allowed and
listed. A count that stays equal while identities change is a failure (the old `FAIL delta = 0` is
deleted). **Summary counts alone (`OK`/`WARN`/`FAIL` numbers) are never V5 identity evidence** — the
`broken` (and `warnings`) identity triples drive the check. The unchanged V5 implementation
(`validator.py:781`) calls `parse_checker_json`, which requires top-level `root`, `scanned_files`,
`total_targets`, `ok`, `warn`, `fail`, `broken`, and `warnings` (`validator.py:324-356`). The named
durable captures above are only raw evidence and are **not** directly parseable: the signed-manifest
`link_baseline` (`OK=594 WARN=0 FAIL=392`) is a human-readable string, and `plans/c5-link-baseline-s40.json`
(`OK=595 WARN=0 FAIL=392`, 2026-12-20T09:37Z) is a raw capture lacking top-level `root`. Therefore V5's
pre/post inputs must be one of three **executable** routes — never the absent
`/tmp/opencode/c5-pre.json` (that stale pre-execution `/tmp/opencode/…` binding class was removed from V2
by the prior amendment; V1–V7 still do **not** fail closed on its absence):

1. a **named, schema-valid durable raw checker JSON** with a top-level `broken` identity list (e.g. a
   real-tree 392-failure baseline captured under `plans/`), parsed directly by `parse_checker_json`; or
2. a **specified fail-closed adapter** that normalizes a durable raw capture (the signed-manifest
   `link_baseline` string, or `plans/c5-link-baseline-s40.json`) into V5's schema — supplying `root`,
   `scanned_files`, `total_targets`, `ok`, `warn`, `fail`, `broken`, `warnings` — and fails closed if the
   capture cannot be normalized; or
3. the **separately reviewed real-tree fixture** from §9 item 2 (the reviewed V5 run that parses and
   returns `V5 PASS: 0 new identities; FAIL=0 WARN=0`).

The pre baseline is any one of the above (the durable captures above are used via route 2). Every route
yields identity triples for the "no new member" check. The absolute gate is unchanged: **exit 0 with
`FAIL=0` and `WARN=0`**.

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
- **Historical capture (pre-move baseline, measured before the C3 moves; not re-measured here):**
  `OK=132 WARN=0 FAIL=86` (85 vanished `.cao-tasks` targets + the §7.2 typo). Freshly measuring the
  live tree does not lower this — the `.cao-tasks` and typo failures still stand — so this line is
  labelled historical, and the absolute `FAIL=0 WARN=0` rule below is unchanged.
  Exit 0 therefore requires the reviewed source-side repairs in `plans/phase6-link-fix-plan-s23.md`
  under approved ownership — the typo R4 repair, the two repoints, and retirement of the `.cao-tasks`
  links at their citing sources — while checker policy stays unchanged and no broad exclusions are
  applied. Until those land, **C5 sign-off is blocked**; the correct action is to report blocked, not
  to weaken the gate.
- After the gate passes, V5 still runs (V5; §9 item 6): no new broken identities may appear even while
  the count moves from 86 to 0. V5's pre input is an executable one per V5/§9 item 6 — a named
  schema-valid durable raw checker JSON with a `broken` identity list, a fail-closed adapter normalizing
  the durable raw capture (the signed-manifest `link_baseline` `OK=594 WARN=0 FAIL=392`, or
  `plans/c5-link-baseline-s40.json` `OK=595 WARN=0 FAIL=392`, 2026-12-20T09:37Z) into V5's schema, or the
  separately reviewed real-tree fixture — never the absent `/tmp/opencode/c5-pre.json`, and never
  summary counts alone. The absolute gate is **exit 0 with `FAIL=0` and `WARN=0`**. `git ls-files
  .cao-tasks | wc -l` must be 0 (the `.cao-tasks` links are retired at their citing sources under the
  source-only route, not skipped).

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

1. The C1/C3 moves are already executed (`e6e42d8`); nothing moves again; the only remaining content
   changes are C4's declared edits and C6's source-side repairs; C2 decisions recorded.
2. The executed set (3,011 tracked + 18 plain-path adds) matches §10 V2 against authoritative
   per-file evidence (`git show e6e42d8 --name-status` + signed manifest content hashes); the 9
   non-manifest artifacts are reconciled as summary-only.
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
   differs, a protected file changed unexpectedly, the preserved R4 row is missing/modified or its typo repair is absent, or the gate cannot reach
exit 0 (the 68 deferred R1/R2/R3 rows are neither required nor verified at C5 sign-off — their
evidence is historical, per §7/§9/§14). Order (approved): C5 draft (item 3) → C6 remediation (item 4)
→ C5 sign-off after green gate (item 5).

## 14. Non-goals

No moves by C5; no content rewrite beyond the 69 rows; no deletion (D-006: move-not-delete, deletion
user-gated); no edits under `docs/releases/phase0/`; no edits to `README.md` (C2) or
`plans/phase-plan.md` (C4); no `.cao-tasks` recovery; no commit/push (D-010/D-011 local-only until
the user authorises). Of the 69 rewrites, 1 (R4, row 69, `plans/phase3-linux-targets.md:320`) is
independent of any move and is preserved; the other 68 (R1/R2/R3) are move-dependent and are
deferred to C6/C7 source-side remediation (§9 item 4, §10 V4) — C5 itself applies none and the
archive keeps its pre-rewrite links.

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

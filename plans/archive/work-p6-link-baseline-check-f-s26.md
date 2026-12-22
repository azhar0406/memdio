# P6 link baseline — live claim verification (s26, check F)

**Task:** `P6-LINK-BASELINE-CHECK-F-S26` — verify the claims in
`plans/phase6-link-baseline-s23.md` against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checklist or script was edited; no Git mutation; no test, build, benchmark or network.
Commands were limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `find`, read-only Python
checks, and `git rev-parse/status/log/show/ls-files/merge-base/cat-file`.
**Capture:** 2026-12-17T15:18–15:21Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked tree differs from HEAD only by
the pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-link-baseline-s23.md` — 443 lines / 46,269 B, sha256
`c05d3d7b26a6836084b4056b904d8e6d75e07931e558e2e5a9c67e980b8e7bd0`, mtime 2026-12-17 04:21:15Z,
tracked at `dfdef82`, clean. Header anchors to `phase5-parity @ 64fae9b` (commit exists and is an
ancestor of HEAD; current branch `phase5-parity`).
**Reviews:** `plans/review-phase6-link-baseline-s23.md` (CHANGES_REQUESTED, 2 corrections),
`plans/review-phase6-link-baseline-fix-s23.md` (CHANGES_REQUESTED, 4 corrections), and
`plans/review-phase6-link-baseline-fix2-s23.md` (**Verdict: APPROVED**, fix-2 state). No later
review file modifies that approval.

---

## 1. Verdict

**The baseline is internally accurate and verified for its 2026-12-17 04:21Z snapshot; its 86-row
inventory is still a valid subset of the live findings.** Table row counts, per-category totals,
per-source rollup, distinct-target table, absence checks, frozen-artifact provenance, owner
assignment and the script/grounding citations all reproduce. All 86 baseline identities
`(path, line, target)` remain present **exactly** in the live checker's broken set.

The main live caveat is scope drift: live at 15:11–15:18Z is `Scanned 3175 Markdown files, 890
relative link(s). OK=531 WARN=0 FAIL=359`, exit 2. The same 22 distinct targets remain, but 273
additional broken identities now come from snapshot copies under `phase5-results/` and new work
docs (e.g. `plans/work-p5-master-evidence-index-s24.md`). Thus "86 / 218 stay stable" was true only
through the document's observation window, and its §8 `MODE=before` script (hard-coded
`EXP_FAIL=86`) no longer passes on the live tree. Minor issues: the frozen-copy note says "verified
in §4" although the provenance paragraph is at `:147` in §3, and §4.1 appears before the `## 4.`
heading.

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Target claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Header: date 2026-12-17 (first observed 2026-12-16), branch `phase5-parity @ 64fae9b`, read-only, owns file only (`:1–4`) | Commit `64fae9be…` exists and `git merge-base --is-ancestor 64fae9b HEAD` returns 0; current branch is `phase5-parity`; target is tracked clean at `dfdef82`; no evidence of edits/moves by it. | **TRUE** |
| 2 | Observed scan: 392 files, 218 links, OK=132 WARN=0 FAIL=86 exit 2; scan-count drift sequence 306→317→319→322→336→392 while counts/link total stay stable (`:6–12`) | Historical baseline corroborated by `plans/phase6-c3-prep-s23.md:313` (2026-12-16, 306/218/132/0/86) and both early reviews (336-file run, 218 links, 132/0/86). Live at 15:11–15:18Z: **3175 files / 890 links / OK=531 WARN=0 FAIL=359**, exit 2. The stability claim no longer holds live because snapshot copies and new work docs add broken links. | **Historical TRUE; live stale** (D1) |
| 3 | All 86 §2–§4 rows re-parsed from latest strict run match live `path:line target -> resolved` findings row for row (`:12`) | Parsed all baseline §2–§4 tables: **86** identities (A=64, B=21, C=1); compared with live checker JSON at 15:11Z: **86/86 baseline identities still present exactly**; live has 359 broken identities (86 + 273 new) over the same 22 distinct target names. | **TRUE for the baseline set; live set expanded** (D1) |
| 4 | §1 summary: A=64, B=21, C=1, total=86; A+B=85 `.cao-tasks` links; C is `phase3-wheel极matrix.md` at `plans/phase3-linux-targets.md:320` with real `plans/phase3-wheel-matrix.md` existing (`:24–33`) | Table counts and 85=64+21 verified; `plans/phase3-linux-targets.md:320` contains `[phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17)`; `plans/phase3-wheel-matrix.md` exists and is tracked; live JSON shows the same one C target (4 repeated findings incl. snapshots). | **TRUE** |
| 5 | Category A (64): `.cao-tasks/20261205-phase0-resume` absent from tree/index/refs, only `.cao-tasks/verification/` survives; no disposition approved (§1 and §4.1 `:149–151`) | `.cao-tasks/` contains only `verification/` (4 files); `git ls-files .cao-tasks` = 0; `git log --all -- .cao-tasks` = 0 commits; `plans/archive/CONSOLIDATION-SUMMARY.md` etc. exist. Claims are explicitly bounded to sources checked; no contradiction. | **TRUE (within stated limits)** |
| 6 | Category B (21): includes 2 `postfix-gate-a37-short.json` links at `plans/e6-verify-completion.md:43,52`; frozen copy `docs/releases/phase0/postfix-gate-a37-short.json` exists and matches recorded provenance; `:147` notes 2,497 B and sha256 `bf7375d3…` (`:29,121–147`) | Category B table has 21 rows; frozen file exists, size **2,497 B**, sha256 **bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826**; `docs/releases/phase0/provenance.md:41` records same size/hash; commit `336714b` exists ("docs(release): archive Phase 0 E6 evidence"). Target says "verified in §4" but the provenance paragraph is in §3 at `:147` (see D2). | **Substance TRUE; minor section citation wrong** (D2) |
| 7 | §2–§4 per-finding tables have 64 A rows, 21 B rows, 1 C row; §6 distinct-target table has 22 rows summing 64/21/1=86; §5 rollup 7 files sum 86 (`:50–215`) | Parsed rows: A=64, B=21, C=1; distinct target rows=22 (A=16, B=5, C=1) with sums 64/21/1=86; rollup rows: 29+25+14+9+4+3+2 = 86, categories A/B/C = 64/21/1. All seven source files are in the C3 prep §2.3 snapshot (grep confirms each). | **TRUE** |
| 8 | §7 ownership: C3 candidate set is the 7 `plans/*.md` files only under approved scope; C6 owns only `scripts/check_relative_links.py`; C5 pending path/ownership reconciliation; C1/C2/C4/C7 none; alternatives unapproved (`:216–231`) | Execution plan C3 file set/C5/C6 structure supports this; `review-phase6-c3-prep-s23.md` is CHANGES_REQUESTED; `review-phase6-c3-prep-s23.md` not an approved manifest; C5 summary path conflict cited at execution plan `:140` is real; no exclusion approved (script has no `.cao-tasks` warn or skip-target rule). | **TRUE** |
| 9 | §1.1 rejected segment rule and required exception contract (exact identities, anchored root, omitted-findings inventory, strict exit semantics, negative controls) (`:35–46`) | Live script `WARN_DIR_SEGMENTS=("docs","history","legacy-plans")` (`L33`), `SKIP_DIRS` includes `.cao-tasks` only for source walking (`L29`), `is_warn_dir` is exact prefix (`L173–178`), and `check_root` fails `.cao-tasks` targets. No segment-anywhere filter exists; baseline's description matches the actual code. | **TRUE** |
| 10 | §8 fail-closed verification: embedded bash captures/asserts rc and identity multiset, MODE before/after, matrix of 12 controls, tested 2026-12-17 MODE=before (rc 2, 86 identities, all 12 pass) (`:233–396`) | Script logic matches checker fields and expected values by static inspection: row parser extracts 86 rows from §2–§4; `run_case` controls (clean/existing-target/new-typo/lookalike/nested/outside-root/dotdot/symlink/verification fail/warning strict/nonstrict/invocation error) correspond to actual checker behavior (`:274–276` exit semantics; parser exits 3 for missing root). **Historical test was not re-run** because `MODE=before` hard-codes `EXP_FAIL=86` and the live tree now has 359 fails; no saved test output was found, so the "tested" line is accepted only as historical. | **Logic TRUE; historical test not replayed; live stale** (D1/D3) |
| 11 | §9 grounding: script lines, execution plan §8.2–§8.6 "324/236/231/5 at 2026-12-12", readiness §6, dryrun audit, C3 prep §3, live reads, reviews (`:400–409`) | `scripts/check_relative_links.py` has SKIP_DIRS L29, WARN_DIR_SEGMENTS L33, CLI L216–226, renderer L229–242. `plans/phase6-readiness-s23.md` §6 confirms `SKIP_DIRS` has 7 entries incl. `.cao-tasks` and bare `venv/` absent (L211–228). Dryrun audit confirms `.cao-tasks` gone/gitignored and `docs/releases/phase0` intact (L19,29,47,75,103). Execution plan §8.2 currently contains **both** 218/132/86 (L241–243) and 236/231/5 (L246,248), so the cited "324/236/231/5" is the stale half of an internally inconsistent source; all named files exist. | **Grounding refs exist; source has split baseline** (D3) |
| 12 | §10 remediation: fix-1 overbroad segment rule withdrawn; fix-2 corrects; only this doc and fix-2 work report edited; C6 prep's `SKIP_TARGET_DIRS = (".cao-tasks",)` must not be applied; measured status unchanged 132/0/86 (`:413–439`) | `review-phase6-link-baseline-fix2-s23.md` is APPROVED; `plans/phase6-c6-checker-fix-prep-s23.md:44` contains `SKIP_TARGET_DIRS = (".cao-tasks",)` and segment-membership logic at `:79,88`; no checker edit exists (live script hash unchanged from ad0). The 132/0/86 "measured status unchanged" is historical; live is 531/0/359. | **Historical TRUE; live stale** (D1) |

---

## 3. Defects and observations

- **D1 — Snapshot counts are no longer live (`:3–12`, `:386–389`, `:436–438`).** Live strict run is
  `Scanned 3175 Markdown files, 890 relative link(s). / OK=531 WARN=0 FAIL=359`, exit 2. The 86
  baselines identities remain exactly present, but 273 additional broken identities (mostly
  duplicated snapshot copies under `phase5-results/` plus new work docs) have appeared since the
  04:21Z capture. The statement that OK/WARN/FAIL and 218 links "stay stable" is disproved outside
  its observation window, and the embedded `MODE=before` check (hard-coded `EXP_FAIL=86`) would now
  fail. This is timestamped drift rather than an error at writing time, but readers must not treat
  86 as the current total; the baseline inventory is a valid subset of the live 359.
- **D2 — Frozen-copy note cites "§4" for a provenance check in §3 (`:29` vs `:147`).** The
  provenance paragraph is at line 147 (Category B), while §4 starts at line 155 (Category C). The
  document also places `### 4.1 Evidence limits...` at line 149, before the `## 4.` heading at 155
  — a numbering/order blemish. Values (2,497 B, sha256 `bf7375d3…`) are exact.
- **D3 — Grounding depends on a self-contradictory execution-plan section (`:403`).** The cited
  `plans/phase6-execution-plan.md` §8.2 still reports 218 links/OK132/FAIL86 at L241–243 while L246
  and L248 report OK=231/FAIL=5 and links/broken=236/5. The baseline quote "324/236/231/5" matches
  the stale half; the baseline's own live numbers (392/218/132/86) are the ones reproduced by its
  inventory and later reviews. Also the §8 "all 12 matrix controls passed" test is not re-runnable
  now because its `MODE=before` precondition no longer holds; no saved test output was found.
- **Observation — all substantive baseline facts checked are accurate.** Row counts (64/21/1, total
  86; 22 distinct target names), per-file rollup (7 files, 86), absence evidence (`.cao-tasks` only
  `verification/`, 0 index entries, 0 local-ref commits), the frozen artifact hash (2,497 B,
  `bf7375d3…`, provenance.md:41, commit `336714b`), owner-set disjointness, and the exact 86
  baseline identities all match live. The fix-2 review is APPROVED; no later correction is needed
  to the historical claim set beyond the live-drift caveat.

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T15:18–15:21Z, the tracked target at `dfdef82`, the
  live checker JSON capture under `/home/node/tmp/opencode`, the cited baseline/review/prep files,
  and Git history (`64fae9b`, `336714b`). No source, checker, plan or Git state change was made;
  no benchmark was run; only this report file was written in the workspace.
- The baseline's original 04:21Z strict run cannot be replayed exactly because the tree has gained
  files since; the current run differs as recorded in D1. The historical matrix-test claim was
  checked by code inspection only.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched here).

# P6-C3 Control Facts Verify (s26)

**Objective:** Verify the tracked-list and clean-diff claims in `plans/work-p6-c3-control-files-s25.md` against live files.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:3xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Tracked and clean

Every path named in the s25 scope list was checked with `git ls-files --error-unmatch` and `git status --porcelain`:

| File | Exists | Tracked | Local modification |
|---|---|---|---|
| `plans/phase6-c3-execution-plan-draft-s24.md` | yes | yes | none |
| `plans/work-p6-c3-execution-checklist-status-s24.md` | yes | yes | none |
| `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` | yes | yes | none |
| `plans/work-p6-c3-live-inventory-final-fix-s24.md` | yes | yes | none |
| `plans/work-p6-c3-live-inventory-final-s24.md` | yes | yes | none |
| `plans/work-p6-c3-prep-final-recheck-s24.md` | yes | yes | none |
| `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` | yes | yes | none |
| `plans/phase6-c3-live-inventory-fix-s24.md` | yes | yes | none |
| `plans/phase6-c3-prep-fix-s24.md` | yes | yes | none |
| `plans/phase6-c3-prep-s23.md` | yes | yes | none |

The s25 "Unchanged confirmation" command (`git diff --name-only HEAD -- <paths>`) returns empty output, exit 0: **clean diff CONFIRMED**.

## 2. Draft §4 content

- The two prerequisites are present verbatim at `plans/phase6-c3-execution-plan-draft-s24.md:122–128`: (1) reviewed replacement authored; (2) formal reference-update plan approved and executed before reclassification.
- The named control group (`phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md`, Phase 6 execution/ops/dry-run/readiness/C3–C6 prep records) and "no control file … authorized for movement" are at `:132–135`. CONFIRMED.
- The D-003 hold, no-content-changes, no-filename-workaround, no-inferred-global-guarantees and no-authorization-by-precedent constraints are all at `:137–149`. CONFIRMED.
- §2.1/`:49,55–57` withdraw the "safe-move candidates / approved move sequence" implication and reclassify the nine-file audit as historical observation. CONFIRMED.

## 3. Defects

1. **The tracked-list claim's command does not cover the whole list.** s25 says "All listed above are tracked under `git ls-files plans/phase6*`", but 8 of the 11 listed paths are `plans/work-p6-c3-*` (and one is `plans/phase6-c3-*`), which the `plans/phase6*` pathspec does not match. The files are in fact tracked (verified individually above), so the conclusion is right but the stated evidence command is wrong; it should be `git ls-files -- <each path>` or `git ls-files plans/phase6* plans/work-p6-c3*`.
2. **The list contains the same file twice.** `plans/phase6-c3-prep-fix-s24.md` appears at two positions (once as "approved fix", once as "c3 prep fix"), so the 11 bullets name only 10 unique paths. The diff command likewise repeats it. The duplicate does not affect the clean-diff result but the count is misleading.

## 4. Verdict

The central facts hold: all 10 distinct named control-chain files exist, are tracked, and have no local modifications (diff command empty, exit 0; `git status --porcelain` empty for each). Defects 1–2 are wording/count errors in the evidence command and list, not factual failures.

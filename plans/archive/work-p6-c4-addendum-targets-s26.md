# P6-C4 Addendum Targets Verify (s26)

**Objective:** Verify the D5 addendum target lines in `plans/phase-plan.md` and the governing policy lines in `plans/phase6-ops-docs.md` as recorded by `plans/work-p6-c4-addendum-target-s25.md`.
**Mode:** Read-only. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17T12:57Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`).

## 1. `plans/phase-plan.md` target lines

`plans/phase-plan.md` is 185 lines / 13,200 B, SHA-256 `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b` (matches the s24 capture in `plans/work-p6-c4-addendum-verify-s24.md:121`; no drift).

| s25 line | Live check | Content |
|---|---|---|
| L55 | MATCH | `| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; \`rm\` commands prepared; review APPROVED | \`d5-deletion-readiness-20261211.md\` |` |
| L63 | MATCH | `| 1 | **D5** — delete 3 byte-identical root duplicates: \`e4-auth-runbook-path-consistency-review.md\`, \`e6-gate-run-checklist-draft.md\`, \`manifest-pending-recheck.md\` | destructive, local | none | task-dir copies stay; irreversible → user-only |` |
| L75 | MATCH | `E5 GREEN on both hosts, ... D5/D4/C resolved ... **Not met today.**` |
| L86 | MATCH | `1. D5 deletion (user-authorized) and D4 commit.` |

Whole-word `D5` count: `grep -ow D5 plans/phase-plan.md | wc -l` = **4** (lines 55, 63, 75, 86). The 6 lines that contain the substring `D5` include lines 64 and 87, which match only inside `MD5`; they are not standalone `D5` occurrences. The s25 "exactly 4 whole-word occurrences" claim is correct.
Line 1 is the `SUPERSEDED (frozen history, R1)` banner pointing to `plans/phase-plan-r5.md`: MATCH.

## 2. `plans/phase6-ops-docs.md` policy lines

`plans/phase6-ops-docs.md` is 252 lines, SHA-256 `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`.

- **L101:** `2. **Historical docs are never rewritten.** Append dated addenda or supersession banners ...` — MATCH.
- **L126:** `6. **Phase-plan Phase 0 table superseded.** \`plans/phase-plan.md\` Phase 0 rows (D4 "uncommitted", D5 "READY, NOT DELETED", E5/E6 "NOT STARTED") contradict handoff §4; P11 inventory items 1–3 confirm. The phase-plan needs a dated supersession addendum, not a rewrite ...` — MATCH (s25 quotes it with an ellipsis).

## 3. Defects

1. **§3 marker claim is wrong as scoped.** s25 says `grep` for "D5 supersession" returns 0 results. Live: `grep -n 'D5 supersession' plans/phase-plan.md` returns nothing (exit 1), but `grep -rn 'D5 supersession' plans/` returns **52 lines across many files**, because earlier audit notes quote that exact marker (for example `plans/work-p6-c4-d5-line-recheck-fix2-s24.md:22,72,259`). The claim holds only for the target file, so it must be scoped to `plans/phase-plan.md` and worded as "no D5-specific supersession marker in the target file", not as a repository-wide zero.

No other defect found: target lines, policy lines, whole-word count and the whole-file banner all match live files, and the target files are unchanged since the s24 baseline.

## 4. Verdict

The D5 addendum target lines and the governing policy lines are verified against the live files. Because of defect 1, the s25 conclusion that everything is "fully compliant" needs the §3 claim corrected before it is treated as final.

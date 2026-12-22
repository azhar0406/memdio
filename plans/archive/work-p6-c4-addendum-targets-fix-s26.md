# P6-C4 Addendum Targets Verify — FIX (s26)

**Objective:** re-verify the D5 addendum target lines in `plans/phase-plan.md` and the governing
policy lines in `plans/phase6-ops-docs.md` as recorded by `plans/work-p6-c4-addendum-target-s25.md`,
and **correct the one reported defect**: the "D5 supersession grep = 0" claim is valid only when
scoped to the target file; a recursive grep of `plans/` finds many matching lines.

**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark, test or build was run. Only this report was written.

**Capture:** original report `2026-12-17T12:57Z`; this fix recheck `2026-12-17T13:05Z UTC` ·
root `/home/node/work/memdio` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch
`phase5-parity`). The target files are unchanged between captures (hashes below), so the only
changed quantity is the drifting recursive grep count.

## 1. `plans/phase-plan.md` target lines (unaffected by the fix; re-verified)

`plans/phase-plan.md` is 185 lines / 13,200 B, SHA-256
`6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b` (matches the s24 capture in
`plans/work-p6-c4-addendum-verify-s24.md:121`; no drift).

| s25 line | Live check | Content |
|---|---|---|
| L55 | MATCH | `| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; \`rm\` commands prepared; review APPROVED | \`d5-deletion-readiness-20261211.md\` |` |
| L63 | MATCH | `| 1 | **D5** — delete 3 byte-identical root duplicates: \`e4-auth-runbook-path-consistency-review.md\`, \`e6-gate-run-checklist-draft.md\`, \`manifest-pending-recheck.md\` | destructive, local | none | task-dir copies stay; irreversible → user-only |` |
| L75 | MATCH | `E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. **Not met today.**` |
| L86 | MATCH | `1. D5 deletion (user-authorized) and D4 commit.` |

Whole-word `D5` count: `grep -ow D5 plans/phase-plan.md | wc -l` = **4** (lines 55, 63, 75, 86).
The 6 lines containing the substring `D5` also include lines 64 and 87, which match only inside
`MD5`; they are not standalone `D5` occurrences. The s25 "exactly 4 whole-word occurrences" claim
is correct. Line 1 is the `SUPERSEDED (frozen history, R1)` banner pointing to
`plans/phase-plan-r5.md`: MATCH.

## 2. `plans/phase6-ops-docs.md` policy lines (unaffected; re-verified)

`plans/phase6-ops-docs.md` is 252 lines, SHA-256
`21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`.

- **L101:** `2. **Historical docs are never rewritten.** Append dated addenda or supersession banners ...` — MATCH.
- **L126:** `6. **Phase-plan Phase 0 table superseded.** \`plans/phase-plan.md\` Phase 0 rows (D4 "uncommitted", D5 "READY, NOT DELETED", E5/E6 "NOT STARTED") contradict handoff §4; P11 inventory items 1–3 confirm. The phase-plan needs a dated supersession addendum, not a rewrite ...` — MATCH (s25 quotes it with an ellipsis).

## 3. Corrected claim — "D5 supersession grep = 0" (the one defect)

**Defect:** s25 (`plans/work-p6-c4-addendum-target-s25.md:27`) states "A `grep` for 'D5 supersession'
returns 0 results. This is the expected pre-execution state." That is true **only** for the target
file. It is false as a repository/`plans/`-wide statement, because many audit, review and
checklist notes quote the exact marker string.

**Exact reproducible commands and scopes:**

```bash
cd /home/node/work/memdio
# (a) CORRECT, narrow claim — target file only:
grep -n 'D5 supersession' plans/phase-plan.md
echo "exit=$?"                                   # -> no output, exit=1 (0 matches)
# (b) BROADER scope that makes the claim false — recursive over plans/:
grep -rn 'D5 supersession' plans/ | wc -l         # -> 56 matching lines at 13:05Z
grep -rl 'D5 supersession' plans/ | wc -l         # -> 27 matching files at 13:05Z
# (c) illustrative quotes of the marker (not the target file):
grep -rn 'D5 supersession' plans/ | head -5
```

**Corrected statement:** "No D5-specific supersession marker is present in the **target file**
`plans/phase-plan.md` (`grep -n 'D5 supersession' plans/phase-plan.md` → 0 matches, exit 1). This
is the expected pre-execution state for that file. The marker string itself does occur elsewhere
under `plans/` — 56 matching lines in 27 files at this recheck — where audit and checklist notes
quote it as the string to detect (e.g. `plans/work-p6-c4-d5-line-recheck-fix2-s24.md:22,72,259`,
`plans/phase6-c4-execution-checklist-fix-s24.md:79,88`). Those are references to the marker, not an
inserted addendum in the target."

**Count drift (why the number is not the authority):** the original s26 report recorded 52 lines
for `grep -rn 'D5 supersession' plans/`; at this recheck the same command returns **56** lines in
27 files. The count rises as concurrent agents write planning notes. The load-bearing fact is
"zero in the target file, non-zero elsewhere under `plans/`"; any exact total is a time-scoped
observation and must be recaptured with command (b) above. For wider context, limiting the same
search to Markdown files across the worktree (excluding `.git`/`.venv`) returns 82 lines at this
recheck — a third, distinct scope that must not be conflated with either figure.

No other defect was found: target lines, policy lines, whole-word count and the whole-file banner
all match live files, and both target files are unchanged since the s24 baseline.

## 4. Verdict

With §3 corrected as above, the D5 addendum target lines and governing policy lines are verified
against the live files and the s25 report's pre-execution conclusion is sound **only when the
"0 results" claim is read as scoped to `plans/phase-plan.md`**. This fix changes no source or
evidence and authorizes no edit, execution, or Git action; C4's execution gates remain closed.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-addendum-targets-fix-s26.md` | created (this revised report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).

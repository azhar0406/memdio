# P6-C4 Addendum Targets Verify — FIX2 (s26)

**Task:** Address the two required changes in `plans/review-work-p6-c4-addendum-targets-fix-s26.md` against `plans/work-p6-c4-addendum-targets-fix-s26.md`.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:51:31Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`). Target files unchanged since s24: `plans/phase-plan.md` SHA-256 `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b` (185 lines / 13,200 B); `plans/phase6-ops-docs.md` SHA-256 `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`.

## 1. Target lines and policy lines (unchanged, re-verified)

- `plans/phase-plan.md` lines 55, 63, 75, 86 are the four whole-word `D5` lines (`grep -ow D5 | wc -l` = 4). Lines 64 and 87 contain `D5` only inside `MD5`. Line 1 is the `SUPERSEDED (frozen history, R1)` banner pointing to `plans/phase-plan-r5.md`.
- `plans/phase6-ops-docs.md` L101 is the "Historical docs are never rewritten" rule; L126 is the "Phase-plan Phase 0 table superseded" finding.

## 2. RC1 — marker conclusions narrowed

**The exact prescribed marker is absent from the target.** `grep -n 'D5 supersession' plans/phase-plan.md` → no output, exit 1 (case-sensitive literal). This proves only that this exact string is absent. It does not prove that no differently worded D5-specific supersession marker or addendum exists:

- case-insensitive, same string, under `plans/`: 90 lines;
- lines in `plans/*.md` containing both "supersed…" and the whole word `D5`: 66.

These are heuristic tallies of *references to* the marker concept, not a parse of the target file, so they cannot establish absence of a differently worded marker either. The target file's actual state is: a whole-file `SUPERSEDED` banner at line 1, and the four `D5` lines above with the s24 content; whether a D5-specific addendum should be added is an execution-time decision, not validated by marker absence.

Accordingly, marker absence alone does **not** validate s25's broad "fully compliant" / "matches the pre-execution baseline required for the approved C4 execution sequence" conclusion. The draft checklist keeps execution gated on recorded decisions, boundary and ownership approvals, plan amendments and confirmation (`plans/phase6-c4-execution-checklist-fix-s24.md:33–43`). No authorization is concluded here; C4's execution gates remain closed.

## 3. RC2 — reproducible, fail-closed counts

Each command below was run at 13:51:31Z with grep's own exit status checked (grep exits 0 = matches found, 1 = none, 2 = error). Counts are time-scoped: concurrent agents keep writing under `plans/`, and this report itself contains the marker string, so a later run will differ.

```bash
cd /home/node/work/memdio
# (a) target file, exact marker:
grep -n 'D5 supersession' plans/phase-plan.md
rc=$?; [ "$rc" -le 1 ] || { echo "grep error $rc" >&2; exit 1; }
echo "target_rc=$rc"                      # -> 1 (no match)

# (b) recursive over plans/, fail-closed:
out=$(grep -rn 'D5 supersession' plans/); rc=$?
[ "$rc" -le 1 ] || { echo "grep error $rc" >&2; exit 1; }
printf '%s\n' "$out" | grep -c ''         # -> 88 lines at 13:51:31Z
grep -rl 'D5 supersession' plans/ | wc -l # -> 37 files (rc checked the same way)

# (c) worktree Markdown scope, explicit pruning, fail-closed:
find . \( -path ./.git -o -path ./.venv -o -path ./target -o -path ./node_modules -o -path ./.cao-tasks \) -prune \
  -o -type f -name '*.md' -print0 |
  xargs -0 grep -nH 'D5 supersession' > /home/node/tmp/opencode/d5_md.out
rc=$?; [ "$rc" -le 1 ] || { echo "grep error $rc" >&2; exit 1; }
wc -l < /home/node/tmp/opencode/d5_md.out  # -> 114 lines at 13:51:31Z
```

Inclusion rules for (c): every regular file named `*.md` under `.`, tracked or untracked, pruning only `.git`, `.venv`, `target`, `node_modules` and `.cao-tasks`. It does not cover non-Markdown files, ignored files outside those directories, or files changed after the capture.

Earlier figures (52 in the first s26 report, 56 in the fix) were captured without checking grep's status and at earlier times; the current fail-closed values are 88 lines / 37 files under `plans/` and 114 lines for worktree Markdown. Only the qualitative fact is stable: **0 in the target file, non-zero elsewhere under `plans/`**.

## 4. Verdict

Both corrections are applied: the marker conclusion is limited to "the exact prescribed marker is absent from the target", the whole-file banner is distinguished, and the counts are now fail-closed, scope-defined and time-stamped. No authorization, edit or execution is concluded; C4 remains gated.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-addendum-targets-fix2-s26.md` | created (this revised report) |

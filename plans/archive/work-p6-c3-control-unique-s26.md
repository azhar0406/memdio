# P6-C3 CONTROL-UNIQUE-S26 — Unique Control File List Count & Tracked State

**Task:** Verify the unique control-file list count and tracked state live.
**Scope basis:** `plans/work-p6-c3-control-files-s25.md` (s25), whose Scope enumerates the C3 control-chain files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17 (UTC), repo `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Unique control-file list count

The s25 Scope section lists **12** paths, but two are duplicated, so the list collapses to a smaller unique set.

| Source | Mentions | Unique |
|---|---:|---:|
| s25 **Scope** bullet list | 12 | **10** |
| s25 **whole file** (all path mentions) | 24 | **10** |

Duplicated paths in the Scope list:
- `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` — listed **2×**
- `plans/phase6-c3-prep-fix-s24.md` — listed **2×**

**10 unique control files:**

| # | File |
|---|---|
| 1 | `plans/phase6-c3-execution-plan-draft-s24.md` |
| 2 | `plans/phase6-c3-live-inventory-fix-s24.md` |
| 3 | `plans/phase6-c3-prep-fix-s24.md` |
| 4 | `plans/phase6-c3-prep-s23.md` |
| 5 | `plans/work-p6-c3-execution-checklist-status-s24.md` |
| 6 | `plans/work-p6-c3-live-inventory-final-fix-s24.md` |
| 7 | `plans/work-p6-c3-live-inventory-final-s24.md` |
| 8 | `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` |
| 9 | `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` |
| 10 | `plans/work-p6-c3-prep-final-recheck-s24.md` |

## 2. Tracked state (live at HEAD `e1b9066`)

Every one of the 10 unique files was checked with plain `git ls-files <path>` (tracked), then
`git diff --name-only HEAD -- <path>` and `git status --porcelain` (modified).

| # | File | Tracked | Modified @HEAD |
|---:|---|:---:|:---:|
| 1 | `phase6-c3-execution-plan-draft-s24.md` | yes | no |
| 2 | `phase6-c3-live-inventory-fix-s24.md` | yes | no |
| 3 | `phase6-c3-prep-fix-s24.md` | yes | no |
| 4 | `phase6-c3-prep-s23.md` | yes | no |
| 5 | `work-p6-c3-execution-checklist-status-s24.md` | yes | no |
| 6 | `work-p6-c3-live-inventory-final-fix-s24.md` | yes | no |
| 7 | `work-p6-c3-live-inventory-final-s24.md` | yes | no |
| 8 | `work-p6-c3-prep-final-recheck-fix2-s24.md` | yes | no |
| 9 | `work-p6-c3-prep-final-recheck-fix3-s24.md` | yes | no |
| 10 | `work-p6-c3-prep-final-recheck-s24.md` | yes | no |

- **Tracked:** all 10/10 (plain `git ls-files` returns each path; exit 0).
- **Unmodified:** all 10/10 — `git diff --name-only HEAD -- <all 10>` returns empty and
  `git status --porcelain -- <all 10>` returns empty.
- **Result: PASS** — 10 unique files, all tracked, all unchanged relative to HEAD.

## 3. Tracked-state accuracy note (s25 glob claim)

s25 claims the files are "tracked under `git ls-files plans/phase6*`." Verified live:

- `git ls-files plans/phase6*` matches **4** of the 10 unique files:
  `phase6-c3-execution-plan-draft-s24.md`, `phase6-c3-live-inventory-fix-s24.md`,
  `phase6-c3-prep-fix-s24.md`, `phase6-c3-prep-s23.md`.
- The remaining **6** `work-p6-*` files are **tracked** (plain `git ls-files` returns them) but do
  **not** match the `plans/phase6*` glob.

So the glob-based claim covers only the 4 `phase6-c3-*` files; the 6 `work-p6-*` files are tracked
but outside that glob. All 10 are nonetheless tracked and unmodified.

## 4. Methodology note

- `git ls-files --error-unmatch -q <path>` returned **rc=129** even for known-tracked files in this
  environment, so it is **not** a reliable "is tracked" check here. Plain `git ls-files <path>`
  (exit 0 + path echoed) is authoritative.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline,
untouched by this task). No new tracked-file change; the only new artifact is this report. No source,
plan, decision or evidence file was modified; no Git-mutating command was run; no benchmark executed.

## 6. Conclusion

The C3 control-chain set resolves to **10 unique files**. All 10 are tracked and all 10 are
unchanged relative to HEAD `e1b9066`. The s25 unique count (12 entries → 10 unique) and the
"no local modifications" claim are both confirmed live. The s25 "tracked under
`git ls-files plans/phase6*`" glob claim is only partially accurate (matches 4 of 10; the other 6 are
tracked but outside that glob).

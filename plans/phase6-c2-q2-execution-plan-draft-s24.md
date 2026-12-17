# P6 C2 Q2 execution plan draft — Option A (keep at root), READ-ONLY

**Task:** draft a read-only execution plan for the recommended Option A from
`plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` (21 KB, read complete) and its linked docs,
with exact edits, link/ref updates and verification.
**Mode:** READ-ONLY. This file is the only write. **Nothing is executed.** Q2 remains an open user
decision and the gate in §5 stands.
**Capture:** 2026-12-17T10:3xZ · branch `phase5-parity` · HEAD moving.

## 1. Baseline (verified live)

| Fact | Value |
|---|---|
| `memdio-issues.md` | 376 B, tracked, clean (`git status` empty), sha256 `dacc93c80d54e85a…` |
| Content | title + one 2026-12-11 entry (CRC mismatch on stored object `35087515`, store-integrity check flagged) |
| Inbound Markdown links to it | **0** (grep for `](memdio-issues.md)` finds only quoted grep examples in plans, not links) |
| Prose mentions | 38 working-tree lines / 15 files; 20 active instruction lines in 5 planning files (`phase6-execution-plan.md` 7, `phase6-docs-consolidation-plan.md` 5, `phase6-consolidation-dryrun.md` 3, `phase6-chunk-precheck.md` …) |
| Q2 statement | `plans/phase6-execution-plan.md:51,86`: keep at root **or** move to `docs/history/` |

## 2. What Option A changes

Option A keeps the file at the root as the live issues log. Therefore:

- **No byte edit to `memdio-issues.md`.** This is deliberate: the open CRC follow-up stays as
  written and discoverable. It is not closed by this plan.
- **No link updates, no prose updates**: every existing mention stays accurate because the path does
  not change (contrast Option B's 20 active lines).

## 3. Exact edit list under Option A (after the ruling is recorded)

| # | File | Edit | Who |
|---|---|---|---|
| 1 | the ruling record (outside C2: user decision record / `decisions.md` if the owner chooses) | Record the Q2 ruling "keep at root". Shape: a dated entry naming Q2 and Option A. **Exact text is the owner's to write**; this draft proposes none as final. | user / supervisor |
| 2 | `status.md` | Append one line after the ruling, e.g. `- <UTC> <role>: Q2 ruling recorded: memdio-issues.md kept at root as live tracker; no C2 edit.` Append-only: existing 5 lines stay byte-exact. | C2 / supervisor |
| 3 | `memdio-issues.md` | **None.** | — |
| 4 | `plans/phase6-execution-plan.md` (and other planning files) | Optional: mark the Q2 row as decided. **Outside C2's edit scope**; only if the plan owner authorizes it. | plan owner |

The CRC follow-up in the log remains **open** and is not a C2 edit; a future store-integrity check
is a separate task.

## 4. Verification steps (read-only, after the ruling record exists)

1. `sha256sum memdio-issues.md` → still `dacc93c8…` (no byte change).
2. `git status --porcelain -- memdio-issues.md` → empty (no move, no edit).
3. `python3 scripts/check_relative_links.py` → `missing=0` (no link can break; run for completeness).
4. Confirm the ruling record exists and names Q2 + Option A; confirm the status line is appended,
   not rewritten (`git diff -- status.md` shows only an added line).
5. Confirm no `docs/history/memdio-issues.md` exists (Option A did not move it).

## 5. Gate (preserved)

- **Q2 is an OPEN user decision.** Option A is *recommended* (fix3 §5), not selected. Fix2's
  "Selected"/"Decision" labels were withdrawn (fix3 §5.4).
- C2 edits to `memdio-issues.md`: **none authorized** (fix3 §6). No byte edit, move or deletion.
- Recording the ruling is **outside C2 and must precede execution** (fix3 §5.3).
- Supervisor acceptance of a document records a recommendation; it does not authorize a keep, a
  move, a deletion or any C2 edit.

## 6. Not done by this draft

No ruling recorded, no status line written, no file moved or edited, no plan file updated.

*Read-only; no source, evidence or git state modified.*

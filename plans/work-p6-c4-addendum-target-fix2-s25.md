# P6-C4 Addendum Target Audit (s25) — FIX2

**Task:** resolve the two precision fixes in `plans/review-work-p6-c4-addendum-target-fix-s25.md`
(CHANGES_REQUESTED) against `plans/work-p6-c4-addendum-target-fix-s25.md` (which is **not** modified).
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark, test or build. Only this report was written. Read-only commands used: `grep`, `sed`,
`wc`, `sha256sum`, `date`, `git status`, in-memory shell only.
**Capture:** `2026-12-17T14:31Z` (UTC), `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 0. Correction summary

The s25 FIX already resolved the four required changes of the original review
(`review-work-p6-c4-addendum-target-s25.md`, RC1–RC4). This FIX2 resolves the **two** precision
fixes of the follow-up review:

| RC | Defect in the s25 FIX | Correction applied here |
|---|---|---|
| 1 | §3/§5 claimed "no D5-specific supersession marker is present" / "no D5-specific marker is present" — a claim the single literal grep does not prove | Narrowed to what the command actually proves: the exact prescribed string `D5 supersession` is absent (grep exit 1); differently worded supersession text is not excluded; the whole-file banner at L1 remains present. Same wording carried into §5 |
| 2 | Capture line was a placeholder `2026-12-17T13:2xZ`; `grep … \| wc -l` reports only `wc`'s success and does not fail closed on a recursive read error | Replaced with the real UTC capture time; recursive grep status captured and its stderr checked before accepting either count; counts labelled as a point-in-time snapshot; existing time-scope/self-growth caveat preserved |

## 1. `plans/phase-plan.md` target lines

Live: 185 lines / 13,200 B, sha256 `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`,
mtime 2026-12-16 12:27Z. (Hash re-confirmed live.)

| Line | Content (exact, full line) |
|---|---|
| L55 | `| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` |` |
| L63 | `| 1 | **D5** — delete 3 byte-identical root duplicates: `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` | destructive, local | none | task-dir copies stay; irreversible → user-only |` |
| L75 | `E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. **Not met today.**` |
| L86 | `1. D5 deletion (user-authorized) and D4 commit.` |

Whole-word count: `grep -ow D5 plans/phase-plan.md | wc -l` → **4** (lines 55, 63, 75, 86). The
substring `D5` also appears on lines 64 and 87 inside `MD5`; those are not standalone occurrences.
L1 is the `SUPERSEDED (frozen history, R1)` banner pointing to `plans/phase-plan-r5.md`.

The s25 FIX's own classification labels ("Phase 0 Status", "Blocked Action", "Exit Criterion",
"Work-order Step") are the audit's readings, not text from the file.

## 2. `plans/phase6-ops-docs.md` policy lines

Live: 252 lines, 32,963 B, sha256 `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`,
mtime 2026-12-16 12:27Z.

- **L101 (excerpt):** "2. **Historical docs are never rewritten.** Append dated addenda or supersession
  banners …" — the policy is present; this is an excerpt, not the full line.
- **L126 (excerpt):** "6. **Phase-plan Phase 0 table superseded.** `plans/phase-plan.md` Phase 0 rows
  (D4 "uncommitted", D5 "READY, NOT DELETED", E5/E6 "NOT STARTED") contradict handoff §4; P11 inventory
  items 1–3 confirm. The phase-plan needs a dated supersession addendum, not a rewrite …" — excerpt.

## 3. Supersession marker search (scoped + error-checked)

**The exact prescribed marker `D5 supersession` is absent from the target file `plans/phase-plan.md`
(grep exit 1). This does not exclude differently worded supersession text.** The separate whole-file
banner at L1 (`SUPERSEDED (frozen history, R1)`) remains present.

```bash
cd /home/node/work/memdio
grep -n 'D5 supersession' plans/phase-plan.md   # no output, exit 1
```

The command proves only that the literal string `D5 supersession` is absent from that one target file.
It does **not** by itself establish any broader absence claim (e.g. that no differently worded
supersession text exists). If a broader absence is desired, it must be shown by a separate full-target
inspection rather than inferred from this single literal search.

This is not a repository-wide zero. The marker string is quoted by many audit, review and checklist
notes. The recursive count below is error-checked: `grep`'s own exit status is captured and its stderr
checked before either count is accepted (0 stderr bytes ⇒ no read errors):

```bash
grep -rn 'D5 supersession' plans/ > /tmp/d5s.out 2> /tmp/d5s.err
# grep exit: 0 ; grep stderr bytes: 0   (0 = no read errors)
wc -l < /tmp/d5s.out           # 120 line-refs
sed -n 's/^\(.*\):[0-9]*:.*$/\1/p' /tmp/d5s.out | sort -u | wc -l   # 46 files
```

At the capture time `2026-12-17T14:31Z` this yielded **120** quoted line-refs across **46** files under
`plans/`. The count is time-scoped and grows as concurrent sessions write notes, so these are a
point-in-time snapshot, not a permanent total; the load-bearing fact is the scope split — zero exact-
marker matches in the target file, non-zero under `plans/`. Quoted examples:
`plans/work-p6-c4-d5-line-recheck-fix2-s24.md:22,72` and `plans/phase6-c4-execution-checklist-fix-s24.md:79,88`.

The whole-file banner at L1 (`SUPERSEDED (frozen history, R1)`) is a separate, broader supersession and
is present.

## 4. S24 baseline comparison (substantiated)

**Baseline:** `plans/work-p6-c4-addendum-verify-s24.md` (the earlier audit of the same targets).
**Method:** compare the live hash of each target file to the hash that baseline records.

```bash
sha256sum plans/phase-plan.md plans/phase6-ops-docs.md
```

| File | S24 baseline records | Live | Drift |
|---|---|---|---|
| `plans/phase-plan.md` | 13,200 B / 185 L / `6249014830a5dffa…` (baseline `:121–122`) | same | none |
| `plans/phase6-ops-docs.md` | 32,963 B / `21a122e4…` (baseline `:101–102`) | same | none |

This is the extent of the drift claim: the two inspected target files are byte-identical to the S24
baseline. It is not a claim about any other file.

## 5. Conclusion (narrowed)

For the D5 addendum target only: the target lines in `plans/phase-plan.md` (L55/63/75/86, whole-word
D5 = 4) and the governing policy lines in `plans/phase6-ops-docs.md` (L101/126) match the live files and
the S24 baseline. The exact prescribed marker `D5 supersession` is absent from the target file
`plans/phase-plan.md` (grep exit 1) — this does not exclude differently worded supersession text; the
separate whole-file banner at L1 remains present. That is the pre-execution condition for the target
file, as far as the exact-marker check reaches.

This does **not** establish that the C4 execution gate is open. `plans/phase6-c4-execution-checklist-s24.md`
still lists mechanism, boundary, ownership, execution-plan and row-10 confirmation as blocking
requirements before edits; this target audit cannot attest those. No C4 approval, authorization or
broader compliance is implied.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-addendum-target-fix-s25.md` | unchanged (original s25 FIX, reviewed) |
| `plans/work-p6-c4-addendum-target-fix2-s25.md` | created (this report) |

## 7. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run; no benchmark,
test or build was executed.

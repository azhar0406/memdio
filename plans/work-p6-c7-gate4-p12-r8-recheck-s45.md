# Fresh R8-style integrity re-check of P12 (C7 gate 4) — READ ONLY (s45)

Reproduces `review-r8-evidence-index.md` R8 method at current HEAD `27f04b5`. P12 (`plans/evidence-index.md`)
was **not** edited; the checker lives in scratch outside the repo
(`/home/node/tmp/opencode/p12-recheck-s45.py`). No commit/push/tag/delete.

## Commands / UTC / exit codes
- `git rev-parse --short HEAD` → `27f04b5` (branch `phase6-archive`).
- `ls -d .cao-tasks/20261205-phase0-resume` → **No such file or directory**.
- `ls -d docs/history/artifacts-2026-12-11` → **No such file or directory**.
- `git check-ignore .cao-tasks/20261205-phase0-resume` → matches (gitignored).
- `git tag -l v0.2.0` → `v0.2.0` **exists**; `git tag -l '*'` → `v0.2.0` (1 tag).
- `python3 /home/node/tmp/opencode/p12-recheck-s45.py` → **EXIT 0**.
- UTC start 2026-12-21T06:20:44Z.

## Counts (fresh R8 run vs HEAD 27f04b5)
| Class | Count |
|---|---|
| File rows parsed, sections 2-9 | 690 (§2=9 §3=27 §4=21 §5=322 §6=159 §7=138 §8=14) |
| Section-9 directory rows | 12 |
| OK (path + size) | **0** |
| Missing on disk (files) | **690 / 690** |
| Size mismatches | 0 (n/a — every path absent) |
| Directory rows OK | **0 / 12** |
| Archived root docs present | **0 / 9** (`docs/history/artifacts-2026-12-11/INDEX.md` absent)

Representative missing (file:line): §2 L46 `docs/history/artifacts-2026-12-11/dev-result.md`, L47 `…/e3-decision-request-review.md`, L48 `…/e4-runbook-result-accuracy.md`; §9 L802 `__pycache__/`, L803 `codec-target-artifact/`. All 9 archived roots absent: `dev-result.md`, `e3-decision-request-review.md`, `e4-runbook-result-accuracy.md`, `release-handoff-review.md`, `release-handoff-review-2.md`, `macos-wheel-check-proposal-review.md`, `rust-analyzer-crash.md`, `wheel-link-validation-execution-review-2.md`, `wheel-link-validation-execution-review-2-caveats.md`.

## R8 finding disposition
R8 (2026-12-11) at its completion: 691 OK / 3 broken rows / 3 size mismatches / 4 of 9 archived roots missing a row.
P12 **text** now reflects R8's structural fixes: §2 lists all 9 archived roots (L46-54, R8's "4/9 missing" resolved);
line 34 reads `Repo root | 0` with text "all 9 root .md artifacts archived" (R8's line-34 mismatch resolved).
**But** the R8 path/size method cannot pass at HEAD 27f04b5: the backing trees are **absent from the working tree** —
`.cao-tasks/20261205-phase0-resume/` (base for §3-9) is gitignored and missing; `docs/history/artifacts-2026-12-11/`
(base for §2) is missing. So 0/702 rows resolve on disk. R8 passed 691/697 only because it ran on a local copy that
had these trees; P12 §1 itself warns none of it survives a clean clone. The "broken-row" class R8 cited is subsumed
here (everything is now simply absent).

## Stale header (P12 L5: `HEAD=62096dd`, origin `6f7ba48`, 0 tags)
- P12 HEAD `62096dd` → actual `27f04b5`.
- P12 tag count `0` → `v0.2.0` **exists** (1 tag).
- Origin `6f7ba48` left as-claimed (no fetch).

## Verdict: **NOT CONFIRMED**
P12 cannot be integrity-confirmed at HEAD 27f04b5 via the R8 method: its entire backing evidence tree is absent from
the checkout, so 0/702 rows resolve and 0/9 archived roots are present. The index text matches R8's structural remediation,
but that is unverifiable without the backing tree. Header is also stale (sha 62096dd→27f04b5; tag 0→v0.2.0 present).

## Fresh regeneration needed? **YES** (only after backing tree is present) — next agent-can-do actions (do NOT regenerate now)
1. Restore/recreate the Phase 0 evidence tree at HEAD 27f04b5: `.cao-tasks/20261205-phase0-resume/` (the 693 top-level
   entries: §3-8 files + §9 dirs) and `docs/history/artifacts-2026-12-11/` (9 archived root docs + INDEX.md). The task
   dir is gitignored (`.gitignore:174:.cao-tasks/`); the archive dir is NOT ignored (`git check-ignore` rc 1), is absent,
   has zero `git ls-tree -r HEAD` entries and no `git log --all` path history — both still require capture-based
   reconstruction (e.g. `plans/e4-a37-buildtree-md5.md` / runbook heredoc / archived copies), not from git.
2. Re-run the checker against the restored tree: re-check all 702 current rows (690 file + 12 directory) and investigate
   every missing/mismatched row after restoration; re-sum §9 byte totals, verify all 9 archived roots
   against INDEX.md.
3. Refresh P12's stale header: sha 62096dd→actual, tag line (0→`v0.2.0` present), and re-stat R8's stale sizes
   (§5 `e6-execution-runbook.md`, `rebuild-readiness-checklist.md`, `status.md`).
All of the above P12 re-check steps require the backing tree on disk first; until then the index is unverifiable. P12
itself is not modified here.

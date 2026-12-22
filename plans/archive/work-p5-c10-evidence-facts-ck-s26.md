# P5-C10-EVIDENCE-FACTS-CK-S26 — c10-no-pymc-grep.txt (447 B / 9 L / `311b2b00`), live (3rd pass)

**Capture cutoff: 2026-12-17 19:58:21Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Third full
pass** (BX 19:09:05Z, CD 19:28:04Z) — byte-identical at all three.

## 1. Requested identity — all three claims VERIFIED (3rd time)

| Claim | Live at 19:58:21Z | Verdict |
|---|---|---|
| **447 B** | `stat -c %s` = **447** | **VERIFIED** |
| **9 L** | `wc -l` = `awk END{NR}` = LF-byte count = **9**, fully terminated | **VERIFIED** |
| sha `311b2b00` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | **VERIFIED** |
| Git | 1 path tracked; `git status --porcelain` empty; `git show` (typo guard) / `git show HEAD:<path>` blob sha = same sha | clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second (with c9/c11/c15), unchanged | frozen |

Exit record re-confirmed by marker count: `Exit code: 0` appears exactly **1×** (line `:7`, with the
"expected: inverted grep found no matches" parenthetical); `:9` empty-match-set line intact.

## 2. INDEX and review state

`INDEX:20` unchanged — the false "PRESENT, **INCOMPLETE HEADER** / Untracked" row (header present at `:3–5`, file
tracked and HEAD-identical; corroborated by the APPROVED index-c10-row lineage). Broad `.*c10` tally now
**9 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED (was 8/12 at BX). Since then: 19:09:36 CR index-c10-row (fix
report), 19:32:10 CR c10-proof (report-level), and **19:36:58 APPROVED `review-work-p5-c10-evidence-header-b`** —
C10 joins the header-b approval wave (C2, C4, C6, C8, C9, C10, C15 APPROVED; C3 sole CR). Census
19:57:56→cutoff: one non-C10 review (`c2-review-status-fix`).

## 3. Verdict

**All three requested facts verify exactly for the third consecutive pass — 447 B, 9 fully-terminated lines,
`311b2b00…e07a4c` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z.** C10's
artifact keeps verifying clean across 19:09/19:28/19:58 captures; the two newer CRs target reports about it, and
the criterion now carries a fresh header-b approval (19:36:58Z). What C10 still needs is one edit nobody has
made: rewriting `INDEX:20`, whose two governing descriptors have been demonstrably false at every capture.

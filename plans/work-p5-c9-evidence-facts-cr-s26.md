# P5-C9-EVIDENCE-FACTS-CR-S26 — c9-no-tolerance-grep.txt (720 B / 13 L / `a3e5cb74`), live (4th pass)

**Capture cutoff: 2026-12-17 20:26:47Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth full
pass** (BX 19:11:03Z, CD 19:31:03Z, CK 19:56:51Z) — byte-identical at all four.

## 1. Requested identity — all three claims VERIFIED (4th time)

| Claim | Live at 20:26:47Z | Verdict |
|---|---|---|
| **720 B** | `stat -c %s` = **720** | **VERIFIED** |
| **13 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **13**, fully terminated | **VERIFIED** |
| sha `a3e5cb74` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | **VERIFIED** |
| Git | `git status-porcelain`-style guards aside: `git status --porcelain` empty (porcelain=[]), and `git show HEAD:` blob → `git show HEAD:<path>` blob sha = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second (with c10/c11/c15), unchanged | frozen |

## 2. INDEX and review state

`INDEX:19` still the stale "NOT ACCEPTANCE-GRADE / Untracked / wrong command / Re-run needed" row (4th
documenting pass; blessed rewrite of 19:10:34Z still unapplied). Broad `.*c9` tally now **12 APPROVED / 7
CHANGES_REQUESTED** (was 12/6 at CK): the new entry is **20:23:40 CR `review-work-p5-c9-evidence-lines-f`** —
C9's entry in the "evidence-lines-f" wave came back as CHANGES_REQUESTED (report-level, like the wave's C3
predecessor at 20:17:20Z that was approved; here it was not). Artifact-side approvals unchanged: ev-c9-identity
18:42:12, index-c9-row 19:10:34, evidence-header-b 19:49:18. Census 20:24:27→cutoff: `answer-tests-g` and
`c15-evidence-lines-f` landed — nothing C9 beyond the CR above.

## 3. Verdict

**All three requested facts verify exactly for the fourth consecutive pass — 720 B, 13 fully-terminated lines,
`a3e5cb74…09e1d` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z.** The
artifact is now four-for-four on identity across 75 minutes; C9's review field remains the strongest in the sweep
(12/7, three approvals standing on the artifact itself), and its open items are unchanged and purely
documentary: execute the blessed `INDEX:19` rewrite, and address the 20:23:40Z evidence-lines-f report CR.

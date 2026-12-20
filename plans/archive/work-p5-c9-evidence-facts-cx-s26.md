# P5-C9-EVIDENCE-FACTS-CX-S26 — c9-no-tolerance-grep.txt (720 B / 13 L / `a3e5cb74`), live (6th pass)

**Capture cutoff: 2026-12-17 20:58:01Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Sixth full
pass** (BX 19:11:03Z, CD 19:31:03Z, CK 19:56:51Z, CR 20:26:47Z, CU 20:44:15Z) — byte-identical at all six. No
worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (6th time)

| Claim | Live at 20:57–20:58Z | Verdict |
|---|---|---|
| **720 B** | `stat -c %s` = **720** | **VERIFIED** |
| **13 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **13**, fully terminated | **VERIFIED** |
| sha `a3e5cb74` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | **VERIFIED** |
| Git | 1 path tracked; `git show`/`git status`-typo guard aside (one unpathed porcelain call flooded the known dirty-listing — memdio-issues.md/status.md modified, consistent with standing state): the real path-scoped check gives porcelain=[] and `git show HEAD:<path>` blob hashes to the same sha → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged across six passes | frozen |

## 2. INDEX and review state — static for the third consecutive capture

`INDEX:19` still the stale "NOT ACCEPTANCE-GRADE / Untracked / wrong command / Re-run needed" row (6th
documenting pass; blessed rewrite of 19:10:34Z still awaiting execution). Broad `.*c9` tally holds at **12
APPROVED / 7 CHANGES_REQUESTED**, 0 BLOCKED; tail unchanged: index-c9-row AP 19:10:34 · evidence-header-b AP
19:49:18 · **CR `c9-evidence-lines-f` 20:23:40 (newest C9 verdict, report-level)**. Census 20:57:25→cutoff: one
review landed (`c4-footer-j`), not C9-scoped.

## 3. Verdict

**All three requested facts verify exactly for the sixth consecutive pass — 720 B, 13 fully-terminated lines,
`a3e5cb74…09e1d` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z: 6-for-6
with zero drift across ~107 minutes.** C9's standing is unchanged: strongest review field in the sweep, purely
documentary open items (`INDEX:19` rewrite execution; the 20:23:40Z report-level CR).

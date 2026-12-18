# P5-C9-EVIDENCE-FACTS-CU-S26 — c9-no-tolerance-grep.txt (720 B / 13 L / `a3e5cb74`), live (5th pass)

**Capture cutoff: 2026-12-17 20:44:15Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth full
pass** (BX 19:11:03Z, CD 19:31:03Z, CK 19:56:51Z, CR 20:26:47Z) — byte-identical at all five.

## 1. Requested identity — all three claims VERIFIED (5th time)

| Claim | Live at 20:44:15Z | Verdict |
|---|---|---|
| **720 B** | `stat -c %s` = **720** | **VERIFIED** |
| **13 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **13**, fully terminated | **VERIFIED** |
| sha `a3e5cb74` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | **VERIFIED** |
| Git | 1 path tracked; `git status --porcelain` = []; `git show HEAD`-blob = same sha → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second (with c10/c11/c15), unchanged across five passes | frozen |

## 2. INDEX and review state — static since the CR pass

`INDEX:19` still the stale "NOT ACCEPTANCE-GRADE / Untracked / wrong command / Re-run needed" row (5th
documenting pass; blessed rewrite of 19:10:34Z approval still unapplied — the rewrite itself is approved, only
its execution is outstanding). Broad `.*c9` tally holds at **12 APPROVED / 7 CHANGES_REQUESTED**, 0 BLOCKED;
newest C9 verdict unchanged at **20:23:40 CR `c9-evidence-lines-f`** (report-level), above the standing artifact
approvals ev-c9-identity 18:42:12, index-c9-row 19:10:34, evidence-header-b 19:49:18. Census 20:43:39→cutoff:
quiet.

## 3. Verdict

**All three requested facts verify exactly for the fifth consecutive pass — 720 B, 13 fully-terminated lines,
`a3e5cb74…09e1d` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z: 5-for-5
with zero drift across 73 minutes.** C9 remains the sweep's strongest review field (12/7) and its open items stay
purely documentary: execute the blessed `INDEX:19` rewrite and address the 20:23:40Z report-level CR. The
artifact's own claim (no tolerance/fuzz flags in the recorded grep pipeline) has never been contradicted at any
capture.

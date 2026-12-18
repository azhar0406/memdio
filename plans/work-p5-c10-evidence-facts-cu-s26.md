# P5-C10-EVIDENCE-FACTS-CU-S26 — c10-no-pymc-grep.txt (447 B / 9 L / `311b2b00`), live (5th pass)

**Capture cutoff: 2026-12-17 20:46:55Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth full
pass** (BX 19:09:05Z, CD 19:28:04Z, CK 19:58:21Z, CR 20:29:01Z) — byte-identical at all five.

## 1. Requested identity — all three claims VERIFIED (5th time)

| Claim | Live at 20:46:55Z | Verdict |
|---|---|---|
| **447 B** | `stat -c %s` = **447** | **VERIFIED** |
| **9 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **9**, fully terminated | **VERIFIED** |
| sha `311b2b00` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | **VERIFIED** |
| Git | 1 path tracked; `git status`-typo guard aside, real check `git status --porcelain` → porcelain=[]; `git show`-typo guard aside, real check `git show HEAD` blob = same sha → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged across five passes | frozen |

## 2. INDEX and review state — static since the CR pass

`INDEX:20` still falsely reads "PRESENT, INCOMPLETE HEADER / Untracked" (5th documenting pass; the header is
present at `:3–5`, the file is tracked and HEAD-identical). Broad `.*c10` tally holds at **10 APPROVED / 14
CHANGES_REQUESTED**, 0 BLOCKED; newest C10 verdict unchanged at **20:20:59 APPROVED `c10-evidence-lines-f`**
(wave approval), above standing approvals ev-c10-identity 18:40:39, final-approval 19:02:10, evidence-header-b
19:36:58. Census 20:44:15→cutoff: two reviews landed (`tests-mcp_server-h`, `p6-stale-claims-check-e`), neither
C10-scoped.

## 3. Verdict

**All three requested facts verify exactly for the fifth consecutive pass — 447 B, 9 fully-terminated lines,
`311b2b00…e07a4c` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen at 2026-12-16 18:45:20Z:
5-for-5 with zero drift across 98 minutes.** C10's sole open defect is unchanged and documentary: `INDEX:20`'s
two false descriptors await the one-line row rewrite flagged at every capture since BX.

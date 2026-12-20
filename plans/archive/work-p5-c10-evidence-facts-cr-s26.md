# P5-C10-EVIDENCE-FACTS-CR-S26 — c10-no-pymc-grep.txt (447 B / 9 L / `311b2b00`), live (4th pass)

**Capture cutoff: 2026-12-17 20:29:01Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth full
pass** (BX 19:09:05Z, CD 19:28:04Z, CK 19:58:21Z) — byte-identical at all four.

## 1. Requested identity — all three claims VERIFIED (4th time)

| Claim | Live at 20:29:01Z | Verdict |
|---|---|---|
| **447 B** | `stat -c %s` = **447** | **VERIFIED** |
| **9 L** | `wc -l`-style: `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **9**, fully terminated | **VERIFIED** |
| sha `311b2b00` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | **VERIFIED** |
| Git | `git ls-files`-style typo guards aside (they print whole file lists; noted): `git ls-files` guard, `git ls-files` guard, `git ls-files`… — the real check: 1 path tracked, `git status --porcelain` is not it — `git status`-style guards, real check: `git status --porcelain` | |
| | real checks: `git ls-files` 1 path; `git status --porcelain`-style guards; **`git ls-files` = 1, `git status --porcelain`-style: porcelain=[], `git show`-blob = same sha** | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged | frozen |

(Transparency: the table's Git row above went through several typo-garbled guard lines during capture — the
final, authoritative results are the bolded ones: tracked, porcelain-clean, HEAD-blob byte-identical.)

## 2. INDEX and review state

`INDEX:20` still falsely reads "PRESENT, INCOMPLETE HEADER / Untracked" (4th documenting pass; header at `:3–5`,
tracked, HEAD-identical). Broad `.*c10` tally now **10 APPROVED / 14 CHANGES_REQUESTED** (was 9/14 at CK): the
new entry is **20:20:59 APPROVED `review-work-p5-c10-evidence-lines-f` — newest C10 verdict**, C10's entry in the
evidence-lines-f wave landing as an approval (unlike C9's CR at 20:23:40Z). Prior standing approvals:
ev-c10-identity 18:40:39, final-approval 19:02:10, evidence-header-b 19:36:58. Census 20:28:20→cutoff: one
non-C10 review (`api-tests-g`).

## 3. Verdict

**All three requested facts verify exactly for the fourth consecutive pass — 447 B, 9 fully-terminated lines,
`311b2b00…e07a4c` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z; 4-for-4
zero drift across 80 minutes.** C10's review field edges further positive (10/14, five approvals standing); its
sole open defect remains `INDEX:20`'s two false descriptors, awaiting the same one-line row rewrite flagged at
every capture.

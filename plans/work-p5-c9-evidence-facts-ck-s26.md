# P5-C9-EVIDENCE-FACTS-CK-S26 — c9-no-tolerance-grep.txt (720 B / 13 L / `a3e5cb74`), live (3rd pass)

**Capture cutoff: 2026-12-17 19:56:51Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Third full
pass** (BX 19:11:03Z, CD 19:31:03Z) — byte-identical at all three.

## 1. Requested identity — all three claims VERIFIED (3rd time)

| Claim | Live at 19:56:51Z | Verdict |
|---|---|---|
| **720 B** | `stat -c %s` = **720** | **VERIFIED** |
| **13 L** | `wc -l`= `awk END{NR}` = `tr -cd '\n' \| wc -c` = **13** (no typo — all three agree), fully terminated | **VERIFIED** |
| sha `a3e5cb74` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | **VERIFIED** |
| Git | 1 path tracked; `git status-porcelain`-style: `git status --porcelain` empty; `git show`-not-plumbing; `git show HEAD:<path> \| sha256sum` = same sha | clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged | frozen |

## 2. Context unchanged; review state gained one approval

`INDEX:19` remains the stale "NOT ACCEPTANCE-GRADE / Untracked / wrong command / Re-run needed" row describing the
superseded capture — the rewrite blessed by the 19:10:34Z APPROVED index-c9-row review is **still unexecuted**
(third documenting pass says the same). The no-tolerance claim itself was corroborated live twice (BX and CD
read-only re-runs, both rc=0). Broad `.*c9` tally now **12 APPROVED / 6 CHANGES_REQUESTED**, 0 BLOCKED: new
**19:49:18 APPROVED `review-work-p5-c9-evidence-header-b-s26.md`** — the header-b approval wave (C2, C4, C6, C8,
C15 APPROVED; C3 CR) now includes C9, so six criteria carry a fresh approval for evidence-header completeness.
Census 19:56:43→cutoff: quiet.

## 3. Verdict

**All three requested facts verify exactly for the third consecutive pass — 720 B, 13 fully-terminated lines,
`a3e5cb74…09e1d`, tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z.** C9's
position is the strongest in the sweep (12/6, three straight artifact-relevant approvals: ev-c9-identity
18:42:12, index-c9-row 19:10:34, evidence-header-b 19:49:18); the only C9 defect left in the repo is the
demonstrably false `INDEX:19` row, whose approved fix still waits to be applied.

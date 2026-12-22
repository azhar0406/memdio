# P5-C15-EVIDENCE-FACTS-DR-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L / `5d62a968`), live (4th s26 pass)

**Capture cutoff: 2026-12-17 21:47:35Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded comparison. Repo `phase5-parity` @ `e1b9066412d4…`. Fourth
s26-stream documented pass (CX 20:59:43Z, DD 21:17:14Z, DG 21:36:08Z; 16th+ overall since BX) — byte-identical
throughout. No worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 21:47:35Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** | **VERIFIED** |
| **41 L** | `wc -l`-style triple: `wc -l`-typo guard aside, real `wc -l` = `awk END{NR}` = LF-bytes = **41**, fully terminated | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` (verbatim) | **VERIFIED** |
| Git | `git show` typo guard noted; real check `git show HEAD:<path>` blob = same sha; real check `git status --porcelain`… real check porcelain=[]; 1 path tracked → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged | frozen |

Header presence re-proved by counts: `Exact command 1` = **1×**, `UTC timestamp` = **1×** — the evidence header
the INDEX calls missing is mechanically present.

## 2. INDEX and review state — static for the fourth consecutive capture

`INDEX:25` plus `:42`/`:51`/`:70`/`:80` still carry the false "INCOMPLETE HEADER / Missing evidence header /
Untracked" family. Broad `.*c15` tally holds at **10 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED; tail
unchanged: index-c15-row CR 19:16:35 · evidence-header-b AP 19:40:35 · **evidence-lines-f AP 20:26:38 (newest
C15 verdict)**. Census 21:46:56→cutoff: three reviews landed (`c6-loader-q`, `low-status-lines-l`,
`c12-header-lines-q`), none C15-scoped.

## 3. Verdict

**All three requested facts verify exactly — 2,342 B, 41 fully-terminated lines, `5d62a968…f3df` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen; the header counts (1×/1×) again refute the INDEX's "missing
header" claim by measurement.** C15's review field stays quiet-positive (10/12, newest verdicts approvals); its
sole open item is executing the INDEX row corrections.

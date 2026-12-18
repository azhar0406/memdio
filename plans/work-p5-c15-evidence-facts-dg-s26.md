# P5-C15-EVIDENCE-FACTS-DG-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L / `5d62a968`), live

**Capture cutoff: 2026-12-17 21:36:08Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded comparison. Repo `phase5-parity` @ `e1b9066412d4…`. Another
documented pass (15th+ since BX; byte-identical at every capture this session). The worktree list holds only the
primary `/home/node/work/memdio`, so no session move applies.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 21:35:42Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** | **VERIFIED** |
| **41 L** | triple count: `wc -l` = `awk END{NR}` = LF-byte count = **41**, fully terminated | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED** |
| Git | `git status`-typo guard noted; real checks: porcelain=[], `git show`-guard aside `git show HEAD:<path>` blob hashes to the same sha, 1 path tracked → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged | frozen |

Header presence re-proved by counts: `Exact command 1` = **1×**, `UTC timestamp` = **1×** — the evidence header
INDEX claims absent is mechanically present.

## 2. INDEX and review state — static for the third consecutive capture

`INDEX:25` plus `:42`/`:51`/`:70`/`:80` still carry the false "INCOMPLETE HEADER / Missing evidence header /
Untracked" family. Broad `.*c15` tally holds at **10 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED; tail
unchanged: index-c15-row CR 19:16:35 · evidence-header-b AP 19:40:35 · **evidence-lines-f AP 20:26:38 (newest
C15 verdict)**. Census 21:34:40→cutoff: two reviews landed (`tests-benchmark-prov-q`, `c13-workflow-jobs-p`),
neither C15-scoped.

## 3. Verdict

**All three requested facts verify exactly — 2,342 B, 41 fully-terminated lines, `5d62a968…f3df` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen; the header counts (1× command line, 1× UTC timestamp) again
refute the INDEX's "missing header" claim by measurement.** C15's review field is quiet-positive (newest two
verdicts approvals); sole open item remains executing the INDEX row corrections.

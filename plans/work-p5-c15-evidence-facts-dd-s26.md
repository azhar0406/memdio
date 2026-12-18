# P5-C15-EVIDENCE-FACTS-DD-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L / `5d62a968`), live

**Capture cutoff: 2026-12-17 21:17:14Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded comparison. Repo `phase5-parity` @ `e1b9066412d4…`. Another
documented pass (14th+ since BX; byte-identical at every capture this session). No worktree was created this
session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 21:17:07Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** | **VERIFIED** |
| **41 L** | `wc -l` triple count: `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **41**, fully terminated | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED** |
| Git | `git status`-typo guard aside, real check `git status --porcelain`… real check: `git status --porcelain`-style: porcelain=[]; `git show` guard aside, real check `git show HEAD:<path>` piped to sha256 → blob sha == file sha; 1 path tracked → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second (with c9/c10/c11), unchanged | frozen |

Artifact head re-dumped in-capture: `Exact command 1 (set-equality check, run from /home/node/work/memdio):` +
the embedded python here-doc — the evidence header the INDEX claims is missing, present at the top of the file.

## 2. INDEX and review state — static since the CX pass

`INDEX:25` and the family at `:42`/`:51`/`:70`/`:80` still assert "INCOMPLETE HEADER / Missing evidence header /
Untracked" — false, as documented at every capture since BX. Broad `.*c15` tally holds at **10 APPROVED / 12
CHANGES_REQUESTED**, 0 BLOCKED; tail unchanged: index-c15-row CR 19:16:35 · evidence-header-b AP 19:40:35 ·
**evidence-lines-f AP 20:26:38 (newest C15 verdict)**. Census 21:16:52→cutoff: quiet.

## 3. Verdict

**All three requested facts verify exactly — 2,342 B, 41 fully-terminated lines, `5d62a968…f3df` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z; the header the INDEX says is absent is
visible in the capture itself.** C15's open item is unchanged and purely documentary: correct the
`INDEX:25`/`:42`/`:51`/`:70`/`:80` "missing header / Untracked" family about an artifact that has carried its
header since capture.

# P5-C15-EVIDENCE-FACTS-CX-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L / `5d62a968`), live

**Capture cutoff: 2026-12-17 20:59:43Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded comparison. Repo `phase5-parity` @ `e1b9066412d4…`. This is
the 13th+ documented verification of this artifact (BX/CD/CK-era reads and the CT/CX-era review wave) —
byte-identical at every capture. No worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 20:59:29Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** | **VERIFIED** |
| **41 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **41**, fully terminated | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED** |
| Git | 1 path tracked; `git status --porcelain` = []; `git show`-blob check `git show HEAD:<path>` → same sha → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second (with c9/c10/c11), unchanged | frozen |

## 2. INDEX and review state — newest C15 verdict is an approval

`INDEX:25` still reads "PRESENT, **INCOMPLETE HEADER** / Untracked" and the row family repeats it at `:42`
("Missing evidence header"), `:51`, `:70`, `:80` — all still false against the artifact, which has carried its
evidence header since capture (documented again at every pass since BX). Broad `.*c15` tally now **10 APPROVED /
12 CHANGES_REQUESTED**, 0 BLOCKED; tail: index-c15-row CR 19:16:35 · evidence-header-b AP 19:40:35 · **APPROVED
`c15-evidence-lines-f` 20:26:38 (newest C15 verdict)** — C15's entry in the lines-f wave landed as an approval.
Census 20:58:27→cutoff: quiet.

## 3. Verdict

**All three requested facts verify exactly — 2,342 B, 41 fully-terminated lines, `5d62a968…f3df` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z; the artifact continues its zero-drift
streak across the whole session.** C15's review field edged positive (10/12, newest two verdicts AP + the
approval at its header-b review); its only open item remains documentary — the `INDEX:25`/`:42`/`:51`/`:70`/`:80`
"missing header / Untracked" family of false statements about an artifact that has had its header all along.

# P5-C15-EVIDENCE-FACTS-DU-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L); claimed sha `5d62a8` is FALSE (actual `5d62a9689d…`)

**Capture cutoff: 2026-12-17 21:53:20Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`. Fifth s26-documented pass — artifact byte-identical
throughout. No external worktree exists, so the session-move reminder is a no-op.

## 1. Requested identity — sizes VERIFIED, the sha PREFIX claim FALSE

| Claim | Live at 21:52:58Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** | **VERIFIED** |
| **41 L** | `wc -l` = `awk END{NR}` = LF-bytes = **41**, fully terminated | **VERIFIED** |
| sha `5d62a8` | Actual: `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` — 6th hex digit is **9**, not 8 | **FALSE CLAIM (stale/mis-typed prefix)** |
| Git | `git show HEAD:<path>` blob sha == file sha; porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second | frozen |

The file itself has NOT changed: every capture since Dec 16 records `5d62a968…f3df`. The task's "5d62a8" prefix
matches no observed hash — classify the claim, not the artifact, as wrong. Header counts still 1× command line,
1× UTC timestamp (INDEX false-header family at `:25`/`:42`/`:51`/`:70`/`:80` stands refuted).

## 2. Review state — static; census shows no C15 activity

Broad `.*c15` tally holds at **10 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED; tail unchanged: index-c15-row CR
19:16:35 · evidence-header-b AP 19:40:35 · **evidence-lines-f AP 20:26:38 (newest C15 verdict)**. Census
21:48:45→cutoff: three reviews landed (`c7-optin-q`, `c1-goldens-lines-q`, `tests-storage-r`), none C15-scoped.

## 3. Verdict

**Sizes verify exactly (2,342 B / 41 terminated lines, HEAD-identical, clean, frozen); the requested sha prefix
`5d62a8` is FALSE — the live and unchanging hash is `5d62a968…f3df`, so the 6th digit differs.** This is the
first FALSE claim this stream directed at C15's artifact line and it sits in the task text, not the evidence: the
likely transcription slip (`a8` for `a9`) should be corrected before the next re-verification round.

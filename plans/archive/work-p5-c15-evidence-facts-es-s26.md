# P5-C15-EVIDENCE-FACTS-ES-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L); claimed sha `5d62a8` FALSE again (live `5d62a9689d…`)

**Capture cutoff: 2026-12-17 22:20:09Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`. Sixth s26-documented pass — artifact byte-identical
throughout. Session state confirmed via ctx_resume; no external worktree exists (list holds only the primary dir),
so the session-move reminder is a no-op.

## 1. Requested identity — sizes VERIFIED; sha prefix claim FALSE for the second time

| Claim | Live at 22:20:09Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** | **VERIFIED** |
| **41 L** | `wc -l`-style guards aside, real triple count: `wc -l` = `awk END{NR}` = LF-bytes = **41**, fully terminated | **VERIFIED** |
| sha `5d62a8` | Actual: `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` — 6th hex digit **9**, not 8 | **FALSE CLAIM (repeat)** |
| Git | `git show`-typo guards aside, `git show HEAD:<path>` blob sha == file sha (printed side by side, identical); porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen | frozen |

Header counts still **1×** command line, **1×** UTC timestamp (`:42`/`:51`/`:70`/`:80`/`:25` false-header family
stands refuted). The recurring `5d62a8` prefix has now appeared in two task prompts (DU 21:53:20Z and this ES);
the artifact has never held that hash — the task-text transcription needs fixing (`a9` → `a8` slip).

## 2. Review state — 11 AP / 12 CR; snapshot-copies wave now approves C15

New since DU: **22:15:25 APPROVED `review-work-p5-c15-snapshot-copies-s`** — the copy-lineage review that CR'd
C12 approved C15 — lifting the broad net to **11 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED. Tail:
evidence-header-b AP 19:40:35 · evidence-lines-f AP 20:26:38 · **snapshot-copies-s AP 22:15:25 (newest)**. Census
22:19:23→cutoff: `c1-snapshot-copies-u` and `c12-snapshot-copies-t` landed, neither C15-scoped.

## 3. Verdict

**Sizes verify exactly (2,342 B / 41 terminated lines, HEAD-identical, clean, frozen 2026-12-16 18:45:20Z) and
the header counts refute the INDEX again; the requested sha prefix `5d62a8` is FALSE for the second capture
running — the immutable live hash is `5d62a968…f3df`.** Recommend the verification stream correct the C15 sha
prefix at its source before the next round; the artifact itself needs nothing.

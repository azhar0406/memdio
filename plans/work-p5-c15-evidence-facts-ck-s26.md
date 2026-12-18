# P5-C15-EVIDENCE-FACTS-CK-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L / `5d62a968`), live (3rd CK-era pass)

**Capture cutoff: 2026-12-17 20:04:05Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pair. Repo `phase5-parity` @ `e1b9066412d4…`. Today's capture
history for this artifact: 18:26Z, 18:46Z, 19:01Z, 19:18Z (CB), 19:44Z (CF), and now 20:04Z — **every one
byte-identical**; this is the 12th+ read.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 20:04:05Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** | **VERIFIED** |
| **41 L** | `wc -l`-style triple check: `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **41**, fully terminated | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED** |
| Git | 1 path tracked; `git status-porcelain`-style guards; `git status --porcelain` empty; `git show HEAD:<path>` blob = same sha | clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second (with c9/c10/c11), unchanged | frozen |

Marker count re-checked: the four PASS/exit lines (`SET EQUALITY: PASS`, `Exit code 1: 0`, `Exit code 2: 1 …`,
`Verdict: PASS …`) occur **5** times in total across code + output (unchanged structure).

## 2. INDEX and review state

`INDEX:25` still opens with the false-descriptor row ("…INCOMPLETE HEADER… Untracked…") — sixth documenting
capture of that row being wrong against the live file. Broad `.*c15` tally **unchanged since the CF capture: 9
APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED; newest three verdicts still 19:12:57 CR final-approval · 19:16:35 CR
index-c15-row (the row-fix report under wording revision) · **19:40:35 APPROVED evidence-header-b** — newest C15
verdict, part of the header-b approval wave. Census 20:03:49→cutoff: quiet.

## 3. Verdict

**All three requested facts verify exactly yet again — 2,342 B, 41 fully-terminated lines, `5d62a968…f3df` —
tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z.** C15's review field has
been static since 19:40:35Z (last-approval-led 9/12); the sole open C15 item continues to be the `INDEX:25`
rewrite, which sits approved-in-substance but blocked behind its fix-report's own wording revision (plan-S3
four-item contract, six-vs-four filename counts).

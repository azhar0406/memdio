# P5-C1-EVIDENCE-FACTS-CX-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (5th pass)

**Capture cutoff: 2026-12-17 20:49:48Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth full pass**
(18:26Z era, CB 19:16:38Z, CO 20:11–20:13Z, CR 20:19:12Z) — byte-identical at every capture. No worktree was
created this session, so the worktree-move reminder is a no-op; the session directory remains the primary
`/home/node/work/memdio`.

## 1. Requested identity — all four size/line claims VERIFIED, both shas re-measured exact

| File | Claim | Live at 20:49:48Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; `wc -l`-triple = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git | — | both files: `git show HEAD:<path>` blob sha == file sha and `git status`-style check `git status --porcelain` empty → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across all five passes | frozen |

## 2. Verdict records and review state (static since CR, 30 minutes ago)

Original: `Exit code : 0 → PASS`, `--check OK: no drift`, honest WORKTREE-DIRTY disclosure. Final: `:14` snapshot
`RESULT: PASS`, `:61`/`:72` `exit code: 0`, `:78–79` runs exit 0, `:80` `C1-VERDICT=PASS`. Strict P5-C1 tally
holds at **12 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED, with the same unbroken three-approval tail: 19:30:50
evidence-header-b · 20:05:23 diff-tests-d · **20:13:10 evidence-lines-f (newest C1 verdict)**. Census
20:49:37→cutoff: quiet. `INDEX:11` still points only at the 03:27:59Z original (stale-pointer family).

## 3. Verdict

**All requested facts verify exactly for the fifth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both files
porcelain-clean, mtimes frozen: 5-for-5 with zero drift across ~83 minutes.** C1 stays the best-positioned
criterion in the sweep (12/9, three straight approvals); its sole open item remains the one-line `INDEX:11`
pointer update to the current `-final-s24` artifact.

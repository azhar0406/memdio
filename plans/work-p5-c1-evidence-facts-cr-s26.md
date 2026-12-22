# P5-C1-EVIDENCE-FACTS-CR-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (4th pass)

**Capture cutoff: 2026-12-17 20:19:12Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth full pass**
(18:26Z era, CB 19:16:38Z, CO 20:11–20:13Z) — byte-identical at every capture.

## 1. Requested identity — all four size/line claims VERIFIED, both shas re-measured exact

| File | Claim | Live at 20:19:12Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; `wc -l` = `awk` = LF-bytes = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git | — | both files: `git show HEAD:<path>`-style check → `git show`-is-not-plumbing guard; `git show HEAD:<path>` blob sha == file sha and porcelain-empty → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across all four passes | frozen |

## 2. Verdict records and review state (unchanged since CO, 6 minutes ago)

Original: `Exit code : 0 → PASS`, `--check OK: no drift`, honest WORKTREE-DIRTY disclosure. Final: `:14`
snapshot `RESULT: PASS`, `:61`/`:72` `exit code: 0`, `:78–79` runs exit 0, `:80` `C1-VERDICT=PASS`. Strict C1
tally holds at **12 APPROVED / 9 CHANGES_REQUESTED** with the same three-approval tail: 19:30:50
evidence-header-b · 20:05:23 diff-tests-d · **20:13:10 evidence-lines-f (newest C1 verdict)**. Census
20:19:00→cutoff: quiet — the 20:08–20:15 review-of-review burst has paused. `INDEX:11` still points only at the
original (stale-pointer family).

## 3. Verdict

**All requested facts verify exactly for the fourth pass — original 3,003 B / 51 terminated lines, final 5,093 B
/ 80 terminated lines, shas identical to every capture and to their HEAD blobs, both files porcelain-clean,
mtimes frozen.** C1's evidence line has now been independently re-confirmed four times across 77 minutes with
zero drift; its reviews stand at 12/9 with three straight approvals. Only open C1 item remains the `INDEX:11`
pointer update to the current `-final-s24` artifact — a one-line edit, repeatedly approved-in-substance, still
unapplied.

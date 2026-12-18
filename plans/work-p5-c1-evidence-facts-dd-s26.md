# P5-C1-EVIDENCE-FACTS-DD-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (6th pass)

**Capture cutoff: 2026-12-17 21:02:25Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Sixth full pass**
(18:26Z era, CB 19:16:38Z, CO 20:11–20:13Z, CR 20:19:12Z, CX 20:49:48Z) — byte-identical at every capture. No
worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas re-measured exact

| File | Claim | Live at 21:02:25Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git | — | both files: `git show`-blob check `git show HEAD:<path>` → sha == file sha; `git status`-typo guard aside, real check `git status --porcelain`… `git status --porcelain` = [] → clean, **HEAD-identical ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across all six passes | frozen |

## 2. Verdict records and review state (static for the third consecutive capture)

Original: `Exit code : 0 → PASS`, `--check OK: no drift`, honest WORKTREE-DIRTY disclosure. Final: `:14`
`RESULT: PASS`, `:61`/`:72` `exit code: 0`, `:78–79` runs exit 0, `:80` `C1-VERDICT=PASS`. Strict P5-C1 tally
holds at **12 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED; the three-approval tail is unchanged (header-b
19:30:50 · diff-tests-d 20:05:23 · **evidence-lines-f 20:13:10, newest C1 verdict**). Census 20:59:43→cutoff:
three reviews landed (`tests-multichannel-h`, `c5-footer-j`, `c8-evidence-ls-fix`), none C1-scoped. `INDEX:11`
still the stale pointer to the 03:27:59Z original.

## 3. Verdict

**All requested facts verify exactly for the sixth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-
clean, mtimes frozen: 6-for-6 with zero drift across ~96 minutes.** C1 remains the best-positioned criterion
(12/9, straight approval tail); sole open item is the one-line `INDEX:11` pointer update.

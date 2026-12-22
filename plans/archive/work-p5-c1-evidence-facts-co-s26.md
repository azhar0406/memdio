# P5-C1-EVIDENCE-FACTS-CO-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (3rd pass)

**Capture cutoff: 2026-12-17 20:13:42Z** (identity at 20:11:26Z; HEAD-blob trio re-proved at 20:13:42Z).
Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run of
`--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Third full pass** (earlier: 18:26Z era, CB 19:16:38Z).

## 1. Requested identity — all four size/line claims VERIFIED, both shas re-measured exact

| File | Claim | Live at 20:11:26Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = 51, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` = requested `68f5344e…` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; `wc -l` = `awk` = LF-bytes = 80, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git (all three c1 files, incl. 1,264 B/22 L `-s24` sibling) | — | at 20:13:42Z each file: `git show HEAD:<path>` blob sha == file sha **and** `git status --porcelain` empty → **HEAD-IDENTICAL + CLEAN ×3** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z / 07:45:18Z — unchanged since 19:16Z pass | frozen |

## 2. Verdict records (unchanged, same line numbers as CB)

Original: `Exit code : 0 → PASS` under the `gen_parity_goldens.py --check` command, `--check OK: no drift`,
honest WORKTREE-DIRTY disclosure (21-path list), supersedes the 2026-12-16T18:47Z predecessor. Final: `:14`
snapshot `RESULT: PASS`; `:61`/`:72` `exit code: 0`; `:78–79` runs `exit code 0; output_bytes=21`; `:80`
**`C1-VERDICT=PASS`**.

## 3. INDEX and review state — three straight approvals now

`INDEX:11` still cites only the 03:27:59Z original (stale-pointer family member). Strict C1 tally now **12
APPROVED / 9 CHANGES_REQUESTED** (was 8/9 at CB): the last three verdicts are an unbroken approval chain —
**19:30:50 `c1-evidence-header-b`** (joining the header-b wave), **20:05:23 `c1-diff-tests-d`**, and
**20:13:10 `review-work-p5-c1-evidence-lines-f` (newest C1 verdict, seconds before cutoff)**. Census
20:08:31→cutoff: six reviews landed (`c4-hex-e`, `c12-raw-dir-count-e`, `rust-ext-tests-e`, `c3-native-shim-d`,
`c2-ubuntu-lines-e`, `c1-evidence-lines-f`) — the review-of-review wave is broad but none of it touches the
artifacts.

## 4. Verdict

**All requested facts verify exactly — original 3,003 B / 51 terminated lines and final 5,093 B / 80 terminated
lines, both shas re-measured identical, all three c1 files proven HEAD-blob-identical AND porcelain-clean at
20:13:42Z, mtimes frozen.** C1 closes this round as the best-positioned criterion in the sweep: 12/9 with three
consecutive approvals, a PASS verdict at both lineage ends, and no open defect except the known `INDEX:11`
stale pointer to the current `-final-s24` artifact.

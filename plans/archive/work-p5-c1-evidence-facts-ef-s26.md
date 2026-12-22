# P5-C1-EVIDENCE-FACTS-EF-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (10th pass)

**Capture cutoff: 2026-12-17 22:05:16Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Tenth full pass** (… CX
20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z) — byte-identical at every capture. The worktree
list holds only the primary `/home/node/work/memdio` (checked live), so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact

| File | Claim | Live at 22:05:16Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l`-style guards aside, real triple count `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git | — | both: `git show` guards aside, `git show HEAD:<path>` blob sha == file sha; `git status` guards aside, real check porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across ten passes | frozen |

Markers: original `Exit code     : 0  →  PASS` (`:33`, padded) **1×**, `--check OK: no drift` **1×**; final
`RESULT: PASS` **1×**, `exit code: 0` **2×**, `C1-VERDICT=PASS` **1×**.

## 2. Review state — strict tally 14 AP / 11 CR; two more verdicts since EB

Strict P5-C1 net moves **13/10 → 14 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED: **22:00:31 APPROVED
`criteria-quote-r`** and **22:02:45 CHANGES_REQUESTED `evidence-header-s`** (newest C1 verdict). Tail:
goldens-lines-q CR 21:50:49 · criteria-quote-r AP 22:00:31 · evidence-header-s CR 22:02:45. Census 22:03:31→
cutoff: one review landed (`c8-green-content-s`), not C1-scoped. `INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the tenth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 10-for-10, zero drift across ~158 minutes.** C1 remains the best-reviewed criterion (14/11); open
items: the one-line `INDEX:11` pointer update and answering `evidence-header-s`.

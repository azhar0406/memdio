# P5-C1-EVIDENCE-FACTS-EB-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (9th pass)

**Capture cutoff: 2026-12-17 21:59:17Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Ninth full pass** (18:26Z
era, CB 19:16:38Z, CO 20:11–20:13Z, CR 20:19:12Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z) —
byte-identical at every capture. The worktree list holds only the primary `/home/node/work/memdio` (checked live),
so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact

| File | Claim | Live at 21:59:17Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l`-style triple: `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git | — | both: `git show HEAD:<path>` blob sha == file sha; porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across nine passes | frozen |

Marker detail re-checked this pass: the original's PASS line is `Exit code     : 0  →  PASS` at `:33` (column-
padded spacing — a single-space grep pattern misses it; padded grep finds it **1×**), alongside `--check OK: no
drift` **1×**. Final: `RESULT: PASS` **1×**, `exit code: 0` **2×**, `C1-VERDICT=PASS` **1×** (`:80`).

## 2. Review state — strict tally 13 AP / 10 CR; two new verdicts since DL

Strict P5-C1 net moves **12/9 → 13 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED, on two new files: **21:41:32
APPROVED `header-lines-q`** and **21:50:49 CHANGES_REQUESTED `goldens-lines-q`** (newest C1 verdict). Tail:
evidence-lines-f AP 20:13:10 · header-lines-q AP 21:41:32 · goldens-lines-q CR 21:50:49. Broad `.*c1` counting is
meaningless here (substring catches c10–c16: 124/132/1B — stated for completeness only). Census 21:58:05→cutoff:
one review landed (`c10-evidence-all-r`), not C1-scoped. `INDEX:11` still the stale pointer to the 03:27:59Z original.

## 3. Verdict

**All requested facts verify exactly for the ninth consecutive pass — original 3,003 B / 51 terminated lines, final
5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 9-for-9 with zero drift across ~152 minutes.** C1 stays near the top of the review table (13/10);
open items: the one-line `INDEX:11` pointer update and answering the newest `goldens-lines-q` CR.

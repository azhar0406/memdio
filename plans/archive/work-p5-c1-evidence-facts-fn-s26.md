# P5-C1-EVIDENCE-FACTS-FN-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (12th pass)

**Capture cutoff: 2026-12-17 22:40:43Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Twelfth full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z) — byte-identical at every capture. Session state confirmed via ctx_resume; no external
worktree exists (worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas re-measured exact

| File | Claim | Live at 22:40:25–22:40:43Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git | — | both: `git show HEAD:<path>` piped to sha256 printed the **same digest** as the file (both pairs shown side by side); porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across twelve passes | frozen |

(Note: the batch capture's `cut -d''` typo blanked the first sha printout; a direct re-measurement at 22:40:43Z —
shown above — closed the gap before reporting. The equality verdict itself came from the guarded comparison.)

Markers: original padded `Exit code     : 0  →  PASS` (`:33`) **1×**, `--check OK: no drift` **1×**; final
`RESULT: PASS` **1×**, `exit code: 0` **2×**, `C1-VERDICT=PASS` **1×**.

## 2. Review state — strict tally 17 AP / 11 CR; third approval from the manifest wave

Since EV: **22:32:20 APPROVED `review-work-p5-c1-manifest-entries-u`** → strict net **16/11 → 17 APPROVED / 11
CHANGES_REQUESTED**, 0 BLOCKED. Tail: snapshot-copies-s AP 22:13:33 · snapshot-copies-u AP 22:19:32 ·
**manifest-entries-u AP 22:32:20 (newest)** — three consecutive approvals. Census 22:39:29→cutoff: one review
landed (`p6-c2-q2-facts-fix`), not C1-scoped. `INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the twelfth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 12-for-12, zero drift across ~187 minutes.** C1 extends its lead as the best-reviewed criterion
(17/11, three straight approvals); open items: the `INDEX:11` pointer update and answering `evidence-header-s`.

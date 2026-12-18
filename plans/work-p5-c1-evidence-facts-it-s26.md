# P5-C1-EVIDENCE-FACTS-IT-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (18th pass)

**Capture cutoff: 2026-12-17 23:42:31Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighteenth full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z, GO 23:02:40Z, HI 23:14:50Z, ID 23:26:24Z, IL 23:32:55Z) —
byte-identical at every capture. Session state confirmed via ctx_resume; no external worktree exists (worktree
list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 23:42:29Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both; real check `git status`-style guard aside, real check `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across eighteen passes | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to IL/ID/HI/GO/FN/GB.

## 2. Review state — strict tally 21 AP / 11 CR; seventh straight approval

Since IL: **23:36:33 APPROVED `review-work-p5-c1-manifest-diff-ab`** — the AB-wave manifest-diff re-review approves
C1 (same wave that re-approved C3 at 23:35:03 after its AB CR). Strict net **20/11 → 21 APPROVED / 11
CHANGES_REQUESTED**, 0 BLOCKED (counted 20 times identically); tail: criteria-exact-aa AP 23:16:54 · criteria-exact-ab
AP 23:26:32 · **manifest-diff-ab AP 23:36:33 (newest)** — seven consecutive approvals. Census 23:39:30→cutoff:
four reviews landed (`c12-`/`c7-`/`c9-criteria-exact-ac`, `c3-criteria-exact-ad`) — AC/AD waves, none C1-scoped.
`INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the eighteenth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 18-for-18, zero drift across ~4.2 hours.** C1 clears **21 approvals** against 11 CRs (seven straight
approvals); open items: the `INDEX:11` pointer update and answering `evidence-header-s`.

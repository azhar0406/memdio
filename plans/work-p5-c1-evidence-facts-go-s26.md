# P5-C1-EVIDENCE-FACTS-GO-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (14th pass)

**Capture cutoff: 2026-12-17 23:02:40Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourteenth full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z) — byte-identical at every capture. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the session-move reminder is
a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 23:02:40Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both; `git status --porcelain` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across fourteen passes | frozen |

Markers re-counted live: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final
`C1-VERDICT=PASS` **1×**, `RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to the FN/GB captures.

## 2. Review state — strict tally 18 AP / 11 CR; fourth straight approval

Since GB: **23:01:35 APPROVED `review-work-p5-c1-snapshot-diff-z`** — the Z-wave that CR'd C2 approves C1's
snapshot diff set → strict net **17/11 → 18 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED. Tail: snapshot-copies-u
AP 22:19:32 · manifest-entries-u AP 22:32:20 · **snapshot-diff-z AP 23:01:35 (newest)** — four consecutive
approvals. Census 23:00:05→cutoff: two reviews landed (`c1-snapshot-diff-z`, `c4-criteria-exact-aa`); the C1 file
is the approval above. `INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the fourteenth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 14-for-14, zero drift across ~3.6 hours.** C1 extends its lead as the best-reviewed criterion
(18/11, four straight approvals); open items: the `INDEX:11` pointer update and answering `evidence-header-s`.

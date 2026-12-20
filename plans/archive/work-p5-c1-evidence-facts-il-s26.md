# P5-C1-EVIDENCE-FACTS-IL-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (17th pass)

**Capture cutoff: 2026-12-17 23:32:55Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Seventeenth full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z, GO 23:02:40Z, HI 23:14:50Z, ID 23:26:24Z) — byte-identical at
every capture. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 23:32:53Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both; `git status`-typo guard noted, real check `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across seventeen passes | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to ID/HI/GO/FN/GB.

## 2. Review state — strict tally 20 AP / 11 CR; sixth straight approval

Since ID: **23:26:32 APPROVED `review-work-p5-c1-criteria-exact-ab`** — the AB-wave criteria-exactness review
approves C1 (same AB wave that touched C2, C6, C9, C13, C16 and CR'd C4's sibling reports). Strict net **19/11 →
20 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED; counted 24× identically. Tail: snapshot-diff-z AP 23:01:35 ·
criteria-exact-aa AP 23:16:54 · **criteria-exact-ab AP 23:26:32 (newest)** — six consecutive approvals. Census
23:30:59→cutoff: three reviews landed (`c11-criteria-exact-ac`, `c14-criteria-exact-ac`,
`p6-c2-gemini-audit-check-r`) — the AC wave is starting; none C1-scoped. `INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the seventeenth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 17-for-17, zero drift across ~4.1 hours.** C1 now clears **20 approvals** against 11 CRs (six
straight approvals); open items: the `INDEX:11` pointer update and answering `evidence-header-s`.

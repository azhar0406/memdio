# P5-C1-EVIDENCE-FACTS-JB-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (20th pass)

**Capture cutoff: 2026-12-17 23:53:23Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Twentieth full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z, GO 23:02:40Z, HI 23:14:50Z, ID 23:26:24Z, IL 23:32:55Z, IT
23:42:31Z) — byte-identical at every capture. Session state confirmed via ctx_resume; no external worktree exists
(worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 23:53:22Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (print-pipe guards collapsed to plain commands); `git status`-typo guard noted, real check `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across twenty passes | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to IT/IL/ID/HI/GO/FN/GB.

## 2. Review state — strict tally 21 AP / 12 CR: the AD wave CRs C1 (documentary)

Since IT: **23:46:41 CHANGES_REQUESTED `review-work-p5-c1-criteria-exact-ad`** — the AD-wave criteria-exactness
review asks for report-surface changes (the artifact data itself matches again, per section 1; the same AD wave CR'd
C3 at 23:42:15). Strict net **21/11 → 21 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED (counted 7× identically);
streak of seven approvals ends, but C1 stays the best-reviewed criterion. Tail: criteria-exact-ab AP 23:26:32 ·
manifest-diff-ab AP 23:36:33 · **criteria-exact-ad CR 23:46:41 (newest)**. Census 23:49:51→cutoff: five reviews
landed (`c11-`/`c14-`/`c4-`/`c8-manifest-diff-ad`, `c13-criteria-exact-ad`), none C1-scoped. `INDEX:11` still the
stale pointer.

## 3. Verdict

**All requested facts verify exactly for the twentieth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 20-for-20, zero drift across ~4.4 hours.** C1 leads 21/12; the AD CR targets the report surface, not
the data. Open items: answer `criteria-exact-ad`, the `INDEX:11` pointer update, `evidence-header-s`.

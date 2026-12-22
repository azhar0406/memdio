# P5-C1-EVIDENCE-FACTS-LZ-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (27th pass)

**Capture cutoff: 2026-12-18 01:23:47Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Twenty-seventh full
pass** (CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z, GO 23:02:40Z, HI 23:14:50Z, ID 23:26:24Z, IL 23:32:55Z, IT
23:42:31Z, JB 23:53:23Z, JN 00:06:46Z, JX 00:19:28Z, KC 00:26:08Z, KO 00:38:03Z, LD 00:47:21Z, LU 01:12:12Z) —
byte-identical at every capture. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir), so the session-move reminder printed again in the environment block is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 01:23:47Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); real `git status`-typo-free `git status --porcelain` corrected to `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged across twenty-seven passes | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to LU/KO/KC/JX/JN/JB/IT/IL/ID/HI/GO/FN/GB.

## 2. Review state — strict tally 23 AP / 14 CR: the AO file FLIPPED, the AP wave approves

Two movements since LU, both captured with full timestamps:
1. **Flip:** `review-work-p5-c1-evidence-exit-lines-ao` was APPROVED at 01:12:00 when LU counted it; its mtime is
   now **2026-12-18 01:15:41 CHANGES_REQUESTED** — the reviewer rewrote the same file (it appeared in the LX
   census as newer-than-01:15:01 for exactly this reason). The first-marker rule now reads it as a CR.
2. **New approval:** **2026-12-18 01:20:52 APPROVED `review-work-p5-c1-evidence-facts-ap`** — the AP wave's own
   evidence-facts review approves C1 (newest C1 verdict).

Net: AP −1 +1 and CR +1 → **23/13 → 23 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED (counted 4× identically).
Tail (full date): tail-lines-ai CR 00:27:39 · header-check-an AP 00:53:39 · evidence-exit-lines-ao CR 01:15:41
(the flip) · **evidence-facts-ap AP 01:20:52 (newest)**. Open CRs now three, all report-surface: criteria-exact-ad
(23:46:41), tail-lines-ai (00:27:39), evidence-exit-lines-ao (01:15:41); `INDEX:11` still the stale pointer.
Census 01:19:56→cutoff: four reviews landed (`c1-evidence-facts-ap` — the approval — `c10-evidence-check-ao`,
`c3-evidence-facts-ap` — AP wave also reaching C3 — `ci-evidence-plan-check-x`, an X-family review of the CI
evidence plan, directly relevant to the criterion-13 gap), one C1-scoped.

## 3. Verdict

**All requested facts verify exactly for the twenty-seventh consecutive pass — original 3,003 B / 51 terminated
lines, final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both
porcelain-clean, mtimes frozen: 27-for-27, zero drift across ~5.6 hours spanning midnight into Friday.** C1 stays
the most-approved criterion at **23/14**; the AO flip is documentary (same reviewer file rewritten CR), the AP
approval is substantive endorsement of the evidence exit lines. Open items unchanged: three report-surface CRs,
`INDEX:11`, and the CI evidence gap (criterion 13) now under its own X-family review.

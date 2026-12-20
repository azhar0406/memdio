# P5-C1-EVIDENCE-FACTS-MG-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (28th pass)

**Capture cutoff: 2026-12-18 01:33:22Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Twenty-eighth full
pass** (CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z, GO 23:02:40Z, HI 23:14:50Z, ID 23:26:24Z, IL 23:32:55Z, IT
23:42:31Z, JB 23:53:23Z, JN 00:06:46Z, JX 00:19:28Z, KC 00:26:08Z, KO 00:38:03Z, LD 00:47:21Z, LU 01:12:12Z, LZ
01:23:47Z) — byte-identical at every capture. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes
remain 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only
the primary dir), so the session-move reminder printed again in the environment block is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 01:33:21Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side; one deliberate guard typo failed safely with stderr discarded first); real `git status --porcelain`-clean check `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged across twenty-eight passes | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to LZ/LU/KO/KC/JX/JN/JB/IT/IL/ID/HI/GO/FN/GB.

## 2. Review state — strict tally static at 23 AP / 14 CR; census quiet (AQ wave on c8 only)

No new C1 verdict since LZ: net holds **23 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED (counted 6× identically at
01:33:21Z). Tail (full date): criteria-exact-ad CR 23:46:41 · tail-lines-ai CR 00:27:39 · header-check-an AP
00:53:39 · evidence-exit-lines-ao CR 01:15:41 (the rewrite flip) · **evidence-facts-ap AP 01:20:52 (newest)**.
Open CRs remain three, all report-surface: criteria-exact-ad (23:46:41), tail-lines-ai (00:27:39),
evidence-exit-lines-ao (01:15:41); `INDEX:11` still the stale pointer. Census 01:30:23→cutoff: **one** review
landed (`c8-evidence-facts-aq` — the AQ evidence-facts wave spreading), none P5-C1-scoped. The CI evidence gap
(criterion 13) remains open and is under its own X-family review (`ci-evidence-plan-check-x`).

## 3. Verdict

**All requested facts verify exactly for the twenty-eighth consecutive pass — original 3,003 B / 51 terminated
lines, final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both
porcelain-clean, mtimes frozen: 28-for-28, zero drift across ~5.7 hours spanning midnight into Friday.** C1 stays
the most-approved criterion at **23/14**; open items unchanged: three report-surface CRs, `INDEX:11`, and the CI
evidence gap (criterion 13).

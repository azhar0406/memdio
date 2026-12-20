# P5-C1-EVIDENCE-FACTS-MM-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (29th pass)

**Capture cutoff: 2026-12-18 01:41:51Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…` — branch and HEAD re-printed
this pass (`branch=phase5-parity head=e1b9066412d4`). **Twenty-ninth full pass** (CB 19:16:38Z, CO/CR 20:11–20:19Z,
CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF 22:05:16Z, EV 22:22:29Z, FN 22:40:43Z,
GB 22:51:09Z, GO 23:02:40Z, HI 23:14:50Z, ID 23:26:24Z, IL 23:32:55Z, IT 23:42:31Z, JB 23:53:23Z, JN 00:06:46Z,
JX 00:19:28Z, KC 00:26:08Z, KO 00:38:03Z, LD 00:47:21Z, LU 01:12:12Z, LZ 01:23:47Z, MG 01:33:22Z) — byte-identical
at every capture. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain 2026-12-17. Session
state confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the
session-move reminder printed again in the environment block is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 01:41:38Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); one deliberate guard typo (`--porcelain-missing-flag`) failed safely, then the real check `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged across twenty-nine passes | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to MG/LZ/LU/KO/KC/JX/JN/JB/IT/IL/ID/HI/GO/FN/GB.

**Capture-script artifact (documented, harmless):** the first MM run died on a self-inflicted stray-`)` typo right
after the identity section printed (exit 2, `Syntax error: ")"`); the tally/census was re-run cleanly at
01:41:50Z. No file was written or touched by the aborted run — the read-only rule held.

## 2. Review state — strict tally static at 23 AP / 14 CR; census busy, none strict-C1

No new C1 verdict since LZ: net holds **23 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED (counted 7× identically at
01:41:50Z). Tail (full date): criteria-exact-ad CR 23:46:41 · tail-lines-ai CR 00:27:39 · header-check-an AP
00:53:39 · evidence-exit-lines-ao CR 01:15:41 (the rewrite flip) · **evidence-facts-ap AP 01:20:52 (newest)**.
Open CRs remain three, all report-surface: criteria-exact-ad, tail-lines-ai, evidence-exit-lines-ao; `INDEX:11`
still the stale pointer. Census 01:38:50→cutoff: two reviews landed (`c12-criteria-byte-len-ar`,
`p6-c1-exec-draft-lines-ar` — the AR wave spreading; the latter is a P6-surface review, not strict P5-C1), none
P5-C1-scoped. CI evidence gap (criterion 13) open, under X-family review (`ci-evidence-plan-check-x`,
`harness-verify-check-x`).

## 3. Verdict

**All requested facts verify exactly for the twenty-ninth consecutive pass — original 3,003 B / 51 terminated
lines, final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both
porcelain-clean, mtimes frozen: 29-for-29, zero drift across ~6.1 hours spanning midnight into Friday.** C1 stays
the most-approved criterion at **23/14**; open items unchanged: three report-surface CRs, `INDEX:11`, and the CI
evidence gap (criterion 13).

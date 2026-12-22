# P5-C1-EVIDENCE-FACTS-NT-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (32nd pass)

**Capture cutoff: 2026-12-18 02:24:02Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Thirty-second full
pass** (lineage through NN at 02:16:39Z; immediately preceding captures ND 01:58:30Z, MM 01:41:51Z, MG
01:33:22Z, LZ 01:23:47Z, LU 01:12:12Z, LD 00:47:21Z, KO 00:38:03Z, KC 00:26:08Z, JX 00:19:28Z, JN 00:06:46Z, JB
23:53:23Z, IT 23:42:31Z, IL 23:32:55Z, ID 23:26:24Z, HI 23:14:50Z, GO 23:02:40Z, FN 22:40:43Z, GB 22:51:09Z) —
byte-identical at every capture. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir) and none is being created by this task, so the `session.move` suggestion printed in the environment
block is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 02:24:01Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); sentinel-guarded typo lines (`sha256sum`-style/`git show-nonexistent`/`--porcelain-typo`) failed safely, real check `git status` → `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged across thirty-two passes | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to NN/ND/MM/MG/LZ/LU/KO/KC/JX/JN/JB/IT/IL/ID/HI/GO/FN/GB.

## 2. Review state — strict tally static at 24 AP / 14 CR; census window EMPTY (first quiet window this stream)

No new C1 verdict since ND: net holds **24 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED (counted 8× identically
at 02:24:01Z). Tail (full date): tail-lines-ai CR 00:27:39 · header-check-an AP 00:53:39 · evidence-exit-lines-ao
CR 01:15:41 (the rewrite flip) · evidence-facts-ap AP 01:20:52 · **evidence-facts-ar AP 01:54:10 (newest)**. Open
CRs remain three, all report-surface: criteria-exact-ad (23:46:41), tail-lines-ai (00:27:39),
evidence-exit-lines-ao (01:15:41 — its fix was filed at 02:05:14 as
`plans/work-p5-c1-evidence-exit-lines-ao-fix-s26.md`); `INDEX:11` still the stale pointer. Census
02:22:34→cutoff: **zero** new `review-*` files — the first empty window in the stream, matching the environment's
own reminder that reviews are written by other workers. Note elsewhere: the AV wave reached C3 during this hour
(`review-work-p5-c3-evidence-command-lines-av-s26.md` CR 02:20:56, per the NS capture) — C1 unaffected. CI
evidence gap (criterion 13) open, under X-family review.

## 3. Verdict

**All requested facts verify exactly for the thirty-second consecutive pass — original 3,003 B / 51 terminated
lines, final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both
porcelain-clean, mtimes frozen: 32-for-32, zero drift across ~7 hours spanning midnight into Friday.** C1 holds
its lead at **24/14**, strongest of any criterion; open items unchanged: three report-surface CRs (one already
fixed), `INDEX:11`, and the CI evidence gap (criterion 13).

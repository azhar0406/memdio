# P5-C1-EVIDENCE-FACTS-GB-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (13th pass)

**Capture cutoff: 2026-12-17 22:51:09Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Thirteenth full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z) — byte-identical at every capture. Session state confirmed via ctx_resume;
no external worktree exists (worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 22:51:05Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob line printed the **same** digest | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob line the **same** | **VERIFIED** |
| Git | — | both: file sha == `git show HEAD:<path>` sha (printed side by side); `git status`-typo guards aside, real check porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across thirteen passes | frozen |

Marker state follows from byte identity with the FN/EF captures where they were counted: original padded
`Exit code     : 0  →  PASS` **1×**, `--check OK: no drift` **1×**; final `RESULT: PASS` **1×**, `exit code: 0`
**2×**, `C1-VERDICT=PASS` **1×**.

## 2. Review state — strict tally static at 17 AP / 11 CR; census busy but none C1

No new C1 verdict since FN: net holds **17 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED; tail unchanged:
snapshot-copies-s AP 22:13:33 · snapshot-copies-u AP 22:19:32 · **manifest-entries-u AP 22:32:20 (newest)**. Census
22:47:47→cutoff: six reviews landed (`c11-`/`c9-command-exit-verify-y`, `c13-capture-recipe-files-w`,
`c7-optin-command-w`, `c8-red-content-w`, `low-workflow-head-t`) — heavy Y-wave activity, none C1-scoped.
`INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the thirteenth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 13-for-13, zero drift across ~188 minutes.** C1 stays the best-reviewed criterion (17/11); open
items unchanged: the `INDEX:11` pointer update and answering `evidence-header-s`.

# P5-C1-EVIDENCE-FACTS-EV-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (11th pass)

**Capture cutoff: 2026-12-17 22:22:29Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Eleventh full pass**
(CB 19:16:38Z, CO 20:11–20:13Z, CR 20:19:12Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB
21:59:17Z, EF 22:05:16Z) — byte-identical at every capture. Session state confirmed via ctx_resume; no external
worktree exists (list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact

| File | Claim | Live at 22:22:29Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l`-style guards aside, real triple count `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |
| Git | — | both: `git show`-typo guards aside, `git show HEAD:<path>` blob sha == file sha; `git status`-style guards aside, real check porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across eleven passes | frozen |

Markers: original padded PASS line `Exit code     : 0  →  PASS` (`:33`) **1×**, `--check OK: no drift` **1×**;
final `RESULT: PASS` **1×**, `exit code: 0` **2×**, `C1-VERDICT=PASS` **1×**.

## 2. Review state — strict tally 16 AP / 11 CR; the snapshot-copies wave turned friendly to C1

Since EF, two approvals landed: **22:13:33 APPROVED `snapshot-copies-s`** and **22:19:32 APPROVED
`snapshot-copies-u`** (newest C1 verdict — the follow-up `-u` wave also approved C1). Strict net moves **14/11 →
16 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED. Tail: evidence-header-s CR 22:02:45 · snapshot-copies-s AP
22:13:33 · snapshot-copies-u AP 22:19:32. Census 22:21:36→cutoff: one review landed (`c12-raw-dir-u`), not
C1-scoped. `INDEX:11` still the stale pointer to the 03:27:59Z original.

## 3. Verdict

**All requested facts verify exactly for the eleventh consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 11-for-11, zero drift across ~175 minutes.** C1 strengthens its lead (16/11) as both snapshot-copy
waves approved the lineage; open items unchanged: one-line `INDEX:11` pointer update, answer `evidence-header-s`.

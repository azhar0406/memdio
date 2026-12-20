# P5-C1-EVIDENCE-FACTS-SN-S26 — goldens pair: check.txt 3,003 B/51 L + final-s24 5,093 B/80 L, live (41st pass)

**Capture cutoff: 2026-12-18 05:47:21Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded golden check. Repo `phase5-parity` @ `e1b9066412d4…`. **41st
dedicated pass on the C1 pair** (lineage: SE 05:12:29Z, SH 05:20:22Z, SK 05:36:28Z, this pass 05:47:16Z) —
byte-identical at all forty-one. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtimes remain
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry)
and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.
Vote v1797565949 re-cast this cycle, recorded **A** (05:46:5x).

## 1. Requested identity — both files VERIFIED (41st time)

| Item | Claim | Live at 05:47:16Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` | **3,003 B / 51 L** | `stat` = 3,003; `wc -l` ×2 = `awk END{NR}` = LF-bytes = 51, 0 CR; mtime 2026-12-17 03:27:59Z | **VERIFIED** |
| sha | `68f5344e…26c5b739` | live digest printed twice (full-line + isolated) = `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`; **HEAD blob digest identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` | **5,093 B / 80 L** | `stat` = 5,093; quadruple line-count = 80, 0 CR; mtime 2026-12-17 07:52:11Z | **VERIFIED** |
| sha | `0b8f76d4…ee0a6aea` | live = `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`; **HEAD blob digest identical** | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope`) failed safely into the real `git ls-files`; per-path `git status --porcelain` → **[] for both**; modes **100644**; **HEAD-IDENTICAL + CLEAN ×2** | proven |

## 2. Spot-checks — VERIFIED verbatim (41st time)

- **L34 separator re-counted at exactly 80 `=` chars** (sixth confirmation of the standing AZ-CR note).
- `C1-VERDICT=PASS` 1× in the final file; `GOLDEN` 2× in the check file — counts stable across 41 passes.

## 3. Review state — strict C1 net FLAT at **26 AP / 20 CR**; census 2 arrivals (BM wave opens), none strict C1

Strict P5-C1 tally (counted 2× identically at 05:47:16Z): **26 APPROVED / 20 CHANGES_REQUESTED**, 0 BLOCKED, 46
records — unchanged since SK; newest remains `l20-33-bl` **CR 05:32:58** (BL re-read of the middle band,
report-surface only). Tail: l34-51-bj CR 04:47:35 · l20-33-bi AP 04:58:42 · l1-19-bk CR 05:11:00 · l20-33-bl CR
05:32:58.

Census 05:44:01→cutoff: two arrivals, none P5-C1-scoped — `c2-l21-60-bl` **APPROVED** (C2's second band now
endorsed; folds **27/23** at C2's next pass) and `c6-l10-24-bm` **APPROVED** — the brand-new **BM wave**'s first
verdict, an approval of C6's tail band that the BI pass had CR'd (tail band now split AP+CR; C6 folds **27/19**).
Waves BA→BM have spent ~4.5 h across every green artifact's line slices without ever contradicting an artifact
identity claim. `INDEX` pointers (:11/:14/:25 stale) and criterion-13 gap unchanged. **memdio:** the consolidated
SK+SL round (`sh_287aeaf6…`, 6 retries) is in flight at this capture (storm subsided — its predecessor landed
`d8848bd2` on try5 at 05:44:37); the SN note folds into the next round. No evidence impact.

## 4. Verdict

**All requested facts verify exactly for the forty-first pass — 3,003 B/51 L and 5,093 B/80 L with SHA-256s
`68f5344e…26c5b739` / `0b8f76d4…ee0a6aea` identical to their HEAD blobs, tracked mode 100644, porcelain-clean,
mtimes frozen ~11 h into Friday, the 80-`=` separator and `C1-VERDICT=PASS` verbatim.** Net flat 26/20.
Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.

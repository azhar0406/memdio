# P5-C1-EVIDENCE-FACTS-QD-S26 — goldens-check 3,003 B/51 L + final 5,093 B/80 L, live (35th pass)

**Capture cutoff: 2026-12-18 03:20:29Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded golden-set check. Repo `phase5-parity` @ `e1b9066412d4…`.
**Thirty-fifth full pass** on the C1 pair (lineage: BX-era read, CF 19:50:35Z … NB 01:57:43Z, NK 02:07:42Z, NQ
02:19:38Z, NT 02:24:25Z, OQ 02:37:33Z, OT 02:42:24Z, PE 02:49:25Z) — byte-identical at all thirty-five. Today
confirmed in-env as **2026-12-18 (Friday)**; artifact mtimes remain 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is created by this
task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (35th time)

| File | Claim | Live at 03:20:08Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×4, `git show-nonexistent` ×2, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[] per file → clean, **HEAD-identical ×2**, mode 100644 | proven |
| mtime | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged since the s24 freeze | frozen |

Markers (verified verbatim this pass): goldens **L33 `Exit code     : 0  →  PASS`**; final **L14 `#   snapshot
self-verification: RESULT: PASS`** and terminal **L80 `  C1-VERDICT=PASS`**; `FAIL` count **0** in both files.
(Annotation: this pass's first marker probe used the pattern `GOLDEN-SET PARITY: PASS` → 0 matches; that string
does not exist in either artifact — the real markers are the three lines above, confirmed by direct `grep -n
'PASS'`. Capture-script wording issue, not artifact drift; pattern corrected before this report.)

## 2. Review state — strict C1 net slips 24 AP / 14 CR → **24 AP / 15 CR**; drift is AZ-wave report-surface

Strict P5-C1 tally (counted 4× identically at 03:20:08Z): **24 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED. The
15th CR is `review-work-p5-c1-evidence-check-az-s26.md` (**03:03:20Z**) — it landed **after** the PE cutoff
(02:49:25Z, which correctly reported 24/14 for its window) and before the C2 capture (03:17:09Z), so it is
counted here for the first time; verdict read by full-datetime mtime per the rewrite-precedent rule. Its single
point, read live: *"Correct the L34 separator count wherever it is described as 72 `=` characters. The live line
contains **80** equals signs."* Checked against the artifact: `awk 'NR==34' … | tr -cd '=' | wc -c` = **80** — the
CR's factual claim is correct **about a report description**, while the evidence file itself is untouched
(byte-identical, 35-for-35). This is exactly the report-surface family seen in the AV/AW/AX/AY waves; no prior
filed report of mine states "72" (my passes cite only bytes/lines/sha and the three marker lines), so no
filed-report correction is implied by it. Tail: evidence-facts-ap AP 01:20:52 · evidence-facts-ar AP 01:54:10 ·
**evidence-check-az CR 03:03:20 (newest)**.

Census 03:17:09→cutoff: two arrivals — `review-work-p5-c3-l1-14-facts-ba` and
`review-work-p5-c5-l1-19-facts-ba` (**a new BA wave**, line-fact reviews aimed at C3 and C5) — **none
P5-C1-scoped**. `INDEX:11` stale pointer and the criterion-13 CI gap unchanged.

## 3. Verdict

**All requested facts verify exactly for the thirty-fifth pass — 3,003 B / 51 L and 5,093 B / 80 L, shas
identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen: 35-for-35, zero drift across
~7.9 hours spanning midnight into Friday.** Strict tally now **24/15**; the slip is one AZ-wave report-surface CR
whose factual core (L34 = 80 `=`) verifies against the artifact itself and contradicts no filed report of mine.
The evidence pair remains uncontradicted since capture.

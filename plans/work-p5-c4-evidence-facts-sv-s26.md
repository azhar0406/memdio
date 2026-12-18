# P5-C4-EVIDENCE-FACTS-SV-S26 — codec matrix pair: USE_RUST0 2,818 B / USE_RUST1 2,817 B, both 34 L, live (42nd pass)

**Capture cutoff: 2026-12-18 06:09:37Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded codec matrix. Repo `phase5-parity` @ `e1b9066412d4…`. **42nd
dedicated pass on the C4 pair** (41 prior; most recent: RR 40th, SH 41st 05:25:05Z) — byte-identical at all
forty-two. Today confirmed in-env as **2026-12-18 (Friday)** (env banner + live `date -u`); artifact mtimes
remain 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists and none is created by
this task, so the `session.move` suggestion is a **no-op**. Vote v1797565949 re-cast, **recorded A** (06:09:34).

## 1. Requested identity — both legs VERIFIED (42nd time)

| Item | Claim | Live at 06:09:34Z | Verdict |
|---|---|---|---|
| `…USE_RUST0.txt` | **2,818 B** | `stat` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, 0 CR; mtime 2026-12-17 04:35:42Z | **VERIFIED** |
| its sha | `8787971e…42b748b` | live digest, **HEAD blob digest identical**; mode **100644** | **VERIFIED** |
| `…USE_RUST1.txt` | **2,817 B** | `stat` = 2,817; triple line-count = **34**, 0 CR; mtime 2026-12-17 04:35:51Z | **VERIFIED** |
| its sha | `8d94c63b…485f246` | live digest, **HEAD blob digest identical**; mode **100644** | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope`) failed safely (stderr line only, printed to terminal not file); per-path porcelain → **[] for both legs**; **HEAD-IDENTICAL + CLEAN ×2** | proven |

## 2. The pair delta — 5th live re-probe, VERIFIED as L21 timing text

Full `diff` re-captured to a scratch file: **8 changed lines across 3 hunks**, `delta = 2,818 − 2,817 = +1`.
The changed content: the header block (USE_RUST flag swap + per-leg wall-clock/UTC lines — **byte-neutral**, same
width) and `21c21`: **`12 passed in 14.66s`** (19 chars, RUST0) vs **`12 passed in 9.34s`** (18 chars, RUST1) —
both extracted verbatim from the diff. **The 1-byte delta is entirely the L21 timing string**, flag flip and
clock lines excluded — fifth consecutive live reproduction of this finding.

## 3. Review state — strict C4 net 23 AP / 17 CR → **23 AP / 19 CR** (two fresh slice CRs); census 3 arrivals, none strict C4

Strict P5-C4 tally (counted 2× identically at 06:09:34Z): **23 APPROVED / 19 CHANGES_REQUESTED**, 0 BLOCKED, 42
records. Since SH: `l1-10-bl` **CR 05:41:30** and `l15-24-bm` **CR 05:52:18** — both report-surface slices whose
subject reports quote the pair's digests unchanged; no CR has ever disputed 2,818/2,817/34/34 or the digests.
Tail: l1-10-bh CR 04:33:46 · l15-24-bi AP 04:45:48 (middle-band endorsement holds) · l1-10-bl CR · **l15-24-bm CR
(newest)**.

Census 06:06:43→cutoff: three arrivals, none P5-C4-scoped — `c8-status-verify-ax` **APPROVED (re-endorsement
rewrite**, first seen AP in the 05:12 window; same verdict, one record), `c16-evidence-recheck-bc` **CR** (C16
register scrutiny continues alongside human gate D-001) and `c14-l1-10-bn` **APPROVED**. **memdio:** the SS+SU
fold round (`sh_287c32bd…`) is in flight at this capture (its first try still awaiting lock as of the tail read);
the SV note queues into the next round — the auxiliary store's lock storm (10+ full rounds eaten since 05:23)
reflects heavy concurrent writers, not any problem with our evidence. `INDEX` pointers and criterion-13 gap
unchanged.

## 4. Verdict

**All requested facts verify exactly for the forty-second pass — 2,818 B and 2,817 B, 34 fully-terminated LF
lines each, SHA-256s `8787971e…42b748b` / `8d94c63b…485f246` identical to their HEAD blobs, modes 100644, both
legs porcelain-clean, mtimes frozen 9 s apart, and the 1-byte delta proven once more (5th time) to be the L21
timing string alone.** Net 23/19. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate
(red-leg converging; status-verify now re-approved).

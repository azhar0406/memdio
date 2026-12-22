# P5-C4-EVIDENCE-FACTS-TF-S26 — codec matrix pair: USE_RUST0 2,818 B / USE_RUST1 2,817 B, both 34 L, live (43rd pass)

**Capture cutoff: 2026-12-18 06:25:31Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded codec matrix. Repo `phase5-parity` @ `e1b9066412d4…`. **43rd
dedicated pass on the C4 pair** (42 prior; most recent: SV 06:09:37Z) — byte-identical at all forty-three. Today
confirmed in-env as **2026-12-18 (Friday)** (env banner + live `date -u`); artifact mtimes remain 2026-12-17.
Session state confirmed via ctx_resume; no external worktree exists and none is created by this task, so the
`session.move` suggestion is a **no-op**. Vote v1797565949 re-cast, **recorded A** (06:25:28).

## 1. Requested identity — both legs VERIFIED (43rd time)

| Item | Claim | Live at 06:25:28Z | Verdict |
|---|---|---|---|
| `…USE_RUST0.txt` | **2,818 B** | `stat` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, 0 CR; mtime 2026-12-17 04:35:42Z | **VERIFIED** |
| its sha | `8787971e…42b748b` | live digest, **HEAD blob digest identical**; mode **100644**, git blob OID `46270b042a10f257a6221623ad6e6a1615c42d98` newly on record | **VERIFIED** |
| `…USE_RUST1.txt` | **2,817 B** | `stat` = 2,817; triple line-count = **34**, 0 CR; mtime 2026-12-17 04:35:51Z | **VERIFIED** |
| its sha | `8d94c63b…485f246` | live digest, **HEAD blob digest identical**; mode **100644**, git blob OID `0b56d602425c1a3d287835d11d46760c93f09717` newly on record | **VERIFIED** |
| Git | — | sentinel guards (`git ls-nope`, `git status-bogus`) failed safely (stderr lines only); per-path porcelain → **[] for both legs**; **HEAD-IDENTICAL + CLEAN ×2** | proven |

## 2. The pair delta — 6th live re-probe, VERIFIED as L21 timing text

Full `diff` re-captured to a scratch file under the approved temp dir: **8 changed lines across 3 hunks**,
`delta = 2,818 − 2,817 = +1`. The changed content: the header block (USE_RUST flag swap + per-leg wall-clock/UTC
lines — **byte-neutral**, same width) and `21c21`: **`12 passed in 14.66s`** (19 chars, RUST0) vs **`12 passed in
9.34s`** (18 chars, RUST1) — both extracted verbatim from the diff. **The 1-byte delta is entirely the L21 timing
string**, flag flip and clock lines excluded — sixth consecutive live reproduction of this finding.

## 3. Review state — strict C4 net 23 AP / 19 CR → **23 AP / 20 CR / 0 BLOCKED** (the bo CR landed as foreshadowed); census 1 arrival, not strict C4

Strict P5-C4 tally (counted 2× identically at 06:25:28Z): **23 APPROVED / 20 CHANGES_REQUESTED**, 0 BLOCKED, 43
records. The sole change since SV is `l15-24-bo` **CR (06:22:38)** — the BO wave's middle-band slice, report
wording only, whose arrival the TD report had already predicted at 23/20; it quotes `8787971e…42b748b` /
`8d94c63b…485f246` / 34/34/2,818/2,817 unchanged. No CR in the BA→BO lineage has ever disputed the pair's bytes.
Tail: l15-24-bi **AP 04:45:48** (middle-band endorsement holds) · l1-10-bl CR 05:41:30 · l15-24-bm CR 05:52:18 ·
**l15-24-bo CR 06:22:38 (newest)**.

Census 06:23:25→cutoff: one arrival, not P5-C4-scoped — `low-criteria-6-bc` **APPROVED**, which grows the
low-criteria gap-docs family to **33 records / 23 AP / 10 CR** and endorses the C6 gap documentation (C6's own
artifact needs no gap doc; this covers the family record). **memdio:** the SV/SW/SY/TC folded round
(`sh_287cfd4f…`) is in flight at capture (try1 lock-eaten at the 06:25:29 read; three full rounds lost to the
storm since 05:59, stored predecessors `d8848bd2`/`46d0ead9`); the TF note joins its fold-forward. `INDEX`
pointers (:11/:14/:25 stale) and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the forty-third pass — 2,818 B and 2,817 B, 34 fully-terminated LF lines
each, SHA-256s `8787971e…42b748b` / `8d94c63b…485f246` identical to their HEAD blobs, modes 100644 (blob OIDs
now on record), both legs porcelain-clean, mtimes frozen 9 s apart, and the 1-byte delta proven once more (6th
time) to be the L21 timing string alone.** Net 23/20. Substantive open items unchanged: criterion 13, C16 human
gate, C8 gate (red-leg converging, gate open pending green re-run).

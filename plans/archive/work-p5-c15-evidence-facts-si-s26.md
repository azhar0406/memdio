# P5-C15-EVIDENCE-FACTS-SI-S26 — c15-parity-doc-set-equality.txt 2,342 B / 41 L / sha 5d62a968…, live (3rd dedicated pass)

**Capture cutoff: 2026-12-18 05:30:18Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded set-equality checker. Repo `phase5-parity` @ `e1b9066412d4…`.
**Third dedicated evidence-facts pass on the C15 artifact** (lineage: RK 04:07:27Z, SA 04:54:56Z, this pass
05:30:01Z) — byte-identical at all three. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime
remains 2026-12-16. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one
entry) and none is created by this task, so the `session.move` suggestion reprinted in the environment block is
a no-op. Vote v1797565949 stands **recorded: A** (developer offset set — the only internally consistent one
against the frozen 5,516 B C3 artifact; re-cast recorded again this cycle).

## 1. Requested identity — all claims VERIFIED (third consecutive time)

| Item | Claim | Live at 05:30:01Z | Verdict |
|---|---|---|---|
| `c15-parity-doc-set-equality.txt` bytes | **2,342 B** | `stat -c %s` = 2,342 | **VERIFIED** |
| lines | **41 L** | `wc -l` ×2 = `awk END{NR}` = LF-bytes = **41**, fully terminated (0 CR; all five counts agreed) | **VERIFIED** |
| sha | `5d62a968…` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` — full tail `…59d0f3df`, printed twice independently; HEAD blob digest **identical** | **VERIFIED** |
| md5 (recorded since s24 era) | `62e03dbd` | `62e03dbd7eb4a2488f489b300f186d7e` | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope`) failed safely into the real `git ls-files`; **four** redundant porcelain reads all → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c9/c10), frozen ~10h45m | frozen |

## 2. Gates / content — VERIFIED verbatim (3rd time)

Exact-string counts: `SET EQUALITY: PASS` **2×** (source-print + captured output — the documented pair, not a
discrepancy), `missing (actual - listed): []` 1×, `extra (listed_parity - actual): []` 1×, `Exit code 1: 0` 1×,
`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` 1× — both gates green in the documented
format, provenance block unchanged (UTC stamp 18:45:12Z, 8 s pre-mtime).

## 3. Review state — strict C15 net FLAT at **17 AP / 17 CR** (even net held); census 0 arrivals — first quiet window in ~40 min

Strict P5-C15 tally (counted 2× identically at 05:30:15Z): **17 APPROVED / 17 CHANGES_REQUESTED**, 0 BLOCKED, 34
records. One notable **re-endorsement rewrite**: `l1-10-bh` — first AP at 04:36:34 (the endorsement that evened
the net at SA's pass), **rewritten 05:00:30 with the same APPROVED verdict** (one record, current marker; the
wave re-reading and re-confirming its own approvals). Tail: full-facts-az CR 03:14:49 · l25-41-bb CR 03:30:07 ·
l1-14-facts-ba AP 03:31:24 · **l1-10-bh AP (mtime 05:00:30, newest)**.

Census 05:28:36→cutoff: **zero** new `review-*` files — the BA→BL line-cite wave has paused (last arrivals were
the C10-pass census: c9-l1-8-bl CR, c8-red-l1-20-bk CR, low-criteria-14-bb AP, all covered in the C10 report).
`INDEX:11/:14/:25` pointers and criterion-13 gap unchanged. **memdio:** the s26 lock-storm is at its heaviest of
the day — the SF-C7 note was lock-eaten on **all 8** tries (chain ended 05:30:09), the SH-C1 chain is still in
its retry loop as of this capture (try1+ eaten), so the consolidated fold-forward rides on the next quiet
window; the C10 search probe itself also locked (05:29:41). No evidence impact — memory is auxiliary.

## 4. Verdict

**All requested facts verify exactly for the third consecutive pass — 2,342 B, 41 fully-terminated LF lines,
SHA-256 `5d62a968…59d0f3df` and MD5 `62e03dbd…186d7e` both identical to the recorded digests and to the HEAD
blob, tracked mode 100644, porcelain-clean on quadruple read, mtime frozen at 2026-12-16 18:45:20Z — with both
green gate attestations verbatim.** Net holds even at 17/17. Substantive open items unchanged: criterion 13, C16
human gate, C8 gate.

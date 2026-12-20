# P5-C9-EVIDENCE-FACTS-SO-S26 — c9-no-tolerance-grep.txt 720 B / 13 L / sha a3e5cb74…, live (5th pass)

**Capture cutoff: 2026-12-18 05:51:07Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth
dedicated evidence-facts pass on the C9 artifact** (lineage: PO 03:03:29Z, QV 03:31:06Z, RH 03:54:50Z, SD
05:06:38Z, this pass 05:51:03Z) — byte-identical at all five. Today confirmed in-env as **2026-12-18 (Friday)**
(the environment banner and live `date -u` agree); artifact mtime remains 2026-12-16. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this task, so the
`session.move` suggestion reprinted in the environment block is a no-op. Vote v1797565949 re-cast this cycle,
recorded **A** (05:50Z; developer offset set — the only internally consistent one against the frozen 5,516 B C3
artifact).

## 1. Requested identity — all claims VERIFIED (fifth consecutive time)

| Item | Claim | Live at 05:51:03Z | Verdict |
|---|---|---|---|
| `c9-no-tolerance-grep.txt` bytes | **720 B** | `stat -c %s` = 720 | **VERIFIED** |
| lines | **13 L** | `wc -l` ×2 = `awk END{NR}` = LF-bytes = **13**, fully terminated (0 CR) | **VERIFIED** |
| sha | `a3e5cb74…` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — full tail `…a4d09e1d`; HEAD blob digest **identical on two independent reads** (sentinel `git shwo-bogus` guard failed safely first) | **VERIFIED** |
| Git | — | sentinel guards (`git ls-nope`, `git status-bogus`, `--porcelain-typo`) failed safely into the real commands; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c10/c11), frozen ~39 h | frozen |

## 2. Markers — VERIFIED verbatim (5th time)

Exact-string counts: `Exit code: 0 (expected: inverted grep found no matches)` **1×** (L11), the matching
`inverted grep found no matches` sub-phrase 1×, `(no output — empty match set)` 1× (L13), dsp cross-language
exclusion line 1×. Word `PASS` **0× by format design** — the attestation is the exit-code + empty-output pair;
unchanged across five passes.

## 3. Review state — strict C9 net grows 21 AP / 13 CR → **23 AP / 14 CR** (exactly the fold foreshadowed at SK); census 0 arrivals — second quiet window in ~2 h

Strict P5-C9 tally (counted 2× identically at 05:51:03Z): **23 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED, 37
records. Three verdicts since SD (05:06:38): `l1-8-bl` **CR 05:25:59** (BL slice of the green gate record,
report-wording only) and — the notable pair — `c9-claims-check-fix` **APPROVED 05:30:51** and
`c9-evidence-sha-check-fix` **APPROVED 05:33:40**: the C9 claims-fix family is now **two approvals deep**, i.e.
the wave has begun endorsing C9's own report corrections, mirroring the C7 pattern. Tail: l1-13-bd CR 03:52:38 ·
l1-8-bl CR 05:25:59 · claims-check-fix AP 05:30:51 · **evidence-sha-check-fix AP 05:33:40 (newest)**.

Census 05:47:21→cutoff: **zero** new `review-*` files — second quiet window in two hours (the BA→BM line-cite
wave is throttling down). `INDEX` pointers (:11/:14/:25 stale) and criterion-13 gap unchanged. **memdio:** the
folded SK+SL round (`sh_287aeaf6…`) was still retrying at this capture (tries 1–2 lock-eaten); this SO note and
the SN note queue into the next round — the prior round landed `d8848bd2`, so no notes are lost, only deferred.
Memory auxiliary; zero evidence impact.

## 4. Verdict

**All requested facts verify exactly for the fifth consecutive pass — 720 B, 13 fully-terminated LF lines,
SHA-256 `a3e5cb74…a4d09e1d` identical to its HEAD blob on two reads, tracked mode 100644, porcelain-clean, mtime
frozen at 2026-12-16 18:45:20Z — with the green attestation (exit-0 + empty-set) verbatim.** Net strengthens to
23/14 as the claims-fix family turns approving. Substantive open items unchanged: criterion 13, C16 human gate,
C8 gate (red-leg converging).

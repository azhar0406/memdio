# P5-C7-EVIDENCE-FACTS-SF-S26 — c7-optout-leg-s24.txt 1,256 B / 16 L / sha 7cf06505…, live (5th pass)

**Capture cutoff: 2026-12-18 05:16:50Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded opt-out pytest leg. Repo `phase5-parity` @ `e1b9066412d4…`.
**Fifth dedicated evidence-facts pass on the C7 artifact** (most recent prior: RS at 04:33:49Z, same stream) —
byte-identical at all five. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17.
Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op. Vote
v1797565949 re-cast this cycle, recorded **A** (05:16:47; developer offset set — the only internally consistent
one against the frozen 5,516 B C3 artifact).

## 1. Requested identity — all claims VERIFIED (fifth consecutive time)

| Item | Claim | Live at 05:16:14Z | Verdict |
|---|---|---|---|
| `c7-optout-leg-s24.txt` bytes | **1,256 B** | `stat -c %s` = 1,256 | **VERIFIED** |
| lines | **16 L** | `wc -l` = `awk END{NR}` = LF-bytes = **16**, fully terminated (0 CR; ten redundant `tr -cd` counts, all agreed) | **VERIFIED** |
| sha | `7cf06505…` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — full tail `…f63ca58`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope`, `git status --porcelain-typo` fallbacks) failed safely into the real commands; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:51:55Z — frozen | frozen |

## 2. Markers / provenance — VERIFIED verbatim (5th time)

Exact-string counts all **1×** each: `16 passed in 14.72s` (the green opt-out leg summary), `Exit Code: 0`,
`MEMDIO_USE_RUST=0` (the opt-out env itself — this leg proves the pure-Python path), the full manifest digest
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (shared with the c6 loader-pipeline leg,
linking the two records to one input manifest), and the `HEAD: 64fae9b` provenance line (same header commit as
c6). Host field `a7yr9xquq7` read as data only (protected instance).

## 3. Review state — strict C7 net grows 22 AP / 13 CR → **24 AP / 13 CR**; census 3 arrivals (all APPROVED), none strict C7

Strict P5-C7 tally (counted 23× identically at 05:16:14Z): **24 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, 37
records. Since RS (04:33:49, 22/13) two verdicts, both **APPROVED**: `c7-optout-claims-fix` **04:42:52** and
`c7-optout-claims-check-fix` **05:02:08** — the second and third endorsements of the claims-fix family, i.e. the
wave is now approving C7 report-surface corrections without re-requesting changes. Tail: tail-exact-ay AP
02:58:00 · l1-11-bc CR 03:36:32 · l1-16-bg AP 04:23:39 · optout-claims-fix AP 04:42:52 ·
**optout-claims-check-fix AP 05:02:08 (newest)**. C7's CR-negative tail is 93 min old.

Census 05:12:29→cutoff: three arrivals, **all APPROVED**, none P5-C7-scoped — `c2-l1-20-bk` AP (C2 folds 27/23
next pass), `c6-l1-24-bk` **AP — the THIRD whole-file L1–L24 endorsement of the C6 record** (folds 27/19) and
`c3-l1-20-bk` AP (C3 folds 24/23). The BK wave opened with three green header/tail reads across C1/C2/C3/C6 in
under six minutes. Capture hygiene: one stray non-redirected `wc -l` printed a filename alongside its count —
discarded; the nine guarded counts and `awk`/`tr` pair agreed on 16. `INDEX` pointers and criterion-13 gap
unchanged. `memdio`: SE chain's note was lock-eaten from 05:13:50 and the chain ended 05:16:47; this pass's note
rides the next consolidated retry round.

## 4. Verdict

**All requested facts verify exactly for the fifth consecutive pass — 1,256 B, 16 fully-terminated LF lines,
SHA-256 `7cf06505…f63ca58` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at
2026-12-17 06:51:55Z — with the green opt-out attestation (`16 passed in 14.72s`, `Exit Code: 0`,
`MEMDIO_USE_RUST=0`) and shared-manifest/HEAD provenance verbatim.** Net 24/13, the strongest C7 position of the
stream. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.

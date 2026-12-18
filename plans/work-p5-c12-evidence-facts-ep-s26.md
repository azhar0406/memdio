# P5-C12-EVIDENCE-FACTS-EP-S26 — c12-rust-verification-loop.txt (6,875 B / 107 L / `743c2444`), live (5th pass)

**Capture cutoff: 2026-12-17 22:17:26Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loop. Repo `phase5-parity` @ `e1b9066412d4…`. Fifth documented
pass (DD 21:15:21Z, DG 21:33:15Z, CK-era re-checks, DU 21:53:20Z) — byte-identical throughout. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary directory), so the
session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 22:17:07Z | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = **6,875** | **VERIFIED** |
| **107 L** | guards aside, real triple count: `wc -l` = `awk END{NR}` = LF-line count = **107**, fully terminated | **VERIFIED** |
| sha `743c2444` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (verbatim; the HEAD-blob line printed the same digest) | **VERIFIED** |
| Git | `git show`-typo guard aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`/porcelain guards aside, real check porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:46:33Z** — unchanged | frozen |

## 2. Internal math re-derived live (5th time)

`test result: ok` lines: **7**; per-suite passed counts sum = **115** (awk over the seven lines); RESULTS block:
**7 × `exit 0`**. The INDEX "(115 tests)" figure and the all-green loop record remain exactly consistent.

## 3. Review state — tally 21 AP / 30 CR; snapshot-copies wave CRs C12

Since DU: header-lines-q AP 21:47:15 (already counted) and now **22:13:33 CHANGES_REQUESTED
`review-work-p5-c12-snapshot-copies-s`** — the snapshot-copies wave, which approved C4/C3 copies, landed a CR on
C12's copy-lineage review (documentary). Broad `.*c12` net **21 APPROVED / 30 CHANGES_REQUESTED**, 0 BLOCKED;
tail: raw-results-p AP 21:32:39 · header-lines-q AP 21:47:15 · snapshot-copies-s CR 22:13:33. Census 22:16:33→
cutoff: one review landed (`c9-snapshot-copies-t`), not C12-scoped.

## 4. Verdict

**All three requested facts verify exactly — 6,875 B, 107 fully-terminated lines, `743c2444…fe79` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen, and the loop internals (7 suites, 115 tests, 7 × exit 0)
reconcile on the fifth re-derivation.** The new C12 CR targets the snapshot-copy write-up, not the artifact data;
no data defect anywhere in the file.

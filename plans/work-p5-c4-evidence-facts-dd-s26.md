# P5-C4-EVIDENCE-FACTS-DD-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (3rd pass)

**Capture cutoff: 2026-12-17 21:09:33Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Third
pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z) — byte-identical. No worktree was created this session, so the
worktree-move reminder is a no-op.

## 1. Requested identity — all claims VERIFIED (3rd time)

| File | Claim | Live at 21:09:33Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l`-triple = 34, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = 34, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | **VERIFIED** |
| Git | — | both: `git show`-style guard aside, real check `git show HEAD:<path>` blob sha == file sha; `git status`-guard aside, real check `git status --porcelain` → porcelain=[] each → clean, **HEAD-identical ×2** | proven |
| mtime | — | 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state

RUST1: `12 passed in 9.34s` exactly **1×**; RUST0: `12 passed / 0 failed / 0 skipped / 0 errored` PASS line
**1×**, `Exit code: 0` **1×** — both legs green at capture. Broad `.*c4` net now **22 APPROVED / 40
CHANGES_REQUESTED**, 0 BLOCKED (was 20/38 at CO). Newest three in the net: 20:28:08 APPROVED `p6-c4-prep-check-c`
and 20:52:35 CR `p6-c4-d5-map-check-f` are **P6-scoped, not P5-C4 verdicts** (broad-net pollution documented at
every capture); the newest **P5-C4** verdict is **20:57:35 APPROVED `review-work-p5-c4-footer-j`**. Census
21:09:17→cutoff: quiet. `INDEX:14` (the sweep's only fully-correct row) and the honest `:50` local-only note
unchanged.

## 3. Verdict

**All requested facts verify exactly for the third pass — RUST0 2,818 B and RUST1 2,817 B, both 34
fully-terminated lines, shas `8787971e…` / `8d94c63b…` re-measured identical — both tracked, porcelain-clean,
HEAD-blob-identical, mtime-frozen at 04:35:42/51Z.** C4's evidence stays unimpeached; the CR churn is entirely at
the report layer (and increasingly in P6-adjacent files that merely contain "c4"), and the criterion's
substantive gap is unchanged: one distro, one Python, no CI (criterion 13).

# P5-C4-EVIDENCE-FACTS-CO-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (2nd pass)

**Capture cutoff: 2026-12-17 20:17:06Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Second
pass** (first: CF 19:50:35Z) — byte-identical.

## 1. Requested identity — all claims VERIFIED (2nd time)

| File | Claim | Live at 20:17:06Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l`-style triple: `wc -l` = `awk END{NR}` = LF-bytes = 34, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = 34, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | **VERIFIED** |
| Git | — | both: `git show`-is-not-plumbing guard noted; `git show HEAD:<path>` → `git show HEAD:<path>` blob sha == file sha, porcelain-empty → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtime | — | 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — re-confirmed, not drift.

## 2. Verdict records

RUST1: `12 passed in 9.34s` occurs exactly **1×**; RUST0: `:21` `12 passed in 14.66s`, `:23` `Exit code: 0`, `:25`
`Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored`. Both legs green at capture; structure identical to
the CF pass.

## 3. Review state — two new report-level CRs since CF

Broad `.*c4` net now **20 APPROVED / 38 CHANGES_REQUESTED**, 0 BLOCKED (was 20/36 at 19:50Z): **20:11:12 CR
`c4-hex-e`** and **20:14:48 CR `c4-evidence-lines-f`** — the fast-moving review-of-review wave (same lineage as
C1's `evidence-lines-f` APPROVED) keeps hitting C4's reports, not the artifacts. Newest artifact-side anchor is
still **19:31:40 APPROVED evidence-header-b** (with 19:03:53 APPROVED index-c4-row behind it). Census
20:16:44→cutoff: quiet. `INDEX:14` (the sweep's only fully-correct row) and the honest `:50` local-only note are
unchanged.

## 4. Verdict

**All requested facts verify exactly for the second pass — RUST0 2,818 B and RUST1 2,817 B, both 34
fully-terminated lines, shas `8787971e…` / `8d94c63b…` re-measured identical — both tracked, porcelain-clean,
HEAD-blob-identical, mtime-frozen at 04:35:42/51Z.** C4's evidence remains unimpeached; the churn is entirely in
its report chain (38 CRs, two within the last six minutes), and the criterion's substantive gap is unchanged: one
distro, one Python, no CI (criterion 13).

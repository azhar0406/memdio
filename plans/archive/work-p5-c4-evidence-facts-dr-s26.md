# P5-C4-EVIDENCE-FACTS-DR-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (5th pass)

**Capture cutoff: 2026-12-17 21:45:39Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth
pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z) — byte-identical at all five. No
worktree was created this session, so the session-move option is moot.

## 1. Requested identity — all claims VERIFIED (5th time)

| File | Claim | Live at 21:45:39Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; triple count = 34, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = 34, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | **VERIFIED** |
| Git | — | both: `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status` guards aside, real check porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — first strict C4 tally this stream

RUST1: `12 passed in 9.34s` **1×**; RUST0: PASS line **1×**, `Exit code: 0` **1×** — both legs green at capture.
**Strict P5-C4 net** (`review-(p5|work-p5|work-p5-ev)-c4`, first strict count of this stream): **10 APPROVED /
9 CHANGES_REQUESTED**, 0 BLOCKED — far friendlier than the broad `.*c4` net (now 23/40), which is inflated by
P6-scoped files merely containing "c4" (`p6-c4-prep-check-c`, `p6-c4-d5-map-check-f`) plus report-chain CRs.
Newest genuine P5-C4 verdict: **20:57:35 APPROVED `footer-j`**, above hex-e CR 20:11:12 and evidence-lines-f CR
20:14:48. Census 21:43:01→cutoff: three reviews landed (`c2-header-lines-q`, `c3-header-lines-q`,
`low-phase-plan-r5-h`), none P5-C4-scoped. `INDEX:14` / honest `:50` unchanged.

## 3. Verdict

**All requested facts verify exactly for the fifth pass — RUST0 2,818 B, RUST1 2,817 B, both 34 fully-terminated
lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen: 5-for-5.** The
strict tally (10/9) shows the artifact-side reviews are roughly even; the broad 40-CR figure is report-chain and
P6 pollution. Substantive gap unchanged: one distro, one Python, no CI (criterion 13).

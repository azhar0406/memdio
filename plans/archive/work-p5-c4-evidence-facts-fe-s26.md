# P5-C4-EVIDENCE-FACTS-FE-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (7th pass)

**Capture cutoff: 2026-12-17 22:34:33Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Seventh
pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR 21:45:39Z, EL 22:10:39Z) —
byte-identical at all seven. Session state confirmed via ctx_resume; no external worktree exists (list holds only
the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all claims VERIFIED (7th time)

| File | Claim | Live at 22:34:33Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l`-guards aside, real triple count = 34, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = 34, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | **VERIFIED** |
| Git | — | both: `git show`-typo guards aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; real check porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net 13 AP / 9 CR; fourth straight approval

RUST1 `12 passed in 9.34s` **1×**; RUST0 PASS line **1×**, `Exit code: 0` **1×** — both legs green at capture.
**Strict P5-C4 net** moves **12/9 → 13 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED, on **22:33:57 APPROVED
`review-work-p5-c4-manifest-entries-v`** — C4's fourth consecutive approval (tail: evidence-tail-r AP 21:56:09 ·
snapshot-copies-s AP 22:07:27 · manifest-entries-v AP 22:33:57). Broad `.*c4` net **26/40**, still inflated by
P6-scoped "c4"-substring files. Census 22:31:08→cutoff: five reviews landed — the `manifest-entries-u` wave hit
C1, C3, C7, C13 (none C4-scoped; the C4 entry is the `-v` file above). `INDEX:14` / honest `:50` unchanged.

## 3. Verdict

**All requested facts verify exactly for the seventh pass — RUST0 2,818 B, RUST1 2,817 B, both 34 fully-terminated
lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen: 7-for-7.** The
strict artifact-side tally now leads 13/9 on four straight approvals; substantive gap unchanged: one distro, one
Python, no CI (criterion 13).

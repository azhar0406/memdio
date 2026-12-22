# P5-C4-EVIDENCE-FACTS-DG-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (4th pass)

**Capture cutoff: 2026-12-17 21:27:26Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth
pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z) — byte-identical at all four. The worktree list
holds only the primary `/home/node/work/memdio` (checked live), so no session move applies.

## 1. Requested identity — all claims VERIFIED (4th time)

| File | Claim | Live at 21:27:25Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` triple: `wc -l` = `awk END{NR}` = LF-line count = 34, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = 34, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | **VERIFIED** |
| Git | — | both: `git status` guards aside, real check `git status --porcelain` real check → porcelain=[] each; `git show` guards aside, real check `git show HEAD:<path>` piped to sha256 → blob sha == file sha each → clean, **HEAD-identical ×2** | proven |
| mtime | — | 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state

RUST1: `12 passed in 9.34s` **1×**; RUST0: PASS line (`12 passed / 0 failed / 0 skipped / 0 errored`) **1×**,
`Exit code: 0` **1×** — both legs green at capture, structure unchanged. Broad `.*c4` net holds at **22 APPROVED /
40 CHANGES_REQUESTED**, 0 BLOCKED (static since DD). Net-tail note: the two entries newer than the last P5-C4
verdict — 20:28:08 APPROVED `p6-c4-prep-check-c`, 20:52:35 CR `p6-c4-d5-map-check-f` — are **P6-scoped files
merely containing "c4"**; the newest genuine P5-C4 verdict remains **20:57:35 APPROVED `footer-j`**. Census
21:24:22→cutoff: four reviews landed (`c2-bytes-fix`, `c13-expected-k`, `tests-encoder-n`,
`tests-benchmark-prov-n`), none P5-C4-scoped. `INDEX:14` / honest `:50` unchanged.

## 3. Verdict

**All requested facts verify exactly for the fourth pass — RUST0 2,818 B, RUST1 2,817 B, both 34 fully-terminated
lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen.** C4's evidence
stays unimpeached (4-for-4); its reports keep collecting CRs (40), the substantive gap is unchanged: one distro,
one Python, no CI (criterion 13).

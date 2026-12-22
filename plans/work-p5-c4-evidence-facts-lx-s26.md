# P5-C4-EVIDENCE-FACTS-LX-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (22nd pass)

**Capture cutoff: 2026-12-18 01:19:56Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Twenty-second
full pass** (lineage: BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR 21:45:39Z,
EL 22:10:39Z, FE 22:34:33Z, GD 22:54:54Z, HB 23:10:55Z, HX 23:24:23Z, II 23:30:59Z, IY 23:49:51Z, JH 23:56:36Z,
JV 00:15:11Z, KA 00:22:07Z, KI 00:32:10Z, KS 00:40:58Z, LG 00:50:32Z, LJ 00:55:39Z, LM 01:00:43Z, LQ 01:05:30Z) —
byte-identical at all twenty-two. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir), so the session-move reminder printed again in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (22nd time); one capture-script artifact, target untouched

| File | Claim | Live at 01:18:38Z / recheck 01:19:55Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both; real `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

**Capture-script artifact (documented, harmless):** the first LX run's guard line assigned `fs=` the raw
`sha256sum` output without the `| cut` stage, so its comparison line printed `CHECK … fs=<hash>  phase5-results/…`
even though the displayed hash prefix matched the HEAD-blob digest and porcelain was empty. A clean recheck at
**01:19:55Z** printed `HEAD-IDENTICAL+CLEAN` for both files. No stray files were created by the guard lines (no
`dev/` entry); the evidence files are unmodified — the read-only rule held. Repo-level porcelain shows only the
known dirty tracked files (`memdio-issues.md`, `status.md`, `decisions.md`) plus untracked helper scripts of other
workers (`.memq-batch2.sh`, `.memq-pending.sh`) — none from this task.

Markers: RUST1 `12 passed in 9.34s` **1×**; RUST0 PASS line **1×**, `Exit code: 0` **1×** — both legs green.
The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net 20 AP / 11 CR: the AO approval lands

**Strict P5-C4 net moves 19/11 → 20 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED (counted identically at 01:18:38
and 01:19:55), on **2026-12-18 01:09:32 APPROVED `review-work-p5-c4-evidence-tail-exact-ao`** — the AO
evidence-exactness family approves C4 (7th C4 approval since 23:01:59). Tail (full date): tail-lines-ai AP
00:31:50 · header-compliance-fix AP 00:32:23 · header-lines-fix CR 00:35:24 · header-check-an AP 00:59:05 ·
**evidence-tail-exact-ao AP 01:09:32 (newest)**. Open C4 CRs remain two, both report-surface: footer-identity-w
(22:41:26) and header-lines-fix (00:35:24). Broad `.*c4` net **32/42** at last count (LQ), still P6-inflated.
Census 01:15:01→cutoff: four reviews landed (`c1-evidence-exit-lines-ao`, `c10-evidence-check-ao`,
`c2-evidence-facts-ap` — the AP wave now writing its own evidence-facts reviews — `p6-exec-plan-headings-ap`),
none P5-C4-scoped. `INDEX:14` / honest `:50` unchanged; CI gap (criterion 13) name-checked by the
c13-ci-run-json-absent-am review.

## 3. Verdict

**All requested facts verify exactly for the twenty-second pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
22-for-22, zero drift across ~5.5 hours spanning midnight into Friday.** Strict tally leads **20/11** — C4 stays
the only criterion the AE, AI, AN and AO waves all approve. Substantive gap unchanged: no CI run, one distro, one
Python (criterion 13).

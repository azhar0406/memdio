# P5-C4-EVIDENCE-FACTS-KS-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (17th pass)

**Capture cutoff: 2026-12-18 00:40:58Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Seventeenth
pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR 21:45:39Z, EL 22:10:39Z, FE
22:34:33Z, GD 22:54:54Z, HB 23:10:55Z, HX 23:24:23Z, II 23:30:59Z, IY 23:49:51Z, JH 23:56:36Z, JV 00:15:11Z, KA
00:22:07Z, KI 00:32:10Z) — byte-identical at all seventeen, across the midnight boundary. Session state confirmed
via ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the session-move
reminder printed again in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (17th time)

| File | Claim | Live at 00:40:55Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = LF-bytes = **34**, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; double count = **34**, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side; one bad-delimiter guard printed empty and was re-run clean — no artifact touch); `git status`-typo guards aside, real `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF, still day-old timestamps after midnight | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net 18 AP / 11 CR: header reviews split on C4

RUST1 `12 passed in 9.34s` **1×**; RUST0 PASS line **1×**, `Exit code: 0` **1×** — both legs green at capture.
**Strict P5-C4 net moves 17/10 → 18 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED (counted 6× identically), on two
new verdicts since KI: **00:32:23 APPROVED `review-work-p5-c4-header-compliance-fix`** (5th straight approval)
then **00:35:24 CHANGES_REQUESTED `review-work-p5-c4-header-lines-fix`** — a successor header review still asking
report-surface changes (artifact data matches again, section 1). Tail: tail-lines-ai AP 00:31:50 ·
header-compliance-fix AP 00:32:23 · **header-lines-fix CR 00:35:24 (newest)**. Broad `.*c4` net **31/42**, still
P6-inflated. Census 00:38:03→cutoff: three reviews landed (`c12-`/`c16-tail-lines-am` — the AM wave opens —
`low-criteria-12-ad`), none P5-C4-scoped. `INDEX:14` / honest `:50` unchanged.

## 3. Verdict

**All requested facts verify exactly for the seventeenth pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
17-for-17, zero drift spanning midnight.** Strict tally leads 18/11; open CRs (footer-identity-w, header-lines-fix)
are report-surface. Substantive gap unchanged: one distro, one Python, no CI (criterion 13).

# P5-C4-EVIDENCE-FACTS-JV-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (14th pass)

**Capture cutoff: 2026-12-18 00:15:11Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourteenth
pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR 21:45:39Z, EL 22:10:39Z, FE
22:34:33Z, GD 22:54:54Z, HB 23:10:55Z, HX 23:24:23Z, II 23:30:59Z, IY 23:49:51Z, JH 23:56:36Z) — byte-identical at
all fourteen, now across the midnight boundary. Session state confirmed via ctx_resume; no external worktree exists
(worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all claims VERIFIED (14th time)

| File | Claim | Live at 00:15:11Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); `git status`-typo guards aside, real check `git status --porcelain` corrected to `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF, still day-old timestamps after midnight | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net 16 AP / 10 CR; the AE wave approves C4

RUST1 `12 passed in 9.34s` **1×**; RUST0 PASS line **1×**, `Exit code: 0` **1×** — both legs green at capture.
**Strict P5-C4 net moves 15/10 → 16 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED (counted 5× identically), on
**2026-12-18 00:03:58 APPROVED `review-work-p5-c4-criteria-exact-ae`** — the AE-wave criteria-exactness review
APPROVES C4 (unlike its C1/C2/C3 siblings, which the same wave CR'd on report surface; C4's report wording met the
bar). Tail: criteria-exact-aa AP 23:01:59 · manifest-diff-ad AP 23:49:53 · **criteria-exact-ae AP 00:03:58
(newest)** — three straight approvals. Broad `.*c4` net **29/41**, still P6-inflated. Census 00:12:25→cutoff: two
reviews landed (`c11-manifest-entries-ag`, `p6-c7-fix2-check-r`), none P5-C4-scoped. `INDEX:14` / honest `:50`
unchanged.

## 3. Verdict

**All requested facts verify exactly for the fourteenth pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
14-for-14, zero drift spanning midnight.** Strict tally now leads **16/10** on the AE approval — C4 is the only
criterion the AE wave approved outright. Substantive gap unchanged: one distro, one Python, no CI (criterion 13).

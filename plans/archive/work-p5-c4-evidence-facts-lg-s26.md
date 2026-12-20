# P5-C4-EVIDENCE-FACTS-LG-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (18th pass)

**Capture cutoff: 2026-12-18 00:50:32Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighteenth
full pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR 21:45:39Z, EL 22:10:39Z, FE
22:34:33Z, GD 22:54:54Z, HB 23:10:55Z, HX 23:24:23Z, II 23:30:59Z, IY 23:49:51Z, JH 23:56:36Z, JV 00:15:11Z, KA
00:22:07Z, KI 00:32:10Z, KS 00:40:58Z) — byte-identical at all eighteen. Today confirmed in-env as **2026-12-18
(Friday)**; evidence mtimes remain 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists
(worktree list holds only the primary dir), so the session-move reminder printed again in the environment block is
a no-op.

## 1. Requested identity — all claims VERIFIED (18th time)

| File | Claim | Live at 00:50:31Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` (×3 concordant) = LF-bytes = **34**, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); real `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net static at 18 AP / 11 CR; census busy, none C4

RUST1 `12 passed in 9.34s` **1×**; RUST0 PASS line **1×**, `Exit code: 0` **1×** — both legs green at capture.
**Strict P5-C4 net unchanged: 18 APPROVED / 11 CHANGES_REQUESTED** (counted 8× identically), 0 BLOCKED; tail
unchanged — criteria-exact-ae AP 00:03:58 · tail-lines-ai AP 00:31:50 · header-compliance-fix AP 00:32:23 ·
**header-lines-fix CR 00:35:24 (newest)** — the sole open C4 CR is report-surface. Broad `.*c4` net **31/42**,
still P6-inflated. Census 00:47:21→cutoff: three reviews landed (`c13-ci-run-json-absent-am` — re-confirming the
criterion-13 CI gap by name, `c15-tail-lines-am`, `c6-header-check-an` — an AN wave opening), none P5-C4-scoped.
`INDEX:14` / honest `:50` unchanged.

## 3. Verdict

**All requested facts verify exactly for the eighteenth pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
18-for-18, zero drift spanning midnight.** Strict tally leads 18/11. Substantive gap unchanged and now
name-checked by a review: no CI run JSON (criterion 13), one distro, one Python.

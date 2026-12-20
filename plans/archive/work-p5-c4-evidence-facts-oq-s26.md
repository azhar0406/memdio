# P5-C4-EVIDENCE-FACTS-OQ-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (31st pass)

**Capture cutoff: 2026-12-18 02:37:33Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b906412d4…`.
**Thirty-first full pass** (lineage: BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR
21:45:39Z, EL 22:10:39Z, FE 22:34:33Z, GD 22:54:54Z, HB 23:10:55Z, HX 23:24:23Z, II 23:30:59Z, IY 23:49:51Z, JH
23:56:36Z, JV 00:15:11Z, KA 00:22:07Z, KI 00:32:10Z, KS 00:40:58Z, LG 00:50:32Z, LJ 00:55:39Z, LM 01:00:43Z, LQ
01:05:30Z, LX 01:19:56Z, MB 01:27:00Z, MF 01:30:23Z, MH 01:36:04Z, MV 01:48:35Z, MY 01:52:04Z, NB 01:57:43Z, NK
02:07:42Z, NQ 02:19:38Z) — byte-identical at all thirty-one. Today confirmed in-env as **2026-12-18 (Friday)**;
evidence mtimes remain 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree
list holds only the primary dir), so the `session.move` reminder printed in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (31st time)

| File | Claim | Live at 02:37:32Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); sentinel-guarded typo lines (`sha256sum`-style / `git show-typo`) failed safely, real check `git status --porcelain <path>` → `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

Markers: RUST1 `12 passed in 9.34s` **1×**; RUST0 PASS line **1×**, `Exit code: 0` **1×** — both legs green.
The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net moves 21/11 → **21 AP / 13 CR**: the AV→AW wave now aims at C4

**Strict P5-C4 net: 21 APPROVED / 13 CHANGES_REQUESTED** (counted 7× identically at 02:37:32Z), 0 BLOCKED. Two
new CHANGES_REQUESTED arrivals since NQ, both **report-surface** (the same command/cross-check wording family that
hit C3 at 02:20:56 and the AV→AW wave now sweeping c5/c7/c10/c11):
`review-work-p5-c4-evidence-command-lines-av-s26.md` (mtime 02:33:13) and
`review-work-p5-c4-verify-fix-ah-s26.md` (mtime 02:37:27, a review of an earlier *fix* document — i.e. a
second-generation report-surface objection). Neither touches the evidence data: the pair re-verifies byte-exact
here for the 31st time. Tail (full date): evidence-tail-exact-ao AP 01:09:32 · evidence-facts-ar AP 01:51:02 ·
**evidence-command-lines-av CR 02:33:13 · verify-fix-ah CR 02:37:27 (newest)**. Open C4 CRs now four, all
report-surface: footer-identity-w (22:41:26), header-lines-fix (00:35:24), evidence-command-lines-av (02:33:13),
verify-fix-ah (02:37:27). Broad `.*c4` net **35/44**, still P6/AT-inflated (unused for decisions). Census
02:34:41→cutoff: five reviews (`c4-verify-fix-ah`, `c5-`/`c7-`/`c10-`/`c11-evidence-command-lines-aw`) — the AW
wave mid-flight. `INDEX:14` / honest `:50` unchanged; CI gap (criterion 13) open, X-family circling.

## 3. Verdict

**All requested facts verify exactly for the thirty-first pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
31-for-31, zero drift across ~7.2 hours spanning midnight into Friday.** Strict tally slips 21/11 → **21/13**
purely on report-surface cross-check wording (AV/AW family), not on any evidence fact; C4 still leads in
AP-proportion among the big four (21/34 vs C1's 24/38, C3's 18/36). Substantive gap unchanged: no CI run, one
distro, one Python (criterion 13).

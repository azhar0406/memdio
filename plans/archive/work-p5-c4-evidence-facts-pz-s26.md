# P5-C4-EVIDENCE-FACTS-PZ-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (35th pass)

**Capture cutoff: 2026-12-18 03:14:56Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`.
**Thirty-fifth full pass** (lineage: BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR
21:45:39Z, EL 22:10:39Z, FE 22:34:33Z, GD 22:54:54Z, HB 23:10:55Z, HX 23:24:23Z, II 23:30:59Z, IY 23:49:51Z, JH
23:56:36Z, JV 00:15:11Z, KA 00:22:07Z, KI 00:32:10Z, KS 00:40:58Z, LG 00:50:32Z, LJ 00:55:39Z, LM 01:00:43Z, LQ
01:05:30Z, LX 01:19:56Z, MB 01:27:00Z, MF 01:30:23Z, MH 01:36:04Z, MV 01:48:35Z, MY 01:52:04Z, NB 01:57:43Z, NK
02:07:42Z, NQ 02:19:38Z, OQ 02:37:33Z, OW 02:42:24Z, PC 02:47:39Z, PF 02:55:33Z) — byte-identical at all
thirty-five. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the
`session.move` reminder reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (35th time)

| File | Claim | Live at 03:14:55Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); sentinel-guarded typo lines (`sha256sum-guard`, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

Markers: RUST0 PASS line **1×**, `Exit code: 0` **1×**; RUST1 `12 passed in 9.34s` **1×** — both legs green. The
1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net slips to 21 AP / 14 CR; the 14th CR arrived 36 s after PF

**Strict P5-C4 net: 21 APPROVED / 14 CHANGES_REQUESTED** (counted 3× identically at 03:14:55Z), 0 BLOCKED. The
net moved from 21/13 (held through PF) because **`review-work-p5-c4-evidence-mid-lines-ax-s26.md` (CR) landed at
02:56:07Z — 36 seconds after the PF cutoff of 02:55:34Z**, so PF correctly reported "none strict C4" for its
window while the AX wave's C4 line-citation review arrived moments later; this pass counts it (verdict by
full-datetime mtime per the rewrite-precedent rule). Tail: evidence-facts-ar AP 01:51:02 ·
evidence-command-lines-av CR 02:33:13 · verify-fix-ah CR 02:37:27 · **evidence-mid-lines-ax CR 02:56:07
(newest)**. Open C4 CRs remain report-surface line/wording citations; none contradicts the artifact. Broad
`.*c4` net **35/44**, still P6-inflated (unused for decisions). Census 03:11:50→cutoff: five arrivals
(`c11-l1-9-facts-az`, `c12-l90-107-az`, `c15-full-facts-az`, `c8-green-full-az`, `low-criteria-5-av` — the AZ
wave now spanning C8/C11/C12/C15 plus a low-criteria review), **none P5-C4-scoped**. `INDEX:14` / honest `:50`
unchanged; CI gap (criterion 13) open.

## 3. Verdict

**All requested facts verify exactly for the thirty-fifth pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
35-for-35, zero drift across ~7.8 hours spanning midnight into Friday.** Strict tally now **21/14** — the slip is
a timing artifact of the AX wave (CR landed seconds after PF's cutoff), report-surface only. Substantive gap
unchanged: no CI run, one distro, one Python (criterion 13).

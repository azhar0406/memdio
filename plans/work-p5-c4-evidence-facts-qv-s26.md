# P5-C4-EVIDENCE-FACTS-QV-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (37th pass)

**Capture cutoff: 2026-12-18 03:29:00Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`.
**Thirty-seventh full pass** (lineage: BX-era read, CF 19:50:35Z … NB 01:57:43Z, NK 02:07:42Z, NQ 02:19:38Z, OQ
02:37:33Z, OW 02:42:24Z, PC 02:47:39Z, PF 02:55:33Z, PZ 03:14:55Z, QK 03:23:00Z) — byte-identical at all
thirty-seven. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (37th time)

| File | Claim | Live at 03:28:58Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); sentinel guards (`sha256sum`-style typos ×4, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

Markers (duplicate-counted): RUST0 PASS line **1×/1×**, `Exit code: 0` **1×**; RUST1 `12 passed in 9.34s` **1×** —
both legs green. The 1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net static at 21 AP / 15 CR; census busy but none strict C4

**Strict P5-C4 tally (counted 6× identically at 03:28:58Z): 21 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED —
unchanged since QK (the 15th CR being `l25-34-facts-az` 03:22:17, already analysed there as a two-point
report-wording review that itself confirms L25–L34 byte-identical across both files). Tail:
evidence-command-lines-av CR 02:33:13 · verify-fix-ah CR 02:37:27 · evidence-mid-lines-ax CR 02:56:07 ·
**l25-34-facts-az CR 03:22:17 (newest)**. Broad `.*c4` net unchanged-P6-inflated (unused for decisions). Census
03:27:50→cutoff: two arrivals — `review-work-p5-c16-l1-40-facts-ba` (BA wave now engaging C16's first 40 lines)
and `review-work-p5-c5-l1-9-bb` (**a new BB wave opening at C5 L1–9**) — **none P5-C4-scoped**. `INDEX:14` /
honest `:50` unchanged; CI gap (criterion 13) open.

## 3. Verdict

**All requested facts verify exactly for the thirty-seventh pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
37-for-37, zero drift across ~8 hours spanning midnight into Friday.** Strict tally steady at **21/15** (all
report-surface); the review wave has moved on to C16/C5 without touching C4 this window. Substantive gap
unchanged: no CI run, one distro, one Python (criterion 13).

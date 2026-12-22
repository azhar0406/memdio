# P5-C4-EVIDENCE-FACTS-QX-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (38th pass)

**Capture cutoff: 2026-12-18 03:34:05Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`.
**Thirty-eighth full pass** (lineage: BX-era read, CF 19:50:35Z … NK 02:07:42Z, NQ 02:19:38Z, OQ 02:37:33Z, OW
02:42:24Z, PC 02:47:39Z, PF 02:55:33Z, PZ 03:14:55Z, QK 03:23:00Z, QV 03:28:58Z) — byte-identical at all
thirty-eight. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (38th time)

| File | Claim | Live at 03:33:46Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); sentinel guards (`sha256sum-typo`, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain-typo`→`git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

Markers: RUST0 PASS line **1×** (`Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored`, re-counted 3×),
`Exit code: 0` **1×**; RUST1 `12 passed in 9.34s` **1×** — both legs green. 1-byte delta = env-flag text, not
drift. **Capture-script note:** the first capture exited 2 on a self-inflicted stray-paren sentinel line — all
artifact checks had already printed complete PASS results before the error; tally + census were re-run cleanly at
03:34:01–04Z (same fail-safe pattern as the C2-QV pass; artifact untouched).

## 2. Verdict records and review state — strict net static at 21 AP / 15 CR; census busy, none strict C4

**Strict P5-C4 tally (counted 20+ times identically at 03:34:01Z, including a full per-line dump of 21
APPROVED + 15 CHANGES_REQUESTED): 21 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED — unchanged since QK. Tail:
evidence-command-lines-av CR 02:33:13 · verify-fix-ah CR 02:37:27 · evidence-mid-lines-ax CR 02:56:07 ·
**l25-34-facts-az CR 03:22:17 (newest)** — all four open CRs are report-wording citations; the AZ one itself
confirms L25–L34 byte-identical across both files. Census 03:31:06→cutoff: four arrivals —
`c12-l45-90-bb`, `c3-l30-54-bb` (BB wave spreading to C12/C3), `c15-l1-14-facts-ba` (BA at C15), and
`low-criteria-14-aq` (another low-criteria review in the criterion-13 family) — **none P5-C4-scoped**.
`INDEX:14` / honest `:50` unchanged; CI gap (criterion 13) open.

## 3. Verdict

**All requested facts verify exactly for the thirty-eighth pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
38-for-38, zero drift across ~8 hours spanning midnight into Friday.** Strict tally steady **21/15**; the line-
citation waves (BA/BB) continue to fan across other criteria without touching C4's evidence. Substantive gap
unchanged: no CI run, one distro, one Python (criterion 13).

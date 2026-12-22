# P5-C2-EVIDENCE-FACTS-RX-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (7th pass)

**Capture cutoff: 2026-12-18 04:41:24Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Seventh dedicated pass** (lineage: PZ 03:17:09Z, QO 03:25:09Z, QV 03:27:11Z,
RA 03:37:48Z, RJ 04:00:40Z, RP 04:23:11Z) — byte-identical at all seven. Today confirmed in-env as **2026-12-18
(Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists
(worktree list holds one entry) and none is created by this task, so the `session.move` suggestion reprinted in
the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (seventh consecutive time)

| Item | Claim | Live at 04:41:23Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guard (`git status-typo`) failed safely; `git show` ×2 printed inside the guarded pipeline; final real `git status --porcelain`-guarded check → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

## 2. Requested tail — VERIFIED verbatim (7th time)

Tail: `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` → terminal **`C2-VERDICT=PASS`**; `PASS` count
2, `FAIL` count 0. Disambiguation unchanged: the requested triple matches **`c2-byte-parity-final-s24.txt`** among
the three c2 candidates.

## 3. Review state — strict C2 net grows 24 AP / 21 CR → **25 AP / 22 CR**; census 7 arrivals, none strict C2

Strict P5-C2 tally (counted 3× identically at 04:41:23Z): **25 APPROVED / 22 CHANGES_REQUESTED**, 0 BLOCKED, 47
records. Since RP (04:23:11, 24/21) two strict verdicts: `l21-60-bh` **APPROVED 04:23:58** (BH slice endorsement —
was already visible in the RP tail list, now counted) and `evidence-verify-ax` **CR 04:34:14** (flagged in the RT
census, counted here; report-surface only, artifact bytes/lines/sha untouched). Tail: l61-100-bd AP 03:42:32 ·
l101-129-bf CR 04:05:21 · l1-19-bg CR 04:13:33 · l21-60-bh AP 04:23:58 · **evidence-verify-ax CR 04:34:14
(newest)**.

Census 04:36:24→cutoff: seven arrivals — the **BI wave opens** (`c1-l20-33-bi` **APPROVED**, `c6-l10-24-bi` CR),
`c12-l45-70-bh` **APPROVED** (C12's disputed middle slice now endorsed), `c14-l221-275-bh` CR, `c15-l1-10-bh`
**APPROVED** (first approval of C15's header since its 16/17 correction era), `c6-l14-24-bh` CR (rewrite, same
verdict across windows), and `low-criteria-10-au` **APPROVED** — the **fourth** low-criteria wave endorsement
(criterion 14, 13-absence, 5, now 10). **None P5-C2-scoped.** memdio: consolidated s26 note LANDED this cycle
(`b3def5cd` after 6 lock retries; RT variant `c99fb9d0`). `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the seventh consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail attestation verbatim.** Net 25/22, still the second-most-reviewed artifact after C12; the artifact itself
stands uncontradicted since the s24 freeze. Substantive open items unchanged: criterion 13, C16 human gate, C8
gate.

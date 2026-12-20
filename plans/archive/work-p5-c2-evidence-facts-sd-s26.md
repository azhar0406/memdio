# P5-C2-EVIDENCE-FACTS-SD-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (8th pass)

**Capture cutoff: 2026-12-18 05:02:28Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Eighth dedicated pass** (lineage: PZ 03:17:09Z, QO 03:25:09Z, QV 03:27:11Z,
RA 03:37:48Z, RJ 04:00:40Z, RP 04:23:11Z, RX 04:41:24Z) — byte-identical at all eight. Today confirmed in-env as
**2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no external
worktree exists (worktree list holds one entry) and none is created by this task, so the `session.move` suggestion
reprinted in the environment block is a no-op. Vote v1797565949 re-cast this cycle, recorded **A** (05:02:23).

## 1. Requested identity — all claims VERIFIED (eighth consecutive time)

| Item | Claim | Live at 05:02:23Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope` fallback) failed safely into the real `git ls-files`; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

## 2. Requested tail — VERIFIED verbatim (8th time)

Tail: `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` → terminal **`C2-VERDICT=PASS`**; `PASS` count
2, `FAIL` count 0. Disambiguation unchanged: the requested triple matches **`c2-byte-parity-final-s24.txt`** among
the three c2 candidates.

## 3. Review state — strict C2 net grows 25 AP / 22 CR → **26 AP / 23 CR**; census 4 arrivals (two watched REWRITES), none strict C2

Strict P5-C2 tally (counted 28× identically at 05:02:23Z): **26 APPROVED / 23 CHANGES_REQUESTED**, 0 BLOCKED, 49
records. Since RX (04:41:24, 25/22): `l61-100-bi` **APPROVED 04:44:43** (BI wave endorses the middle band — the
region of the earlier BD approval, now double-endorsed) and `l101-148-bj` **CR 04:55:28** (BJ slice of the tail
band; report-text only — the artifact's own 148 L / `b3edf050…` are quoted unchanged). Tail: evidence-verify-ax CR
04:34:14 · l61-100-bi AP 04:44:43 · **l101-148-bj CR 04:55:28 (newest)**.

Census 04:58:24→cutoff: four arrivals with two notable **REWRITES** under the current-marker rule —
`c14-l221-275-bh` **CR→APPROVED** (was CR in the 04:36 window, now APPROVED), `c1-l20-33-bi` **CR→APPROVED** (was
CR at 04:44, now APPROVED), `c15-l1-10-bh` **APPROVED** (re-endorsement of the header slice), and
`c7-optout-claims-check-fix` **APPROVED** (third C7-claims-fix family approval; C7's net folds accordingly at its
next pass). The wave is now broadly converting its own earlier line-slice CRs into approvals on re-read. **None
P5-C2-scoped.** `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the eighth consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail attestation verbatim.** Net 26/23: approvals and retracted-then-restored CRs interleave while the
artifact remains uncontradicted since the s24 freeze. Substantive open items unchanged: criterion 13, C16 human
gate, C8 gate.

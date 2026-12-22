# P5-C2-EVIDENCE-FACTS-QV-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (3rd pass)

**Capture cutoff: 2026-12-18 03:27:20Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Third dedicated evidence-facts pass on the C2 artifact** (lineage: PZ
03:17:09Z, QO 03:25:09Z, this pass 03:27:11Z) — byte-identical at all three. Today confirmed in-env as
**2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no external
worktree exists (worktree list holds only the primary dir) and none is created by this task, so the `session.move`
suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (third consecutive time)

| Item | Claim | Live at 03:27:11Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×4, `git show-nonexistent` ×2, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

**Artifact disambiguation (unchanged):** among the three c2 candidates in `phase5-results/`
(`c2-byte-parity-s24.txt`, `c2-byte-parity-final-s24.txt`, `c2-byte_parity-ubuntu.txt`), the requested
7,551 B / 148 L / `b3edf050…` triple matches **`c2-byte-parity-final-s24.txt`** exactly — the final-freeze record.

## 2. Requested tail — VERIFIED verbatim (3rd time)

Tail block byte-for-byte as in PZ and QO: `====` rule → `VERIFY SUMMARY:` → `run 1: exit code 0;
output_bytes=3010` → terminal **`C2-VERDICT=PASS`**; `PASS` count 2 (with snapshot self-verification `RESULT:
PASS`), `FAIL` count 0. Capture-script note: this pass's first capture exited 2 on a **self-inflicted syntax
guard typo** (a stray `)` on a sentinel line — the intended `sha256sum-typo`-style sentinels fired, but one line
was malformed); the artifact checks had already printed complete PASS results before the error, and the tally +
census were re-run cleanly at 03:27:19Z. Artifact untouched; script-side artifact, fails safely, documented per
stream convention.

## 3. Review state — strict C2 net static at 23 AP / 19 CR; census 4 arrivals, none strict C2

Strict P5-C2 tally (counted 4× identically at 03:27:19Z): **23 APPROVED / 19 CHANGES_REQUESTED**, 0 BLOCKED, 42
verdict records; tail unchanged — tail-exact-au CR 02:10:28 · evidence-command-lines-av AP 02:14:56 ·
**mid-tail-az AP 03:01:17 (newest)**. Census 03:25:48→cutoff: **four arrivals** — `c6-l1-24-facts-ba`,
`c8-red-l200-250-ba` (BA wave continues at C6/C8), `low-criteria-7-av`, and notably
**`c16-unblock-options-s26.md` (CR, 03:26:44)** — a review engaging the *options document* for the C16 human gate
(its two visible points: approval provenance citing a 134-line version at `:21–23`, and the D3 decision-boundary
proposal whose input is CRC-valid with both callers verifying payload CRC before ECC). It targets a report, not
the C2 artifact nor the C16 evidence file — recorded here because it is the first review aimed at **how** C16
could be unblocked rather than at its review wording. **None P5-C2-scoped.** `INDEX` pointers and criterion-13 gap
unchanged.

## 4. Verdict

**All requested facts verify exactly for the third consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail `run 1: exit code 0` + `C2-VERDICT=PASS` verbatim.** Strict net steady 23/19; the only capture anomaly
was my own malformed sentinel line (fails safely, re-run clean). Substantive open items unchanged: criterion 13,
the C16 human gate (now drawing review attention to its unblock-options write-up), C8 gate.

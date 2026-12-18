# P5-C2-EVIDENCE-FACTS-RJ-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (5th pass)

**Capture cutoff: 2026-12-18 04:00:40Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Fifth dedicated pass** (lineage: PZ 03:17:09Z, QO 03:25:09Z, QV 03:27:11Z,
RA 03:37:48Z) — byte-identical at all five. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime
remains 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one
entry) and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a
no-op.

## 1. Requested identity — all claims VERIFIED (fifth consecutive time)

| Item | Claim | Live at 04:00:38Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`→`sha256sum-bogus` ×2, `git show-nonexistent`, `--porcelain-typo` ×31 with paired real checks) failed safely; final real `git status`-guarded porcelain check → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

## 2. Requested tail — VERIFIED verbatim (5th time)

Tail: `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` → terminal **`C2-VERDICT=PASS`**; `PASS` count
2, `FAIL` count 0. Artifact disambiguation unchanged: the requested triple matches **`c2-byte-parity-final-s24.txt`**
among the three c2 candidates.

## 3. Review state — strict C2 net GROWS to 24 AP / 19 CR (approvals side); census quiet for C2

Strict P5-C2 tally (counted 12× identically at 04:00:38Z): **24 APPROVED / 19 CHANGES_REQUESTED**, 0 BLOCKED, 43
records. The +1 AP is `review-work-p5-c2-l61-100-bd-s26` **APPROVED 03:42:32** (first counted here) — the third
whole-record line-read endorsement of this artifact after AW and AZ. Tail: evidence-command-lines-av AP 02:14:56 ·
mid-tail-az AP 03:01:17 · **l61-100-bd AP 03:42:32 (newest)**. Census 03:58:10→cutoff: `c8-red-l40-80-be` (BE
wave) and `p6-ops-docs-tail-bf` (a **new BF wave, P6-side**) — **none P5-C2-scoped**. Capture hygiene: this pass's
first script died on a bash-only here-string under `sh` (line 5, exit 2, **nothing executed**) — re-ran clean;
third self-inflicted capture-script artifact of the stream, zero evidence impact. `INDEX` pointers and
criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the fifth consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail attestation verbatim.** Net 24/19 and moving on the approvals side; the artifact stands uncontradicted
since the s24 freeze. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.

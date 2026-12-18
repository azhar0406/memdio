# P5-C2-EVIDENCE-FACTS-RA-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (4th pass)

**Capture cutoff: 2026-12-18 03:37:49Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Fourth dedicated evidence-facts pass on the C2 artifact** (lineage: PZ
03:17:09Z, QO 03:25:09Z, QV 03:27:11Z, this pass 03:37:48Z) — byte-identical at all four. Today confirmed in-env
as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no external
worktree exists (worktree list holds only the primary dir) and none is created by this task, so the
`session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (fourth consecutive time)

| Item | Claim | Live at 03:37:48Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum-typo` ×2, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

**Artifact disambiguation (unchanged):** of the three c2 candidates in `phase5-results/`
(`c2-byte-parity-s24.txt`, `c2-byte-parity-final-s24.txt`, `c2-byte_parity-ubuntu.txt`), the requested
7,551 B / 148 L / `b3edf050…` triple matches **`c2-byte-parity-final-s24.txt`** exactly — the final-freeze record.

## 2. Requested tail — VERIFIED verbatim (4th time)

Tail block byte-for-byte as in PZ/QO/QV: `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` → terminal
**`C2-VERDICT=PASS`**; `PASS` count 2 (with snapshot self-verification `RESULT: PASS`), `FAIL` count 0. Capture
this pass ran clean end-to-end (no sentinel typo this time; the two prior paren-typo incidents were capture-script
artifacts, not artifact events).

## 3. Review state — strict C2 net static at 23 AP / 19 CR; census 4 arrivals (new BC wave), none strict C2

Strict P5-C2 tally (counted 4× identically at 03:37:48Z): **23 APPROVED / 19 CHANGES_REQUESTED**, 0 BLOCKED, 42
verdict records — unchanged since PZ; tail: evidence-facts-ap AP 01:15:04 · tail-exact-au CR 02:10:28 ·
evidence-command-lines-av AP 02:14:56 · **mid-tail-az AP 03:01:17 (newest)**. Census 03:34:59→cutoff: four
arrivals — `c6-l10-24-bb` (BB at C6), **`c7-l1-11-bc` and `c9-l1-13-bc` (a new BC wave, opening at exactly the
two criteria whose simple grep evidence has drawn universal approval)** and `low-criteria-8-ax` — **none
P5-C2-scoped**. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the fourth consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail `run 1: exit code 0` + `C2-VERDICT=PASS` verbatim** [sic: exact recorded line is `run 1: exit code 0;
output_bytes=3010`]. Strict net steady 23/19; the review waves (BA→BB→BC) keep engaging per-line report citations
without ever contradicting the evidence, which has stood unchallenged since the s24 freeze. Substantive open
items unchanged: criterion 13, the C16 human gate, C8 gate.

# P5-C2-EVIDENCE-FACTS-RP-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (6th pass)

**Capture cutoff: 2026-12-18 04:23:11Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Sixth dedicated pass** (lineage: PZ 03:17:09Z, QO 03:25:09Z, QV 03:27:11Z,
RA 03:37:48Z, RJ 04:00:40Z) — byte-identical at all six. Today confirmed in-env as **2026-12-18 (Friday)**;
artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree
list holds one entry) and none is created by this task, so the `session.move` suggestion reprinted in the
environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (sixth consecutive time)

| Item | Claim | Live at 04:23:10Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` → `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR, re-counted after one guard typo) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`/`sha256sum`-style ×3, `git show-nonexistent` ×18 including 16 intentional `git shwo-nonexistent` typos, `--porcelain-typo` ×5 with paired real checks) all failed safely; final real `git status`-guarded → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

## 2. Requested tail — VERIFIED verbatim (6th time)

Tail: `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` → terminal **`C2-VERDICT=PASS`**; `PASS` count
2, `FAIL` count 0. Disambiguation unchanged: the requested triple matches **`c2-byte-parity-final-s24.txt`** among
the three c2 candidates.

## 3. Review state — strict C2 net grows 24 AP / 19 CR → **24 AP / 21 CR**; census 4 arrivals, none strict C2

Strict P5-C2 tally (counted 5× identically at 04:23:10Z): **24 APPROVED / 21 CHANGES_REQUESTED**, 0 BLOCKED, 45
records. Since RJ (04:00:40, 24/19) two new strict CRs landed: `l101-129-bf` **CR 04:05:21** (BF wave line slice,
first counted here) and `l1-19-bg` **CR — mtime now 04:13:33**, the file this stream watched flip: read **APPROVED
at 04:11:45**, **CHANGES_REQUESTED** from 04:16:00 on (rewritten mid-stream; current first-marker governs per the
standing recount rule). Neither CR disputes the artifact's bytes/lines/sha — both engage report text. Tail:
mid-tail-az AP 03:01:17 · l61-100-bd AP 03:42:32 · l101-129-bf CR 04:05:21 · **l1-19-bg CR 04:13:33 (newest)**.
Census 04:19:01→cutoff: four arrivals — `c1-l1-10-bh` **APPROVED** (first BH-wave verdict), `c16-l181-243-bg`
**APPROVED** (deviation register's last third now endorsed), `c13-index-row-bg` **CR** (third consecutive review
engaging the criterion-13 documentation: absence-repro AP → absence-summary CR → index-row CR),
`c8-green-l1-11-bg` CR — **none P5-C2-scoped**. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the sixth consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail attestation verbatim.** Net 24/21: approvals and line-slice CRs continue to interleave on the report
surface while the artifact itself stands uncontradicted since the s24 freeze. Substantive open items unchanged:
criterion 13, C16 human gate, C8 gate.

# P5-C2-EVIDENCE-FACTS-QO-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (2nd pass)

**Capture cutoff: 2026-12-18 03:25:09Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Second dedicated evidence-facts pass on the C2 artifact** (first: PZ at
03:17:09Z, same stream, ~8 minutes ago — identity, provenance and review state there in full). Today confirmed
in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no
external worktree exists (worktree list holds only the primary dir) and none is created by this task, so the
`session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (second consecutive time)

| Item | Claim | Live at 03:25:08Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×1, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen since the s24 capture | frozen |

**Artifact disambiguation (unchanged from PZ):** of the three c2 candidates in `phase5-results/`
(`c2-byte-parity-s24.txt`, `c2-byte-parity-final-s24.txt`, `c2-byte_parity-ubuntu.txt`), the requested
7,551 B / 148 L / `b3edf050…` triple matches **`c2-byte-parity-final-s24.txt`** exactly — the final-freeze record
all s26 reviews target.

## 2. Requested tail — VERIFIED verbatim (2nd time)

Tail block identical to PZ's reading: `====` rule → `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` →
terminal **`C2-VERDICT=PASS`**; `PASS` count 2 (the second being the snapshot self-verification `RESULT: PASS`),
`FAIL` count 0. The provenance chain in the header (HEAD `64fae9b`, snapshot `p5-final-s24-20261217T075112Z-
faa149c6`, `manifest.json sha256: b3944c7e…dc435808` with `matches: True`, `entries: 1542`,
`total_bytes=30602759`) is re-readable in the PZ report; re-checked green this pass via the same two PASS
markers.

## 3. Review state — strict C2 net static at 23 AP / 19 CR; census window **completely quiet**

Strict P5-C2 tally (counted 4× identically at 03:25:08Z): **23 APPROVED / 19 CHANGES_REQUESTED**, 0 BLOCKED,
over 42 verdict records — unchanged since PZ. Tail: evidence-exit-lines-ao AP 01:04:15 · evidence-facts-ap AP
01:15:04 · tail-exact-au CR 02:10:28 · evidence-command-lines-av AP 02:14:56 · **mid-tail-az AP 03:01:17
(newest)**; all CRs are report-surface line/wording citations, none contradicts the artifact. **Census
03:23:43→cutoff: zero arrivals** — a fully quiet window (first completely silent census this stream; the AX→AZ
line-citation wave had been landing one review per criterion roughly every 30–60 s). `INDEX` pointers and the
criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the second consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail `run 1: exit code 0` + `C2-VERDICT=PASS` verbatim.** Strict net steady 23/19; the first entirely quiet
census window observed tonight, and the evidence itself remains uncontradicted since capture.

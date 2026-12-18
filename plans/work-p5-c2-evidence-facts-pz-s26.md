# P5-C2-EVIDENCE-FACTS-PZ-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live

**Capture cutoff: 2026-12-18 03:17:09Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **First dedicated evidence-facts pass on the C2 artifact in this stream**
(C2 previously covered per-wave: manifest-entries-ag AP, tail-lines-am CR, header-check-an AP,
evidence-exit-lines-ao AP, evidence-facts-ap AP, tail-exact-au CR, evidence-command-lines-av AP, mid-tail-az AP).
Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is created by this
task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 03:17:08Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`/`sha256sum-guard`, `git show-nonexistent` ×2, `--porcelain-typo` ×2) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

**Artifact disambiguation:** `phase5-results/` holds three c2 candidates (`c2-byte-parity-s24.txt`,
`c2-byte-parity-final-s24.txt`, `c2-byte_parity-ubuntu.txt`); the requested 7,551 B / 148 L / `b3edf050…` triple
matches **`c2-byte-parity-final-s24.txt`** exactly — the final-freeze record, the file all s26 reviews target.

## 2. Requested tail + provenance — VERIFIED verbatim

- Tail block: `====` rule → `VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` → **`C2-VERDICT=PASS`**
  as the terminal verdict line; `PASS` count 2 (the second is the snapshot self-verification `RESULT: PASS`),
  `FAIL` count 0.
- Header L1–L14: criterion-2 title (`cargo test --locked --test byte_parity`, FINAL FREEZE s24); branch
  `phase5-parity`; HEAD `64fae9be…` (`64fae9b`); host `a7yr9xquq7` (protected instance, read as data only);
  Debian 12; `UTC … captured: 2026-12-17T07:52:13Z` (= mtime, self-consistent); frozen snapshot
  `source-snapshot-final-s24`, `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`, `manifest.json sha256:
  b3944c7e…dc435808` with `manifest.sha256 matches: True`, `identity_digest: faa149c6…`, `entries: 1542 (527
  tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, self-verification `RESULT: PASS`.

## 3. Review state — strict C2 net 23 AP / 19 CR (LS-era 20/18 now stale); census quiet for C2

Strict P5-C2 tally (counted 5× identically): **23 APPROVED / 19 CHANGES_REQUESTED**, 0 BLOCKED, over 42 verdict
records — moved up from the 20/18 last noted (LS-era) as the AU/AZ waves continued: tail-exact-au CR 02:10:28 ·
evidence-command-lines-av AP 02:14:56 · **mid-tail-az AP 03:01:17 (newest)**. The AZ wave's C2 line-citation
review approved, continuing the pattern that the byte-parity record itself has never been contradicted. Census
03:15:41→cutoff: two arrivals (`c16-l200-244-az`, `low-criteria-5-av`), **none P5-C2-scoped**. `INDEX` pointers
and the criterion-13 gap unchanged; C2's own open substantive note remains the single-host/single-toolchain
scope (the `c2-byte_parity-ubuntu.txt` companion is the second environment, separate artifact).

## 4. Verdict

**All requested facts verify exactly — 7,551 B, 148 fully-terminated LF lines, SHA-256 `b3edf050…2a47d757`
identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at 2026-12-17 07:52:13Z — and the
tail carries `run 1: exit code 0` + `C2-VERDICT=PASS` verbatim.** C2's 23/19 net is entirely review-surface
history; the artifact itself, with its self-consistent snapshot provenance chain, stands uncontradicted.

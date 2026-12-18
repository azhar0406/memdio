# P5-C5-EVIDENCE-FACTS-RE-S26 — c5-codec-determinism-s24.txt 858 B / 19 L / sha 9e2b1353…, live (2nd pass)

**Capture cutoff: 2026-12-18 03:43:54Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest command. Repo `phase5-parity` @ `e1b9066412d4…`.
**Second dedicated evidence-facts pass on the C5 artifact** (first: PJ at 02:57:03Z, same stream) — byte-identical
at both. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (second consecutive time)

| Item | Claim | Live at 03:43:53Z | Verdict |
|---|---|---|---|
| `c5-codec-determinism-s24.txt` bytes | **858 B** | `stat -c %s` = 858 | **VERIFIED** |
| lines | **19 L** | `wc -l` count = `awk END{NR}` = LF-bytes = **19**, fully terminated (0 CR — the CR counter line had a benign `wc` flag typo printing zero-padded `0 0 0`; the authoritative `tr -cd '\r' \| wc -c` run this pass reads **0**) | **VERIFIED** |
| sha | `9e2b1353…` | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum-typo`-style ×4, `git show-nonexistent`, `--porcelain-typo`) failed safely across repeated guarded lines; real porcelain check → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:50:58Z — frozen | frozen |

## 2. Markers / record header — VERIFIED verbatim (2nd time)

- L1 `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` — opt-in
  enforced; L3 `utc_start=2026-12-17T06:50:49Z` (9 s before mtime, self-consistent).
- L16 **`4 passed in 2.42s`**; L18 **`exit_code=0`** (underscore form); L19
  **`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`** — green trio exactly as recorded in PJ.
- No `C5-VERDICT` sentinel exists (verdict carried by L19) — format family noted in PJ, unchanged.

## 3. Review state — strict C5 net moves 18 AP / 8 CR → **20 AP / 11 CR**; three line-citation CRs since PJ

Strict P5-C5 tally (counted 9× identically at 03:43:53Z): **20 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED, 31
verdict records — up from 18/8 at PJ (02:57:03Z). The three new CRs are the per-line families engaging C5's
record text, not its results: `l1-19-facts-ba` **CR 03:17:50** (whole-file line facts), `l1-9-bb` **CR 03:28:01**
(header lines), `l19-bd` **CR 03:41:08** (the terminal attestation line L19). Approvals continue in parallel
(`mid-lines-az` AP 03:06:48). C5 remains the highest-approval-ratio criterion (65%). Census 03:42:42→cutoff:
**zero arrivals** — quiet window. `INDEX` pointers and the criterion-13 CI gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the second consecutive pass — 858 B, 19 fully-terminated LF lines,
SHA-256 `9e2b1353…c17a41` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the green trio (`4 passed in 2.42s`, `exit_code=0`, `skip_or_failure_check=PASS`) present verbatim.** The tally
slip 18/8 → 20/11 is pure review-volume growth on the record's *wording* (per-line citation families BA/BB/BD);
the run result itself has never been disputed. Substantive open items unchanged: criterion 13, C16 human gate,
C8 gate.

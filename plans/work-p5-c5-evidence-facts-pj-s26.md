# P5-C5-EVIDENCE-FACTS-PJ-S26 — c5-codec-determinism-s24.txt 858 B / 19 L / sha 9e2b1353…7a41 + markers, live

**Capture cutoff: 2026-12-18 02:57:03Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest command. Repo `phase5-parity` @ `e1b9066412d4…`. **First
dedicated evidence-facts pass on the C5 artifact in this stream** (C5 was previously covered only per-wave:
criteria-exact AA–AE, manifest-diff-ad, tail-lines-ai, evidence-facts-ar AP, evidence-command-lines-aw). Today
confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is created by this
task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 02:57:02Z | Verdict |
|---|---|---|---|
| `c5-codec-determinism-s24.txt` bytes | **858 B** | `stat -c %s` = 858 | **VERIFIED** |
| lines | **19 L** | `wc -l` = `awk END{NR}` = LF-bytes = **19**, fully terminated (0 CR) | **VERIFIED** |
| sha | `9e2b1353…7a41` | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum-typo`/`git show-nonexistent` ×2/`--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:50:58Z — frozen | frozen |

## 2. Requested markers — VERIFIED verbatim

- L16 **`4 passed in 2.42s`** — pytest summary line.
- L18 **`exit_code=0`** (underscore form, not "Exit code").
- L19 **`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`** — the run's own greenness attestation.
- Record header L1–L3: `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
  tests/test_codec_determinism.py`, `cwd=/home/node/work/memdio`, `utc_start=2026-12-17T06:50:49Z` — opt-in
  enforced, single-window run (06:50:49→58Z, matching mtime).
- No `C5-VERDICT` sentinel exists in this artifact (count 0) — unlike c1/c3/c12, the C5 record carries its verdict
  in the `skip_or_failure_check=PASS` line; not a discrepancy, just a different format.

## 3. Review state — strict C5 net 18 AP / 8 CR (best AP-ratio of any criterion); census quiet, none strict C5

Strict P5-C5 tally (counted 2× identically): **18 APPROVED / 8 CHANGES_REQUESTED**, 0 BLOCKED, over 26 verdict
records. Newest C16-adjacent waves confirm the pattern — the AW wave reached C5 too (`evidence-command-lines-aw`
CR 02:37:31, the same cross-check-wording family that hit c3/c4/c10/c11), after `evidence-facts-ar` **APPROVED
01:58:03** in the AR sweep. Tail: criteria-exact-ae CR 00:03:57 · tail-lines-ai CR 00:34:06 ·
evidence-facts-ar AP 01:58:03 · evidence-command-lines-aw CR 02:37:31. Census 02:55:34→cutoff: three arrivals
(`c14-tail-exact-ay`, `c6-tail-exact-ay` — a new AY wave — `c4-evidence-mid-lines-ax`), **none P5-C5-scoped**.
CI gap (criterion 13) still the open substantive item; `INDEX` pointers unchanged.

## 4. Verdict

**All requested facts verify exactly — 858 B, 19 fully-terminated LF lines, SHA-256 `9e2b1353…c17a41` identical
to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — and the green markers (`4 passed in
2.42s`, `exit_code=0`, `skip_or_failure_check=PASS`) are present verbatim.** C5's review net (18/8) is the
strongest in the stream; its sole recent CR is the familiar report-surface wording family, evidence untouched.

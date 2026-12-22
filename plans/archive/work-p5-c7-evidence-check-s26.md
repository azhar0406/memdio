# WORK — P5 C7 opt-out-leg evidence claims, live verification (s26)

**Task:** verify the C7 opt-out-leg evidence claims in the latest reports, read-only.

**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, test, plan,
decision or evidence file was edited; no Git-mutating command; no benchmark; no pytest rerun.

**Capture:** 2026-12-17T14:06:01Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**"Latest reports" checked** (most recent C7 reports by mtime): `work-p5-c7-status-fix3-s25.md`
(14:04), `review-work-p5-c7-status-fix2-s25.md` (14:03), `work-p5-c7-evidence-lines-s26.md`
(13:57), `review-work-p5-c7-status-fix-s25.md` (13:57), `work-p5-c7-status-live-s26.md` (13:53),
`work-p5-c7-optout-exit-s26.md` (13:38).

## 1. Core evidence claims — all reproduce

Artifact `phase5-results/c7-optout-leg-s24.txt`, re-measured live:

| Claim | Live measurement | Result |
|---|---|---|
| Exists, git-tracked, clean | `git ls-files --error-unmatch` succeeds; `git status --porcelain -- <path>` empty | ✅ |
| SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | exact | ✅ |
| **1,256 bytes** (fix3 `:22`, live `:18`/`:58`, fix2 `:15`, exit-table `:73`) | **1,256** (`stat` / `wc -c`) | ✅ |
| 16 lines | 16 (`wc -l` and `splitlines`) | ✅ |
| L1 command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | exact | ✅ |
| L2 `Versions: Python 3.11.2, pytest 9.2.0`; L4 UTC `Thu Dec 17 06:51:07 UTC 2026`; L5 `HEAD: 64fae9b`; L6 manifest `dbaf5a1d…` | exact | ✅ |
| L13 sixteen progress dots `[100%]`; L14 `16 passed in 14.72s`; L16 `Exit Code: 0` | exact | ✅ |
| Modified "Dec 17 06:51 UTC", mode `rw-r--r--` | mtime 2026-12-17T06:51:55Z, mode `0644` | ✅ |

Corroborations:

- Test-function counts: `test_codec_parity_matrix.py` = **12**, `test_codec_determinism.py` = **4**,
  sum **16** — matches `16 passed` (`optout-exit-s26.md:42–44`).
- `64fae9b` is an ancestor of `e1b9066`, **30 commits** behind (`:51`; fix3 `:19`).
- Scoped 5-file diff `64fae9b..e1b9066`: `dsp.rs`, `lib.rs`, `multichannel.rs`, `_parity_native.py`,
  `test_codec_determinism.py` = **5 files, 147 insertions, 89 deletions** — exactly the
  review-fix2 `:16` claim (`dfdef82` removed one line `import hashlib`).
- Snapshot comparison (fix3 §2): helper `01aacb2c…`/12,626 B and determinism
  `e572c857…`/7,668 B **identical** across s24 snapshots; `lib.rs`
  `9c63da14…`→`d6708630…`, `multichannel.rs` `766263ba…`→`bfa3b2f1…` and native `.so`
  8,983,984 B `9db3e059…` → 9,188,200 B `d70bd1e9…` **differ** — all reproduce.
- Citations reproduce: `phase5-exit-criteria.md:11` proof command/exit 0/Local-only;
  `phase5-ci-evidence-plan.md:30` "exactly the `USE_RUST=0` half of the matrix";
  `work-p5-exit-table-s26.md:73` PASS(local)/narrow review/no rerun and `:239–240`
  "if a fresh stamp is wanted"; `work-p5-evidence-tree-s25.md:46,55` pending-rerun set
  c5/c6/c7/c9/c16, tally 5.

## 2. Defects found in the checked reports (evidence file itself is intact)

**D1 — wrong byte count in `plans/work-p5-c7-evidence-lines-s26.md`.** It records **1,312 bytes**
at `:33, :61, :72, :74, :99, :120, :126` (7 occurrences, several marked ✅ VERIFIED), whereas the
live file is **1,256 bytes** (56 fewer). Its SHA-256, 16-line count, timestamp, permissions and
"exists" claims are all correct; only the size is wrong. No review of this report exists in
`plans/` (filename/content grep at 14:06Z). The correct value is corroborated by four other
latest reports (fix3, status-live, optout-exit, fix2) and by the evidence file's own bytes.

**D2 — stale/overstated claims in `plans/work-p5-c7-optout-exit-s26.md`.**
- `:32` calls the command "pure-Python / no-Rust-extension mode"; but `MEMDIO_PARITY_REQUIRE=1`
  makes the native extension mandatory, and both test modules call `require_native()` and compare
  native output (fix3 §3). The run selected the Python codec leg; it did not run without Rust.
- `:50–54` states "Nothing Rust/native was touched by that drift, so the pure-Python opt-out result
  is unaffected" — contradicted by the scoped diff (three Rust sources + helper changed) and the
  differing native `.so` in the snapshots (fix3 §2).
- `:53–54` says a fresh rerun "would still be required to close the criterion at the current HEAD"
  — `plans/work-p5-exit-table-s26.md:239–240` frames rerun as conditional ("if a fresh stamp is
  wanted"), and fix3 §4 records it as an open question, not an unconditional requirement.

No review of this report exists in `plans/` either. Fix3 (14:04) is later than both defective
reports and states the corrected positions; these two files were not edited in this task.

## 3. Verdict

The C7 opt-out-leg **evidence claims reproduce**: artifact identity (1,256 B / 16 lines / sha
`7cf06505…`), command, 16 passed / exit 0, ancestry, test counts, git diff, snapshot comparisons
and cited plan lines are all intact. Two *report-level* defects remain on disk — a 1,312-byte
size error in `work-p5-c7-evidence-lines-s26.md` and stale native/freshness statements in
`work-p5-c7-optout-exit-s26.md` — neither of which changes the evidence file or the carried-forward
PASS. No toolchain rerun or criterion acceptance was performed.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-evidence-check-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.

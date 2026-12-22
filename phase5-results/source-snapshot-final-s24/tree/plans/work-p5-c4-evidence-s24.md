# Work order P5-C4-EVIDENCE (s24) — criterion 4 local evidence on Debian

**Date:** 2026-12-17 · **Session:** s24 · **Branch state:** read-only w.r.t. source; no git mutations, no source edits, no benchmarks.

## Supervisor decision (input)

Criterion 4 in `plans/phase5-exit-criteria.md` line 8 ("Codec matrix, including exact signal
normalization and MC3M framing, passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q
tests/test_codec_parity_matrix.py` exits 0. **Local-only.**") is Local-only. Evidence is
recorded locally only, named by the TRUE host OS **Debian** (never "ubuntu"). This supersedes
the earlier 16-cell `{py3.11..3.14}×{ubuntu,macos}` matrix plan for c4.

## Environment (verified on this host)

- Host OS (true distro): **Debian GNU/Linux 12 (bookworm)** — `/etc/os-release` → `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `VERSION_ID="12"`, `VERSION_CODENAME=bookworm`.
- `uname -a`: `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the string "Ubuntu" appears ONLY in the kernel build string; the distro is Debian.
- Interpreter: `Python 3.11.2` (`/home/node/work/memdio/.venv/bin/python`)
- pytest: `pytest 9.2.0`
- Working directory for all runs: `/home/node/work/memdio`
- Gate: `MEMDIO_PARITY_REQUIRE=1` → the native extension is mandatory; with it set, a missing
  native raises (no `pytest.skip` path, per `tests/_parity_native.py` docstring, plan R5).
  The native wheel is installed in `.venv`, so all legs executed the native surface.

## Runs (all from repo root; UTC window 2026-12-17T04:34–04:35Z, metadata captured 04:35:06Z)

1. **Base** (no `MEMDIO_USE_RUST` override):
   `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest...` → exact: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`
   → `12 passed in 9.57s`, exit code **0**, 0 skipped.
2. **Opt-out leg:** `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`
   → `12 passed in 14.66s`, exit code **0**, 0 skipped.
3. **Native leg:** `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`
   → `12 passed in 9.34s`, exit code **0**, 0 skipped.

Each run's full stdout/stderr (including the pytest-asyncio `PytestDeprecationWarning` banner,
which is environment noise, not a failure) is reproduced verbatim in the evidence files.

## Skip policy verdict

`--collect-only -q` lists exactly **12 required tests**: `test_p_c01_c0_empty`,
`test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`, `test_p_c04_c3_random`,
`test_p_c05_c4_clean`, `test_p_c06_c4_corruption`, `test_p_c06_c4_malformed_rejected`,
`test_p_c07_c5_unicode`, `test_p_c08_c6_1mib`, `test_mc3m_framing_byte_identical`,
`test_mem3_signal_normalization_pinned`, `test_no_numeric_tolerance_predicates`.
All three runs report `12 passed` with **zero skips** (the string "skipped" appears nowhere in
any output). The "fail the evidence if any required test is skipped" rule therefore does not
trigger; both evidence files stand as **PASS**.

## Deliverables written (this task only)

- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` — run 2 evidence: header
  (exact command, Python 3.11.2 / pytest 9.2.0, Debian host + uname note, UTC timestamp),
  full output, exit code 0.
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` — run 3 evidence, same structure.
- `phase5-results/INDEX.md` — **c4 row updated** to `PRESENT (local Debian py3.11)` with the
  supersession note; the two summary bullets ("Entirely missing", "PENDING rerun") and the
  "Next steps" item that listed c4 were adjusted for consistency. Only the c4-related lines were
  touched; I was the only editor of INDEX.md for this task.
- This file: `plans/work-p5-c4-evidence-s24.md`.

## Scope compliance

No benchmarks run (local-only, small pytest suite on host). No git mutations (no add/commit/
stash; the branch working tree was already dirty before this task and only gained the files
listed above). No source edits (`tests/`, `memdio/`, `memdio-rs/` untouched). Raw run captures
kept at `/tmp/opencode/p5c4/{base,rust0,rust1}.out` for this session.

## Notes for the supervisor

- The base (no-override) leg is recorded here, not as a third evidence file, because the task
  named only the `USE_RUST0`/`USE_RUST1` files; base output matches the other legs.
- `criterion 7` (opt-out leg) also runs `test_codec_parity_matrix.py` under `USE_RUST=0`; run 2
  here covers that half of c7 and can be cross-referenced when c7 evidence is regenerated.
- One memory decode failed (`memdio decode 46feec84…`: CRC mismatch) — the s23 c4 audit note is
  unreadable via memdio; everything else searched fine and the package worked.

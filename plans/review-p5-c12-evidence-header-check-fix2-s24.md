# Review — P5 C12 evidence-header check, fix 2 (developer fd060806), s24

**Verdict: APPROVED.** Both required changes from the prior review are closed, and every fact in
this 259-line report reproduces — 48 checks, zero defects. The report is also honest about what it
does *not* claim (no current-tree validation, no bit-for-bit replay, no inferred test failure).

## RC1 — citations and the two pinned-toolchain runs (§1) ✓

- The loop (`c12-rust-verification-loop.txt`, 107 lines, `C12-VERDICT=PASS`, generated 07:46:29Z)
  cites its raw directory at L99–100: `c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,
  maturin-develop,pytest-native-parity}.log` plus `results.tsv`, `versions.txt`, `input-hashes.txt`,
  `native-provenance.txt`, start/end UTC — and that directory contains exactly that set (13 files,
  **no `chain.log`**) ✓.
- The fix2 `results.tsv` has **seven rows** (fmt/clippy/test/machete/deny/maturin/pytest,
  07:46:04–07:46:11Z, every exit 0) matching the loop's own result block (L63–69) row for row ✓;
  `start_utc.txt`/`end_utc.txt` = 07:45:57Z/07:46:11Z ✓; its `versions.txt` is the seven-line
  1.85.0 set ✓; `fmt.log` is empty (0 B) ✓; other logs start with `Compiling …` ✓.
- The 07:47 `c12-raw-final-s24-toolchain-fix/` is correctly characterised as a **separate later
  capture**: start/end 07:47:22Z/07:47:48Z (after the loop finished) ✓; `results.tsv` has **six
  rows with a fifth command column**, including the root-relative
  `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`
  ✓; its `versions.txt` is richer (branch, head=64fae9b…, utc_start, host, os, **pwd=/home/node/
  work/memdio**, full toolchain set, `toolchain=1.85.0-… (overridden by memdio-rs/rust-toolchain.toml)`)
  ✓; `maturin-build.log` = 559 B with `maturin-build.rc` = 0 ✓; `native-provenance.txt` utc =
  07:47:38Z ✓; no `chain.log` ✓.
- `chain.log` belongs **only** to the 04:35 pre-fix capture: 10,217 B ✓; `chain_meta.txt` =
  `chain exit=0 start=2026-12-17T04:35:39Z end=2026-12-17T04:35:43Z` ✓; `results.tsv` = header row
  + five steps + `chain_all_five` ✓; `versions.txt` begins `== host ==` and records 1.100.1 ✓.
  The prior report's "both raw directories contain chain.log" is properly corrected, and the
  individual-exits-vs-chain-exit distinction is made exactly as the review asked ✓.
- Historical scope (§1.4): the loop pins HEAD 64fae9b with a dirty worktree (L2–3) and 12 input
  hashes (L25–37) — I re-hashed all twelve and they still match the live tree ✓; the pin is
  `memdio-rs/rust-toolchain.toml` `channel = "1.85.0"` ✓; the pass is scoped to recorded historical
  runs ✓; HEAD at capture = `b413cdf` ✓.

## RC2 — S3 header conformance and replayability (§2) ✓

- The contract is quoted verbatim from `plans/phase5-ci-evidence-plan.md` L73–75 ("Every evidence
  file must begin with: the exact command line, the tool version …, the host OS, and the UTC
  timestamp — so a later reader can re-run it bit-for-bit.") ✓.
- The per-file header table reproduces row by row: the loop holds all four fields but mid-file
  (commands L53–60, versions L39–46, host L48–51, per-step UTC L62–69) — "closest to the intent,
  not literal conformance" ✓; both `versions.txt` files and both `results.tsv` files begin as
  described ✓; the 04:35 `versions.txt` has no UTC ✓; raw logs/`chain.log` carry no header ✓.
  The "collective coverage, not per-file conformance" finding is the right correction of the prior
  overstatement ✓, and primary vs supporting files are distinguished ✓.
- The 07:46 working-directory inconsistency is real and fully verified: loop L4 says "Working
  directory for cargo steps: `/home/node/work/memdio/memdio-rs`", L53 says commands ran "from
  memdio-rs/", yet L60's pytest path `tests/test_native_python_byte_parity.py` exists only at the
  repository root (17,529 B) — `memdio-rs/tests/` holds six files without it ✓; the 07:47 capture
  records the root-relative form with `pwd=/home/node/work/memdio` ✓. Both pytest logs show
  `11 passed`, so the report correctly calls this a documentation/provenance inconsistency and
  infers **no test failure** ✓ — and correctly refuses the bit-for-bit replay claim until
  contemporaneous cwd/argv provenance exists ✓.

## Notes (non-blocking)

- §1.1's "the seven-line 1.85.0 set used by the loop header" is fair: the loop's header lists
  `cargo-machete 0.10.1` while fix2's `versions.txt` lists a bare `0.10.1` — same version set,
  cosmetic naming difference.
- §3's corrected summary block and §5's change map are internally consistent with the body.
- Read-only claim holds: the plan file and all inspected evidence (loop, all three raw dirs) are
  git-clean.

*Read-only review: loop re-read and re-measured (line counts, L2–3/L25–37/L39–46/L48–51/L53–60/
L62–69/L83/L99–100/L104); all three raw directories listed and their results.tsv/versions.txt/
start-end/chain files re-read; twelve input hashes re-hashed; the evidence-plan quote and the pin
file re-checked; git status checked; no edits, no git mutations.*

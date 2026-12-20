# Review: C3 post-move checks s38

**Verdict: CHANGES_REQUESTED.** The `c3_link_gate.py` commands and exit-code table are substantially correct, but the artifact does not accurately cover `phase5_verify.sh` and contains several misleading operational statements.

## Required changes

1. **Add the required Phase 5 verification invocation and correct the read-only claim (line 3).** The governing s35 user order explicitly requires `scripts/phase5_verify.sh` + link checker after the moves, but no Phase 5 command appears. Document `bash scripts/phase5_verify.sh` at the required post-move point and its stop-on-first-failure/exit-status behavior. This script is not read-only, accepts no `--root`, and has no C3 link-gate step: it changes to the repo root, runs the golden/Rust/native parity and criteria checks, creates/removes a scratch venv, invokes cargo/maturin, and writes `phase5-results/*`. Its PASS can still list criteria NOT PROVEN, so do not equate it with Phase 5 exit approval. Keep the separate C3 link commands.

2. **Describe both CLIs' writes and parser semantics precisely.** `c3_link_gate.py` never mutates scanned Markdown, but line 22's `--json plans/after-pilot-link-report.json` explicitly writes beneath the repo root, contradicting the blanket “no ... write” statement. `--mode` is parser-required; `--manifest` is optional at parser level (missing/unreadable input yields an empty disposition map), though it is operationally necessary for correct `archive-warn` attribution of archive candidates not yet physically under `plans/archive/`. Revise lines 3/7 accordingly.

3. **Correct the live-doc set on line 9.** The manifest's seven `live_docs` are not all top-level `*.md`: `docs/README.md` is included alongside six top-level documents. Name the manifest `live_docs` set or list all seven; do not redefine it as top-level-only.

4. **Make move reconciliation exact on line 35.** A destination cannot “match a disposition.” Reconcile each executed move against the signed row's `path`, `destination` (`plans/archive/<basename>`), and `disposition == ARCHIVE CANDIDATE`; include untracked files moved with plain `mv` as well as tracked files moved with `git mv`. Identify the strict whole-tree gate as an optional stronger cleanliness check, not a signed acceptance requirement—the signed gate allows WARN in archive and requires zero new FAILs plus live FAIL=0.

## Verification

Read `c3_link_gate.py`, all 451 lines of `phase5_verify.sh`, and signed `acceptance.post_move_gate_plan`; ran only `c3_link_gate.py --help` and `bash -n scripts/phase5_verify.sh` (OK). No mutating verification was run. `memdio search` completed, but the selected note's `memdio decode` failed with a CRC mismatch; review continued from repository evidence.

Post-review `memdio encode` also timed out after 170 seconds and returned no memory ID; this did not affect the repository-based findings.

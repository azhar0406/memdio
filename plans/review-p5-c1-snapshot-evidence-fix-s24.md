# Review — P5 C1 snapshot evidence fix (session 24)

**Verdict: APPROVED.** The fix fully addresses the single required change: it labels the earlier 07:45Z check/report as historical, cites the approved 07:47:58Z frozen-state C1 run as current evidence, and proves snapshot-byte attribution for the C1 input set through per-file manifest hashes — not the manifest digest alone.

## Required change — verified

**Correct the evidence attribution and final-acceptance status.**

- §1 labels `phase5-results/c1-goldens-check-s24.txt`, `plans/work-p5-c1-snapshot-evidence-s24.md`, and the 03:23Z file as **HISTORICAL**, explicitly stating the manifest digest alone does not prove snapshot provenance. Verified: all three files exist; the 07:45Z file runs from the live worktree, not the snapshot tree.
- §2 cites the reviewed APPROVED frozen-state run in `plans/work-p5-c1-c2-rerun-fix2-s24.md` (07:47:58Z–07:47:59Z, `--check OK: no drift`, exit 0, Python 3.11.2). Verified: that report exists, is approved by `plans/review-p5-c1-c2-rerun-fix2-s24.md`, and records the same C1 command, output, exit code, and C12 before/after hash set.
- §3 provides per-file SHA-256 comparisons for nine C1 input/output paths against the snapshot `manifest.json`. I independently ran the embedded verification script: all nine paths **MATCH**. Manifest digest `dbaf5a1d…` and snapshot id `p5-stable-s24-20261217T043400Z-07a76158` confirmed.
- §3.1 attributes the later run: all nine C1 input mtimes predate 07:47:58Z (newest is `gen_parity_goldens.py` at 2026-12-16T18:55:22Z); `--check` regenerates in memory and compares without rewriting inputs. Verified by reading the generator's `check()` function (lines 578–614): it builds goldens in memory and compares stable JSON/Rust-token content against committed files — read-only, no writes.

## Independent verification

- Generator imports (`gen_parity_goldens.py` L48–70): `memdio_rs` (`__init__.py`), `memdio.core.ecc`, `memdio.core.encoder`, `memdio.core.multichannel`; output paths are `codec_vectors.json`, `signals.bin`, `parity_goldens.rs`. The nine hashed paths cover all project-source imports and all three golden outputs. No native `.so` exists in the tree (glob for `memdio_rs_native*.so` returned nothing), so the pure-Python fallback is active — no compiled binary input is missing from the set.
- The referenced frozen-state report's C12 hash set (§2.2) matches live `sha256sum` of the five C12 files, confirming the run's working-tree state is distinct from the old snapshot but the C1 inputs match the snapshot bytes.
- No cargo rerun, no source edits, no Git mutations — confirmed by the report's own scope statements and the read-only review boundary.

## Notes (non-blocking)

- The fix includes `memdio_rs/_loader.py` in the nine-path set; the generator imports `memdio_rs` directly rather than through `_loader`, but including it is conservative and harmless.
- Standard-library and numpy dependencies are environment-level, not project source; correctly excluded from the hash comparison.

Read-only review; no files changed.

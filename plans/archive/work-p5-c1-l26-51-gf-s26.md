# P5-C1-L26-51-GF-S26 — L26-51 of `c1-goldens-check.txt`

**Task:** quote lines 26-51 verbatim of `phase5-results/c1-goldens-check.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size / lines | 3,003 B / 51 lines |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |

## L26-51 (verbatim)

```
                clean-HEAD claim.
Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python
Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2
                (Rust toolchain not used by this command; the crate side of the
                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)
Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check
Working dir   : /home/node/work/memdio
Exit code     : 0  →  PASS
================================================================================
COMMAND OUTPUT
--------------------------------------------------------------------------------
--check OK: no drift
EXIT=0
--------------------------------------------------------------------------------
GOLDEN FILES COMPARED BY --check
  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata
                                             fields are excluded from the stable
                                             comparison, see stable_document())
  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)
  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)
--------------------------------------------------------------------------------
NOTES
  - Re-run in this session against the current source state; previous file
    (2026-12-16T18:47Z) is superseded by this one.
  - No repository source was edited to produce this evidence.
================================================================================
```

Empty lines: . All lines end with a single LF.

## Result

L26-51 quoted above (the file's tail): the end of the dirty-state note, interpreter, tool versions (uv 0.13.5; Python 3.11.2; crate side pinned to 1.79.0 at capture), exact command, working dir, `Exit code : 0 → PASS`, and the COMMAND OUTPUT / GOLDEN FILES / NOTES sections (`--check OK: no drift`, `EXIT=0`). Whole file: 3,003 B, 51 lines, SHA-256 `68f5344e…5b739`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l26-51-gf-s26.md` | created (this report) |

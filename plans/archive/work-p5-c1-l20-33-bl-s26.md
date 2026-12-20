# P5-C1-L20-33-BL-S26 — L20-33 of `c1-goldens-check.txt`

**Task:** quote lines 20-33 verbatim of `phase5-results/c1-goldens-check.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size / lines | 3,003 B / 51 lines |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |

## L20-33 (verbatim)

```
                  tests/_parity_native.py
                  tests/test_codec_determinism.py
                  tests/test_loader_pipeline_parity.py
                  tests/test_native_python_byte_parity.py
                  tests/test_parity_native_locator.py
                This evidence describes exactly that dirty state; it is not a
                clean-HEAD claim.
Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python
Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2
                (Rust toolchain not used by this command; the crate side of the
                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)
Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check
Working dir   : /home/node/work/memdio
Exit code     : 0  →  PASS
```

L25-26 and L29-33 are continuation lines indented to align under the labels. L26 contains an em dash (`—`, U+2014); L33 an arrow (`→`, U+2192). All lines end with a single LF.

## Result

L20-33 quoted above: the tail of the dirty-state file list, the "not a clean-HEAD claim" note, interpreter and tool versions (uv 0.13.5, Python 3.11.2; Rust toolchain not used, crate pinned to 1.79.0), the exact goldens command, working dir, and `Exit code : 0 → PASS`. Whole file: 3,003 B, 51 lines, SHA-256 `68f5344e…5b739`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l20-33-bl-s26.md` | created (this report) |
